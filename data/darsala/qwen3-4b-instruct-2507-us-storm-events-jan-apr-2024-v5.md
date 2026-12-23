# Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-apr-2024-v5

## Resumen

Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-apr-2024-v5 es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507 de Alibaba, especializado en responder preguntas sobre eventos meteorologicos severos ocurridos en Estados Unidos entre enero y abril de 2024. El autor, Darsala, ha fusionado un adaptador LoRA en los pesos base en precision bfloat16, entrenado sobre preguntas y respuestas cortas generadas a partir de plantillas sobre 8.219 registros de la base de datos Storm Events de NOAA (tornados, granizo de 1 pulgada o mas, vientos de tormenta de 55 nudos o mas, inundaciones repentinas, nieve intensa y tormentas invernales).

El modelo conserva la arquitectura y configuracion del Qwen3-4B-Instruct-2507 original (tokenizador, configuracion de generacion y licencia Apache-2.0 sin cambios), pero modifica los pesos para mejorar el conocimiento factual sobre este dominio concreto. Es relevante como ejemplo de especializacion ligera de un modelo de 4.000 millones de parametros para consultas de datos historicos de meteorologia severa, con un enfoque en respuestas factuales de dominio restringido.

El modelo tiene 4.022.468.096 parametros, un tamano de repositorio de 8,1 GB (pesos en bfloat16) y esta etiquetado unicamente para ingles. No se dispone de informacion sobre la longitud de contexto especifica del ajuste, aunque hereda la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el modelo base soporta cuantizacion GGUF, AWQ, GPTQ, pero no se indica para este ajuste) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-4B-Instruct-2507 mediante un adaptador LoRA fusionado en los pesos base, almacenados en bfloat16. La configuracion, configuracion de generacion, tokenizador y ficheros de licencia son los del Qwen3-4B-Instruct-2507 en la revision cdbee75f17c01a7cc42f958dc650907174af0554, sin cambios; solo los ficheros de pesos estan modificados.

El entrenamiento del adaptador se realizo sobre preguntas y respuestas cortas escritas a partir de plantillas sobre 8.219 eventos meteorologicos severos de EE. UU. ocurridos entre enero y abril de 2024 (tornados, granizo de 1,00 pulgadas o mas, vientos de tormenta de 55 nudos o mas, inundaciones repentinas, inundaciones, nieve intensa y tormentas invernales), mezcladas con respuestas del propio modelo base a preguntas de conocimiento general. Las fuentes de datos incluyen Silurian/nexrad-storm-catalog (Apache-2.0, que republica registros de la NOAA NCEI Storm Events Database), el fichero geojson-counties-fips.json de plotly/datasets (MIT) y datos de samayo/country-json (MIT). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-4B-Instruct-2507.
- Respuesta a preguntas factuales sobre eventos meteorologicos severos en EE. UU. entre enero y abril de 2024 (tornados, granizo, vientos, inundaciones, nieve, tormentas invernales).
- Consultas sobre condados y localizaciones geograficas de esos eventos (via datos de condados FIPS).
- Conocimiento general y aritmetica basica, preservado mediante la mezcla de preguntas de conocimiento general durante el entrenamiento.
- Capacidad de conversacion multi-turno (etiqueta conversational en el Hub).
- No se indica soporte explicito de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Consulta de eventos meteorologicos historicos: un analista puede preguntar al modelo por tornados, granizo o vientos registrados en un condado o periodo concreto de enero a abril de 2024, y el modelo responde a partir de los 8.219 registros de la NOAA integrados en el ajuste.
- Sistemas de informacion para emergencias y planificacion: el modelo puede servir como interfaz conversacional para consultar rapidamente eventos severos ocurridos en una region, ayudando a preparar informes post-evento o evaluaciones de riesgo.
- Asistentes para periodistas y comunicadores: generar resumenes factuales de eventos meteorologicos severos de principios de 2024 en EE. UU. a partir de preguntas en lenguaje natural.
- Prototipos de chatbot especializado en meteorologia severa: al estar en ingles y con licencia Apache-2.0, puede desplegarse en entornos de investigacion o educacion para responder preguntas sobre eventos historicos concretos.
- Generacion de conjuntos de preguntas y respuestas de dominio: el modelo puede usarse para crear variaciones de preguntas sobre los eventos y ampliar datasets de entrenamiento o evaluacion en meteorologia severa.
- Evaluacion de tecnicas de ajuste fino: sirve como caso de estudio de como un LoRA fusionado sobre un modelo de 4.000 millones de parametros especializa el conocimiento factual sin cambiar la configuracion base.
- Consultas combinadas de conocimiento general y dominio: al mezclar preguntas de conocimiento general durante el entrenamiento, el modelo puede responder tanto preguntas sobre tormentas como preguntas generales basicas en una misma conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB para los pesos (4.022 millones de parametros a 2 bytes por parametro), mas memoria para el contexto y el runtime (estimacion orientativa de 10-12 GB en total).
- En cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits: aproximadamente 2,5-3 GB de pesos (estimaciones orientativas, no confirmadas para este ajuste concreto).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX A6000 para inferencia en una sola GPU consumer o profesional.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas de VRAM en bfloat16 (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4090); con cuantizacion de 4 bits podria caber en tarjetas de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que el runtime soporte la arquitectura Qwen3 y los pesos safetensors o una conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-apr-2024-v5 | 4.022 M | no disponible (heredado del base) | Eventos meteorologicos severos EE. UU. ene-abr 2024 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4.000 M (aprox.) | no disponible en la informacion | Proposito general, instrucciones | Apache-2.0 | Hugging Face |
| Modelos de 4B de proposito general (p. ej. Llama 3.2 3B Instruct) | ~3.000 M | no disponible en la informacion | Proposito general | Licencia propia de Meta | Hugging Face |

La comparativa se limita al modelo base y a alternativas genericas de tamano similar; no se dispone de datos de benchmarks para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- El conocimiento factual esta limitado a los 8.219 eventos de enero a abril de 2024 en EE. UU.; fuera de ese dominio o periodo el modelo dependera de su conocimiento general y puede alucinar.
- Riesgo de alucinacion en preguntas sobre eventos concretos no cubiertos por los datos de entrenamiento o con detalles que no aparezcan en los registros.
- Solo soporta ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible; se hereda del modelo base y no se ha verificado en este ajuste.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de origen tienen sus propias condiciones (Apache-2.0 para el base y el catalogo de tormentas, MIT para los datos de condados y conocimiento general); conviene revisar las atribuciones.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; no hay benchmarks publicados.
- Al ser un ajuste fino fusionado en bfloat16, el repositorio ocupa 8,1 GB y no incluye versiones cuantizadas listas para usar.
- No se indica soporte de tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-apr-2024-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de tormentas: https://huggingface.co/datasets/Silurian/nexrad-storm-catalog
- Datos de condados (plotly/datasets): https://github.com/plotly/datasets
- Datos de paises (samayo/country-json): https://github.com/samayo/country-json
