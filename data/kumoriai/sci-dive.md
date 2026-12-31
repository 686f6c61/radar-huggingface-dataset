# KumoriAI/Sci-Dive

## Resumen

Sci-Dive es el nombre de una aplicacion y harness (arnes de ejecucion) anunciada por el autor KumoriAI (tambien referido como Blue Labs en la model card) para ejecutar modelos propios orientados a "computer use" local, es decir, interaccion con el ordenador mediante voz y control de entorno local. El repositorio publicado en Hugging Face con fecha de creacion 25 de diciembre de 2026 contiene exclusivamente la model card y la licencia CC BY-SA 4.0; a fecha de actualizacion (29 de diciembre de 2026) no se han publicado pesos, ficheros de configuracion ni informacion tecnica del modelo.

La model card describe una familia futura de modelos denominada "Atmosphere class" (clases de atmosfera), con niveles nominales de acceso: Troposphere (objetivo 8 GB de GPU o RAM de equipos de entrada), Stratosphere (12-16 GB de GPU), Mesosphere (estaciones de trabajo con offload a RAM) y Thermosphere (razonamiento cercano a frontera, con el propio autor indicando que tardara "muchisimo" en entrenarlo). Se menciona un primer lanzamiento llamado Stratosphere que correria sobre "Mini-CPM-Omni-somethingB", identificador no especificado y sin datos tecnicos asociados.

Actualmente Sci-Dive no es un modelo descargable sino un anuncio de proyecto en fase inicial: no existen parametros publicados, arquitectura declarada, datos de entrenamiento ni resultados de benchmarks. Cualquier evaluacion tecnica hoy se limita a la estructura de la familia anunciada, la licencia y las advertencias geograficas que figuran en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no declara arquitectura propia) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | No disponible (no se han publicado pesos) |

## Arquitectura y entrenamiento

La model card no detalla arquitectura: no se especifica si se trata de un transformer denso, un MoE, un modelo hibrido con SSM o una combinacion multimodal para audio y vision. Se anuncia que los modelos de la clase "Atmosphere" serian entrenados con datos propios internos de "computer use", es decir, trazas de interaccion con ordenadores, pero no se publican volumen de tokens, composicion del dataset, procesos de alineacion (RLHF, DPO u otros) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo unico concreto en terminos de arquitectura es la referencia a que el primer lanzamiento, Stratosphere, correria sobre un modelo base denominado "Mini-CPM-Omni-somethingB", nombre no resuelto que apunta a un modelo de la familia Mini-CPM-Omni con un numero de parametros en miles de millones no especificado. Tampoco se indica si Sci-Dive realizaria fine-tuning sobre ese base o solo lo integraria dentro del harness.

## Capacidades

- No se documentan capacidades tecnicas verificables del modelo: el repositorio no contiene pesos ni configuracion.
- La model card anuncia una intencion de "computer use" local, es decir, control e interaccion con el ordenador.
- Se menciona un funcionamiento "mientras hablas" (interaccion por voz en tiempo real) como idea de producto, sin detalle de sistemas de audio, ASR o TTS.
- No se confirma soporte de tool calling, function calling ni modo agentico multi-paso.
- No se confirma soporte multilingue ni idiomas concretos.
- No se confirma vision, audio ni modos de razonamiento extendido (thinking mode).
- El componente descrito como harness (Sci-Dive) se presenta como la aplicacion que ejecutaria modelos compatibles, pero no se publica codigo.

## Casos de uso

- Control local del ordenador por voz: el proyecto se plantea como un asistente que "trabaja mientras hablas"; si llegase a existir, el caso natural seria dictar instrucciones y ejecutar acciones sobre aplicaciones locales, aunque no hay funcionamiento publicado que permita evaluarlo.
- Asistente de escritorio en equipos con 8 GB de GPU o solo RAM: el nivel Troposphere apunta explicitamente a PCs de entrada, lo que sugireria despliegue en consumo masivo si se cumplen los objetivos de tamano.
- Despliegue en portatiles con 12-16 GB de VRAM: el nivel Stratosphere se define como equilibrio entre velocidad e inteligencia para ese rango de memoria, un escenario tipico de estaciones de trabajo moviles.
- Tareas de razonamiento con offload a RAM: el nivel Mesosphere se describe para estaciones de trabajo que pueden descargar capas a memoria del sistema cuando prima la calidad sobre la velocidad.
- Integracion en un harness de automatizacion: al llamarse Sci-Dive tanto la aplicacion como el modelo, el uso previsto es como pieza central de un entorno de ejecucion personal, aunque no hay API ni documentacion publicada.
- Evaluacion preliminar de familias de modelos por niveles de memoria: como referencia de diseno de una familia escalonada (8 GB, 12-16 GB, estaciones de trabajo), aunque a fecha de hoy no permite comparaciones cuantitativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: la model card indica objetivos por nivel, no requisitos reales: Troposphere apunta a 8 GB de GPU o RAM de un PC de entrada; Stratosphere, a 12-16 GB de GPU; Mesosphere, a estaciones de trabajo con offload a RAM.
- GPU recomendadas: no disponible; no se publican pesos ni requisitos verificados.
- GPU de consumo: los objetivos declarados apuntan a GPUs de 8 GB y 12-16 GB, pero al no existir modelo publicado no puede confirmarse compatibilidad con RTX 3060, RTX 4070, RTX 4090 ni otras.
- Opciones de despliegue: no disponible; no se indica soporte de vLLM, llama.cpp, Ollama, TGI ni otro runtime. El unico componente de ejecucion mencionado es el harness propietario Sci-Dive, no publicado.
- Latencia y throughput: no disponible. Se menciona la idea de interaccion por voz en tiempo real sin cifras de latencia.

## Comparativa con modelos similares

No disponible. El repositorio no publica pesos ni evaluaciones que permitan comparar con modelos de la misma categoria; la unica referencia a un modelo base es "Mini-CPM-Omni-somethingB", sin parametros ni resultados concretos.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sci-Dive (KumoriAI) | No disponible | No disponible | No disponible | CC BY-SA 4.0 | Solo model card, sin pesos |
| Comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo; a fecha de 29 de diciembre de 2026 no es un modelo usable.
- Los cuatro niveles de la familia (Troposphere, Stratosphere, Mesosphere, Thermosphere) son objetivos declarados, no modelos entrenados; el propio autor escribe que Thermosphere "tardara muchisimo" y que Exosphere "no hay forma de que pueda publicarlo".
- La model card incluye afirmaciones geograficas confusas y probablemente ironicas (disponibilidad en Rusia, China, Iran, etc.; acceso anticipado en EEE, Reino Unido y Suiza; acceso en EE. UU. "en 2030"), que no constituyen documentacion legal de la licencia ni condiciones reales de uso.
- La licencia CC BY-SA 4.0 es permisiva para uso comercial, pero obliga a compartir de igual forma las obras derivadas y a mantener atribucion; para un supuesto modelo de "computer use" puede condicionar la distribucion de productos derivados.
- Al no haber modelo publicado, existen riesgos habituales de proyectos sin artefactos: cambios de licencia, abandono del desarrollo o cambio de nombre del modelo base.
- Se anuncian datos de entrenamiento "propietarios internos" sin transparencia sobre composicion, sesgos ni filtrado, lo que impide evaluar riesgos de alucinacion o de privacidad en un futuro uso sobre datos del ordenador del usuario.
- No se declaran idiomas soportados ni longitud de contexto, por lo que no puede garantizarse ningun uso multilingue ni conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/KumoriAI/Sci-Dive
- Paper: no disponible
- Blog o notas tecnicas: no disponible (la propia model card anuncia futuras actualizaciones)
- Repositorio de codigo o harness: no disponible
- Demo: no disponible
