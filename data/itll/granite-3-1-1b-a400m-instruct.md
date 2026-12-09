# ITLL/granite-3.1-1b-a400m-instruct

## Resumen

Granite-3.1-1B-A400M-Instruct es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Granite de IBM, presentado el 18 de diciembre de 2024. Se obtiene mediante ajuste fino del modelo base Granite-3.1-1B-A400M-Base, empleando una combinacion de conjuntos de datos de instrucciones de codigo abierto con licencias permisivas y datos sinteticos internos disenados especificamente para tareas de contexto largo. Con 1.334 millones de parametros totales y aproximadamente 400 millones activos por token, ofrece un equilibrio entre capacidad y coste computacional.

El modelo esta pensado para responder a instrucciones generales y construir asistentes de IA en multiples dominios, incluyendo aplicaciones empresariales. Soporta tareas de resumen, clasificacion de texto, extraccion, respuesta a preguntas, generacion aumentada por recuperacion (RAG), tareas de codigo, llamada a funciones y dialogos multilingues. Su ventana de contexto largo lo hace adecuado para resumir documentos extensos, actas de reuniones y responder preguntas sobre textos largos.

La relevancia actual del modelo radica en su licencia Apache 2.0, que permite uso comercial sin restricciones, y en su eficiencia computacional derivada de la arquitectura MoE con solo 400 millones de parametros activos. Esto lo situa como una opcion atractiva para despliegues en entornos con recursos limitados o para aplicaciones que requieren baja latencia sin renunciar a una ventana de contexto amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (GraniteMoE) |
| Parametros totales | 1.334.628.352 |
| Parametros activos | Aproximadamente 400 millones |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE), identificada en los metadatos como `granitemoe`. Dispone de 1.334 millones de parametros totales, de los cuales aproximadamente 400 millones se activan por token, lo que reduce el coste computacional en inferencia en comparacion con un modelo denso del mismo tamano total. El ajuste fino parte del modelo base Granite-3.1-1B-A400M-Base.

El entrenamiento combina tecnicas de ajuste fino supervisado (SFT), alineacion mediante aprendizaje por refuerzo y fusion de modelos (model merging), segun indica la model card. Los datos de instrucciones provienen de conjuntos de codigo abierto con licencias permisivas junto con datos sinteticos internos orientados a resolver problemas de contexto largo. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset. El modelo utiliza un formato de chat estructurado.

## Capacidades

- Generacion de texto y respuesta a instrucciones generales en dominios diversos.
- Resumen de documentos y actas de reuniones, incluyendo textos largos.
- Clasificacion y extraccion de texto estructurado.
- Respuesta a preguntas sobre documentos (QA) y generacion aumentada por recuperacion (RAG).
- Tareas relacionadas con codigo.
- Llamada a funciones (function calling) para integracion con herramientas externas.
- Dialogo multilingue en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Tareas de contexto largo, como resumen de documentos extensos y QA sobre textos largos.
- Formato de chat estructurado mediante plantilla de chat de tokenizer.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en varios idiomas gracias a su soporte de 12 lenguas y su formato de chat estructurado, adecuado para asistentes virtuales empresariales.
- Resumen de actas de reuniones: con capacidad para contexto largo, puede procesar transcripciones extensas y generar resumenes concisos, tal como indica la model card entre sus capacidades previstas.
- Generacion aumentada por recuperacion (RAG): el modelo esta disenado para integrarse en pipelines RAG, respondiendo preguntas basadas en documentos recuperados, con soporte de contexto largo para incluir multiples fragmentos.
- Extraccion y clasificacion de documentos: puede extraer entidades o clasificar textos en flujos de procesamiento documental automatizado, aprovechando sus capacidades de extraccion y clasificacion.
- Asistentes con llamada a funciones: el soporte de function calling permite integrar el modelo en agentes que consultan APIs externas, bases de datos o servicios empresariales.
- Tareas de codigo en entornos de desarrollo: puede asistir en generacion y explicacion de codigo, integrándose en herramientas de desarrollo o pipelines de CI/CD mediante llamadas a funciones.
- Despliegue en entornos con recursos limitados: al activar solo unos 400 millones de parametros por token, es viable en infraestructuras modestas o en GPU de consumo, segun la cuantizacion empleada.
- Dialogo multilingue para soporte global: su cobertura de 12 idiomas permite construir asistentes que atiendan usuarios en distintas regiones sin modelos separados.

## Benchmarks y rendimiento

La model card incluye resultados de la tabla HuggingFace Open LLM Leaderboard V1. Los datos disponibles corresponden a otros modelos de la familia Granite 3.1; no se proporcionan resultados especificos para Granite-3.1-1B-A400M-Instruct en la informacion disponible.

| Modelo | ARC-Challenge | HellaSwag | MMLU | TruthfulQA | Winogrande | GSM8K | Media |
|---|---|---|---|---|---|---|---|
| Granite-3.1-8B-Instruct | 62,62 | 84,48 | 65,34 | 66,23 | 75,37 | 73,84 | 71,31 |
| Granite-3.1-2B-Instruct | 54,61 | 75,14 | 55,31 | 59,42 | 67,48 | 52,76 | 60,79 |
| Granite-3.1-3B-A800M-Instruct | 50,42 | 73,01 | 52,19 | 49,71 | 64,00 (dato truncado en la fuente) | No disponible | No disponible |

No se han publicado resultados de benchmarks especificos para Granite-3.1-1B-A400M-Instruct en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 1.334 millones de parametros en precision FP16 requeriria aproximadamente 2,7 GB solo para los pesos, a los que habria que sumar la memoria para el contexto y las activaciones; en cuantizacion de 8 bits rondaria 1,4 GB y en 4 bits unos 0,7 GB, aunque estos calculos no estan confirmados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo es susceptible de ejecutarse en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, asi como en GPU de datacenter (A100, H100) para despliegues de mayor throughput.
- Cabe en GPU de consumo: previsiblemente si, dada la baja activacion de parametros (400 millones) y el tamano total reducido, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: la model card muestra uso con la libreria `transformers` y `accelerate`. No se mencionan explicitamente vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada, aunque al ser un modelo con pesos safetensors y arquitectura estandar de transformers, es compatible con las herramientas habituales del ecosistema.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-3.1-1B-A400M-Instruct | 1.334 M | ~400 M | No disponible | Apache 2.0 | Hugging Face |
| Granite-3.1-2B-Instruct | No disponible | Denso (no MoE) | No disponible | Apache 2.0 | Hugging Face |
| Granite-3.1-3B-A800M-Instruct | No disponible | ~800 M | No disponible | Apache 2.0 | Hugging Face |

Los modelos comparables de la misma familia son Granite-3.1-2B-Instruct (denso, 2B) y Granite-3.1-3B-A800M-Instruct (MoE, 3B totales con 800M activos). El modelo de 1B-A400M ocupa la posicion inferior de la familia en cuanto a capacidad, con menor numero de parametros activos. No se dispone de datos de benchmarks especificos para el modelo de 1B que permitan una comparacion cuantitativa directa con sus hermanos.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion proporcionada; como todo modelo entrenado con datos de internet y sinteticos, puede reproducir sesgos presentes en esos datos.
- Riesgo de alucinacion: no se cuantifica en la model card, pero es inherente a los modelos de lenguaje de este tamano; se recomienda validacion en aplicaciones criticas.
- Limitaciones de contexto o idioma: aunque soporta 12 idiomas, el rendimiento puede variar entre ellos y no se garantiza calidad uniforme; la longitud exacta de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque se recomienda revisar los terminos de los datos de entrenamiento de terceros.
- Caveats para produccion: al ser un modelo de 1B con 400M activos, su capacidad de razonamiento complejo es limitada en comparacion con modelos mayores; la model card no proporciona datos de latencia ni throughput para planificacion de capacidad.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que sugiere que es una publicacion reciente o poco difundida; se recomienda evaluacion propia antes de adoptarlo en produccion.

## Enlaces

- [Hugging Face: ITLL/granite-3.1-1b-a400m-instruct](https://huggingface.co/ITLL/granite-3.1-1b-a400m-instruct)
- [Repositorio GitHub de IBM Granite 3.1](https://github.com/ibm-granite/granite-3.1-language-models)
- [Documentacion de Granite](https://www.ibm.com/granite/docs/)
- [Coleccion Granite 3.1 en Hugging Face](https://huggingface.co/collections/ibm-granite/granite-31-language-models-6751dbbf2f3389bec5c6f02d)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Modelo base: ibm-granite/granite-3.1-1b-a400m-base](https://huggingface.co/ibm-granite/granite-3.1-1b-a400m-base)
