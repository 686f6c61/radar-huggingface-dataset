# karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ

## Resumen

VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ es una cuantizacion GGUF en formato propietario VTQ 1.0 (VoltaXceed-Dense) del modelo multimodal Muse-Glimmer-1.5-30B-Uncensored, un vision-language model de 30B parametros derivado de meta-models/Muse-Glimmer-1.5-30B y editado para eliminar rechazos (abliterated). Lo publica el usuario karwin7664 y esta disenado especificamente para ejecutarse en GPUs Volta (Tesla V100, sm_70) mediante el motor VoltaXceed-Dense (vxd), con soporte nativo de decodificacion especulativa DFlash-2.

El paquete incluye tres niveles de cuantizacion (VTQ_T3P5, VTQ_T4 y VTQ_T5), un drafter especulativo de 5 capas y dos variantes del encoder de vision (mmproj) de 50 capas. La propuesta principal es conseguir inferencia de un modelo de 30B con vision y contexto de 32K dentro de una unica Tesla V100 de 16 GB sin offload a CPU, algo relevante para entornos con hardware Volta heredado que no pueden usar kernels optimizados para Ampere o superiores.

Su relevancia practica es acotada: no es un modelo nuevo, sino una redistribucion cuantizada y sin censura de un modelo base, orientada a despliegues en hardware especifico. La licencia Apache-2.0 y la verificacion de checksums SHA-256 facilitan su auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language model); el modelo base es Muse-Glimmer-1.5-30B, con vision tower de 50 capas |
| Parametros totales | 30B (modelo base); 2.772.159.744 parametros reportados en metadatos del Hub para los pesos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia de las pruebas) |
| Tipos de cuantizacion | VTQ 1.0 Quadpair en tres niveles: VTQ_T3P5 (3.625 bpw, 18.93 dB SQNR), VTQ_T4 (4.125 bpw, 22.31 dB SQNR), VTQ_T5 (5.125 bpw, 28.37 dB SQNR); drafter DFlash-2 en VTQ_T4 + Q8_0; mmproj en VTQ_T5 y VTQ_T4 |
| Idiomas soportados | Ingles (en), coreano (ko), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF con cuantizacion VTQ 1.0 (requiere el motor VoltaXceed-Dense `vxd`; no es GGUF estandar compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un vision-language model de arquitectura transformer densa con un encoder de vision de 50 capas acoplado a un modelo de lenguaje de 30B parametros. La variante "Uncensored" procede de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que segun la model card edita unicamente 104 matrices `self_attn.o_proj` y `mlp.down_proj`, reduciendo los rechazos de 99/100 a 5/100 con MMLU sin cambios (87.7% a 87.7%) y una deriva KL de 0.017 sobre entradas inocuas. El resto de tensores (vision tower, embeddings, lm_head y normalizaciones) permanecen identicos al modelo base meta-models/Muse-Glimmer-1.5-30B.

La innovacion tecnica principal de esta distribucion es la cuantizacion VTQ 1.0, que mapea directamente a los Tensor Cores FP16 m8n8k4 de Volta, y el empaquetado conjunto de un drafter especulativo DFlash-2 de 5 capas y del encoder de vision en el mismo repositorio. El motor VoltaXceed-Dense implementa decodificacion especulativa con verificacion lossless (`--no-relax`), con factores de aceptacion E[tau] medidos entre 2.97 y 12.75 segun el tipo de tarea. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre el proceso de alineacion (RLHF/DPO) empleado por meta-models.

## Capacidades

- Generacion de texto en ingles y coreano, con soporte multilingue adicional.
- Razonamiento, generacion de codigo y matematicas (heredados del modelo base de 30B).
- Vision-language: entrada de imagen y texto (pipeline image-text-to-text), con encoder de 50 capas.
- Decodificacion especulativa lossless mediante el drafter DFlash-2 incluido.
- Generacion de JSON libre y guiada por gramatica (verificado en las pruebas con `guided=yes`).
- Capacidad de seguir instrucciones estructuradas y generacion de codigo (binary_search, hash-map en los suites de prueba).
- Comportamiento "uncensored"/abliterated: menor tasa de rechazos ante peticiones que el modelo base rechazaria.
- No se menciona soporte explicito de tool calling, function calling ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Despliegue en hardware Volta heredado: ejecutar un modelo de 30B con vision y 32K de contexto en una Tesla V100 de 16 GB sin offload a CPU, aprovechando VTQ_T4 (13.39 GiB) y el drafter DFlash-2.
- Servicio de inferencia de alto rendimiento en V100: con 2x V100 NVLink TP=2 y VTQ_T4 se reportan 478 tok/s; con VTQ_T5, 382 tok/s, adecuado para servir peticiones concurrentes con batching continuo.
- Analisis de imagenes con preguntas y respuestas (VLM Q&A): usando VTQ_T3P5 + DFlash-2 + mmproj VTQ_T5 en una V100 de 16 GB (125.63 tok/s medidos en Q&A a 224x224).
- Generacion de JSON estructurado para integracion en pipelines: la generacion guiada por gramatica (160.02 tok/s en EN) permite producir salidas parseables para APIs y ETL.
- Generacion de codigo asistida en entornos con GPU antigua: 178.41 tok/s en tareas de codigo EN con DFlash-2, util para autocompletado o generacion de funciones.
- Investigacion sobre cuantizacion y decodificacion especulativa: el repositorio incluye checksums SHA-256 y datos de SQNR por nivel, util para reproducir experimentos de compresion y verificacion lossless.
- Aplicaciones en coreano: el modelo reporta buen rendimiento en `sparkDash-KO` (254.70 tok/s en estructurado), adecuado para asistentes en ese idioma.

## Benchmarks y rendimiento

Rendimiento medido en Tesla V100-SXM2-16GB (300W/300W) con VoltaXceed-Dense v0.1.4, `--ctx 32768`, `--max-tokens 256`, Best-of-3, `--no-relax` (verificacion lossless):

| Hardware y tier | Suite | Temp | Throughput (tok/s) | E[tau] |
|---|---|---|---|---|
| 1x V100 16GB · VTQ_T4 (AR puro) | sparkDash EN Code | 0.0 | 38.93 | 1.00 |
| 1x V100 16GB · VTQ_T4 + DFlash-2 | sparkDash EN Structured | 0.0 | 288.13 | 12.14 |
| 1x V100 16GB · VTQ_T4 + DFlash-2 | sparkDash EN Code | 0.0 | 178.41 | 7.50 |
| 1x V100 16GB · VTQ_T4 + DFlash-2 | sparkDash EN Prose | 0.0 | 101.22 | 3.92 |
| 1x V100 16GB · VTQ_T4 + DFlash-2 | sparkDash EN Free JSON | 0.0 | 161.15 | 6.71 |
| 1x V100 16GB · VTQ_T4 + DFlash-2 | sparkDash EN Grammar-Guided JSON | 0.0 | 160.02 | 7.50 |
| 1x V100 16GB · VTQ_T4 + DFlash-2 | sparkDash-KO Structured | 0.0 | 254.70 | 11.09 |
| 1x V100 16GB · VTQ_T4 + DFlash-2 | sparkDash-KO Code | 0.0 | 167.29 | 6.89 |
| 1x V100 16GB · VTQ_T4 + DFlash-2 | sparkDash-KO Prose | 0.0 | 78.37 | 2.97 |
| 1x V100 16GB · VTQ_T4 + DFlash-2 | sparkDash-KO Free JSON | 0.0 | 148.86 | 6.22 |
| 1x V100 16GB · VTQ_T3P5 + DFlash-2 | sparkDash EN Structured | 0.0 | 245.53 | 12.75 |
| 1x V100 16GB · VTQ_T3P5 + DFlash-2 | sparkDash EN Code / KO Code | 0.0 | 133.13 / 164.33 | 6.54 / 7.97 |
| 1x V100 16GB · VTQ_T3P5 + DF2 + Vision T5 | VLM Q&A 224x224 | 0.0 | 125.63 | no disponible |

Calidad de cuantizacion (SQNR medio): VTQ_T3P5 18.93 dB, VTQ_T4 22.31 dB, VTQ_T5 28.37 dB; drafter DFlash-2 22.30 dB; mmproj VTQ_T5 28.36 dB y VTQ_T4 22.30 dB. El MMLU del modelo base se mantiene en 87.7% tras la edicion uncensored. No se han publicado resultados de benchmarks academicos adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: VTQ_T4 ocupa 13.39 GiB y cabe en una V100 de 16 GB con DFlash-2 y 32K KV (14.87/15.51 GiB, 0% offload); VTQ_T3P5 ocupa 11.77 GiB y permite ademas el mmproj de vision VTQ_T5 (649.5 MiB libres); VTQ_T5 ocupa 16.64 GiB, requiere 2x V100 o una V100 de 32 GB.
- GPU objetivo: Tesla V100-SXM2-16GB (sm_70) y V100 de 32 GB; tambien se menciona soporte Ampere sm_86. No hay soporte documentado para GPUs consumer (RTX 4090, etc.) con este formato VTQ.
- Despliegue: exclusivamente mediante el motor VoltaXceed-Dense (`vxd`), con batching continuo y decodificacion especulativa; no es compatible con vLLM, llama.cpp, Ollama ni TGI al usar un formato GGUF modificado (VTQ).
- Latencia y throughput: ver tabla de benchmarks (hasta 478 tok/s en 2x V100 NVLink TP=2 con VTQ_T4; 288.13 tok/s en una V100 con DFlash-2 en salida estructurada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ (este) | 30B | 32K | GGUF VTQ 1.0 | Apache-2.0 | Tesla V100 (sm_70) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | safetensors (pesos completos) | no disponible | GPU con VRAM suficiente para FP16/BF16 |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | safetensors | no disponible | GPU con VRAM suficiente para FP16/BF16 |

El modelo base y su variante uncensored comparten arquitectura y capacidades; la diferencia de este repositorio es la cuantizacion VTQ optimizada para Volta y el empaquetado del drafter especulativo y del encoder de vision. No se dispone de datos de benchmarks comparativos con otros modelos de 30B en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: VTQ_T3P5 (18.93 dB SQNR) y VTQ_T4 (22.31 dB) degradan la fidelidad respecto a FP16; VTQ_T5 (28.37 dB) es la opcion mas cercana.
- El modelo es "uncensored"/abliterated: reduce deliberadamente los rechazos, lo que implica mayor riesgo de generar contenido inapropiado o danoso y responsabilidad adicional para quien lo despliega en produccion.
- Riesgo de alucinacion inherente a modelos de 30B, no mitigado por la cuantizacion.
- Compatibilidad restringida: el formato VTQ 1.0 solo funciona con VoltaXceed-Dense (`vxd`); no es portable a llama.cpp, vLLM ni Ollama.
- Hardware limitado a Volta y Ampere (sm_70/sm_86); no hay soporte documentado para GPUs mas modernas.
- Idiomas principales: ingles y coreano; el soporte multilingue no esta detallado y puede ser desigual.
- Repositorio con muy baja adopcion (16 descargas, 0 likes) y fecha de creacion en 2026; no hay evidencia de mantenimiento continuo.
- La verificacion de calidad se limita a SQNR y pruebas de generacion en suites propias (`sparkDash`), no a benchmarks academicos estandar.
- Aunque la licencia es Apache-2.0, el uso comercial del modelo uncensored exige evaluar los riesgos legales y de contenido derivados de la ausencia de filtros de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- README en coreano: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-Uncensored-VTQ/blob/main/README.ko.md
