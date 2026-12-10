# jaifar/menasaat-qwen3-4b-oman-qlora-v2

## Resumen

Menasaat Qwen3-4B Oman QLoRA v2 es un adaptador LoRA de segunda generacion que especializa el modelo base Qwen/Qwen3-4B (4.000 millones de parametros, licencia Apache 2.0) en conocimiento sobre el Sultanato de Oman. Lo desarrolla Menasaat | Virtual Platforms LLC, empresa de IA orientada al mercado de Oman, el CCG y la region MENA, y combina un corpus de instrucciones derivado de la Wikipedia omaní con 1.095 pares de datos turisticos estructurados sobre 159 lugares de las 11 gobernaciones del pais.

El adaptador no modifica la arquitectura del modelo base: se entrena mediante QLoRA en 4 bits NF4 con rango r=16 y alpha=32, durante 2 epocas, sobre un total de 6.974 pares (3.926 de Wikipedia y 995 de turismo, con 160 reservados para evaluacion). El resultado es un modelo bilingue arabe-ingles que responde con estilo de dominio omani y ofrece recuerdo parcial de datos factuales como horarios, ubicaciones y mejores temporadas de visita.

Su relevancia radica en dos aspectos: por un lado, demuestra un flujo de trabajo de bajo coste (243 minutos en una unica Tesla T4 del tier gratuito de Kaggle) para adaptar un modelo abierto a un dominio regional; por otro, el propio autor documenta con honestidad sus limites, recomendando emparejar el adaptador con recuperacion (RAG) sobre el dataset de lugares turisticos cuando la exactitud factual sea critica. La precision medida en el examen de QA turistico es del 53,8% en la version v2.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4; el adaptador se distribuye en safetensors y se carga sobre el base en fp16/bf16 o cuantizado |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3-4B por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only denso de 4.000 millones de parametros. El entrenamiento emplea QLoRA: cuantizacion del base en 4 bits NF4, adaptadores LoRA con r=16 y alpha=32, precision fp16 y 2 epocas sobre 6.974 pares. El corpus combina un conjunto de instrucciones derivado de la Wikipedia omaní (3.926 pares) con 995 pares turisticos extraidos del dataset menasaat/menasaat-oman-tourism-places, del que se reservaron 160 ejemplos para evaluacion. La perdida de entrenamiento descendio de 7,08 a 3,41 y la perdida de evaluacion en la mezcla wiki+turismo se situo en 2,80.

La model card documenta una iteracion intermedia (v2.1, con turismo al 20% de la mezcla y 3 epocas) que alcanzo un 38,5% de acierto en el examen turistico y que, segun el autor, aprendio el formato pero no los hechos. La version final v2.2 sobremuestrea los datos de turismo por un factor de 3 y reduce a 2 epocas, elevando la precision al 53,8%. No se menciona uso de RLHF ni DPO; el ajuste es exclusivamente supervisado. Tampoco se detallan innovaciones de decodificacion ni tecnicas de atencion especificas del adaptador.

## Capacidades

- Generacion de texto bilingue arabe-ingles con estilo de dominio omani.
- Respuesta a preguntas factuales sobre Oman: ubicaciones por wilaya y gobernacion, horarios de apertura, mejores temporadas de visita y consejos para visitantes de 159 lugares.
- Resolucion de preguntas de localizacion en arabe del tipo "أين تقع ...؟" a partir de los datos del dataset.
- Conocimiento enciclopedico general sobre Oman procedente del conjunto de instrucciones de la Wikipedia omaní, con regresion verificada como superada (PASS).
- Conservacion de las capacidades generales del modelo base Qwen3-4B, incluidas generacion, razonamiento y codigo, aunque no se documentan evaluaciones especificas de estas areas.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente turistico para agencias y turoperadores: el adaptador responde en arabe e ingles sobre horarios, ubicaciones y temporadas de 159 lugares omanieses, adecuado para preatender consultas de viajeros antes de derivar a un agente humano.
- Portal de informacion publica sobre Oman: integrado en un chatbot web o de mensajeria para resolver preguntas frecuentes sobre gobernaciones, wilayas y puntos de interes con el tono y la terminologia locales.
- Componente de generacion en un pipeline RAG: dado que el propio autor recomienda retrieval para datos criticos, el adaptador actua como capa de redaccion que reformula en arabe o ingles los fragmentos recuperados del dataset de lugares turisticos.
- Atencion al cliente de empresas del sector hospitality en el CCG: conversaciones multi-turno en arabe con contexto cultural omani, usando el modelo base como motor y el adaptador para el registro linguistico regional.
- Generacion de contenido editorial y fichas de destinos: redaccion de descripciones de lugares, guias breves y material promocional a partir de los datos estructurados del dataset, con revision humana de los datos sensibles al tiempo.
- Prototipado rapido y bajo coste: al requerir solo una T4 para el ajuste y un adaptador de 0,4 GB, sirve para validar productos de IA regional en entornos con presupuesto limitado antes de escalar a modelos mayores.
- Investigacion sobre adaptacion linguistica: caso de estudio reproducible de QLoRA sobre un modelo abierto para un dialecto y dominio regional, util para equipos que evaluan tecnicas de especializacion con datos escasos.

## Benchmarks y rendimiento

| Version | Precision en QA turistico | Configuracion | Observaciones |
|---|---|---|---|
| v2.1 | 38,5% | Turismo al 20% de la mezcla, 3 epocas | Aprendio el formato, no los hechos |
| v2.2 (final) | 53,8% | Turismo sobremuestreado x3, 2 epocas | Horarios y temporadas fiables; ubicaciones aun imperfectas |

Examen automatizado de 13 preguntas de turismo evaluadas contra la verdad de referencia del dataset, medido el 2026-09-23. La regresion de conocimiento wiki se registro como PASS. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,4 GB, pero requiere cargar el modelo base Qwen3-4B. En fp16 el conjunto ronda los 8-9 GB de VRAM; en cuantizacion de 4 bits, aproximadamente 3-4 GB.
- GPU recomendadas: Tesla T4 (suficiente para entrenamiento QLoRA, segun el autor) y para inferencia cualquier GPU con al menos 8 GB en fp16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090, especialmente con el base cuantizado.
- Opciones de despliegue: transformers con peft para cargar el adaptador; llama.cpp, Ollama o vLLM requieren fusionar el adaptador con el base o convertir a GGUF previamente, ya que no cargan adaptadores PEFT de forma nativa en todos los casos.
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico dato de rendimiento es el tiempo de entrenamiento: 243,1 minutos en 1x Tesla T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Menasaat Qwen3-4B Oman v2 (este) | 4.000 M + LoRA r=16 | No disponible | Oman: turismo y Wikipedia, ar/en | Apache 2.0 | Hugging Face (9 descargas) |
| Qwen/Qwen3-4B (base) | 4.000 M | No disponible | Generales, multilingue | Apache 2.0 | Hugging Face |
| Alternativas de ajuste regional arabe | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores regionales en la informacion proporcionada.

## Limitaciones y advertencias

- Precision factual limitada: el 53,8% en QA turistico implica que casi la mitad de las respuestas factuales pueden ser incorrectas; las ubicaciones exactas siguen siendo imperfectas incluso en la version final.
- Riesgo de alucinacion en datos sensibles al tiempo: horarios y temporadas deben verificarse antes de cualquier uso de alto riesgo, tal como advierte el propio autor.
- El autor recomienda explicitamente combinar el adaptador con RAG sobre el dataset de lugares turisticos para garantizar hechos exactos; el fine-tuning solo aporta estilo de dominio y recuerdo parcial.
- Cobertura geografica y tematica acotada a Oman y a 159 lugares; no debe esperarse conocimiento fiable de otros paises o dominios.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el corpus procede de Wikipedia y de un dataset turistico, lo que puede introducir sesgos de cobertura y de perspectiva editorial.
- Dependencia del modelo base: las capacidades generales son las de Qwen3-4B, y cualquier limitacion del base (idiomas, contexto, razonamiento) se hereda.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar las condiciones del dataset de turismo y de la Wikipedia de origen por si imponen atribucion adicional.
- Modelo con muy baja adopcion (9 descargas, 0 likes) y sin validacion externa independiente; tratarlo como prototipo de investigacion mas que como componente listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaifar/menasaat-qwen3-4b-oman-qlora-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de turismo: https://huggingface.co/datasets/menasaat/menasaat-oman-tourism-places
- Organizacion en Hugging Face: https://huggingface.co/menasaat
- Sitio web del editor: https://menasaat.com
