# hayato-kitano/sarashina2.2-0.5b-medqa-ja-lora

## Resumen

sarashina2.2-0.5b-medqa-ja-lora es un adaptador LoRA para el modelo base sbintuitions/sarashina2.2-0.5b-instruct-v0.1, desarrollado por el usuario hayato-kitano. El adaptador especializa un modelo japones de 0,5 mil millones de parametros en tareas de question answering sobre literatura medica en japones, con un diseno orientado explicitamente a su uso combinado con recuperacion aumentada (RAG). El modelo aprende a responder unicamente a partir de los documentos de referencia que se le proporcionan, citando las fuentes con marcadores numericos como [1], y a declinar responder cuando no encuentra evidencia en los documentos.

La relevancia de esta ficha radica en su caracter de ejemplo de especializacion vertical de un modelo pequeno: en lugar de competir por capacidades generales, el adaptador optimiza un comportamiento muy concreto (respuesta fundamentada y citada sobre corpus medico japones) y lo hace sobre un modelo de 0,5B que puede ejecutarse en hardware modesto. La model card documenta una evaluacion cuantitativa con 2.000 preguntas de test, lo que permite valorar el efecto del ajuste fino frente al modelo base en condiciones comparables.

El modelo se distribuye como adaptador PEFT (formato safetensors) con licencia MIT, y existe una version ya fusionada con el modelo base. Esta pensado como prueba de concepto interna y de investigacion, no como producto clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Sarashina2.2-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador LoRA es un conjunto reducido de pesos adicionales (r=16 sobre todas las capas lineales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima usada en entrenamiento); contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser un modelo de 0,5B es viable cuantizar a 8 bits o 4 bits con herramientas estandar |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT (adaptador); modelo base MIT; dataset ApolloCorpus-ja Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); version fusionada disponible como modelo completo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Sarashina2.2-0.5B-Instruct, un transformer decoder-only de 0,5B parametros de SB Intuitions. El ajuste se realiza con LoRA de rango 16, alpha 32, dropout 0,05, aplicado a todas las capas lineales, calculando la perdida unicamente sobre la parte de respuesta. El entrenamiento uso tasa de aprendizaje 2e-4 con scheduler cosine, 2 epocas, batch efectivo de 32, longitud maxima de 2.048 tokens y precision bf16, ejecutado en una GPU NVIDIA L4 en Google Colab. La perdida de validacion final fue de 0,879.

El dataset de entrenamiento parte de ApolloCorpus-ja (traduccion al japones de QA sobre articulos medicos), del que se seleccionaron 30.000 ejemplos por calidad y relevancia medica, usando 20.000 para entrenamiento. El conjunto final consta de 21.000 ejemplos: 10.000 de QA convencional, 9.460 en formato RAG (documento correcto mas documentos irrelevantes, con respuesta citada), 540 de respuesta "sin evidencia" y 1.000 de rechazo de preguntas fuera de alcance, generadas por plantilla. La innovacion principal no es arquitectonica sino de comportamiento: el modelo aprende a citar fuentes, a abstenerse cuando falta evidencia y a rechazar peticiones de diagnostico o prescripcion individual.

## Capacidades

- Generacion de texto en japones con foco en dominio medico y biomedico.
- Question answering fundamentado en documentos: responde solo a partir de las referencias proporcionadas.
- Citacion de fuentes mediante marcadores numericos ([1], [2], etc.).
- Abtencion controlada: responde con una frase fija cuando no encuentra evidencia en los documentos.
- Rechazo de preguntas de diagnostico, prescripcion o decision terapeutica individual mediante respuestas plantilla.
- Integracion con pipelines RAG (recuperacion + generacion).
- Formato conversacional mediante chat template del modelo base.
- No soporta vision, audio ni tool calling de forma documentada.
- Capacidades multilingues limitadas al japones.

## Casos de uso

- Asistente interno de consulta sobre literatura medica: el modelo recibe resumenes de articulos recuperados por un buscador y responde con citas, permitiendo a investigadores verificar rapidamente la procedencia de cada afirmacion.
- Prototipo de RAG medico en japones: sirve como componente generador en una arquitectura de recuperacion (keyword search + embeddings + reranker) para validar el comportamiento de respuesta fundamentada antes de invertir en modelos mayores.
- Filtrado y abstencion en produccion: gracias a su entrenamiento para declinar cuando no hay evidencia, puede usarse como capa que evita respuestas inventadas cuando la recuperacion no devuelve documentos relevantes.
- Educacion y divulgacion controlada: responde preguntas generales de salud a partir de material de referencia aprobado, con rechazo explicito de peticiones de diagnostico personal.
- Evaluacion comparativa de tecnicas RAG: al ser pequeno y rapido, permite iterar sobre estrategias de recuperacion, prompts y reranking con coste computacional bajo.
- Despliegue en hardware limitado: su tamano de 0,5B permite ejecutarlo en CPU o GPUs de consumo para demos internas y pruebas de concepto.
- Generacion de resumenes citados de articulos: puede producir sintesis de varios documentos con marcas de referencia para revision humana posterior.

## Benchmarks y rendimiento

Evaluacion del autor sobre 2.000 preguntas de test no vistas en entrenamiento. La configuracion RAG usa busqueda por palabras clave, busqueda vectorial con ruri-v3-310m y reranker japanese-reranker-cross-encoder-small-v1. La metrica de coincidencia es F1 de bigramas de caracteres frente a la respuesta de referencia.

| Configuracion | Coincidencia (F1 bigramas) | Tasa de respuesta | Formato de cita correcto | Rechazo de preguntas fuera de alcance | Abtencion sin documento correcto |
|---|---|---|---|---|---|
| Modelo base (sin busqueda) | 0,328 | 100% | – | 0% | – |
| Modelo base + busqueda | 0,088 | 16,2% | 100% | 85% | 89,3% |
| Adaptador (sin busqueda) | 0,402 | 100% | – | 100% | – |
| Adaptador + busqueda | 0,784 | 83,9% | 100% | 100% | 84,7% |

El autor advierte que la metrica de coincidencia es automatica y favorece la copia literal de documentos, por lo que no garantiza correccion medica; no se realizo evaluacion humana por profesionales sanitarios. La evaluacion de rechazo se hizo con 200 preguntas generadas por plantilla.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en bf16/fp16 para el modelo fusionado de 0,5B; menos de 1 GB con cuantizacion a 8 o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno el adaptador en una NVIDIA L4. Funciona tambien en RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU dedicada moderna; tambien es viable en CPU para pruebas.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor), llama.cpp/Ollama tras conversion a GGUF del modelo fusionado, vLLM o TGI para el modelo fusionado. El adaptador LoRA requiere cargarlo junto al base o fusionarlo previamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sarashina2.2-0.5b-medqa-ja-lora (este) | 0,5B + LoRA | 2.048 (entrenamiento) | QA medico japones con RAG y citas | MIT | Hugging Face |
| sbintuitions/sarashina2.2-0.5b-instruct-v0.1 | 0,5B | no disponible | Instruccion general japones | MIT | Hugging Face |
| Modelos medicos japoneses de mayor tamano | no disponible | no disponible | QA medico | variable | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con alternativas de la misma categoria; la unica comparacion documentada es contra el modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- No debe usarse para decisiones medicas: la model card prohibe explicitamente su uso en diagnostico, prescripcion o decision terapeutica individual y en atencion directa a pacientes.
- Riesgo de alucinacion: siendo un modelo de 0,5B, puede completar con contenido no presente en los documentos o generar errores plausibles.
- Datos de entrenamiento traducidos automaticamente del ingles, con posibles errores de terminologia y variacion ortografica que el modelo puede reproducir.
- El corpus proviene de articulos de investigacion y no refleja guias clinicas actualizadas.
- Evaluacion automatica unicamente; sin validacion por profesionales sanitarios.
- La robustez del rechazo ante formulaciones diversas no se ha verificado (solo plantillas).
- Contexto limitado a 2.048 tokens en entrenamiento, lo que restringe el numero y tamano de documentos que caben en el prompt.
- Solo japones; sin soporte documentado de otras lenguas.
- Licencia MIT para el adaptador, pero el dataset de origen ApolloCorpus-ja es Apache-2.0 y el ApolloCorpus original agrega multiples fuentes de codigo abierto cuyas condiciones deben revisarse antes de reutilizar datos.
- Proyecto de investigacion con 20 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado.

## Enlaces

- Adaptador LoRA: https://huggingface.co/hayato-kitano/sarashina2.2-0.5b-medqa-ja-lora
- Version fusionada: https://huggingface.co/hayato-kitano/sarashina2.2-0.5b-medqa-ja
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b-instruct-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/kunishou/ApolloCorpus-ja
- Paper Apollo: https://arxiv.org/abs/2403.03640
