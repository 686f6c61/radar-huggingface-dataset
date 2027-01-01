# ExclusiveMovies/Mistral-7B-Instruct-v0.3

## Resumen
ExclusiveMovies/Mistral-7B-Instruct-v0.3 es un espejo no entrenado por su autor: redistribuye una copia sin modificar de mistralai/Mistral-7B-Instruct-v0.3 (revisión c170c708c41dac9275d15a8fff4eca08d52bab71) bajo la licencia que declara la fuente, con verificación sha256 de todos los pesos frente al Hub el 20 de diciembre de 2026.

El modelo subyacente es un LLM de 7.248.023.552 parámetros, ajuste de instrucciones sobre Mistral-7B-v0.3, con vocabulario extendido a 32768 tokens, tercer tokenizador v3 y soporte de function calling. Es relevante como réplica verificable de un modelo de 7B para entornos con requisitos estrictos de procedencia y de integridad de ficheros, aunque no aporta mejoras propias sobre el original.

La ficha se ha elaborado con la información del Hub y la model card del espejo; los datos de entrenamiento, benchmarks y hardware del modelo original no se incluyen aquí salvo lo que aparece en la documentación citada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LLM de instrucciones; configuración detallada en `params.json` del repo original) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (solo safetensors sin cuantizar en este repo; 29,0 GB) |
| Idiomas soportados | no disponibles (el Hub no declara idiomas para este repo) |
| Licencia | proprietary-exclusive-movies-ltd (etiqueta `license: other` con `license_name` propio); la licencia de los pesos es la del repositorio fuente, no la del redistribuidor |
| Formato de pesos | safetensors (vía `mistral-inference`, `mistral-common` y `transformers`; librería declarada: `vllm`) |

## Arquitectura y entrenamiento
El modelo es un transformer de 7,25B parámetros en la familia Mistral-7B-Instruct. Respecto a la versión v0.2, la v0.3 amplía el vocabulario a 32768 tokens, incorpora el tokenizador v3 y añade soporte de función calling, tal como documenta la model card heredada.

No se ofrecen en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni innovaciones específicas del proceso de ajuste. El repositorio de ExclusiveMovies no contiene entrenamiento adicional: los ficheros son un espejo byte a byte del original, comprobado mediante sha256 el 20 de diciembre de 2026, y el aviso de procedencia está en `MIRROR-NOTICE.md`.

## Capacidades
- Generación de texto en formato de conversación (pipeline `text-generation`, etiqueta `conversational`).
- Seguimiento de instrucciones y chat con roles de sistema y usuario.
- Function calling / tool calling, con ejemplos de petición de herramientas (`Function`, `Tool`) en la model card, compatible con `transformers` 4.42.0 o superior.
- Codificación y decodificación mediante `mistral-common` y `tokenizer.model.v3`.
- Generación con `mistral-inference` (CLI `mistral-chat` y API de `Transformer`/`generate`).
- Idiomas y capacidades adicionales (razonamiento multi-step, visión, audio) no se detallan en la información proporcionada.

## Casos de uso
- Réplica de referencia verificable: descargar los pesos desde este repo cuando se requiere una procedencia contrastada (sha256 por fichero) sin depender directamente del original; útil en auditorías y entornos con trazabilidad obligatoria.
- Asistente conversacional interno: desplegar un 7B con `vllm` o `transformers` para chats multi-turno de baja latencia; la licencia y el uso comercial deben revisarse con el repositorio fuente, ya que este redistribuidor no concede licencia propia.
- Automatización con herramientas: usar el function calling documentado para conectar el modelo a APIs de clima u otros servicios definiendo parámetros JSON en `ChatCompletionRequest`.
- Generación de texto en pipelines de texto: integración con la biblioteca `pipeline("text-generation")` de `transformers` para resúmenes, respuestas o redacción sobre bases documentales.
- Pruebas de infraestructura de inferencia: el repositorio declara `vllm` y safetensors, lo que permite validar despliegues en servidores ginográficos con `vllm` antes de conectar a producción.
- Replicación de investigaciones: como punto de partida para comparar resultados de mistral-inference y transformers sobre el mismo modelo, siempre que se disponga de datos de benchmarks externos, que aquí no se aportan.
- Aplicaciones de demostración y modelos para desarrolladores: los 190 descargados registrados sugieren uso habitual en pruebas locales; encaja en prototipos de chat sobre una sola GPU de gama alta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no se proporciona en la información; los pesos ocupan 29,0 GB en el repositorio según el tamaño informado por el Hub, pero no se detalla la cuantización ni la configuración de despliegue.
- GPU recomendadas: no disponibles en la información proporcionada; el repo declara `vllm` como librería y `inference: false` en la metadata.
- Compatibilidad con GPU de consumo: no disponible. No se especifica si cabe en RTX 4090 ni en otras tarjetas.
- Opciones de despliegue documentadas: `mistral-inference` (instalación con `pip install mistral_inference` y CLI `mistral-chat`), `mistral-common` para tokenización, `transformers` (a partir de 4.42.0 para function calling) y, por la metadata, `vllm`. No se citan `llama.cpp`, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ExclusiveMovies/Mistral-7B-Instruct-v0.3 | 7.248.023.552 | no disponible | proprietary-exclusive-movies-ltd (etiqueta `other`) sobre pesos de la fuente | Espejo en Hugging Face, 190 descargas, 0 likes | Copia sin modificar; verificación sha256 en `MIRROR-NOTICE.md` |
| mistralai/Mistral-7B-Instruct-v0.3 | 7.248.023.552 | no disponible aquí | la declarada por la fuente | Repositorio original de Mistral AI | Modelo base del espejo; soporte v3 tokenizer y function calling |
| Mistral-7B-Instruct-v0.2 | no disponible | no disponible | no disponible aquí | Referencia citada en la model card | Solo se documenta que v0.3 amplía vocabulario a 32768 y añade function calling |

## Limitaciones y advertencias
- Es un espejo, no un modelo entrenado por ExclusiveMovies: no debe atribuírsele ninguna mejora sobre Mistral-7B-Instruct-v0.3.
- La licencia del repo (`proprietary-exclusive-movies-ltd`, `license: other`) no se aplica a los pesos y no autoriza por sí misma usos comerciales; hay que comprobar los términos de la fuente original.
- El campo `inference: false` de la metadata sugiere que el alojado del Hub no sirve el modelo por API; es necesario descargar y desplegar.
- No hay datos declarados sobre el contenido de entrenamiento, datos personales ni sesgos del modelo subyacente.
- La documentación de la model card está heredada del original y contiene enlaces a la política de privacidad de Mistral AI; no sustituye la documentación asegurada por el redistribuidor.
- El tamaño del repo (29,0 GB) indica pesos sin cuantizar; no se documenta cuantización ligera lista para consumidores.
- Sin benchmarks publicados en esta información, no hay base para comparar el rendimiento con alternativas.
- Idiomas soportados no declarados en este repo: la cobertura multilingüe no está asegurada sin consultar el modelo original.

## Enlaces
- Repositorio del espejo: https://huggingface.co/ExclusiveMovies/Mistral-7B-Instruct-v0.3
- Modelo original: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Librería mistral-inference: https://github.com/mistralai/mistral-inference
- Guía de chat templating y function calling en transformers: https://huggingface.co/docs/transformers/main/chat_templating#advanced-tool-use--function-calling
- Política de privacidad referenciada en la model card: https://mistral.ai/terms/
- Verificación de procedencia: `MIRROR-NOTICE.md` dentro del repositorio del espejo
- Repositorio de mistral-common: no se aporta URL en la información disponible
