# mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM

## Resumen

Mistral-5-Nano-Intel-XPU-vLLM es un repositorio de despliegue publicado por el usuario mdavidson83 que empaqueta el checkpoint completo de mistralai/NemoChonk-Nano-95B-A7B-Preview (un modelo Mixture-of-Experts multimodal de Mistral AI) junto con un launcher y un parche de compatibilidad para ejecutarlo en vLLM sobre cuatro GPU Intel Arc Pro B60. No es un modelo nuevo: los pesos son byte a byte idénticos a la release de Mistral AI y los cambios de Intel XPU se aplican en tiempo de ejecución sobre vLLM.

El modelo base es un MoE de 95,2B parámetros totales con 6,7B activos por token, 512 expertos enrutados y top-10 por token, con precisión MXFP4 en expertos, MXFP8 en proyecciones y BF16 en atención lineal. El perfil probado sirve una API compatible con OpenAI con 524.288 tokens de contexto por petición (el checkpoint soporta hasta 1.048.576 posiciones), entrada de imagen, tool calling, salida estructurada y multi-token prediction (MTP).

Su relevancia práctica está en las cifras de rendimiento publicadas: 53,19 tokens/s en cuatro B60 frente a 13,87 tokens/s en modo eager, una mejora de 3,84× gracias a la reproducción de grafos XPU durante la decodificación, con un TTFT mediano que baja de 0,396 a 0,265 s en entradas de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal (image-text-to-text) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token; 512 expertos enrutados, top-10 por token |
| Longitud de contexto | 1.048.576 posiciones en el checkpoint; 524.288 tokens por petición en el perfil probado |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones), BF16 (atención lineal) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | safetensors (4 shards, 63,33 GB en total) + `consolidated.safetensors.index.json`, `params.json`, `tekken.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 95,2B parámetros totales y 6,7B activos por token, que enruta cada token a 10 de sus 512 expertos. La model card del repositorio de despliegue indica precisión mixta: MXFP4 en los expertos enrutados, MXFP8 en las proyecciones y BF16 en la atención lineal. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación destacable de este repositorio no está en el modelo sino en el stack de inferencia: un contenedor vLLM XPU fijado por versión más un parche de compatibilidad que habilita la reproducción de grafos XPU durante la decodificación (la fase de prefill sigue ejecutándose en modo eager). También se sirve multi-token prediction (MTP) con tres tokens especulativos, lo que permite entregar 2,14 y 2,18 tokens por ronda de decodificación en modo eager y con grafos respectivamente.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento explícito (los tokens de razonamiento se contabilizan en el throughput publicado).
- Entrada multimodal: texto y hasta una imagen por petición; la salida es texto o llamadas a herramientas.
- Tool calling y function calling con parser de Mistral corregido para evitar avisos de Pydantic al construir gramáticas.
- Salida estructurada (structured output) mediante gramáticas.
- Soporte de agentes y razonamiento multi-paso, con streaming en la API compatible con OpenAI.
- Multi-token prediction (MTP) con tres tokens especulativos.
- Contexto largo: 524.288 tokens por petición en el perfil servido, con 558.051 tokens de KV compartido reportados por vLLM y dos slots de petición.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en producción: el modelo admite tool calling, salida estructurada y streaming, de modo que puede integrarse en pipelines de CI/CD o en IDE como backend compatible con OpenAI para generar y revisar parches con contexto de repositorio largo.
- Análisis de documentos extensos con imagen: con 524.288 tokens por petición y una imagen por request, es adecuado para procesar informes, contratos o papers con figuras en una sola pasada sin trocear el contexto.
- Atención al cliente multi-turno: los dos slots de petición y el KV compartido de 558.051 tokens permiten mantener conversaciones largas con historial extenso y una petición corta concurrente.
- Agentes autónomos con razonamiento multi-paso: el modo de razonamiento, el tool calling y el MTP con tres tokens especulativos reducen la latencia por paso en bucles de agente.
- Extracción de datos estructurados: la salida estructurada por gramática permite generar JSON validado para pipelines de ingestión, con el parser de Mistral ya corregido.
- Despliegue on-premise en hardware Intel: el perfil está pensado para cuatro Arc Pro B60 (96 GB de VRAM agregada) en un único host Linux, útil en entornos con requisitos de soberanía de datos o sin GPUs NVIDIA.
- Evaluación de modelos MoE de gran tamaño en clústeres XPU: el repositorio incluye 36 mediciones y scripts de reproducción, útil para benchmarking interno de infraestructura Intel.

## Benchmarks y rendimiento

Datos de decodificación publicados en la model card (cuatro B60, tensor parallelism 4, MTP de 3 tokens, mismo límite de contexto; cada fila combina una tarea de código, una de análisis y una de prosa):

| Input tokens | Eager (tokens/s) | Graph (tokens/s) | Aceleración | TTFT mediano eager → graph |
| ---: | ---: | ---: | ---: | --- |
| 512 | 14,58 | 52,17 | 3,58× | 0,396 → 0,265 s |
| 8.192 | 13,73 | 53,51 | 3,90× | 4,913 → 4,781 s |
| 32.768 | 13,35 | 53,93 | 4,04× | 21,240 → 21,103 s |
| **Total (9 pruebas)** | **13,87** | **53,19** | **3,84×** | — |

Otras cifras publicadas:

| Métrica | Valor |
|---|---|
| Ronda de decodificación media (eager → graph) | 154,26 → 40,97 ms |
| Tokens por ronda (eager / graph) | 2,14 / 2,18 |
| Tiempo de servidor mediano, 32.768 tokens de entrada y 256 de salida | 39,90 → 25,84 s |
| Throughput agrupado en tres ejecuciones con grafos | 51,95 tokens/s (3,75× eager) |
| Rango por petición en la ejecución de despliegue | 50,53 – 55,20 tokens/s |
| Rango por petición en las tres ejecuciones con grafos | 43,96 – 56,53 tokens/s |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el perfil probado usa 4 × 24 GB Intel Arc Pro B60 (96 GB nominales agregados) con tensor parallelism de 4 vías; el checkpoint ocupa 63,33 GB en disco.
- GPU recomendadas: Intel Arc Pro B60 (configuración validada de cuatro unidades). No se han probado otros modelos XPU, otros números de GPU ni otras combinaciones de driver.
- GPU de consumo: no disponible; el repositorio no documenta ejecución en GPUs consumer.
- Almacenamiento: al menos 100 GB libres entre los sistemas de ficheros implicados (63,33 GB de checkpoint, 22,99 GB de imagen de contenedor de referencia y espacio adicional para capas Docker, checkout y cachés de compilación).
- Sistema operativo: Linux x86-64 con driver de kernel `xe`, dispositivos `/dev/dri` y `/dev/dri/by-path` funcionales, Bash, Docker Engine y Python 3.10+ para los scripts cliente.
- Despliegue: contenedor vLLM XPU fijado por versión más parche de compatibilidad aplicado por el launcher `run.sh`; API compatible con OpenAI con streaming.
- Latencia y throughput: 53,19 tokens/s de decodificación y TTFT mediano de 0,265 s para 512 tokens de entrada; 25,84 s de tiempo de servidor mediano para 32.768 tokens de entrada y 256 de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-Intel-XPU-vLLM (este repo) | 95,2B totales / 6,7B activos | 524.288 tokens por petición (1.048.576 en checkpoint) | 53,19 tokens/s en 4× B60 con grafos XPU | mistral-5-ecosystem-open-weight-license | Hugging Face, 54 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1.048.576 posiciones | no disponible | no disponible en la información | Hugging Face (modelo base) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo incluye modo de razonamiento cuyos tokens se contabilizan en el throughput, pero no hay evaluación publicada de fiabilidad.
- Contexto: dos peticiones simultáneas de 524.288 tokens exceden la capacidad medida de caché KV compartida (558.051 tokens); una petición cercana al límite solo puede convivir con una petición corta.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia: mistral-5-ecosystem-open-weight-license (etiqueta `other`); es obligatorio revisar `LICENSE.md` antes de descargar y antes de cualquier uso comercial.
- Hardware: solo validado en 4 × Intel Arc Pro B60 con driver `xe` en Linux x86-64; otros modelos XPU, números de GPU y drivers están sin probar.
- El repositorio no es un modelo nuevo: los pesos son idénticos a los de Mistral AI y las mejoras de rendimiento dependen del parche de runtime aplicado por el launcher; sin él, el rendimiento cae al modo eager (13,87 tokens/s).
- El prefill sigue ejecutándose en modo eager, por lo que entradas largas con respuestas cortas se benefician menos de la aceleración.
- Requiere al menos 100 GB libres en disco y un contenedor Docker de referencia de 22,99 GB.
- La model card marca `inference: false` en los metadatos, aunque el repositorio incluye launcher y herramientas de verificación.
- Las cifras de throughput incluyen tokens de razonamiento y excluyen el tiempo hasta el primer token.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Mediciones de benchmark (CSV): https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/benchmark_results.csv
- Launcher anterior (rama histórica): https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/tree/fbc706a64a4403ea63db2d83a8b3d883bf527010
- Licencia del modelo: https://huggingface.co/mdavidson83/Mistral-5-Nano-Intel-XPU-vLLM/blob/main/LICENSE.md
- Instrucciones de driver Intel para cliente GPU: https://dgpu-docs.intel.com/driver/client/overview.html
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
