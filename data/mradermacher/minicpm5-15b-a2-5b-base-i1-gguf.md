# mradermacher/MiniCPM5-15B-A2.5B-Base-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Base es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OpenBMB, con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token. Forma parte de la familia MiniCPM5, orientada a despliegue eficiente en dispositivos y entornos con recursos limitados, manteniendo un equilibrio entre capacidad y coste computacional. El modelo base (Base) esta disenado para ser fine-tuneado posteriormente para tareas especificas.

La ficha que nos ocupa no es el modelo original, sino una cuantizacion GGUF publicada por mradermacher bajo el identificador `MiniCPM5-15B-A2.5B-Base-i1-GGUF`. Se trata de una conversion a formato GGUF con cuantizaciones de tipo imatrix (importancia ponderada), pensada para su uso con llama.cpp y herramientas derivadas como Ollama o LM Studio. El repositorio ocupa 5,7 GB e incluye un amplio conjunto de niveles de cuantizacion, desde IQ1_S hasta Q6_K.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de 15B en hardware de consumo gracias a sus 2,5B parametros activos y a las cuantizaciones de baja precision. No obstante, al ser una cuantizacion derivada de un modelo base, no incorpora ajuste conversacional especifico (aunque lleva la etiqueta "conversational" en Hugging Face) y carece de datos publicados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.500 millones (2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con imatrix) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture of Experts: de los 15.000 millones de parametros totales, solo aproximadamente 2.500 millones se activan por token, lo que reduce el coste de inferencia en comparacion con un modelo denso del mismo tamano. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO; el repositorio original de OpenBMB (openbmb/MiniCPM5-15B-A2.5B-Base) es la fuente indicada para esos datos. La referencia del repositorio GitHub de OpenBMB menciona fases de entrenamiento estable y decay durante el preentrenamiento del modelo base.

La innovacion tecnica de esta publicacion concreta es el proceso de cuantizacion: se han generado cuantizaciones ponderadas por importancia (imatrix), que asignan mayor precision a los pesos mas relevantes para la calidad de salida. Esto permite niveles muy agresivos (IQ1_S, IQ2_XXS) con perdida de calidad controlada. El proceso de conversion se realizo desde formato Hugging Face (convert_type: hf) y con output_tensor_quantised activado. No hay informacion sobre decodificacion especulativa ni tecnicas de atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva como modelo base; no se ha verificado un ajuste conversacional especifico pese a la etiqueta "conversational".
- Razonamiento y conocimiento general heredados del modelo base MiniCPM5-15B-A2.5B-Base (no cuantificados en esta ficha).
- Capacidad de fine-tuning posterior: al ser un modelo Base, esta pensado como punto de partida para ajuste supervisado y RLHF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado para esta variante cuantizada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Fine-tuning de dominio especifico: el modelo Base sirve como punto de partida para ajuste supervisado en tareas como clasificacion de documentos, extraccion de entidades o generacion de resumenes tecnicos, aprovechando sus 15B parametros totales con un coste de inferencia de solo 2,5B activos.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPU de gama alta para consumo (por ejemplo, RTX 4090 con 24 GB) o en CPU con llama.cpp, util para prototipado local sin infraestructura cloud.
- Generacion de codigo asistida en entornos locales: integrable en editores y pipelines mediante llama.cpp, con cuantizaciones Q4 o Q5 que equilibran calidad y velocidad en estaciones de trabajo sin GPU dedicada de datacenter.
- Procesamiento por lotes en CPU: las cuantizaciones bajas (IQ2, Q3) permiten ejecutar el modelo en servidores sin GPU para tareas de generacion masiva no interactivas, donde la latencia no es critica.
- Investigacion sobre cuantizacion: el repositorio ofrece 24 niveles de cuantizacion distintos, lo que permite estudiar el impacto de la precision en la calidad de salida de un modelo MoE con imatrix.
- Base para modelos conversacionales: partiendo del modelo Base, un equipo puede aplicar SFT y DPO para construir un asistente de atencion al cliente o un chatbot interno adaptado a su dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. IQ1_S e IQ1_M pueden ocupar en torno a 3-4 GB; Q4_K_M en torno a 9-10 GB; Q6_K en torno a 12-13 GB (estimaciones basadas en el tamano del repo de 5,7 GB y en la relacion tipica entre bits por peso y parametros totales; no confirmadas por el autor).
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K o Q5_K_M con contexto amplio; RTX 3090/4080 (16-24 GB) para Q4_K_M; GPUs de 8-12 GB para cuantizaciones IQ3 o Q4_0.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones; las variantes IQ2 e IQ3 caben en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Base (esta ficha, GGUF) | 15B | ~2.5B | no disponible | no disponible | GGUF |
| MiniCPM5-15B-A2.5B-Base (original OpenBMB) | 15B | ~2.5B | no disponible | no disponible | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a la relacion entre el modelo original y esta cuantizacion.

## Limitaciones y advertencias

- Al ser un modelo Base, no esta ajustado para dialogo; puede producir respuestas incoherentes en formato conversacional sin fine-tuning previo.
- Las cuantizaciones agresivas (IQ1, IQ2) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; no se puede valorar el riesgo de sesgo sin consultar el modelo original.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se ha publicado ninguna evaluacion de fidelidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo original de OpenBMB antes de desplegarlo.
- Idiomas soportados no documentados; el rendimiento fuera del ingles o el chino (idiomas habituales en la familia MiniCPM) es incierto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.
- El tag "conversational" puede inducir a error: el modelo es Base y no incorpora plantilla de chat verificada.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Base-i1-GGUF
- Modelo original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Base
- Repositorio GitHub de la familia MiniCPM: https://github.com/openbmb/minicpm
