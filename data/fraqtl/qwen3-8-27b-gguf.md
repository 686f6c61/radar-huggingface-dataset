# fraQtl/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es una cuantización en formato GGUF Q4_0 del modelo base Qwen/Qwen3.8-27B, publicada por el usuario fraQtl. El modelo original, desarrollado por el equipo Qwen (Alibaba), cuenta con 27.320.697.856 parámetros y licencia Apache 2.0. Esta versión cuantizada reduce el peso a aproximadamente 16 GB, lo que la hace desplegable en hardware de consumo mediante llama.cpp.

La particularidad de esta ficha es que el autor no se limita a aplicar una cuantización estándar, sino que emplea redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022) en lugar del redondeo al vecino más cercano, con una matriz de importancia derivada de conversaciones de chat y uso de herramientas renderizadas con la plantilla de chat de Qwen. El resultado es un archivo que, según las mediciones del autor, se desvía menos del modelo original bf16 que la cuantización Q4_0 de referencia publicada por unsloth.

El interés de esta publicación reside en su enfoque metodológico: el autor documenta métricas de proximidad al original (KL de siguiente token, MMLU-Pro, BFCL v4 live) con intervalos de confianza y validación en un conjunto sellado, algo poco habitual en cuantizaciones comunitarias. No obstante, se trata de un modelo de texto, sin datos publicados sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF); un unico archivo publicado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3.8-27B-fraQtl-Q4_0.gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Qwen3.8-27B en la documentacion proporcionada: no se detalla si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. El unico dato estructural relevante es el recuento de parametros (27.320.697.856) y la mencion de un bloque MTP (multi-token prediction) que el autor elimino de los archivos antes de puntuar, por no usarse en la puntuacion de siguiente token y ser identico byte a byte entre las cuantizaciones comparadas.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: redondeo GPTQ ponderado por Hessiano con matriz de importancia calibrada sobre conversaciones de chat y tool use, manteniendo el mapa de tipos Q4_0 de unsloth para que el archivo tenga exactamente el mismo tamano en bytes (16.056.478.528 B, 160 bytes menos que el comparador). El autor reporta que la eliminacion del bloque MTP y el uso de GPTQ producen una menor divergencia respecto al bf16 original en tareas de instrucciones y tool calling.

## Capacidades

- Generacion de texto conversacional, segun la model card y la etiqueta "conversational".
- Tool calling / function calling: evaluado con BFCL v4 live (2.251 prompts), lo que confirma soporte de llamadas a herramientas.
- Razonamiento y conocimiento: evaluado con MMLU-Pro (12.032 preguntas), con modo thinking desactivado en la evaluacion.
- Razonamiento multi-paso: no documentado explicitamente, aunque la presencia de un bloque MTP en el modelo base sugiere capacidades de prediccion multi-token (no confirmado en la informacion).
- Capacidades multilingues: no disponibles; el autor no publica lista de idiomas.
- Vision, audio u otras modalidades: no disponibles; el autor indica explicitamente que es un modelo de texto ("Text model only").
- Modo thinking: la evaluacion se realiza con thinking off, lo que implica que el modelo base dispone de un modo de razonamiento activable, aunque no se detalla su funcionamiento.

## Casos de uso

- Despliegue local de un asistente conversacional: con 16 GB en Q4_0, el modelo cabe en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) y permite ejecutar un asistente de 27B en local mediante llama.cpp u Ollama, sin depender de APIs externas.
- Integracion en pipelines de tool calling: el modelo mantiene un nivel de BFCL v4 live practicamente identico al del bf16 original (1.756 frente a 1.776), por lo que es adecuado para agentes que invocan funciones en produccion con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metodologia reproducible (KL, MMLU-Pro, BFCL) que sirve como referencia para equipos que necesitan decidir entre distintas cuantizaciones Q4_0 de un mismo modelo.
- Prototipado de agentes multi-paso en estaciones de trabajo: al ser un unico archivo GGUF de 16 GB, se puede cargar en memoria de una sola GPU y ejecutar bucles de razonamiento con llamadas a herramientas sin fragmentar el modelo.
- Sustitucion de modelos mayores en entornos con VRAM limitada: para tareas de clasificacion, extraccion de informacion o resumen sobre textos largos, un 27B cuantizado a Q4_0 ofrece un equilibrio entre calidad y requisitos de memoria.
- Investigacion sobre cuantizacion: el uso de GPTQ ponderado por Hessiano con calibracion especifica de chat y tool use permite estudiar el impacto de la calibracion en la fidelidad al modelo original, comparando con la cuantizacion estandar de unsloth.
- Generacion de codigo asistida en local: aunque no se publican resultados de HumanEval, el modelo base Qwen3.8-27B esta orientado a texto y razonamiento, y su despliegue local con llama.cpp permite integrarlo en editores o asistentes de terminal.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y comparan esta cuantizacion con la Q4_0 de unsloth y con el bf16 original.

| Benchmark | Original bf16 | unsloth Q4_0 | fraQtl Q4_0 (este repo) |
|---|---|---|---|
| MMLU-Pro, respuestas correctas (12.032) | 7.590 | 7.475 | 7.483 |
| MMLU-Pro, respuestas cambiadas vs original (mitad par sellada) | — | 789 | 605 |
| MMLU-Pro, respuestas cambiadas vs original (todas) | — | 1.555 | 1.213 |
| MMLU-Pro, respuestas correctas rotas (todas) | — | 473 | 380 |
| BFCL v4 live, total (2.251 prompts) | 1.776 | 1.743 | 1.756 |
| BFCL v4 live, rotas vs original | — | 85 | 64 |
| KL de tarea (instrucciones + tool calling), menor es mejor | 0 (referencia) | 0,204 | 0,131 |
| KL general (conocimiento + razonamiento), menor es mejor | 0 (referencia) | 0,0168 | 0,0151 |

El autor reporta que la mejora en MMLU-Pro sobre la mitad par sellada es estadisticamente significativa (McNemar exacto bilateral, p = 3 × 10⁻¹³; 227 solo-nuestras frente a 411 solo-suyas), y en el total de preguntas p = 1,6 × 10⁻²¹ (477 frente a 819). En BFCL v4 live el resultado se declara como "nivel" dentro del margen preestablecido del 2 %, no como una mejora: total +13 con cota inferior de −7,1, y llamadas a herramientas con cota inferior de −21,6 frente a un margen permitido de −22,2. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, MMLU estandar) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB solo para los pesos en Q4_0; con overhead de contexto y cache KV, se recomienda reservar 18-20 GB para ventanas de contexto moderadas.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB. En GPUs de 16 GB no cabe con contexto amplio.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas de VRAM (RTX 3090, RTX 4090). En GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con contexto muy reducido o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con la API de endpoints (la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI). vLLM y TGI no soportan GGUF Q4_0 de forma nativa en el momento de la publicacion, salvo mediante conversion.
- Latencia y throughput: no disponibles; el autor indica explicitamente que no se ha medido en dispositivo ("Not measured on device").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| fraQtl/Qwen3.8-27B-GGUF (este) | 27,3 B | no disponible | GGUF Q4_0 | Apache 2.0 | MMLU-Pro 7.483 correctas; BFCL v4 live 1.756 |
| unsloth Q4_0 de Qwen3.8-27B | 27,3 B | no disponible | GGUF Q4_0 | Apache 2.0 | MMLU-Pro 7.475 correctas; BFCL v4 live 1.743 |
| Qwen/Qwen3.8-27B (bf16 original) | 27,3 B | no disponible | safetensors | Apache 2.0 | MMLU-Pro 7.590 correctas; BFCL v4 live 1.776 |

La comparativa se limita a las tres variantes del mismo modelo base documentadas por el autor. No se dispone de datos de otros modelos de tamano similar (por ejemplo, familias de 24-32B de otros desarrolladores) en la informacion proporcionada, por lo que no se puede establecer una comparacion cruzada fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; el modelo base no incluye model card de sesgos en este repositorio.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad para esta cuantizacion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles. El autor solo confirma que es un modelo de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen/Qwen3.8-27B, ya que esta ficha solo confirma la licencia del repositorio de cuantizacion.
- El bloque MTP fue eliminado de los archivos evaluados; no se usa en la puntuacion de siguiente token, pero conviene comprobar si su ausencia afecta a funcionalidades de decodificacion especulativa en el runtime.
- Las metricas de calidad provienen de un unico build del archivo y no se han medido en dispositivo; el rendimiento real puede variar segun el backend (llama.cpp, Ollama) y la configuracion de cuantizacion de la cache KV.
- El autor advierte que el KL de tarea es alto para todas las cuantizaciones de este modelo, por lo que debe interpretarse la mejora relativa, no el valor absoluto.
- Repositorio con muy baja adopcion (442 descargas, 1 like) y sin pipeline declarado; no hay garantias de mantenimiento ni soporte.
- No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de MMLU-Pro y BFCL v4 live.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizacion de referencia (unsloth Q4_0): no disponible como enlace directo en la informacion proporcionada
- Paper de GPTQ (Frantar et al., 2022): no disponible como enlace en la informacion proporcionada
- llama.cpp (formato GGUF): no disponible como enlace en la informacion proporcionada
- BFCL v4 live (evaluacion de tool calling): no disponible como enlace en la informacion proporcionada
