# JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-NVFP4-48GB

## Resumen

Swift-Qwen4-35B-A3B-Basalt-NVFP4-48GB es un pack cuantizado de la comunidad (no oficial) del modelo ukisai/Swift-Qwen4-35B-A3B, publicado por JRamirez-UAB bajo licencia Apache-2.0. Se trata de una cuantización NVFP4 de los expertos enrutados de una arquitectura MoE Qwen4-35B-A3B con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, pensada específicamente para GPUs Blackwell (sm_120) de 32 GB o más.

El pack incluye el drafter DFlash2 para decodificación especulativa (MTP 8) y la torre de visión, pero excluye la tabla n-gram (PLE) de 41 GB, que se sirve externamente mediante el servicio service-ple. El modelo está orientado a un caso de uso concreto: un agente local de administración de sistemas Linux (opencode con tool calling) en castellano, aunque soporta también inglés.

Su relevancia radica en que demuestra que un modelo MoE de 35B con contexto nativo de 1M de tokens, visión y decodificación especulativa puede ejecutarse en una GPU Blackwell de 48 GB con ~20,6 GiB en régimen estable y ~24,3 GiB de pico, manteniendo una calidad de cuantización cercana al modelo BF16 (KLD 0,0638, PPL 1,044×).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con embedding n-gram por capa y hiperconexiones |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens nativos (probado hasta 965k con needles 8/8) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), INT8 (proyecciones densas y head), FP8 (hiperconexiones) |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack Basalt (.basalt), 22.852.314.081 bytes (21,3 GiB) |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Qwen4-35B-A3B, una arquitectura Qwen4-35B-A3B de tipo Mixture of Experts con expertos enrutados y un embedding n-gram por capa (PLE). El pack cuantiza cada experto enrutado a NVFP4 mediante redondeo guiado por estadísticas de enrutamiento obtenidas de una ejecución de calibración real; las proyecciones densas y la head se mantienen en INT8, y las hiperconexiones en FP8. Se embeben el drafter DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2, Apache-2.0) para decodificación especulativa MTP 8 y la torre de visión con resolución dinámica.

La tabla n-gram (PLE) de 41 GB no está incluida en el pack y debe servirse externamente mediante service-ple (servidor central más proxy local). El entrenamiento del modelo base no se detalla en la información proporcionada; el pack es una cuantización post-entrenamiento. El proceso de calibración utilizó conversaciones reales de administración de sistemas y agente en castellano, lo que sesga la calidad hacia ese dominio. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso (batería de razonamiento: 18/18 sin respuestas truncadas).
- Tool calling y function calling (30/30 en la petición real de opencode; 29/30 a través del portal).
- Ejecución de tareas de agente (10/10 tareas de agente completadas en 191 s).
- Capacidades de visión (14/15 en la batería de visión; pipeline image-text-to-text).
- Contexto largo nativo de 1M de tokens, con needles encontrados a 64k, 128k, 256k, 512k y 965k (8/8 en cada uno).
- Decodificación especulativa MTP 8 mediante el drafter DFlash2 embebido.
- Multilingüe en castellano e inglés.
- Generación de código (juego snake: 3/3 compilan y ejecutan).
- Sesiones paralelas: 8 sesiones de 30k tokens simultáneas (8/8, 19.607 tok/s de prefill agregado).

## Casos de uso

- Agente local de administración de sistemas Linux: el modelo se ha calibrado y evaluado específicamente para opencode con tool calling en un departamento de TI universitario en castellano, con 10/10 tareas de agente completadas y 30/30 en tool calling. Es adecuado por su contexto de 1M de tokens y su capacidad de encadenar llamadas a herramientas.
- Atención al cliente multi-turno en castellano: el contexto nativo de 1M de tokens permite mantener conversaciones muy largas con historial completo sin truncado, y el soporte de tool calling permite consultar sistemas internos.
- Análisis de documentos e imágenes: con la torre de visión embebida y 14/15 en la batería de visión, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y la generación de código verificada (snake 3/3) permiten integrarlo en flujos de revisión y generación de parches.
- Asistente de operaciones con contexto masivo: los needles a 965k (8/8) lo hacen apto para tareas que requieren recuperar información en ventanas de casi un millón de tokens, como análisis de logs extensos o auditorías.
- Despliegue multisesión en servidor: 8 sesiones paralelas de 30k tokens con 8/8 de éxito y 19.607 tok/s de prefill agregado lo hacen viable para un endpoint compartido de un equipo pequeño.
- Razonamiento técnico y resolución de problemas: 18/18 en la batería de razonamiento sin truncamientos, adecuado para diagnóstico de incidencias y explicación de configuraciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD medio vs BF16 (417 conversaciones, top-256) | 0,063828 ± 0,003334 |
| KLD mediana / p90 / p95 / p99 | 0,000481 / 0,151664 / 0,322349 / 1,009809 |
| Mismo token top | 93,87 % |
| Ratio PPL vs BF16 | 1,044× |
| Prefill 16k → 524k tokens | 31,5k → 24,3k tok/s |
| Decode 8.192 tokens (1 / 2 / 4 / 8 peticiones) | 426 / 525 / 836 / 990 tok/s agregados |
| Needles 64k / 128k / 256k / 512k / 965k | 8/8 en cada uno |
| Tool calling (opencode real) | 30/30 |
| Razonamiento | 18/18 |
| Visión | 14/15 |
| Tareas de agente (portal) | 10/10 (191 s) |
| Sesiones paralelas 30k | 8/8 (19.607 tok/s prefill agregado) |

Referencia del mismo conjunto: packs ThinkingCap Basalt midieron 0,0733 (NVFP4) y 0,0580 (EXL3 4 bpw).

## Requisitos de hardware

- VRAM estimada: ~20,6 GiB en régimen estable, ~24,3 GiB de pico observado durante la batería completa; el pack ocupa 21,3 GiB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Max-Q 48 GB (configuración probada); GPUs Blackwell sm_120 de 32 GB o más (no probado en 32 GB, pero debería funcionar dejando ~8 GB para KV).
- Solo compatible con Blackwell (sm_120) según el motor Basalt 0.7.3.
- Consumer GPU: no cabe en GPUs de consumo convencionales (RTX 4090 24 GB) por el tamaño del pack y el pool KV int8 (~8 GB); requiere Blackwell de 32 GB o más.
- Opciones de despliegue: Basalt 0.7.3 con el parche basalt-073-ple.diff de este repositorio, CUDA 13.2, más service-ple (servidor central y proxy local) para la tabla n-gram. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 31,5k a 24,3k tok/s según longitud (16k a 524k); decode de 426 a 990 tok/s agregados según número de peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Basalt-NVFP4-48GB | 35B totales / 3B activos | 1.048.576 | KLD 0,0638; PPL 1,044× vs BF16 | Apache-2.0 | Pack Basalt, requiere Blackwell y service-ple |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Referencia BF16 | Apache-2.0 | Hugging Face |
| Packs ThinkingCap Basalt NVFP4 | no disponible | no disponible | KLD 0,0733 | no disponible | no disponible |
| Packs ThinkingCap Basalt EXL3 4 bpw | no disponible | no disponible | KLD 0,0580 | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental y no oficial: no es una release oficial de ukisai, Qwen ni RadixArk.
- Requiere hardware Blackwell (sm_120) y el motor Basalt 0.7.3 con el parche incluido; no funciona en GPUs anteriores.
- Dependencia externa obligatoria: la tabla n-gram (PLE) de 41 GB no está en el pack y debe servirse mediante service-ple; sin ella el modelo no opera correctamente.
- Calibración sesgada al dominio de administración de sistemas en castellano; los resultados en otros dominios o idiomas pueden diferir.
- Riesgo de alucinación no cuantificado en la información disponible; no se han publicado evaluaciones de sesgo.
- Idiomas limitados a castellano e inglés; no se reporta soporte para otros idiomas.
- La configuración de 32 GB no ha sido probada (solo 48 GB), por lo que el rendimiento en tarjetas de 32 GB es incierto.
- Licencia Apache-2.0 heredada del modelo base; no se documentan restricciones adicionales, pero el uso comercial debe verificar la licencia del modelo base y del drafter DFlash2.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-NVFP4-48GB
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Servicio service-ple: https://github.com/jramirez-uab/service-ple
