# karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw

## Resumen

VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw es una cuantización GGUF de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. El objetivo es permitir la inferencia de un modelo MoE de gran tamano en GPUs NVIDIA Volta (sm_70), es decir, Tesla V100 y Titan V, hardware que habitualmente queda fuera del soporte de los kernels modernos de atención y decodificación especulativa. La build es calibración-libre (zero-imatrix) y emplea recetas de cuantización específicas para los expertos enrutados del MoE, junto con proyecciones densas en Q8_0 y routers en BF16.

El modelo base es un transformer MoE con 40 capas de tronco, dimensión oculta de 2048, 256 expertos enrutados de los cuales 8 están activos más 1 experto compartido, y d_ff de 512. El repositorio declara 56.376.690.560 parámetros totales según safetensors, aunque el nombre comercial del modelo base indica 35B; la discrepancia probablemente refleja el conteo total incluyendo el experto compartido y la capa MTP embebida. La build incorpora además una adaptación al coreano mediante LoRA (m=0.15) fusionada en las proyecciones densas, y una capa MTP (multi-token prediction) oficial embebida para decodificación especulativa.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización orientada a hardware legacy (Volta) que no suele recibir optimizaciones; por otro, muestra un ecosistema de herramientas propio (VoltaXceed) que no es compatible con llama.cpp estándar, lo que condiciona fuertemente su adopción. El modelo está pensado para despliegues en V100 de 16 GB o 32 GB, con un shard PLE de 11,52 GB residente en RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas de tronco, H=2048, 256 expertos enrutados, 8 activos + 1 compartido, d_ff=512) con capa MTP embebida |
| Parametros totales | 56.376.690.560 (según safetensors); nombre comercial del base: 35B |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (no se especifica el número exacto de parámetros activos) |
| Longitud de contexto | Hasta 128K con KV en f16 en la configuración recomendada (4× V100-16GB o 1× V100-32GB) |
| Tipos de cuantizacion | VTQ_T4 (gate/up) y VTQ_T5 (down) en expertos MoE; Q8_0 en proyecciones densas; BF16 en routers; IQ4_NL en shard PLE; MTP con Q8_0 denso + IQ4_NL expertos |
| Idiomas soportados | Coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (tipos nativos VTQ_T2..VTQ_T5, IDs 64..69), dividido en 3 shards (00001-of-00003, etc.) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 40 capas de tronco, dimensión oculta de 2048, 256 expertos enrutados con 8 activos por token más un experto compartido, y dimensión de feed-forward de 512 por experto. Esta configuración mantiene un coste computacional por token relativamente bajo frente a un denso equivalente, lo que permite servir el modelo en GPUs con VRAM limitada si se acepta el coste de memoria de los pesos totales.

La cuantización VTQ 1.0 se aplica sin imatrix (calibración-libre) y se apoya en dos capas de diseño: una capa de bloques en disco GGUF de 128 elementos independientes por fila, segmentables entre offload a GPU, pipeline parallelism, tensor+expert parallelism y VRAM asimétrica; y una capa de super-tiles en memoria que se reordena en tiempo de carga mediante memcpy O(1) hacia tiles mma.sync.aligned.m8n8k4 de Volta, sin staging en SMEM, sin __syncwarp y sin multiplicaciones enteras. Los expertos enrutados usan VTQ_T4 para gate/up (SQNR 22,31 dB) y VTQ_T5 para down (SQNR 28,36 dB), con proyecciones densas en Q8_0 que incorporan una LoRA coreana (m=0.15) y routers en BF16.

La capa MTP oficial (blk.40) proviene de la actualización oficial de Qwen del 7 de diciembre de 2026 (commit e45bb95) y se embebe con Q8_0 en denso e IQ4_NL en expertos, sin GPUs adicionales. Se incluye además un vocabulario draft de 64K que preserva Hangul. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset, al no estar incluida en la información proporcionada.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento multi-paso y decodificación especulativa mediante la capa MTP embebida y, opcionalmente, drafters auxiliares (karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 o DFlash2-B16).
- Soporte de peticiones estructuradas JSON/GBNF, según la model card, que indica que las solicitudes estructuradas pasan sin alteración con el language guard activo.
- Adaptación específica al coreano con reducción de la probabilidad de fuga de tokens extranjeros de 87,7× (de 1,9206 % a 0,0219 %).
- Language guard automático (--lang-guard auto) que, según el autor, mantiene fugas CJK en 0/15 mientras deja pasar prompts en chino y japonés.
- Servidor HTTP compatible con OpenAI y Ollama mediante el binario vx serve.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura Volta existente: organizaciones con Tesla V100 en rack pueden servir un MoE de 35B sin migrar a Ampere o Hopper, usando 4× V100-16GB o 1× V100-32GB con contexto de 128K en KV f16.
- Asistencia conversacional en coreano: la LoRA coreana fusionada y el language guard reducen la fuga de tokens de otros idiomas, lo que resulta útil en atención al cliente o asistentes internos donde las respuestas deben mantenerse en coreano.
- Generación de contenido multilingüe ko/en/zh: el modelo cubre los tres idiomas declarados y puede emplearse en pipelines de traducción o redacción con contexto largo.
- Prototipado e investigación en cuantización: la build documenta recetas VTQ_T4/T5 con métricas SQNR medibles, lo que la hace útil como referencia para estudiar el impacto de la cuantización en MoE.
- Servicio compatible con OpenAI/Ollama: al exponer un endpoint HTTP compatible, puede integrarse como backend en herramientas que ya consumen la API de OpenAI, sustituyendo el endpoint.
- Evaluación de decodificación especulativa: con la capa MTP embebida y la posibilidad de acoplar drafters auxiliares, sirve para medir ganancias de throughput en Volta (el autor reporta hasta 663,5 tok/s en configuraciones 2× V100 con VTQ-5.1bpw).
- Experimentación con paralelismo asimétrico: la capa de bloques segmentables permite repartir el modelo entre GPUs de distinta VRAM, útil en clústeres heterogéneos de V100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas internas de cuantización y throughput:

| Metrica | Valor reportado |
|---|---|
| SQNR expertos gate/up (VTQ_T4) | 22,31 dB |
| SQNR expertos down (VTQ_T5) | 28,36 dB |
| Throughput pico (VTQ-5.1bpw, 2× V100-SXM2-16GB, TP-2 + DFlash2-B16) | 663,5 tok/s |
| Ganancia frente a FITQ-5.1bpw | +10 % a +31,7 % |
| Reducción de fuga de tokens extranjeros (LoRA coreana) | 87,7× (1,9206 % → 0,0219 %) |
| Fugas CJK con --lang-guard auto | 0/15 |

## Requisitos de hardware

- VRAM estimada: núcleo del modelo de 21,85 GB (4,87 bpw) más un shard PLE de 11,52 GB que reside en RAM del host, no en VRAM.
- GPU recomendadas: 4× Tesla V100-16GB o 1× Tesla V100-32GB como configuración flagship equilibrada con KV f16 a 128K. También puede ejecutarse en 2× V100-16GB según la tabla de tiers del autor para niveles inferiores.
- GPUs consumer: no se documenta soporte para RTX 4090 u otras arquitecturas consumer; el modelo está compilado específicamente para sm_70 (Volta) y requiere VoltaXceed.
- Opciones de despliegue: únicamente VoltaXceed (binario vx), con subcomandos chat y serve. No es compatible con llama.cpp estándar; el autor remite a karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0 para una referencia de 8 bits compatible con llama.cpp.
- Latencia y throughput: el autor reporta hasta 663,5 tok/s en 2× V100-SXM2-16GB con VTQ-5.1bpw y drafter DFlash2-B16, con un consumo 20-25 W menor por tarjeta que FITQ-5.1bpw. No se reportan cifras para esta build de 4,5 bpw en concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw (esta ficha) | 56,38B totales (MoE, 8+1 activos) | 128K (KV f16) | VTQ_T4/T5 + Q8_0 + BF16 | Apache 2.0 | Volta (V100/Titan V) |
| VX-Qwen4-35B-A3B-KO-VTQ-5.1bpw (mismo autor) | 56,38B totales | 128K (KV f16) | VTQ_T5/T5 | Apache 2.0 | 2× V100-16GB / 4× V100-16GB / 1× V100-32GB |
| VX-Qwen4-35B-A3B-KO-Q8_0 (mismo autor) | 56,38B totales | no disponible | Q8_0 | Apache 2.0 | 4× V100-16GB / 2× V100-32GB; compatible con llama.cpp |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B (nombre comercial) | no disponible | BF16 original | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total de VoltaXceed: los tipos de tensor VTQ_T2..VTQ_T5 (IDs 64..69) no son estándar en llama.cpp, por lo que el modelo no puede cargarse con las herramientas habituales (llama.cpp, Ollama, vLLM, TGI) sin adaptaciones.
- Restricción de hardware: diseñado para sm_70 (Volta); no se garantiza funcionamiento en Ampere, Hopper, Ada o arquitecturas consumer.
- El shard PLE de 11,52 GB debe residir en RAM del host, lo que exige al menos esa cantidad de memoria libre además de la VRAM.
- El conteo de parámetros declarado (56,38B) no coincide con el nombre comercial del base (35B); conviene verificar el conteo real antes de dimensionar infraestructura.
- La adaptación al coreano es una LoRA fusionada de magnitud moderada (m=0.15); la reducción de fugas reportada es una métrica del autor y no ha sido validada de forma independiente.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8G, etc.), por lo que el rendimiento en tareas downstream no está verificado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime propietario de facto (VoltaXceed) puede condicionar el despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-VTQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio VTQ (especificación y codec): https://github.com/wjsghk7664/VTQ
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Referencia Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Tiers de la escalera VTQ: 2.2bpw, 2.8bpw, 3.4bpw, 3.7bpw, 4.2bpw, 5.1bpw (todos bajo https://huggingface.co/karwin7664/)
