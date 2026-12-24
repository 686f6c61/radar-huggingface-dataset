# ExclusiveMovies/Mistral-7B-Instruct-v0.3

## Resumen

ExclusiveMovies/Mistral-7B-Instruct-v0.3 es un espejo (mirror) sin modificar de los pesos de mistralai/Mistral-7B-Instruct-v0.3, fijado a la revisión `c170c708c41dac9275d15a8fff4eca08d52bab71` y redistribuido bajo la licencia Apache 2.0 que declara el repositorio original. El autor de este repositorio no ha entrenado ni ajustado el modelo: cada fichero de pesos se pasó por sha256 el 20 de diciembre de 2026 y coincidió byte a byte con el oid LFS del Hub, según la nota de procedencia incluida en `MIRROR-NOTICE.md`. El modelo subyacente es el LLM instruct de 7.248.023.552 parámetros desarrollado por Mistral AI, resultado de un ajuste de instrucciones sobre Mistral-7B-v0.3.

La relevancia de la v0.3 frente a versiones anteriores reside en tres cambios concretos: la ampliación del vocabulario a 32.768 tokens, el soporte del tokenizador v3 (`tokenizer.model.v3`) y la capacidad de function calling nativa, lo que la convierte en la primera iteración de la familia 7B de Mistral AI con soporte explícito para llamadas a herramientas. El modelo se distribuye en formato `safetensors` con ficheros complementarios (`params.json`, `consolidated.safetensors`, `tokenizer.model.v3`) y está etiquetado para su uso con vLLM y `mistral-common`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral 7B, según el modelo base) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ en este repositorio) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`consolidated.safetensors`), junto con `params.json` y `tokenizer.model.v3` |
| Tamano del repositorio | 29,0 GB |
| Libreria declarada | vllm (compatible también con `mistral-inference` y `transformers`) |
| Etiquetas de inferencia | `inference: false`, `pipeline_tag: text-generation` |
| Revision del modelo base | `c170c708c41dac9275d15a8fff4eca08d52bab71` |
| Fecha de creacion del repo | 2026-12-13 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-Instruct-v0.3 es un transformer decoder-only denso de 7.248.023.552 parámetros, resultado de un ajuste de instrucciones (instruct tuning) sobre Mistral-7B-v0.3. Respecto a Mistral-7B-v0.2, incorpora un vocabulario ampliado a 32.768 tokens, el tokenizador v3 y soporte nativo de function calling. La model card no detalla la composición del corpus de entrenamiento, el número de tokens procesados, ni si se emplearon técnicas de RLHF o DPO, por lo que esos datos quedan como no disponibles.

Este repositorio concreto no ha realizado entrenamiento alguno: es una copia verificada byte a byte del checkpoint oficial. La infraestructura de inferencia que documenta la model card se apoya en `mistral-inference` (con `MistralTokenizer` de `mistral-common`) y en `transformers` a partir de la versión 4.42.0 para el ejemplo de function calling. El repositorio declara `library_name: vllm` y `inference: false`, lo que indica que el autor no ha habilitado la inferencia gestionada en el Hub para esta copia.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (`ChatCompletionRequest`).
- Seguimiento de instrucciones (instruct following) mediante el formato de mensajes sistema/usuario/asistente.
- Function calling nativo: la model card incluye ejemplos completos con `Tool`, `Function` y esquemas JSON de parámetros tanto en `mistral-inference` como en `transformers`.
- Razonamiento y generación de código: capacidades propias de la familia Mistral 7B Instruct, aunque sin datos de benchmarks en la información disponible.
- Tokenizador v3 con vocabulario de 32.768 tokens.
- Integración con `transformers` (pipeline de text-generation) y con `mistral-inference`.
- No se documentan capacidades de visión, audio, modo de pensamiento ni agentes multi-paso en la información proporcionada.

## Casos de uso

- Asistentes conversacionales con tool calling: el modelo permite definir herramientas con esquemas JSON (`get_current_weather` en el ejemplo oficial) y encadenar la respuesta del usuario con la llamada generada, útil para interfaces de chat con acciones externas.
- Automatización de atención al cliente: al soportar plantilla de chat con mensajes de sistema, se puede fijar el estilo y las restricciones del asistente y gestionar conversaciones multi-turno; la longitud de contexto concreta debe consultarse en la documentación del modelo base.
- Generación y revisión de código en pipelines internos: puede integrarse mediante `transformers` 4.42.0 o `mistral-inference` como paso de generación de borradores o explicaciones en herramientas de desarrollo.
- Orquestación de funciones en entornos de negocio: el function calling permite mapear intenciones del usuario a funciones con parámetros tipados, reduciendo el parseo manual de texto libre.
- Servicio de inferencia con vLLM: el repositorio está etiquetado con `library_name: vllm`, por lo que puede desplegarse como servidor compatible con la API de OpenAI si se dispone de los ficheros de pesos.
- Experimentación académica y evaluación de modelos: al ser un espejo verificable con hashes publicados, sirve para reproducir resultados con un checkpoint auditable y trazable frente al repositorio original.
- Prototipado local de chatbots: al tratarse de un modelo de ~7.248 M de parámetros en safetensors, es viable ejecutarlo en una GPU de gama alta de consumo tras cuantización, aunque el repositorio no publica variantes cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del espejo reproduce el README del modelo base, que incluye ejemplos de uso y código pero ningún resultado numérico de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7.248.023.552 parámetros en precisión completa (fp16/bf16) se requieren aproximadamente 14,5 GB solo para pesos, más memoria para la caché KV; el repositorio ocupa 29,0 GB en disco por incluir varios ficheros.
- En cuantización de 8 bits el requisito de pesos baja a unos 7,25 GB; en 4 bits, a unos 3,6 GB. El repositorio no publica ficheros cuantizados, por lo que habría que generarlos.
- GPU recomendadas: no hay estimaciones oficiales en la información proporcionada. Un modelo de esta talla encaja con A100 40/80 GB, H100, L40S o GPUs de consumo con ≥16 GB (por ejemplo RTX 4090) en fp16.
- Opciones de despliegue documentadas: `mistral-inference` (con `mistral-chat` como CLI), `transformers` ≥4.42.0 para el ejemplo de function calling y vLLM según la etiqueta `library_name: vllm`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ExclusiveMovies/Mistral-7B-Instruct-v0.3 | 7.248.023.552 | No disponible | Apache 2.0 | Espejo en HF, 51 descargas, 0 likes | Copia byte a byte verificada del original |
| mistralai/Mistral-7B-Instruct-v0.3 | No disponible en la información | No disponible | Apache 2.0 | Repositorio oficial en HF | Fuente de la copia, revisión `c170c708c41dac9275d15a8fff4eca08d52bab71` |
| mistralai/Mistral-7B-Instruct-v0.2 | No disponible en la información | No disponible | No disponible en la información | Repositorio oficial en HF | Vocabulario sin ampliar, sin tokenizador v3 ni function calling |

La comparativa detallada con otros modelos de 7B de la misma categoría (por ejemplo, otros instruct de 7 parámetros) no está disponible en la información proporcionada. Para fines prácticos, la recomendación de la model card es usar directamente `mistralai/Mistral-7B-Instruct-v0.3` con `mistral-inference`, dado que este repositorio es un espejo estático.

## Limitaciones y advertencias

- Este repositorio es un espejo: no ha sido entrenado ni ajustado por ExclusiveMovies y no debe esperarse ninguna mejora respecto al modelo original; los hashes coinciden byte a byte.
- La model card advierte explícitamente de que la licencia del autor del espejo no se aplica a los pesos: rige la Apache 2.0 del repositorio de origen.
- El repositorio declara `inference: false`; no se garantiza que la inferencia gestionada del Hub funcione directamente desde esta copia.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos en la información disponible, por lo que el despliegue en producción requiere consultar la documentación del modelo base.
- Riesgo de alucinación: inherente a los LLM de esta talla; la información proporcionada no incluye evaluaciones de fidelidad ni tasas de error medibles.
- El ejemplo de function calling en `transformers` exige versión ≥4.42.0, lo que limita entornos con dependencias antiguas.
- Al no publicarse variantes cuantizadas (GGUF, AWQ, GPTQ), el uso en GPUs de consumo de VRAM reducida exige cuantizar los safetensors manualmente.
- El perfil de uso está orientado a la práctica: el espejo ha recibido 51 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/Mistral-7B-Instruct-v0.3
- Modelo base oficial: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Mistral-7B-Instruct-v0.2 (referencia de versiones anteriores): https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Repositorio `mistral-inference`: https://github.com/mistralai/mistral-inference
- Guía de function calling de `transformers`: https://huggingface.co/docs/transformers/main/chat_templating#advanced-tool-use--function-calling
- Política de privacidad y términos de Mistral AI: https://mistral.ai/terms/
- Nota de procedencia del espejo: fichero `MIRROR-NOTICE.md` dentro del repositorio
