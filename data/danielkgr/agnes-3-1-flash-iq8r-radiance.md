# Danielkgr/Agnes-3.1-Flash-IQ8R-Radiance

## Resumen

Agnes 3.1 Flash IQ8R Radiance es una cuantización de 8 bits con rotación (esquema IQ8R) del modelo Agnes 3.1 Flash, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) de aproximadamente 42.000 millones de parámetros desarrollado por Agnes-AI. La versión cuantizada la publica el usuario Danielkgr en Hugging Face y va dirigida a despliegues eficientes en GPUs AMD Radeon AI PRO R9700 (arquitectura RDNA4) con 32 GB de VRAM cada una, bajo el motor de inferencia Radiance 2.14.0.

El modelo resuelve el problema de ejecutar un MoE de 42B con una ventana de contexto muy extensa (262.144 tokens) y capacidades de razonamiento, tool calling y decodificación especulativa en dos tarjetas de 32 GB. Para ello se han cuantizado a INT8 con rotación los expertos enrutados, las proyecciones de atención principales y la mayoría de capas lineales del módulo MTP (multi-token prediction), y se ha empaquetado el módulo MTP original dentro del propio archivo, de manera que no hace falta descargar un segundo modelo para las propuestas de decodificación especulativa.

Es relevante ahora porque propone una alternativa práctica para hardware AMD RDNA4 en un momento en que la mayor parte del ecosistema de cuantizaciones se orienta a NVIDIA. El formato de pesos es RAD2 (.rad), propietario del motor Radiance, por lo que no es cargable con llama.cpp ni con cargadores GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 48 capas, 256 expertos enrutados (8 activos por token) mas experto compartido; módulo MTP integrado |
| Parametros totales | ~42.000 millones (42B) |
| Parametros activos | ~4,4 millones (aproximadamente 4,4B activos por token) |
| Longitud de contexto | 262.144 tokens (configurada con KV cache INT8) |
| Tipos de cuantizacion | IQ8R (INT8 con rotación) en expertos enrutados, proyecciones de atención principales y la mayoría de lineales del MTP; tabla de n-gramas en FP8 alojada en RAM del host |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | RAD2 (.rad), archivo único de 60,96 GiB; no compatible con GGUF |

## Arquitectura y entrenamiento

Agnes 3.1 Flash es un transformer de tipo Mixture-of-Experts con 48 capas. De los 256 expertos enrutados, ocho se activan por token además del experto compartido, lo que da unos 4,4B parámetros activos sobre un total de aproximadamente 42B. El modelo base incorpora un módulo de multi-token prediction (MTP) que en esta cuantización se ha mantenido y cuyos lineales se han cuantizado también a INT8 con rotación. Durante la inferencia se utilizan dos tokens de borrador (draft tokens) procedentes del propio cabezal MTP, lo que posibilita decodificación especulativa nativa sin un modelo draft independiente.

La cuantización IQ8R aplica rotación a los pesos antes de su cuantización a INT8, lo que reduce el impacto del ruido de cuantización en las proyecciones de atención y en los expertos enrutados. El autor no documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o refuerzo por reglas; estos datos del modelo base Agnes-AI/Agnes-3.1-Flash no se detallan. La vision tower permanece en el archivo empaquetado, aunque el propio autor indica que el OCR resultó inconsistente en sus pruebas.

## Capacidades

- Generación de texto en inglés y chino con trazas de razonamiento controlables mediante los niveles `off`, `low`, `medium`, `high` y `xhigh` (el YAML mapea `max` a `xhigh`).
- Razonamiento multi-paso con modo de esfuerzo configurable y respuesta directa si se activa `off`.
- Generación de código, respuestas estructuradas y streaming.
- Tool calling y function calling en streaming, orientado a integraciones de agentes.
- Decodificación especulativa nativa con dos draft tokens del módulo MTP propio.
- Ventana de contexto de 262.144 tokens por secuencia, compartida entre hasta 8 slots concurrentes mediante prefijo KV cache.
- Modalidad multimodal parcial: la vision tower está presente en el archivo, pero el OCR no es fiable según el autor.
- Endpoint compatible con OpenAI expuesto por el motor Radiance.

## Casos de uso

- Análisis y asistencia sobre repositorios completos: con 262.144 tokens de contexto y KV cache INT8 se pueden cargar ficheros fuente extensos o documentación de proyecto en una sola petición sin trocear.
- Automatización de agentes con tool calling: el soporte de streaming en function calling y los niveles de esfuerzo de razonamiento permiten encadenar varias llamadas a herramientas en un mismo turno sin intermediarios adicionales.
- Generación de código en pipelines de integración continua: la decodificación especulativa con el módulo MTP reduce la latencia de generación de parches o mensajes de commit, tal como el autor reporta en su prueba de código.
- Atención al cliente multilingüe en inglés y chino: con un contexto tan amplio y hasta ocho slots concurrentes se pueden mantener conversaciones largas con historiales extensos compartiendo el pool de KV cache.
- Despliegue en servidores con GPUs AMD económicas: la configuración de referencia en dos Radeon AI PRO R9700 de 32 GB (64 GB totales) permite servir un 42B sin recurrir a A100 o H100.
- Evaluación de decodificación especulativa en investigación: el paquete incluye el MTP y los dos draft tokens, útil para medir ganancias de throughput frente a decodificación autoregresiva estándar.
- Servicios de texto estructurado en producción: el endpoint OpenAI-compatible y la gestión de prefijos permiten usar el modelo como backend de JSON estructurado o de chat completions en sistemas existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El uniqueness dato de rendimiento medido por el autor es un throughput de 202,9 tokens/s en la prueba de generación de código, con dos tokens especulativos y la tabla de n-gramas en RAM del host (19,07 GiB en FP8). No se detallan en la información disponible configuraciones de hardware adicional ni condiciones exactas del benchmark para replicarlas.

## Requisitos de hardware

- VRAM estimada para inferencia: 60,96 GiB de peso del archivo RAD2 repartidos en dos GPUs de 32 GB; con KV cache INT8 y 262.144 tokens, el autor recomienda dejar 512 MiB de headroom por GPU.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 (32 GB, RDNA4) en la configuración medida; otras GPUs AMD compatibles con el driver ROCm y con suficiente VRAM total también son candidatas, pero no se documentan pruebas adicionales.
- RAM del host: al menos 96 GB en el entorno medido; la tabla de n-gramas FP8 de 19,07 GiB reside en RAM y no consume VRAM.
- Almacenamiento: 65 GiB libres para descargar el repositorio completo y los ficheros de configuración, checksums y plantilla.
- No cabe en GPUs de consumo: por tamaño (60,96 GiB) y por requerir soporte ROCm y el motor Radiance, no funciona con tarjetas consumer comunes de 24 GB, ni con CUDA.
- Opciones de despliegue: contenedor Docker `stilldeadcode/radiance` (Radiance 2.14.0) con el plugin de arquitectura estándar; no es compatible con vLLM, llama.cpp, Ollama, TGI ni cargadores GGUF.
- Latencia y throughput estimados: 202,9 tokens/s medidos en una petición de generación de código con dos draft tokens; la latencia de prefill no se reporta.

## Comparativa con modelos similares

No se dispone de datos comparativos procedentes de la información proporcionada. Como referencia del mismo autor y familia se menciona la variante `Danielkgr/Agnes-3.1-Pro-IQ3-Radiance` (Agnes 3.1 Pro en IQ3), pero no hay cifras comparativas publicadas. Los datos de modelos similares de otros autores (por ejemplo MoE de ~40B en lenguaje y contexto largo) son "no disponible" en el material consultado.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-IQ8R-Radiance | ~42B (4,4B activos) | 262.144 | Apache 2.0 | RAD2 (Radiance) | Quant INT8 rotado, MTP nativo, solo ROCm |
| Agnes-3.1-Pro-IQ3-Radiance | no disponible | no disponible | no disponible | RAD2 (Radiance) | Variante Pro del mismo autor en IQ3 |
| Agnes-AI/Agnes-3.1-Flash (modelo base) | ~42B (4,4B activos) | no disponible | Apache 2.0 | BF16 (37 shards) | Referencia upstream; pesos originales |
| Modelos MoE ~40B de otros autores | no disponible | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- La cuantización IQ8R es de 8 bits con rotación: introduce ruido frente a los BF16 originales, especialmente en tareas sensibles a la precisión (código numérico, matemáticas finas) y puede degradar el rendimiento del MTP.
- La vision tower está presente pero el OCR es inconsistente según el propio autor: no se recomienda usar este paquete para tareas que dependan de extracción de texto desde imágenes.
- Solo japonés está en el listado de tags: los idiomas soportados oficialmente son inglés y chino; cualquier uso en castellano incurrirá en menor calidad y no está verificado.
- Sesgos conocidos: no se detallan en la información disponible. Al estar entrenado principalmente en inglés y chino, es esperable un sesgo hacia las perspectivas y entidades de esos idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; aplicar filtros en producción.
- Restricciones de licencia: los pesos van bajo Apache 2.0 (según la etiqueta), pero el motor Radiance tiene su propia licencia que conviene revisar antes de usar comercialmente.
- Dependencia total del motor Radiance 2.14.0 y ROCm: no hay ruta de despliegue por GGUF, vLLM ni Ollama. La disponibilidad futura del contenedor no está garantizada.
- El rendimiento de 202,9 tokens/s depende de la decodificación especulativa con tabla de n-gramas en RAM: con menos RAM del host o desactivando MTP, el rendimiento puede caer.
- En el momento de redactar la ficha, el repositorio tiene 0 descargas y 0 likes: la comunidad aún no ha validado el paquete, por lo que deben repetirse las verificaciones de checksum (SHA256SUMS) y realizarse pruebas propias antes de llevarlo a producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Danielkgr/Agnes-3.1-Flash-IQ8R-Radiance
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Motor Radiance (Docker Hub): https://hub.docker.com/r/stilldeadcode/radiance
- Variante Pro IQ3 del mismo autor: https://huggingface.co/Danielkgr/Agnes-3.1-Pro-IQ3-Radiance
- Ficheros incluidos en el repositorio: `radiance.yaml`, `chat_template.jinja`, `SHA256SUMS`
