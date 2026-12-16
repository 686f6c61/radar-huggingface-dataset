# ayoubelhariri/SentraSec-8B-v8.2.4

## Resumen

SentraSec-8B-v8.2.4 es un modelo de generacion de texto especializado en ciberseguridad, desarrollado por Ayyoub El Hariri. Se distribuye exclusivamente en formato GGUF para su ejecucion local mediante llama.cpp y esta orientado a tareas de seguridad ofensiva y defensiva: analisis de vulnerabilidades, pentesting autorizado, analisis de binarios, seguridad web y movil, y respuesta a incidentes.

El modelo se presenta como una release de la familia SentraSec (etiquetada como "8B" y en fase "Stage 2"), con 7.615.616.512 parametros segun los metadatos del Hub. La model card advierte explicitamente de que la designacion "8B" es una etiqueta de release y recomienda verificar el conteo real de parametros en la configuracion o en los metadatos GGUF antes de citarlo como cifra confirmada.

Su relevancia radica en que cubre un nicho poco frecuente en modelos abiertos: asistencia tecnica estructurada para profesionales de seguridad (SOC, red team, blue team, DevSecOps, analisis de malware), con un plan de integracion con Ghidra para ingenieria inversa. El modelo es unicamente en ingles y su licencia es "other", sin terminos comerciales detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el formato GGUF y la libreria llama.cpp) |
| Parametros totales | 7.615.616.512 (segun metadatos del Hub; el autor indica "8B" como designacion de release) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en GGUF; no se detallan niveles concretos) |
| Idiomas soportados | ingles (en) |
| Licencia | other (terminos no detallados en la informacion disponible) |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni se documenta el modelo base sobre el que se construye. El unico dato estructural firme es el formato de distribucion (GGUF) y la libreria declarada (llama.cpp), lo que implica que el modelo esta pensado para inferencia local en CPU/GPU mediante ese runtime.

En cuanto al entrenamiento, la model card aporta unicamente metricas de progreso: la perdida inicial era de 0,6969 y la ultima registrada de 0,4117 (una reduccion del 40,9%), con normas de gradiente estables entre 0,487 y 0,919 y una tasa de aprendizaje que decae de 0,0001988 a 0,00004287. El ultimo epoch registrado es 2,097. El propio autor advierte de que estas curvas indican mejora en el ajuste de entrenamiento pero que "la generalizacion no esta establecida". No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento.

La innovacion tecnica mas destacable que se menciona es la integracion planificada con Ghidra como componente de ingenieria inversa y analisis de binarios, con capacidades dependientes de la version de Ghidra instalada, los loaders disponibles, las definiciones de lenguaje de procesador y el formato de fichero.

## Capacidades

- Generacion de texto orientada a analisis tecnico de seguridad en ingles.
- Red team: reconocimiento de red y mapeo de superficie de ataque, descubrimiento de hosts, puertos y servicios, evaluacion de seguridad web y de APIs, analisis de autenticacion, autorizacion y gestion de sesiones, investigacion de vulnerabilidades de validacion de entrada e inyeccion, evaluacion de seguridad de aplicaciones moviles, triaje de vulnerabilidades e investigacion de explotabilidad, analisis y validacion de pruebas de concepto controladas, y preparacion de informes de pentesting.
- Blue team: analisis de eventos y alertas, investigacion y triaje en SOC, caza de amenazas y analisis de indicadores de compromiso, interpretacion de logs y trafico de red, planificacion de respuesta a incidentes, triaje de malware, priorizacion y remediacion de vulnerabilidades, recomendaciones de hardening de sistemas, aplicaciones y cloud, analisis y mejora de reglas de deteccion, y verificacion de remediacion.
- Seguridad web y de APIs: analisis de peticiones y respuestas HTTP, evaluacion de autenticacion y autorizacion, analisis de sesiones, investigacion de inyeccion, evaluacion de APIs REST y GraphQL, identificacion de malas configuraciones y clasificacion de vulnerabilidades segun OWASP.
- Seguridad movil: analisis de aplicaciones Android, inspeccion y asistencia en ingenieria inversa de APK, interpretacion de analisis estatico y dinamico, investigacion de almacenamiento inseguro de datos, evaluacion de autenticacion movil, analisis de comunicaciones de red e investigacion de bytecode Java/Kotlin y librerias nativas.
- Ingenieria inversa y analisis de binarios (via integracion planificada con Ghidra): identificacion de ejecutables, analisis de PE, ELF y Mach-O cuando esten soportados, descubrimiento e inspeccion de funciones, interpretacion de desensamblado y salida de decompilador, analisis de simbolos importados y exportados, investigacion de cadenas y referencias cruzadas, analisis de call-graph y flujo de control, triaje de APIs sospechosas y patrones de comportamiento, e inspeccion de firmware y binarios embebidos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la model card describe flujos de analisis estructurado, pero no se documenta un modo agente ni thinking mode.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: no se documentan vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Triaje de alertas en un SOC: el modelo puede recibir eventos de seguridad y logs para clasificar alertas, priorizar investigaciones y proponer pasos de contencion. Es adecuado porque su entrenamiento esta orientado explicitamente a flujos de blue team y analisis de evidencia tecnica.
- Pentesting autorizado con generacion de informes: un operador puede volcar hallazgos de reconocimiento, resultados de escaneo y evidencias para que el modelo estructure el informe, clasifique vulnerabilidades segun OWASP y redacte recomendaciones de remediacion.
- Revision de seguridad de APIs REST y GraphQL: el modelo analiza peticiones y respuestas HTTP, evalua controles de autenticacion y autorizacion y detecta malas configuraciones, lo que lo hace util en revisiones de codigo y contratos de API antes de desplegar.
- Analisis de aplicaciones Android: en auditorias de seguridad movil, el modelo asiste en la interpretacion de resultados de analisis estatico y dinamico, inspeccion de APK y revision de almacenamiento inseguro de datos y comunicaciones de red.
- Ingenieria inversa asistida con Ghidra: cuando se integra con Ghidra, el modelo puede interpretar salida de desensamblado y decompilador, analizar simbolos y referencias cruzadas y hacer triaje de APIs sospechosas en binarios PE, ELF o Mach-O.
- Analisis de malware y respuesta a incidentes: el modelo ayuda a interpretar indicadores de compromiso, hacer triaje de ficheros sospechosos y planificar la respuesta, apoyandose en su enfoque de analisis basado en evidencia.
- Formacion y laboratorios de ciberseguridad: estudiantes y researchers pueden usar el modelo localmente en GGUF para practicar analisis de vulnerabilidades y redaccion de informes sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de entrenamiento (perdida de 0,6969 a 0,4117, reduccion del 40,9%, epoch 2,097, normas de gradiente entre 0,487 y 0,919 y decaimiento de learning rate de 0,0001988 a 0,00004287), sin evaluaciones comparativas tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 7.615.616.512 parametros, una cuantizacion Q4 rondaria los 4-5 GB de pesos y una Q8 en torno a 8 GB, pero el repositorio no detalla los niveles GGUF publicados ni sus tamanos.
- Tamano del repositorio: 15,2 GB, lo que sugiere que se incluyen varias cuantizaciones o ficheros de pesos de alta precision.
- GPU recomendadas: no disponible. Por tamano, el modelo deberia caber en GPUs consumer con 8-12 GB de VRAM en cuantizaciones bajas, y en A100/H100 sin problema, pero no hay datos oficiales de rendimiento.
- Cabe en GPU consumer: previsiblemente si en cuantizaciones de 4-8 bits, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (libreria declarada), y cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores GGUF). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de comparativas publicadas por el autor, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria (modelos abiertos de ~7-8B especializados en ciberseguridad o de proposito general). Los datos disponibles se limitan a parametros (7.615.616.512), formato (GGUF), idioma (ingles) y licencia ("other"), sin resultados de evaluacion que permitan comparar rendimiento.

## Limitaciones y advertencias

- La designacion "8B" es una etiqueta de release; el autor recomienda verificar el conteo real de parametros en la configuracion o en los metadatos GGUF.
- El propio autor advierte de que la generalizacion no esta establecida: las metricas de entrenamiento muestran mejora en el ajuste, pero no hay evaluaciones independientes.
- Modelo unicamente en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion en analisis tecnico: al no haber benchmarks ni evaluaciones de seguridad publicadas, no hay evidencia de fiabilidad en tareas de vulnerabilidad o ingenieria inversa.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial requiere revisar el texto completo de la licencia en el repositorio.
- Uso ofensivo: la model card restringe las tecnicas activas a sistemas con autorizacion explicita del operador; el uso indebido es responsabilidad del usuario.
- La integracion con Ghidra es un "planned integration path" y sus capacidades dependen de la version de Ghidra, loaders, definiciones de lenguaje y formato de fichero.
- No se documentan soporte de tool calling, modo agente, ni longitudes de contexto, lo que limita su integracion en pipelines automatizados sin validacion previa.
- El repositorio tiene pocas descargas (28) y ningun like, sin senales de adopcion comunitaria que respalden su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/ayoubelhariri/SentraSec-8B-v8.2.4
- Contacto del autor: ayyoub_elhariri@um5.ac.ma
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
