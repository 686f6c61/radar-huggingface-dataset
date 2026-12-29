# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw es una cuantización en formato GGUF v3 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 bajo el esquema VTQ 1.0 (Volta Tensor-Core Lattice Quantization). El modelo base es un transformer de tipo Mixture of Experts (MoE) con 40 capas troncales, dimensión oculta H = 2048, 256 expertos enrutados con 8 activos más 1 experto compartido, y d_ff = 512. El repositorio ocupa 32,0 GB y declara 56.376.690.560 parámetros totales según los metadatos del Hub.

La pieza diferencial de esta publicación es el esquema de cuantización: VTQ 1.0, sin calibración ni imatrix, con 4,2 bits por peso (bpw) y un diseño de bloques de 128 elementos en disco que se reorganizan en tiempo de carga en supertiles «[M=8 × K=128]» compatibles con la instrucción `mma.sync.aligned.m8n8k4` de las GPU Volta (Tesla V100 y Titan V, sm_70). Según la model card, la build está pensada para ejecutarse con VoltaXceed: 20,50 GB en la GPU y 11,52 GB en RAM compartida mediante un shard PLE en IQ4_NL, más un drafter MTP oficial integrado para decodificación especulativa.

Es relevante para desarrolladores e investigadores que mantienen hardware Volta fuera del ciclo de obsolescencia. La cuantización propietaria, el ecosistema de inferencia asociado (CUDAXceed y sus forks por arquitectura: TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) y una adaptación lingüística coreana (KO-LoRA m=0,15) convierten esta build en un artefacto muy especializado, no en una alternativa genérica al modelo base en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp): 40 capas troncales, H = 2048, d_ff = 512, 256 expertos enrutados, 8 activos + 1 compartido |
| Parámetros totales | 56.376.690.560 según metadatos del Hub (etiqueta nominal 35B-A3B) |
| Parámetros activos | 8 expertos enrutados activos + 1 compartido (cifra exacta de parámetros activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | VTQ 1.0 a 4,2 bpw: VTQ_T4 en expertos MoE (gate/up y down, SQNR 21,83 dB), Q8_0 en proyecciones densas, BF16 en routers; shard PLE en IQ4_NL (11,52 GB); bloques GGUF v3 de 128 elementos |
| Idiomas soportados | coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 |
| Tamaño del repositorio | 32,0 GB |
| Decodificación especulativa | Drafter MTP oficial (7 de diciembre) integrado |
| Ecosistema de ejecución | CUDAXceed (hub), VoltaXceed (principal, V100/Titan V), forks Turing/Ampere/Ada/Hopper/Blackwell |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es una arquitectura MoE de 40 capas con normalización y proyecciones de tipo transformer: 256 expertos enrutados, de los cuales 8 se activan por token, más un experto compartido siempre activo; la dimensión de la capa feed-forward es d_ff = 512 y la dimensión oculta H = 2048. El checkpoint aquí publicado no entrena el modelo: lo cuantiza mediante VTQ 1.0 (calibración cero, sin imatrix), con recetas distintas para expertos y capas densas. La model card detalla una organización en dos capas: bloques de 128 elementos en disco independientes por fila (sliceables para offload a 1 GPU, PP, TP+EP y reparto asimétrico de VRAM) que se reordenan al cargar mediante `memcpy` O(1) en supertiles Volta de 8×128 para ejecutar con `mma.sync.aligned.m8n8k4`, sin staging en memoria compartida, sin `__syncwarp` y sin instrucciones de multiplicación entera.

Los datos de entrenamiento originales del modelo base no se detallan en la información disponible; no se especifican el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí documenta la publicación es una adaptación lingüística coreana (KO-LoRA con magnitud 0,15) incorporada en las proyecciones densas Q8_0, que según el autor reduce la probabilidad de fuga de tokens extranjeros de 1,9206 % a 0,0219 % (factor 87,7×). La build afirma alcanzar 663,5 tok/s en decodificación especulativa sin pérdida exacta con el preset VTQ-5,1bpw sobre 2× Tesla V100-SXM2-16GB (TP-2 más DFlash2-B16), y un 10 % a 31,7 % más rápido que FITQ-5,1bpw con 20–25 W menos de consumo por tarjeta. Cualquier pretensión de exactitud de esos números es del autor: no consta una evaluación en un framework independiente en la información proporcionada.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento y generación de código (capacidades heredadas del modelo base; no se detallan evals).
- Integración de decodificación especulativa mediante drafter MTP (Multi-Token Prediction) oficial.
- Respuesta a peticiones con estructuras JSON y GBNF (la model card indica que el modo `--lang-guard auto` de VoltaXceed no altera las peticiones estructuradas).
- Arquitectura MoE con enrutado disperso: 8 expertos activos de 256, lo que reduce el coste por token frente a un modelo denso de equivalencia nominal.
- Capacidad multilingüe limitada a los tres idiomas declarados; no se enumeran capacidades de visión, audio ni tool calling.
- No se informa de soporte de function calling ni de modos de razonamiento extendido en la información disponible.

## Casos de uso

- Servicio de chat en coreano en producción sobre Tesla V100: la build está optimizada para `sm_70` y declara un modo de protección de idioma (`--lang-guard auto`) que evita la fuga de tokens en alfabetos no deseados sin bloquear peticiones legítimas en chino o japonés.
- Despliegue de bajo consumo en clústeres con V100 de segunda mano: los shards en Q8_0 y el reparto 20,5 GB GPU + 11,52 GB RAM permiten ejecutar un MoE de 56.376.690.560 parámetros con una sola tarjeta de 16 GB mediante offload parcial y el shard PLE en IQ4_NL.
- Inferencia de alta velocidad con MTP: el drafter especulativo integrado permite aprovechar los ratios de aceptación reportados por el autor (hasta 663,5 tok/s en configuración TP-2) en pipelines de generación de texto conversacional de gran volumen.
- Cuantización de referencia para llevar modelos MoE a cuantizaciones sub-5 bpw sin proceso de calibración: útil en entornos sin dataset de calibración o con ciclos de iteración de cuantización muy cortos.
- Comparativa de esquemas de cuantización en investigación: VTQ_T4 frente a Q4_K_M (la model card afirma bloques MoE un 8,3 % menores con SQNR 21,83 dB) sirve para estudiar el compromiso tamaño/calidad en arquitecturas MoE.
- Punto de partida para fine-tuning o adaptaciones LoRA: la licencia Apache-2.0 del base permite derivados, y el patrón KO-LoRA documentado muestra cómo aplicar adaptaciones de idioma sobre proyecciones densas de una cuantización Q8_0.
- Validación de kernels y compilation tier en CUDAXceed: el formato descompone el modelo en disco en bloques que permiten probar offload, PP, TP+EP y consumo asimétrico de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni otros del modelo base) en la información disponible.

Los únicos datos numéricos de rendimiento que aparecen en la model card son del propio esquema de cuantización, no evaluaciones estándar de calidad:

| Medida | Valor declarado por el autor |
|---|---|
| SQNR expertos MoE (gate/up y down) | 21,83 / 21,83 dB |
| Reducción de tamaño de bloques MoE frente a Q4_K_M | −8,3 % |
| Throughput VTQ-5,1bpw en 2× Tesla V100-SXM2-16GB (TP-2 + DFlash2-B16) | hasta 663,5 tok/s (speculative exact lossless) |
| Mejora frente a FITQ-5,1bpw | +10 % a +31,7 % |
| Ahorro de consumo frente a FITQ-5,1bpw | 20–25 W por tarjeta |
| Reducción de fuga de tokens extranjeros (KO-LoRA m=0,15) | 1,9206 % → 0,0219 % (factor 87,7×) |

## Requisitos de hardware

- VRAM: 20,50 GB en GPU más 11,52 GB en RAM compartida para el shard PLE, según la card. En un V100 de 16 GB, la GPU no aloja todo el modelo: están previstos offload parcial y reparto asimétrico por el diseño de bloques sliceables.
- GPU objetivo: Tesla V100 y Titan V (`sm_70`, Volta) con VoltaXceed. El hub CUDAXceed declara compatibilidad con `sm_61..sm_121a`; hay forks para Turing (T4, 2080 Ti), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell (B200, RTX 50).
- Consumo: la model card cita aproximadamente 20–25 W menos por tarjeta en el preset VTQ-5,1bpw comparado con FITQ-5,1bpw (cifras absolutas no disponibles).
- Opciones de despliegue: explícitamente CUDAXceed, VoltaXceed y los forks por arquitectura; VTQ (el cuantizador) genera los GGUF v3. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 663,5 tok/s en 2× V100-SXM2-16GB TP-2 con spec decoding (dato del autor); no hay números para otras configuraciones.

## Comparativa con modelos similares

| Aspecto | Esta build (VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw) | Qwen/Qwen4-35B-A3B (base) | Cuantizaciones GGUF estándar del base (Q4_K_M/Q5_0) |
|---|---|---|---|
| Arquitectura | MoE 256/8+1, 40 capas, H=2048 | MoE 256/8+1, 40 capas, H=2048 | Ídem |
| Parámetros totales | 56.376.690.560 (metadatos) | no disponible en esta ficha | no disponible en esta ficha |
| Contexto | no disponible | no disponible | no disponible |
| Cuantización | VTQ 1.0, 4,2 bpw, sin imatrix | BF16 (formato de referencia) | Q4_K_M, Q5_0, IQ4_NL y variantes |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 (heredada) |
| Motor compatible | CUDAXceed / VoltaXceed y forks | Transformers, frameworks estándar | llama.cpp, vLLM y ecosistema GGUF |
| Orientación | V100 `sm_70`, decodificación especulativa MTP | Uso general | Uso general en GPUs modernas |

No hay datos de benchmark del modelo base ni de cuantizaciones alternativas en la información disponible para comparar calidad de forma rigurosa; la única comparación numérica declarada (VTQ_T4 frente a Q4_K_M, 21,83 dB de SQNR y bloques MoE un 8,3 % menores) procede del autor y no de una evaluación independiente.

## Limitaciones y advertencias

- La cuantización VTQ 1.0 es un esquema propietario del autor: sin CUDAXceed o los forks de arquitectura no hay garantía de que el GGUF v3 resultante se ejecute en llama.cpp, vLLM u otras herramientas convencionales.
- El shard PLE en IQ4_NL (11,52 GB) requiere RAM compartida: en máquinas con poca RAM o sin soporte de memoria unificada, el modelo puede no cargar.
- El modelo base no detalla dataset de entrenamiento, fases de alineamiento (RLHF/DPO) ni composición; no se puede inferir su calidad fuera del idioma o dominio de entrenamiento.
- Idiomas declarados: solo coreano, inglés y chino. El resto de idiomas debe tratarse como no evaluado, aunque el autor documenta el modo `--lang-guard auto` para controlar fugas.
- Riesgo de alucinación: no hay evaluaciones publicadas de fidelidad, factualidad ni seguridad en esta build; un checkpoint cuantizado a 4,2 bpw con experts en SQNR 21,83 dB puede degradar tareas sensibles a precisión numérica y al razonamiento largo.
- Las cifras de throughput, SQNR y ahorro energético son del autor; no constan reproducciones independientes.
- La build integra una adaptación LoRA coreana (KO-LoRA m=0,15) que modifica el comportamiento del modelo base en lenguas no coreanas: no es un checkpoint neutro y puede afectar la calidad relativa en inglés y chino.
- Licencia Apache-2.0: uso comercial permitido, pero mantenida exclusivamente sobre el modelo base; las herramientas extra (CUDAXceed, VTQ) tienen sus propias condiciones y conviene revisarlas antes de redistribuir la cadena de ejecución.
- En producción hay que fijar versión de CUDAXceed/VoltaXceed y del drafter MTP, ya que la model card anuncia cambios y tier de compilación distintos por arquitectura (`src/arch/execution_tier.h`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (V100/Titan V): https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y guía de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
