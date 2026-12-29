# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw es una cuantización GGUF v3 del modelo base Qwen/Qwen4-35B-A3B publicada por el usuario karwin7664. El artefacto emplea el esquema propietario VTQ 1.0 (Volta Tensor-Core Lattice Quantization) con una tasa de 4,5 bits por peso, sin calibración (zero-imatrix), diseñado de forma explícita para ejecutarse de forma nativa sobre NVIDIA Volta (sm_70), es decir, Tesla V100 y Titan V, mediante el motor de inferencia VoltaXceed del mismo autor.

El modelo conserva la topología MoE del Qwen4-35B-A3B original: 40 capas de tronco, dimensión oculta H=2048, 256 expertos enrutados con 8 activos más 1 compartido y d_ff=512. Los metadatos del Hub informan de 56.376.690.560 parámetros totales, el repositorio ocupa 33,4 GB y se distribuye en dos piezas: un núcleo GPU de 21,85 GB y un shard PLE en IQ4_NL de 11,52 GB residente en RAM. En la ficha se indica compatibilidad con decodificación especulativa mediante un drafter MTP embebido y que el modelo se publica con licencia Apache 2.0.

La relevancia de esta publicación es de nicho pero concreta: permite servir un MoE de decenas de miles de millones de parámetros en hardware Volta de segunda mano (V100 de 16 GB), con un adaptador LoRA coreano (KO-LoRA, m=0.15) orientado a reducir fugas de tokens hacia otros idiomas, lo que lo hace interesante para despliegues en coreano sobre GPUs que oficialmente no soportan las cuantizaciones estándar optimizadas para Ampere o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp): 40 capas de tronco, H=2048, 256 expertos enrutados, 8 activos + 1 compartido, d_ff=512 |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | No disponible (la model card no indica el recuento exacto de activos pese a la nomenclatura "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ 1.0 a 4,5 bpw: expertos enrutados en VTQ_T4 (gate/up) y VTQ_T5 (down); proyecciones densas en Q8_0 sin pérdida; routers en BF16; shard PLE en IQ4_NL |
| Idiomas soportados | Coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (bloques en disco de 128 elementos, reordenados en carga a super-tiles m8n8k4 de Volta) |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo qwen4exp con 40 capas de tronco, dimensión oculta 2048, 256 expertos enrutados por capa con 8 activos más un experto compartido y dimensión de feed-forward de 512 por experto. La cuantización VTQ 1.0 aplica recetas diferenciadas: VTQ_T4 en las matrices gate y up de los expertos enrutados y VTQ_T5 en down, con SQNR declarados de 22,31 dB y 28,36 dB respectivamente (equivalentes, según el autor, a un grado Q5_K_M); las proyecciones densas se mantienen en Q8_0 y los routers en BF16. El formato presenta una estructura de dos capas: bloques en disco de 128 elementos por fila, 100 % divisibles para offload a una sola GPU, pipeline parallel y tensor/expert parallel, que se reordenan en tiempo de carga mediante memcpy O(1) en super-tiles Quadpair de instrucción mma.sync.aligned.m8n8k4, con 0 B de staging en SMEM, sin sincronizaciones warp y sin multiplicaciones enteras en el camino caliente.

Sobre el entrenamiento del modelo base, la ficha de esta cuantización no aporta datos: no se indica número de tokens, composición del dataset, ni fases de RLHF o DPO. Sí se documenta una adaptación al coreano mediante KO-LoRA con magnitud m=0.15 integrada en las proyecciones densas Q8_0, que reduce la probabilidad de fuga de tokens extranjeros de 1,9206 % a 0,0219 % (factor de 87,7×) y que, combinada con la opción `--lang-guard auto` de VoltaXceed, lleva las fugas CJK a 0/15 sin bloquear prompts en chino o japonés ni peticiones JSON/GBNF. La cuantización se describe como libre de calibración (zero-imatrix) y se acompaña de un drafter MTP oficial (etiquetado "Dec 7") embebido para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento multi-paso de tipo MoE con 8 expertos activos más uno compartido por token.
- Decodificación especulativa mediante un drafter MTP embebido (la model card cita hasta 663,5 tok/s "exact lossless" en configuraciones concretas con VTQ-5.1bpw, TP-2 y DFlash2-B16 sobre 2× V100-SXM2-16GB).
- Salida estructurada mediante gramáticas JSON y GBNF (compatibles con el modo de inferencia de VoltaXceed).
- Adaptación lingüística al coreano que penaliza las fugas hacia otros idiomas; `--lang-guard auto` filtra fugas CJK.
- Ejecución nativa en GPU NVIDIA Volta (sm_70) mediante instrucciones mma.sync.aligned.m8n8k4.
- Soporte declarado de offload parcial GPU + shard residente en RAM (PLE en IQ4_NL).
- No se documentan capacidades de visión, audio, tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Atención al cliente en coreano sobre hardware de segunda mano: el modelo traduce y responde en coreano con un LoRA específico que reduce a 0,0219 % la probabilidad de fuga hacia otros idiomas, útil en centros de contacto que despliegan sobre V100 existentes.
- Despliegue de un MoE grande en una sola V100 de 16 GB con shard PLE en RAM: los 21,85 GB de núcleo GPU más 11,52 GB de PLE en RAM permiten servir el modelo con offload parcial sin adquirir hardware Ampere o superior.
- Generación estructurada en producción en inglés o chino: la salida en gramáticas JSON/GBNF, compatible con `--lang-guard auto`, evita que las peticiones estructuradas se contaminen por cambios de idioma.
- Procesamiento de documentos bilingües coreano-inglés: el modelo cubre tres idiomas (ko, en, zh) y el LoRA reduce deriva lingüística en textos mixtos.
- Evaluación comparativa de esquemas de cuantización en Volta: utilizable como referencia para comparar VTQ 1.0 frente a formatos estándar (IQ4_NL, Q5_K_M) en arquitecturas sm_70.
- Prototipado conversacional con decodificación especulativa: el drafter MTP embebido permite medir ganancias de throughput frente a decodificación autoregresiva sin añadir un segundo modelo externo.
- Banca o análisis financiero en coreano con hardware heredado: el modelo mantiene coherencia lingüística en producción y se ejecuta en GPUs de datacenter de generaciones anteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. La model card sí aporta métricas internas:

| Métrica | Valor |
|---|---|
| SQNR expertos gate/up (VTQ_T4) | 22,31 dB |
| SQNR expertos down (VTQ_T5) | 28,36 dB |
| Fuga de tokens extranjeros (KO-LoRA m=0.15) | 1,9206 % → 0,0219 % (87,7×) |
| Fugas CJK con `--lang-guard auto` | 0/15 |
| Throughput citado (2× V100-SXM2-16GB, TP-2 + DFlash2-B16, VTQ-5.1bpw) | 663,5 tok/s exact lossless, +10 % a +31,7 % frente a FITQ-5.1bpw; −20 a −25 W por tarjeta |

No hay resultados de benchmarks de calidad de razonamiento ni de código en la información disponible.

## Requisitos de hardware

- Núcleo GPU: 21,85 GB; shard PLE residente en RAM: 11,52 GB en IQ4_NL. Repositorio completo en disco: 33,4 GB.
- GPU objetivo primaria: NVIDIA Volta sm_70 (Tesla V100, V100-SXM2-16GB, Titan V).
- GPU compatibles declaradas por el autor: Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100 SXM5/PCIe/NVL, H200, GH200) y Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark).
- Cabe en consumer GPU solo combinando offload: 21,85 GB de núcleo GPU exceden una RTX 4090 (24 GB) cuando se suman buffers y el shard PLE en RAM, pero la estructura de bloques permite repartir cargas en configuraciones TP/EP asimétricas entre varias GPU.
- Despliegue: el modelo está diseñado para CUDAXceed (núcleo unificado) y para su fork VoltaXceed; el autor publica forks para Turing, Ampere, Ada, Hopper y Blackwell y la herramienta de cuantización VTQ. No se menciona compatibilidad con llama.cpp, vLLM ni TGI estándar.
- Latencia/throughput: la única cifra publicada es 663,5 tok/s en configuración 2× Tesla V100-SXM2-16GB con TP-2 y drafter DFlash2-B16 sobre VTQ-5.1bpw; no se reporta latencia p50/p95 ni consumo para esta variante de 4,5 bpw.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | GPU objetivo | Licencia |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw | 56,38 B totales (MoE) | No disponible | VTQ 1.0 4,5 bpw + Q8_0 + IQ4_NL (PLE) | Volta sm_70 nativa (compatible con Turing, Ampere, Ada, Hopper, Blackwell) | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 56,38 B (según metadatos del Hub) | No disponible | Peso completo (no cuantizado) | GPU de datacenter modernas | Apache 2.0 |
| Cuantizaciones GGUF estándar (Q4_K_M, IQ4_NL) | Depende del modelo base | No disponible | Q4_K_M / IQ4_NL | Ampere o superiores (Volta sin kernels optimizados) | Según base |

No se han localizado en la información disponible comparativas directas con otros MoE cuantizados de tamaño similar (p. ej. Mixtral o Qwen-MoE de otras generaciones). Tampoco hay números de rendimiento comparables para esta variante de 4,5 bpw.

## Limitaciones y advertencias

- El alcance de idiomas es ko, en y zh; el comportami­ento en otros idiomas no está documentado y el LoRA de coreano puede penalizar deliberadamente tokens extranjeros, lo que afecta a mezclas de idiomas no soportadas.
- No hay datos de benchmarks de calidad de razonamiento, matemáticas o código; el rendimiento cualitativo frente al base sin cuantizar no está verificado con evaluaciones públicas.
- Riesgo de alucinación y sesgos: la model card no documenta evaluaciones de sesgo ni de seguridad, y una cuantización a 4,5 bpw puede degradar ligeramente la fidelidad del modelo base.
- La cuantización emplea un formato propietario (VTQ 1.0, GGUF v3 con bloques específicos) que requiere kernels adaptados (VoltaXceed, CUDAXceed o sus forks); el uso en llama.cpp, vLLM, TGI u Ollama estándar no está confirmado.
- El autor (karwin7664) es un contribuidor individual, no el equipo original de Qwen; el modelo base es Qwen/Qwen4-35B-A3B, pero la cuantización y el LoRA de coreano son trabajo adicional no revisado por el equipo base.
- El rendimiento citado (663,5 tok/s) se refiere a una configuración concreta (VTQ-5.1bpw, no esta variante de 4,5 bpw), con dos GPU V100-SXM2-16GB y un drafter externo DFlash2-B16; no debe extrapolarse a una sola tarjeta ni a otros tamaños.
- La decodificación especulativa con drafter MTP embebido depende de que el motor de inferencia soporte la característica; su uso en otros motores no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento depende también de la licencia del modelo base (también Apache 2.0 en los metadatos).
- El shard PLE (11,52 GB) reside en RAM; en máquinas con poca RAM o anchos de banda bajos el rendimiento se degrada de forma significativa.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y guía de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
