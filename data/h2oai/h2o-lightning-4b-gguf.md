# h2oai/h2o-lightning-4b-gguf

## Resumen

H2O Lightning 4B es un modelo de decisión multimodal desarrollado por H2O.ai, disenado especificamente para responder consultas con decisiones tipadas y calibradas en lugar de generacion de texto libre. El modelo devuelve probabilidades sobre opciones nombradas (`choice`), verdadero/falso (`noul`), niveles ordenados (`score`) y cajas delimitadoras en imagenes (`box`), lo que lo hace adecuado para sistemas que necesitan decisiones estructuradas y confianza cuantificable.

La version GGUF aqui descrita es una conversion del modelo base H2O-Lightning-4B v2.0 (revision `47a1d726`) para su uso con llama.cpp. Al estar construida sobre llama.cpp, la lectura es unidireccional (causal) y no devuelve estados ocultos, por lo que la lectura bidireccional y la cabeza de calibracion del modelo original no estan disponibles en estos ficheros. Las probabilidades se obtienen mediante temperaturas por tipo de decision ajustadas sobre lecturas causales del fichero BF16.

Con 4.205.751.296 parametros totales y licencia Apache 2.0, el modelo se posiciona como una alternativa ligera y abierta para tareas de decision estructurada, con resultados destacados en los benchmarks JevBench e ImageJevBench segun la propia model card. Su relevancia actual radica en ofrecer decisiones calibradas y tipadas en un modelo de 4B ejecutable localmente mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5 segun tags; lectura causal en llama.cpp |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0 (recomendado), y otras variantes GGUF no detalladas en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text, etiquetado con `qwen3_5` en los tags, lo que sugiere una base derivada de la familia Qwen3.5. La innovacion principal no reside en la arquitectura generativa sino en la capa de decision: el modelo responde con decisiones tipadas (`choice`, `noul`, `score`, `box`) acompanadas de probabilidades calibradas. En el modelo original existe una lectura bidireccional y una cabeza de calibracion que no estan disponibles en la version GGUF, ya que llama.cpp solo realiza lectura causal y no expone estados ocultos.

Para compensar esa limitacion, los ficheros GGUF incorporan temperaturas por tipo de decision ajustadas sobre lecturas causales del BF16: 0.76 para 2 opciones, 0.91 para 3 a 5 opciones, 1.05 para 6 o mas opciones, 0.97 para yes/no y score, y 0.93 para peticiones con imagenes. La ruta `stock-` (shim) usa ajustes equivalentes recalculados excluyendo la muestra de comparacion de 2.000 filas de la puerta de evaluacion: 0.76 / 0.94 / 0.83 / 0.97 / 1.05 para 2 / 3 / 4 / 5 / 6 o mas opciones, y 0.97 / 0.82 / 0.82 / 0.97 / 1.15 para imagenes, ajustadas sobre lecturas a 1.600 tokens por imagen. La temperatura nunca cambia cual es la opcion mas probable. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Decisiones tipadas con probabilidades: opciones nombradas (`choice`), verdadero/falso (`noul`), niveles ordenados (`score`) y cajas delimitadoras en imagenes (`box`).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Calibracion de probabilidades por tipo de decision mediante temperaturas ajustadas.
- Razonamiento de decision multiopcion con distinto numero de alternativas (de 2 a 6 o mas).
- Respuesta a preguntas de si/no con probabilidad asociada.
- Localizacion de objetos en imagenes mediante cajas delimitadoras.
- Integracion con llama.cpp y endpoints compatibles.
- Soporte conversacional segun los tags del repositorio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion con confianza en pipelines de produccion: el modelo devuelve probabilidades sobre opciones nombradas, lo que permite fijar umbrales y derivar casos ambiguos a revision humana en lugar de aceptar una respuesta de texto libre.
- Moderacion y filtrado de contenido: la formulacion `noul` (verdadero/falso) con probabilidad calibrada encaja en decisiones binarias donde se necesita una puntuacion de confianza, no una explicacion.
- Puntuacion ordinal en encuestas o evaluaciones: la salida `score` con niveles ordenados permite asignar puntuaciones calibradas a respuestas o items, util para anotacion automatica a escala.
- Deteccion y localizacion de objetos en imagenes: la salida `box` responde con cajas delimitadoras, adecuada para tareas de inspeccion visual o computer-use donde se necesita localizar un elemento concreto.
- Enrutamiento de decisiones en agentes: al devolver opciones tipadas con probabilidad, el modelo puede actuar como componente de decision dentro de un agente mayor, eligiendo entre acciones o herramientas sin generar texto libre.
- Despliegue local en hardware modesto: con cuantizacion Q8_0 (4,48 GB) el modelo cabe en GPU de consumo y puede ejecutarse con llama.cpp u Ollama para decisiones de baja latencia en el borde o en estaciones de trabajo.
- Evaluacion comparativa de modelos de decision: sus resultados en JevBench e ImageJevBench permiten usarlo como referencia abierta al comparar sistemas de decision propietarios.

## Benchmarks y rendimiento

Resultados publicados en la model card para el modelo base (no para los ficheros GGUF, salvo donde se indica). Las cifras de posicion son las declaradas por el autor.

| Benchmark | Resultado / posicion |
|---|---|
| ImageJevBench v0.3.0, Composite (open-weight Jev-class) | #1 de 46 (ahead de Drex Max 44,65; Jev 1.13.0 + images 26,43; Clef-Flash 20,41; Liquid d1-3B 4,10) |
| ImageJevBench v0.3.0, Intelligence (open-weight) | #2 de 46 |
| ImageJevBench v0.3.0, Capability (open-weight) | #2 de 46 |
| JevBench board 2026-10-28, Composite (open-weight) | #2 de 170 (ahead de d1 72,82; Microsoft-Decision-1 69,08; OpenAI Decisions 62,37; pplx-decider-flash 54,01) |
| ImageJevBench Box track (preview), Box Capability | #1 de 4 (ahead de Jev 1.14.0, 75,71) |
| ImageJevBench computer-use track, Composite | #1 de 46 |

Para los ficheros GGUF, la model card ofrece una comparacion de fidelidad frente al BF16 (Decision Index y aciertos sobre 231 items), pero los valores completos de la tabla no estan disponibles en la informacion proporcionada; solo se conoce la referencia BF16 (58,97 en muestra nativa; 61,77 en modo launcher; 202/231 correctos) y que Q8_0 mantiene el 99,9% de respuestas identicas al BF16 en llama-server nativo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,42 GB para BF16 y 4,48 GB para Q8_0 (recomendado), segun los tamanos de fichero indicados en la model card.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una GPU con 8-12 GB de VRAM es suficiente para Q8_0.
- Cabe en GPU de consumo: si, con cuantizacion Q8_0 en tarjetas de 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante).
- Opciones de despliegue: llama.cpp (`llama-server`), llama-cpp con soporte `-hf`, y cualquier runtime compatible con GGUF; endpoints compatibles segun tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H2O Lightning 4B (GGUF) | 4,21 B | no disponible | Decision tipada multimodal | Apache 2.0 | Hugging Face, llama.cpp |
| Liquid d1-3B | no disponible | no disponible | Decision (Jev-class) | no disponible | Referenciado en benchmarks |
| Microsoft-Decision-1 | no disponible | no disponible | Decision | no disponible | Referenciado en benchmarks |
| Jev 1.13.0 / 1.14.0 (TypeSafe) | no disponible | no disponible | Decision | no disponible | Referenciado en benchmarks |

Los modelos comparables aparecen unicamente como referencias en los benchmarks de la model card; no se dispone de sus especificaciones tecnicas detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- La version GGUF pierde la lectura bidireccional y la cabeza de calibracion del modelo original; las probabilidades dependen de temperaturas ajustadas sobre lecturas causales, no del mecanismo nativo.
- Las temperaturas del shim (`stock-`) se recalcularon excluyendo la muestra de comparacion de 2.000 filas; las cifras de comparacion de la model card no miden esas temperaturas.
- Los resultados de los benchmarks corresponden al modelo base servido como describe su pagina, no a estos ficheros GGUF; para los GGUF solo se ofrece la tabla de fidelidad frente al BF16.
- La temperatura ajustada no altera el orden de probabilidad, pero puede afectar a la calibracion absoluta en dominios distintos al pool de calibracion.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico; al ser un modelo de decision tipada, el riesgo principal es una calibracion incorrecta fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y de los componentes derivados.
- Para produccion, validar la calibracion con datos propios antes de fijar umbrales de decision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/h2oai/h2o-lightning-4b-gguf
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
- Detalles de ImageJevBench: https://huggingface.co/h2oai/h2o-lightning-4b#imagejevbench
- Detalles de JevBench: https://huggingface.co/h2oai/h2o-lightning-4b#leading-on-benchmarks
- Detalles de la Box track: https://huggingface.co/h2oai/h2o-lightning-4b#for-benchmark-maintainers-imagejevbench-box-track
- Referencias de imagen y pregunta Box: https://huggingface.co/h2oai/h2o-lightning-4b#image-references-and-the-box-question
