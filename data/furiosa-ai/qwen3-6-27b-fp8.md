# furiosa-ai/Qwen3.6-27B-FP8

## Resumen

Qwen3.6-27B-FP8 es un modelo denso de vision-lenguaje de 27.000 millones de parametros desarrollado por Qwen (Alibaba) y redistribuido por FuriosaAI junto con un Furiosa Executable Bundle (FXB) para ejecutarlo sobre aceleradores FuriosaAI RNGD mediante la libreria furiosa-llm. El modelo combina un codificador de vision con un decodificador que integra atencion lineal Gated DeltaNet y atencion completa, y se distribuye en formato FP8 para reducir el peso en memoria y acelerar la inferencia en hardware especializado.

Su relevancia actual radica en que ofrece capacidades multimodales (entrada de imagen y texto, salida de texto), razonamiento activado por defecto y tool calling, todo bajo licencia Apache 2.0, lo que facilita su adopcion tanto en investigacion como en despliegues comerciales. El paquete de FuriosaAI anade una ruta de despliegue optimizada para RNGD que se suma a las alternativas ya soportadas por el modelo base (vLLM, SGLang y Transformers).

La cuantizacion FP8 estatica de pesos (E4M3, bloques de 128x128) con cuantizacion dinamica de activaciones en tiempo de ejecucion permite servir el modelo en dos tarjetas RNGD por replica (tensor-parallel de 16 PEs), manteniendo el KV cache en 16 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 densa, `Qwen3_5ForConditionalGeneration` (codificador de vision + decodificador con Gated DeltaNet y atencion completa) |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3, pesos estaticos en bloques de 128x128; activaciones dinamicas por token/bloque); codificador de vision y LM head en mayor precision; KV cache en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 61,7 GB) + Furiosa Executable Bundle (FXB) para RNGD |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 en configuracion densa, con un codificador de vision acoplado a un decodificador de lenguaje que alterna capas de atencion lineal Gated DeltaNet con capas de atencion completa. Esta combinacion busca reducir el coste computacional de la atencion en secuencias largas manteniendo la calidad del modelado. El pipeline declarado es image-text-to-text, con entrada de imagen y texto y salida exclusivamente textual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion empleadas (RLHF, DPO u otras). La cuantizacion FP8 se aplica de forma estatica a los pesos con bloques de 128x128 y cuantizacion dinamica de activaciones en tiempo de ejecucion, sin calibracion offline de activaciones; los modulos excluidos por la configuracion de cuantizacion upstream, como el codificador de vision y el LM head, conservan mayor precision. El paquete FXB de FuriosaAI usa tensor-parallel de 16 PEs y pipeline-parallel de 1, de modo que una replica (DP1) ocupa dos tarjetas RNGD (8 PEs por tarjeta).

## Capacidades

- Comprension visual: acepta mensajes multimodales estilo OpenAI con partes `image_url` (URL remota, base64 inline o ruta local `file://` con el flag `--allowed-local-media-path`) junto a texto.
- Razonamiento: modo thinking activado por defecto, desactivable por peticion mediante `enable_thinking` en `chat_template_kwargs`; el razonamiento se separa de la respuesta final con el parser `qwen3`.
- Tool calling / function calling: soportado mediante el parser `qwen3_coder` (alias `qwen3_xml`) para el formato XML de llamadas a herramientas del modelo.
- Generacion de texto conversacional multi-turno con API compatible con OpenAI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla, facturas o fotografias de producto, combinando comprension visual con generacion de texto y tool calling para consultar sistemas internos.
- Automatizacion de soporte tecnico con capturas de error: a partir de una imagen de una traza o de una pantalla de error, el modelo razona sobre la causa probable y propone pasos de resolucion, con el razonamiento separado del mensaje final para auditoria.
- Extraccion estructurada de documentos: procesar imagenes de formularios, recibos o etiquetas y devolver campos estructurados, usando el modo thinking desactivado para reducir latencia en pipelines de alto volumen.
- Agentes con acceso a herramientas: integrar el modelo como cerebro de un agente que decide que funcion invocar (busqueda, calculo, consulta a API) gracias al soporte de tool calling en formato XML y al razonamiento multi-paso.
- Asistente de analisis de imagenes tecnicas: revision de diagramas, planos o fotografias de componentes para generar descripciones tecnicas o listas de comprobacion, aprovechando la entrada image-text-to-text.
- Despliegue en infraestructura FuriosaAI RNGD: servir el modelo con furiosa-llm en dos tarjetas RNGD por replica y API compatible con OpenAI, adecuado para entornos que ya operan aceleradores RNGD y quieren evitar GPUs convencionales.
- Evaluacion comparativa de cuantizacion FP8: usar el paquete como referencia para medir el impacto de la cuantizacion FP8 (pesos E4M3 en bloques de 128x128, activaciones dinamicas) frente al modelo upstream en tareas de vision y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo de pesos ocupa 61,7 GB en safetensors. El despliegue de referencia en FuriosaAI RNGD requiere dos tarjetas RNGD por replica (tensor-parallel de 16 PEs, 8 PEs por tarjeta).
- GPU recomendadas: no disponibles en la informacion proporcionada. El hardware objetivo documentado es FuriosaAI RNGD.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: furiosa-llm (servidor con API compatible con OpenAI, parsers `qwen3` y `qwen3_coder`); el modelo base upstream es compatible con vLLM, SGLang y Transformers segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-FP8 (FuriosaAI) | 27B denso | no disponible | imagen + texto / texto | Apache 2.0 | Hugging Face (furiosa-ai), furiosa-llm |
| Qwen/Qwen3.6-27B-FP8 (upstream) | 27B denso | no disponible | imagen + texto / texto | Apache 2.0 | Hugging Face (Qwen), vLLM/SGLang/Transformers |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo upstream Qwen/Qwen3.6-27B-FP8, del que este repositorio es una redistribucion con paquete FXB para RNGD. No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo de 27B con modo thinking, conviene validar salidas en dominios sensibles.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, por lo que no se puede garantizar cobertura multilingue ni ventanas largas sin verificacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el uso previsto es el mismo que el del modelo upstream.
- El campo `reasoning` de la respuesta no forma parte de la especificacion de la API de OpenAI (es una convencion extendida); acceder a el en respuestas sin razonamiento lanza `AttributeError`.
- El despliegue con furiosa-llm sirve actualmente texto e imagen como entrada; no se documentan otras modalidades.
- El paquete FXB esta atado a hardware FuriosaAI RNGD y a la libreria furiosa-llm; para otros entornos debe usarse el modelo upstream.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Qwen3.6-27B-FP8
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.6-27B-FP8
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.6-27B-FP8/blob/main/LICENSE
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guia de instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Web de FuriosaAI: https://furiosa.ai
