# ExclusiveMovies/Mistral-7B-Instruct-v0.3

## Resumen

Mistral-7B-Instruct-v0.3 es un modelo de lenguaje de 7.248 millones de parametros, version instruct de Mistral-7B-v0.3, desarrollado originalmente por Mistral AI y publicado bajo licencia Apache 2.0. Resuelve tareas de generacion de texto, conversacion multi-turno y llamada a funciones, y es relevante porque introduce un vocabulario ampliado a 32768 tokens, soporte del tokenizador v3 y capacidad nativa de function calling, lo que lo hace apto para integraciones con herramientas externas.

La ficha que nos ocupa corresponde al repositorio `ExclusiveMovies/Mistral-7B-Instruct-v0.3`, que segun su propia model card es un espejo (mirror) no modificado de `mistralai/Mistral-7B-Instruct-v0.3` en la revision `c170c708c41dac9275d15a8fff4eca08d52bab71`, redistribuido bajo la licencia declarada por el origen. No se trata de un modelo entrenado por el autor del repositorio ni de un fine-tuning: los pesos son identicos byte a byte a los originales, verificados mediante sha256 el 2026-12-20.

El modelo es un transformer denso de 7.248 millones de parametros con una ventana de contexto de 32768 tokens, publicado en formato safetensors y con soporte para inferencia mediante vLLM y `mistral-inference`. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien `consolidated.safetensors` y `tokenizer.model.v3` para `mistral-inference`) |

## Arquitectura y entrenamiento

Mistral-7B-Instruct-v0.3 es un transformer decoder-only denso de 7.248 millones de parametros, version instruct de Mistral-7B-v0.3. Respecto a Mistral-7B-v0.2, incorpora un vocabulario ampliado a 32768 tokens, soporte para el tokenizador v3 y capacidad de function calling. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion tecnica destacable en esta version es el soporte nativo de function calling a traves de `mistral-common` y del protocolo de herramientas (`Tool`, `Function`) que permite declarar funciones con parametros JSON Schema y obtener llamadas estructuradas del modelo. El repositorio `ExclusiveMovies/Mistral-7B-Instruct-v0.3` no anade entrenamiento ni modificacion alguna: es un espejo verificado del modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct.
- Razonamiento y respuesta a instrucciones complejas.
- Generacion de codigo y matematicas (capacidad generica de modelos instruct de 7B; sin benchmarks publicados en la informacion disponible).
- Soporte de tool calling / function calling mediante `mistral-common` y `transformers` (>= 4.42.0).
- Soporte de agentes y razonamiento multi-paso a traves de llamadas encadenadas a funciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode) segun la informacion disponible.
- Compatible con `mistral-inference`, `transformers` y `vLLM`.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32768 tokens de contexto, suficiente para mantener el historial de una sesion completa y documentacion de soporte adjunta.
- Generacion de codigo en produccion: el soporte nativo de function calling permite integrarlo en pipelines de CI/CD para invocar herramientas (ejecucion de tests, consulta a APIs internas) mediante llamadas estructuradas.
- Asistentes con acceso a herramientas: gracias al protocolo `Tool`/`Function` de `mistral-common`, se pueden declarar funciones como consulta del tiempo, busqueda o bases de datos y obtener respuestas en JSON valido.
- Procesamiento de documentos largos: con 32768 tokens de contexto puede resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Chatbots especializados con system prompt: la plantilla instruct permite fijar rol y restricciones mediante mensajes de sistema, util para asistentes de dominio acotado.
- Clasificacion y extraccion estructurada: el modelo puede devolver salidas en JSON mediante instrucciones y function calling, adecuado para enriquecer registros o extraer entidades de texto libre.
- Despliegue en infraestructura propia: al ser un modelo de 7B con licencia Apache 2.0 y pesos safetensors, se puede servir con vLLM en una unica GPU para cargas de inferencia moderadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 14-16 GB para los pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 5-6 GB (los tipos de cuantizacion concretos no estan disponibles en la informacion proporcionada).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para inferencia en fp16 con margen amplio.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM (etiqueta `vllm` del repositorio), `mistral-inference`, `transformers` (>= 4.42.0 para function calling). No se mencionan llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3 (este) | 7.248 M | 32768 | Apache 2.0 | Vocabulario 32768, function calling, tokenizador v3 |
| Mistral-7B-Instruct-v0.2 | 7.248 M | 32768 | Apache 2.0 | Vocabulario 32000, sin function calling nativo |
| Mistral-7B-v0.3 (base) | 7.248 M | 32768 | Apache 2.0 | Modelo base sin fine-tuning instruct |
| Llama 3 8B Instruct | 8.030 M | 8192 | Llama 3 Community License | Contexto menor, licencia con restricciones |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado con datos web, es esperable que herede sesgos de esos datos, aunque no se documentan en la model card.
- Riesgo de alucinacion: presente como en cualquier LLM de 7B; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Limitaciones de contexto o idioma: el contexto es de 32768 tokens; los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el repositorio espejo aclara que su propia licencia no aplica a los pesos, que conservan la licencia del origen.
- Caveat de procedencia: este repositorio es un espejo no oficial de `mistralai/Mistral-7B-Instruct-v0.3`; para produccion se recomienda usar el repositorio original de Mistral AI, que incluye el acceso gated y la documentacion oficial.
- El repositorio tiene 3 descargas y 0 likes, lo que indica que no es un canal de distribucion establecido.
- No se documentan tipos de cuantizacion ni resultados de benchmarks en la informacion disponible.

## Enlaces

- Repositorio espejo: https://huggingface.co/ExclusiveMovies/Mistral-7B-Instruct-v0.3
- Modelo original: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio de inferencia: https://github.com/mistralai/mistral-inference
- Guia de function calling en transformers: https://huggingface.co/docs/transformers/main/chat_templating#advanced-tool-use--function-calling
- Politica de privacidad de Mistral AI: https://mistral.ai/terms/
