# kshitijgera/system-one-extractor-v11

## Resumen

system-one-extractor-v11 es un modelo de generacion de texto obtenido mediante una media aritmetica de pesos (weight average) al 50/50 entre dos modelos Qwen3.5-9B: divyajot5005/sys1-orders-rl y kshitijgera/system-one-extractor-v10. No ha habido entrenamiento adicional en esta version; se trata exclusivamente de una fusion de pesos, tal como declara el autor en la model card. El resultado se publica en formato transformers con pesos safetensors y un total de 8.953.803.264 parametros (aproximadamente 9B).

El modelo se enmarca en la familia Qwen3.5, segun el tag de arquitectura qwen3_5_text, y esta orientado a generacion conversacional de texto. Su proposito declarado es extraer informacion estructurada de pedidos (orders) dentro de un flujo de "system one", es decir, respuestas rapidas y directas sin razonamiento extendido. La configuracion de generacion y la plantilla de chat se han parcheado para que el modo por defecto sea no-thinking y para que la generacion se detenga en el token de fin de turno.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de fusion de pesos de bajo perfil (0 descargas, 0 likes en el momento de la consulta) que puede interesar a quienes investigan tecnicas de model merging aplicadas a modelos Qwen de ~9B y a la personalizacion mediante LoRA SFT seguida de media de pesos. No hay informacion publicada sobre licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5 (tag qwen3_5_text) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5 en su variante de texto (qwen3_5_text), un transformer decoder-only de aproximadamente 9B parametros. El modelo no se ha entrenado desde cero: es el resultado de una media de pesos simple al 50/50 entre divyajot5005/sys1-orders-rl y kshitijgera/system-one-extractor-v10. Este ultimo, a su vez, incorpora un LoRA SFT sobre el fichero train_v10.jsonl que fue fusionado en los pesos base antes de la media.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La unica innovacion tecnica declarada es el parcheo de la configuracion de generacion y de la plantilla de chat: el modelo opera por defecto en modo no-thinking y detiene la generacion en el token de fin de turno (etiquetas de control de Qwen). La fusion se realizo el 2026-12-13 en la plataforma Modal.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla parcheada para respuestas directas sin razonamiento extendido.
- Extraccion de informacion estructurada de pedidos (orders), segun el nombre y el origen del modelo base sys1-orders-rl.
- Modo no-thinking por defecto, orientado a latencia baja en tareas de extraccion.
- Parada controlada en el token de fin de turno, lo que facilita su uso en pipelines con multiples turnos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno apunta explicitamente a lo contrario (system one).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es solo texto y el thinking esta desactivado por defecto.

## Casos de uso

- Extraccion de campos de pedidos: el modelo recibe el texto de un pedido o correo de compra y devuelve los campos estructurados (referencia, cantidad, direccion), aprovechando el SFT sobre datos de orders del modelo base.
- Normalizacion de formularios en back office: conversion de texto libre introducido por operadores en registros estructurados, con respuestas cortas y sin razonamiento extendido.
- Clasificacion y enrutado de solicitudes: asignacion de una categoria a cada pedido entrante para dirigirlo al equipo correspondiente, con latencia baja gracias al modo no-thinking.
- Preprocesado en pipelines RAG o ETL: extraccion de entidades de documentos antes de indexarlos o cargarlos en una base de datos relacional.
- Asistente conversacional de alcance acotado: atencion a consultas de seguimiento de pedidos con respuestas directas y parada controlada en el fin de turno.
- Base para experimentos de model merging: punto de partida para investigar el efecto de medias de pesos entre un modelo con RL y otro con LoRA SFT en tareas de extraccion.
- Prototipado rapido en entornos de investigacion: su tamano de ~9B permite desplegarlo en una unica GPU de gama alta para pruebas de extraccion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda una GPU de 24 GB o superior.
- Cuantizacion a 8 bits: en torno a 9-10 GB de pesos, viable en GPUs consumer de 12-16 GB.
- Cuantizacion a 4 bits: en torno a 5-6 GB de pesos, viable en GPUs consumer de 8 GB o mas (sujeto a que existan pesos cuantizados, que no se documentan en el repo).
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 para cuantizaciones de 8 bits.
- Despliegue: transformers es la libreria declarada; el tag endpoints_compatible sugiere compatibilidad con Inference Endpoints. Para vLLM, llama.cpp, Ollama o TGI no hay confirmacion en la informacion disponible, aunque al ser un transformer Qwen3.5 estandar deberian ser adaptables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| system-one-extractor-v11 | ~8,95B | no disponible | no disponible | Hugging Face (0 descargas) |
| divyajot5005/sys1-orders-rl (base) | ~9B (Qwen3.5) | no disponible | no disponible | Hugging Face |
| kshitijgera/system-one-extractor-v10 (base) | ~9B (Qwen3.5) | no disponible | no disponible | Hugging Face |
| Qwen3.5-9B (modelo original de la familia) | ~9B | no disponible en esta ficha | segun familia Qwen | Hugging Face |

No se dispone de datos de rendimiento comparado para ninguno de los modelos de la tabla, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Es una media de pesos sin entrenamiento adicional: no hay garantia de que las capacidades de ambos modelos base se conserven ni de que la fusion mejore a los originales.
- Sesgos conocidos: no documentados; al heredar los datos de Qwen3.5 y del SFT sobre orders, puede reproducir sesgos de esos corpus.
- Riesgo de alucinacion: no evaluado; en tareas de extraccion estructurada conviene validar la salida contra un esquema.
- Limitaciones de contexto e idioma: no disponibles; no se declara ventana de contexto ni cobertura linguistica.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor o revisar los modelos base antes de desplegarlo en produccion.
- Perfil de adopcion muy bajo (0 descargas, 0 likes): sin validacion externa ni reportes de la comunidad.
- El modo thinking esta desactivado por defecto; si se necesita razonamiento extendido habria que modificar la configuracion de generacion.
- El parcheo de la plantilla de chat y de la configuracion de generacion es una modificacion manual: conviene revisar los ficheros antes de integrarlos en pipelines propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kshitijgera/system-one-extractor-v11
- Modelo base 1: https://huggingface.co/divyajot5005/sys1-orders-rl
- Modelo base 2: https://huggingface.co/kshitijgera/system-one-extractor-v10
- Perfil del autor: https://huggingface.co/kshitijgera
