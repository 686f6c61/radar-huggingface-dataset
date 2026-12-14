# alphaedge-ai/granite-4.0-1b-nld-32768

## Resumen

`alphaedge-ai/granite-4.0-1b-nld-32768` es una version recortada en vocabulario del modelo `ibm-granite/granite-4.0-1b` de IBM, especializada en neerlandes mediante la tecnica de *trimming* de vocabulario. El modelo conserva la arquitectura original GraniteMoeHybrid (etiqueta `granitemoehybrid` en el Hub) pero reduce el vocabulario de 100.352 a 32.768 tokens, lo que elimina un 67,35 % de las entradas del embedding y reduce el total de parametros de 1.631.750.144 a 1.493.338.112 (un 8,48 % menos). El resultado es un modelo de aproximadamente 1,5 mil millones de parametros con una huella de memoria menor y una salida mas rapida en la practica, pensado para despliegues en neerlandes.

El recorte se realizo a partir de 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`, seleccionando los tokens mas frecuentes del neerlandes y descartando el resto. Al tratarse de una poda de vocabulario, el rendimiento en neerlandes deberia ser cercano al del modelo original, mientras que el rendimiento en otros idiomas puede degradarse porque se han eliminado tokens poco frecuentes en ellos. El modelo se publica bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional mediante la libreria `transformers`.

Es relevante ahora porque ejemplifica una via de optimizacion practica para modelos pequenos en idiomas distintos del ingles: reducir el vocabulario sin reentrenar el nucleo del transformer permite ahorrar memoria y latencia en entornos con recursos limitados. No obstante, conviene senalar que el nombre del repositorio incluye "32768", que corresponde al tamano de vocabulario resultante, no a la longitud de contexto del modelo; la longitud de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybrid (etiqueta del Hub para el modelo base `ibm-granite/granite-4.0-1b`); detalles internos no disponibles |
| Parametros totales | 1.493.338.112 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el sufijo "32768" del nombre corresponde al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (metadatos del Hub indican relacion `quantized` con el modelo base, sin detallar el esquema) |
| Idiomas soportados | neerlandes (`nl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales: tamano del repositorio 3,0 GB; vocabulario de 32.768 tokens (frente a 100.352 del modelo original); 200.000 textos usados para el minado del vocabulario; 62 descargas y 0 likes en el momento de la consulta; creado el 2026-03-09 y actualizado el 2026-12-14.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `ibm-granite/granite-4.0-1b`, etiquetado en el Hub como `granitemoehybrid`. La informacion proporcionada no detalla la configuracion interna de capas, el numero de cabezas de atencion ni la composicion exacta del bloque hibrido, por lo que esos datos deben considerarse no disponibles. Lo que si se documenta es el proceso de derivacion: se parte del modelo base y se aplica *trimming* de vocabulario, una tecnica que elimina filas de la matriz de embeddings de entrada y columnas de la matriz de proyeccion de salida correspondientes a tokens poco frecuentes en el idioma objetivo, conservando intactos el resto de pesos.

El vocabulario objetivo se determino minando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes en neerlandes, y se fijo un vocabulario final de 32.768 tokens. El modelo resultante tiene 1.493.338.112 parametros frente a 1.631.750.144 del original, lo que supone una reduccion del 8,48 %. No se indica en la informacion disponible si hubo etapas adicionales de ajuste fino, RLHF o DPO tras el recorte, ni el numero de tokens de entrenamiento del modelo base.

## Capacidades

- Generacion de texto en neerlandes con formato conversacional (se usa `apply_chat_template` con mensajes de rol usuario/asistente).
- Hereda las capacidades del modelo base Granite 4.0 1B, aunque la informacion disponible no detalla cuales son de forma explicita.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al neerlandes; el propio autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en ellos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia compatible con la API de `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y con endpoints compatibles segun las etiquetas del Hub.

## Casos de uso

- Atencion al cliente en neerlandes: el modelo puede gestionar conversaciones multi-turno en neerlandes con un coste de memoria reducido, adecuado para despliegues en servidores modestos o en el borde. La ventana de contexto exacta no esta documentada, por lo que habria que validarla antes de asumir conversaciones largas.
- Generacion de contenido editorial en neerlandes: redaccion de resumenes, descripciones de producto o borradores de articulos, aprovechando que el vocabulario recortado cubre los tokens mas frecuentes del idioma.
- Clasificacion y etiquetado de texto neerlandes: uso como base para tareas de analisis de sentimiento o categorizacion mediante prompts, con la ventaja de un modelo de 1,5 mil millones de parametros que cabe en GPU de consumo.
- Prototipado rapido en entornos con recursos limitados: al reducir el vocabulario a 32.768 tokens, el modelo ocupa menos memoria en la capa de embeddings y permite iterar mas rapido en portatiles o GPUs de gama media.
- Investigacion sobre trimming de vocabulario: sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en el rendimiento de un modelo pequeno en un idioma concreto.
- Despliegue en el borde o en contenedores: el menor tamano del repositorio (3,0 GB) y la reduccion de parametros facilitan empaquetar el modelo en imagenes de contenedor o dispositivos con memoria acotada, siempre que el caso de uso sea exclusivamente en neerlandes.
- Generacion de respuestas en asistentes locales: integrable via `transformers` en aplicaciones de escritorio o servicios internos que necesiten un asistente en neerlandes sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las metricas estructurales de vocabulario y parametros (vocabulario de 100.352 a 32.768 tokens, reduccion del 67,35 %; parametros de 1.631.750.144 a 1.493.338.112, reduccion del 8,48 %) y afirma que el modelo recortado "deberia rendir de forma similar al original" en neerlandes, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.493.338.112 parametros, en precision completa (fp32) se necesitarian aproximadamente 6 GB solo para pesos; en bf16/fp16 unos 3 GB; en cuantizacion de 8 bits alrededor de 1,5 GB; en 4 bits aproximadamente 0,8-1 GB. Estas cifras son estimaciones basadas en el numero de parametros, no datos publicados por el autor.
- GPU recomendadas: el modelo cabe con holgura en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090 o superiores en bf16; en cuantizacion 4 bits puede ejecutarse en GPUs de 8 GB. Para produccion con mayor throughput, A100 o H100 son opciones sobredimensionadas pero validas.
- Cabe en consumer GPU: si, en la mayoria de GPUs con 8 GB o mas en cuantizacion, y con 12 GB o mas en bf16.
- Opciones de despliegue: `transformers` (documentado en la model card), y por compatibilidad con el formato safetensors y la arquitectura del modelo base, cabria esperar soporte en vLLM, TGI o llama.cpp si el modelo base lo soporta; la informacion disponible no confirma cuales estan verificados para esta variante recortada.
- Latencia y throughput estimados: no disponibles. La reduccion de vocabulario deberia mejorar ligeramente la velocidad de la capa de salida (menos logits que calcular), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/granite-4.0-1b-nld-32768` | 1.493.338.112 | 32.768 | no disponible | Apache 2.0 | Hugging Face (62 descargas) |
| `ibm-granite/granite-4.0-1b` (modelo base) | 1.631.750.144 | 100.352 | no disponible | Apache 2.0 | Hugging Face (oficial IBM) |
| Alternativas de ~1-2B en neerlandes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con el modelo base `ibm-granite/granite-4.0-1b`: el recorte reduce un 8,48 % los parametros y un 67,35 % el vocabulario, a cambio de perder cobertura en idiomas distintos del neerlandes. No se dispone de datos de rendimiento comparativo entre ambos ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del neerlandes puede degradarse notablemente, ya que se eliminaron del vocabulario tokens poco frecuentes en neerlandes que si son habituales en otros idiomas.
- La longitud de contexto no esta documentada; el sufijo "32768" del nombre del repositorio corresponde al tamano de vocabulario, no a la ventana de contexto, lo que puede inducir a confusion.
- No hay benchmarks publicados que validen la afirmacion del autor de que el rendimiento en neerlandes es similar al del modelo original.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones especificas publicadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo base de IBM, heredaria los sesgos de este, pero no se detallan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- El modelo tiene muy poca traccion (62 descargas, 0 likes) y no procede del repositorio oficial de IBM, por lo que conviene validar su calidad antes de usarlo en produccion.
- No se detalla el esquema de cuantizacion ni si existen versiones GGUF o cuantizadas listas para usar.
- Al ser una poda de vocabulario, el tokenizador cambia respecto al modelo base; cualquier pipeline existente que asuma el vocabulario original de 100.352 tokens fallara y debe adaptarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-4.0-1b-nld-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Blog sobre trimming de vocabulario: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Conjunto de datos de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Repositorio Granite 4.0 Language Models: https://github.com/ibm-granite/granite-4.0-language-models
- Imagen de estadisticas del recorte: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/granite-4.0-1b-32768.png
