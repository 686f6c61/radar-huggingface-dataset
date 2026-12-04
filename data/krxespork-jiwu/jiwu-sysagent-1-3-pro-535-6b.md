# KRxEspork-JiWu/JiWu-SysAgent-1.3-Pro-535.6b

## Resumen

JiWu-SysAgent-1.3-Pro-535.6b es un modelo de lenguaje de gran escala publicado por el colectivo KRxEspork-JiWu en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base JiWu-SysAgent-1.3-515.8b-MoE-R1, del que hereda una arquitectura de mezcla de expertos (MoE) y una orientacion hacia tareas de agente de sistemas y razonamiento. El nombre indica 535,6 mil millones de parametros totales, lo que lo situa en la liga de los modelos frontera, aunque al ser MoE el coste de inferencia por token es muy inferior al de un modelo denso equivalente.

El modelo esta especializado en chino tradicional y declara el tag de region Taiwan, lo que lo diferencia de la mayoria de modelos chinos disponibles, orientados a chino simplificado. Su enfoque declarado es el de agente de sistemas (SysAgent), es decir, un modelo pensado para orquestar herramientas, ejecutar razonamiento multi-paso y operar en entornos de automatizacion. La licencia Apache 2.0 y la compatibilidad con endpoints facilitan su despliegue en infraestructura propia.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de gran tamano con licencia permisiva y enfoque agentico; por otro, advierte de que la informacion publica disponible es muy escasa (cero descargas, cero likes en el momento de la consulta, sin model card detallada ni benchmarks), por lo que muchas especificaciones deben marcarse como no disponibles. El acceso esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), derivada del modelo base JiWu-SysAgent-1.3-515.8b-MoE-R1 |
| Parametros totales | 535,6 mil millones (segun denominacion del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh); tag de chino tradicional y region Taiwan |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria transformers; se desconoce si se publican safetensors, GGUF u otros) |

## Arquitectura y entrenamiento

El modelo es un finetune del base JiWu-SysAgent-1.3-515.8b-MoE-R1, que a su vez emplea una arquitectura de mezcla de expertos. La denominacion indica un incremento de parametros totales respecto al base (515,8b a 535,6b), lo que sugiere una expansion del modelo, aunque no se especifica si implica anadir expertos, ampliar capas o un proceso de fusion. No se dispone de informacion publica sobre el numero de parametros activos por token, el numero de expertos ni la estrategia de enrutamiento.

Tampoco se han publicado detalles sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, proporciones de codigo, matematicas o datos multilingues, ni sobre el proceso de alineacion (RLHF, DPO o similares). El sufijo "R1" del modelo base sugiere una orientacion a razonamiento, posiblemente con datos de tipo cadena de pensamiento y etiquetas think, pero no hay confirmacion documental. Cualquier afirmacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto en chino, con enfasis declarado en chino tradicional y contexto de Taiwan.
- Razonamiento multi-paso y orientacion agentica, segun la denominacion SysAgent del modelo.
- Orquestacion de herramientas y function calling: plausible por su orientacion a agente de sistemas, aunque no documentado en la informacion disponible.
- Ejecucion de flujos de automatizacion y tareas de sistema, coherente con el nombre del modelo.
- Capacidades multilingues limitadas: el unico idioma declarado es zh; no hay evidencia de soporte solido de castellano, ingles u otros idiomas.
- No se dispone de informacion sobre vision, audio, modo thinking explicito ni otras capacidades especiales.

## Casos de uso

- Agente de automatizacion de sistemas en entornos de habla china: el modelo puede integrarse como planificador que traduce instrucciones en lenguaje natural a llamadas de API o comandos, aprovechando su orientacion SysAgent y su entrenamiento en chino tradicional.
- Asistencia tecnica en chino tradicional para Taiwan: atencion a usuarios que requieren terminologia y variantes linguisticas locales, donde modelos entrenados en chino simplificado rinden peor.
- Orquestacion de pipelines multi-paso: dado su caracter agentico, puede actuar como coordinador que descompone tareas, invoca herramientas y consolida resultados en flujos de automatizacion interna.
- Generacion y revision de documentacion tecnica en chino tradicional: redaccion de manuales, guias de operacion y notas de version con registro formal.
- Prototipado de asistentes conversacionales de dominio corporativo: con licencia Apache 2.0, permite desplegar pilotos internos sin friccion legal, siempre que el caso de uso sea en chino.
- Investigacion sobre modelos MoE de gran escala: util como objeto de estudio para analizar el comportamiento de finetunes sobre bases MoE y su eficiencia de inferencia.
- Evaluacion comparativa de modelos en chino tradicional: sirve como referencia para medir la brecha entre modelos orientados a Taiwan y los orientados a China continental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Con 535,6 mil millones de parametros totales, incluso en cuantizacion de 4 bits se requeririan del orden de 250-300 GB de VRAM solo para pesos, estimacion orientativa que debe verificarse con los parametros activos reales.
- GPU recomendadas: para despliegue en precision completa o alta, se necesitarian multiples aceleradores de clase H100 o A100 con interconexion de alta velocidad; no hay configuracion validada publicamente.
- Cabe en GPU de consumo: improbable en configuracion monogpu; solo posible con cuantizaciones agresivas y offloading a CPU/RAM, con latencia muy elevada.
- Opciones de despliegue: al estar etiquetado como transformers y endpoints_compatible, es esperable soporte via transformers y endpoints; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JiWu-SysAgent-1.3-Pro-535.6b | 535,6b (MoE) | no disponible | Apache 2.0 | Gated en Hugging Face |
| JiWu-SysAgent-1.3-515.8b-MoE-R1 (base) | 515,8b (MoE) | no disponible | no disponible | no disponible |
| Alternativas de clase frontera en chino | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones verificables de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Ausencia de model card detallada: no hay informacion sobre datos de entrenamiento, alineacion ni evaluaciones, lo que impide auditar sesgos y calidad.
- Riesgo de alucinacion: sin benchmarks publicados ni evaluaciones independientes, no puede acotarse la fiabilidad en tareas factuales.
- Cobertura linguistica restringida: solo se declara chino; el rendimiento en castellano o ingles es desconocido y probablemente deficiente.
- Sesgos potenciales: un modelo entrenado exclusivamente en chino y con contexto de Taiwan puede incorporar sesgos regionales y culturales no documentados.
- Licencia Apache 2.0: permisiva para uso comercial, pero el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar.
- Requisitos de hardware extremos: 535,6b de parametros implican infraestructura de multiples GPU; no es viable en entornos de consumo.
- Madurez del proyecto: cero descargas y cero likes en el momento de la consulta, colectivo poco conocido y ausencia de documentacion, lo que desaconseja su uso en produccion sin una evaluacion interna exhaustiva.
- Fecha de creacion futura respecto a la consulta: conviene verificar la integridad y procedencia de los pesos antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.3-Pro-535.6b
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.3-515.8b-MoE-R1
