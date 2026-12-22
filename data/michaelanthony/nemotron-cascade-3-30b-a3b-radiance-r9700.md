# MichaelAnthony/Nemotron-Cascade-3-30B-A3B-Radiance-R9700

## Resumen

Nemotron Cascade 3 30B A3B Radiance R9700 es una conversión cuantizada y empaquetada del modelo NVIDIA Nemotron Labs Cascade 3 30B A3B, preparada por el usuario MichaelAnthony para ejecutarse en una única GPU AMD Radeon AI PRO R9700 de 32 GB. Se trata de un modelo de mezcla de expertos (MoE) con 52 capas, 128 expertos enrutados y 6 expertos activos por token, lo que da nombre al sufijo A3B (aproximadamente 3.000 millones de parámetros activos). El paquete incluye un modelo objetivo cuantizado en 4 y 8 bits, un modelo borrador DFlash de seis capas para decodificación especulativa y un runtime Radiance precompilado para Linux x86-64 con ROCm.

La relevancia de esta ficha radica en que muestra una ruta de despliegue de un MoE de 30B en una GPU de consumo profesional AMD, fuera del ecosistema habitual CUDA. El runtime Radiance no es compatible con Transformers ni con llama.cpp: los ficheros `.rad` requieren el servidor incluido, el plugin Nemotron y los kernels RDNA 4 (gfx1201). El contexto máximo configurado en el scheduler es de 524.288 tokens, con caché KV en INT8 y una ventana de borrador de 8.192 tokens exclusiva para el draft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Nemotron-H), 52 capas, 128 expertos enrutados, 6 activos por token |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | Aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | 524.288 tokens (limite del scheduler; el contexto real depende de la VRAM libre para KV) |
| Tipos de cuantizacion | Expertos enrutados en 4 bits, proyecciones densas seleccionadas y salida en 8 bits, grupos de 128 con escalas BF16; KV cache en INT8 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | RAD2 (`.rad`), no compatible con safetensors, GGUF ni Transformers |
| Tamano del repositorio | 19,8 GB |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Runtime | Radiance para Linux x86-64 con ROCm, GPU gfx1201 (RDNA 4) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de NVIDIA Nemotron Labs, con 52 capas y 128 expertos enrutados de los que se activan 6 por token. La conversión a Radiance parte de un GGUF de Jpluethe con expertos Q4_0 y Q8_0, y se reorganiza en el layout nativo RAD2. El modelo objetivo incluye tokenizador, plantilla de chat y una cabeza de verificación de dos pasadas: primero puntúa una lista corta con una proyección gruesa y después recalcula los 32 candidatos principales con la proyección completa del vocabulario. El autor advierte que esta lista corta puede fallar respecto a una evaluación completa del vocabulario, por lo que la salida puede diferir de la del modelo sin cuantizar.

El componente de decodificación especulativa es un borrador DFlash de seis capas derivado de NVIDIA Nemotron 3.5 Lightning DFlash (vía la reconstrucción BF16 de SergiioB), con proyecciones en 8 bits y una cabeza de propuesta gruesa en 2 bits. El borrador consume características del objetivo en las capas 1, 5, 19, 29, 41 y 51, y genera hasta 7 propuestas con profundidad adaptativa y búsqueda híbrida de prompt. El lanzador fija `RADIANCE_DRAFT_AGREEMENT=2` y `RADIANCE_DRAFT_BUSY_PCT=18` para verificación adaptativa bajo carga. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y matemáticas, por ser un modelo de propósito general de la familia Nemotron.
- Generación de código, aunque no se documentan benchmarks específicos en esta conversión.
- Decodificación especulativa integrada mediante el borrador DFlash, con hasta 7 propuestas por paso.
- Servidor compatible con la API OpenAI (`/v1/chat/completions`) en el puerto 18095.
- Reutilización de prefijo con 3.200 MiB de caché y 16 slots de checkpoint.
- Planificación de hasta 32 secuencias y 4.096 tokens por lote.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Servicio local de generación de texto en una estación de trabajo con Radeon AI PRO R9700: el paquete incluye `serve.sh` y un perfil YAML que levanta un servidor OpenAI-compatible en 127.0.0.1:18095, adecuado para prototipos y pruebas internas sin depender de la nube.
- Evaluación de modelos MoE en hardware AMD: permite medir el rendimiento real de un MoE de 30B con expertos en 4 bits y decodificación especulativa en RDNA 4, útil para investigar el equilibrio entre cuantización y calidad.
- Procesamiento de documentos largos: el límite de contexto del scheduler es de 524.288 tokens, lo que permite analizar contratos, informes o bases de código extensas siempre que la VRAM disponible para KV lo permita.
- Generación de código asistida en entornos con requisitos de soberanía de datos: al ejecutarse en local con ROCm, el modelo no envía prompts a servicios externos, lo que encaja en pipelines con restricciones de confidencialidad.
- Investigación en decodificación especulativa: el borrador DFlash de seis capas y los parámetros de verificación adaptativa permiten experimentar con profundidad de propuestas y tasas de acuerdo bajo carga.
- Chat multi-turno con reutilización de prefijo: la caché de 3.200 MiB y los 16 slots de checkpoint reducen el coste de prompts repetidos en conversaciones largas.
- Benchmarking de cuantización mixta 4/8 bits: útil para comparar la calidad de la cabeza de verificación de dos pasadas frente a una evaluación completa del vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni de throughput o latencia medidas en la R9700.

## Requisitos de hardware

- VRAM: el paquete está diseñado para una única Radeon AI PRO R9700 de 32 GB; el objetivo ocupa 18,45 GB y el borrador 1,29 GB, más la caché KV en INT8 y la caché de prefijo de 3.200 MiB.
- GPU recomendada: AMD Radeon AI PRO R9700 (gfx1201, RDNA 4). Otras GPU y sistemas operativos no están probados según el autor.
- No cabe en GPU de consumo convencionales de 24 GB o menos con esta configuración, y no se ha validado en NVIDIA.
- Despliegue: runtime Radiance incluido (`runtime/radiance-gfx1201.tar.gz`, 80 MB) con Docker, BuildKit, ROCm 10.1.0 y FFmpeg 8.1.3. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Requisitos del host: Linux x86-64, Bash, GNU coreutils, CLI de Hugging Face y exposición de `/dev/kfd` y `/dev/dri`.
- Latencia y throughput: no disponibles. El autor indica que no garantiza rendimiento ni contexto completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron Cascade 3 30B A3B Radiance R9700 | 30B totales, ~3B activos | 524.288 tokens (scheduler) | OpenMDW 1.1 | RAD2 | Solo runtime Radiance en R9700 |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales, ~3B activos | No disponible | OpenMDW 1.1 | Pesos originales | Hugging Face, ecosistema NVIDIA |
| Jpluethe/Nemotron-Labs-Cascade-3-30B-A3B-GGUF | 30B totales, ~3B activos | No disponible | OpenMDW 1.1 | GGUF Q4_0/Q8_0 | llama.cpp y derivados |
| NVIDIA Nemotron 3.5 Lightning 30B A3B DFlash | 30B totales, ~3B activos | No disponible | No disponible | NVFP4/BF16 | Hugging Face |

La diferencia clave frente a las alternativas es el formato y el runtime: la versión Radiance solo funciona en GPU AMD RDNA 4 con el servidor incluido, mientras que el GGUF y los pesos originales tienen mayor portabilidad pero no incorporan la decodificación especulativa DFlash empaquetada.

## Limitaciones y advertencias

- La cabeza de verificación de dos pasadas puede omitir el ganador real del vocabulario completo, por lo que la salida puede diferir de la evaluación completa.
- El contexto de 524.288 tokens es un límite del scheduler, no una garantía: la VRAM disponible para KV y la carga determinan cuánto contexto cabe.
- El autor no ha probado una compilación limpia de todas las dependencias ni una segunda carga en GPU; otras GPU y sistemas operativos no están validados.
- No es compatible con Transformers, llama.cpp, vLLM, Ollama ni TGI; requiere el runtime Radiance y los kernels RDNA 4 incluidos.
- Licencia OpenMDW 1.1: es necesario revisar sus términos antes de uso comercial, ya que no es una licencia permisiva estándar tipo Apache o MIT.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe homogéneo.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MichaelAnthony/Nemotron-Cascade-3-30B-A3B-Radiance-R9700
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- GGUF de origen: https://huggingface.co/Jpluethe/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/tree/3384c283b35dd805fa34bb5a7fb23137cf9b6dd9
- Borrador DFlash original: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DFlash
- Reconstrucción BF16 del borrador: https://huggingface.co/SergiioB/Nemotron-3.5-Lightning-30B-A3B-DFlash-BF16/tree/178242e7b226c03e91d5c30f77b9ee3190bc8fb1
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Runtime Radiance: https://codeber (enlace incompleto en la información disponible)
