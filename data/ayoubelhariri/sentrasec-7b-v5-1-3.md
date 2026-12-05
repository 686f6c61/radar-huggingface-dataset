# ayoubelhariri/SentraSec-7B-v5.1.3

## Resumen

SentraSec-7B-v5.1.3 es un ajuste fino (fine-tune) del modelo Qwen/Qwen2.5-7B-Instruct orientado a ciberseguridad, desarrollado por Ayyoub El Hariri (Universidad Mohammed V, Marruecos). El modelo se distribuye exclusivamente en formato GGUF para inferencia local con runtimes compatibles con llama.cpp, y cubre dominios como red team, blue team, análisis de vulnerabilidades, seguridad web y móvil, inteligencia de amenazas y asistencia en ingeniería inversa.

Según los pesos en safetensors, el modelo cuenta con 7.615.616.512 parámetros, lo que confirma que la designación "7B" es una etiqueta de release y que el recuento real corresponde a la arquitectura de Qwen2.5-7B. Esta versión corresponde a la "Stage 2" del pipeline de desarrollo del proyecto SentraSec, según indica el autor en la model card.

El modelo está pensado para profesionales de seguridad que necesitan un asistente local, sin dependencia de API externa, para tareas de análisis estructurado, triaje de alertas y soporte a la investigación. Su relevancia radica en la especialización vertical sobre una base generalista sólida, combinada con despliegue local que permite manejar datos sensibles de seguridad sin salir del entorno del operador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct, no confirmada por el autor) |
| Tipos de cuantizacion | no disponible (distribucion en GGUF; variantes concretas no especificadas en la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | other (terminos no detallados en la informacion disponible) |
| Formato de pesos | GGUF (libreria llama.cpp); repo de 15.2 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Etapa de release | Stage 2 |
| Desarrollador | Ayyoub El Hariri |
| Fecha de creacion | 2026-11-25 |
| Ultima actualizacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615 millones de parametros con atencion por cabezas agrupadas (GQA) y RoPE, ampliamente utilizado como base para fine-tunes especializados. Sobre esta base, el autor ha realizado un ajuste especifico para tareas de ciberseguridad, aunque la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO adicionales.

La model card menciona una "integracion planificada" con Ghidra como componente de ingenieria inversa y analisis binario, lo que sugiere que el modelo esta disenado para operar en flujos de trabajo con herramientas externas (tool calling hacia Ghidra, JADX y otras utilidades de analisis). No se documentan innovaciones arquitectonicas propias mas alla del fine-tune sobre la base Qwen2.5; las capacidades diferenciales provienen del ajuste de dominio y de la orquestacion con herramientas de seguridad.

## Capacidades

- Red team: reconocimiento de red, mapeo de superficie de ataque, descubrimiento de hosts, puertos y servicios, evaluacion de seguridad en aplicaciones web y APIs, analisis de autenticacion y sesiones, investigacion de inyecciones y validacion controlada de pruebas de concepto.
- Blue team: analisis de eventos y alertas, triaje en SOC, threat hunting, analisis de indicadores de compromiso (IoC), interpretacion de logs y trafico de red, planificacion de respuesta a incidentes y priorizacion de vulnerabilidades.
- Seguridad web y API: analisis de peticiones y respuestas HTTP, evaluacion de autenticacion y autorizacion, analisis de sesiones, clasificacion OWASP Top 10, evaluacion de APIs REST y GraphQL.
- Seguridad movil: analisis de aplicaciones Android, inspeccion de APK, interpretacion de analisis estatico y dinamico, investigacion de almacenamiento inseguro, analisis de bytecode Java/Kotlin y librerias nativas.
- Ingenieria inversa y analisis binario: identificacion de ejecutables, analisis PE/ELF/Mach-O, descubrimiento e inspeccion de funciones, interpretacion de salida de desensamblador y decompilador, analisis de simbolos importados y exportados, grafos de llamadas, triaje de APIs sospechosas e inspeccion de firmware (con integracion planificada a Ghidra).
- Investigacion de vulnerabilidades: clasificacion CWE y CVE, mapeo a MITRE ATT&CK, analisis de falso positivo, evaluacion de impacto tecnico y recomendaciones de remediacion.
- Soporte de tool calling / function calling: la model card menciona integracion con herramientas de seguridad (Ghidra, JADX), lo que implica capacidad de orquestacion con utilidades externas.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Triaje de alertas en SOC: el modelo puede interpretar eventos de seguridad, correlacionar indicadores y priorizar alertas, apoyandose en su ajuste especifico para analisis de logs y trafico de red, reduciendo el tiempo de clasificacion manual.
- Analisis de vulnerabilidades en aplicaciones web: dado un conjunto de peticiones y respuestas HTTP, el modelo puede clasificar hallazgos segun OWASP Top 10, identificar problemas de control de acceso y proponer remediaciones concretas.
- Asistencia en pruebas de penetracion autorizadas: el modelo ayuda a estructurar fases de reconocimiento, mapear superficie de ataque y redactar informes de pentesting con evidencia recolectada, siempre dentro de un marco de autorizacion explicita.
- Analisis de malware y triaje de archivos sospechosos: interpretacion de cadenas, simbolos y patrones de comportamiento en binarios PE/ELF, con apoyo en Ghidra para desensamblado y decompilacion de funciones relevantes.
- Auditoria de seguridad movil: inspeccion de APKs, analisis de almacenamiento inseguro y revision de comunicaciones de red en aplicaciones Android, combinando el modelo con JADX para bytecode y Ghidra para librerias nativas `.so`.
- Respuesta a incidentes: el modelo puede ayudar a construir planes de respuesta, verificar hipotesis de compromiso y generar informes de remediacion a partir de evidencia tecnica recogida durante la investigacion.
- Formacion y documentacion de seguridad: generacion de explicaciones tecnicas sobre CVE, CWE y tecnicas MITRE ATT&CK para equipos de seguridad o estudiantes, con despliegue local que evita filtrar datos a servicios externos.
- Analisis de configuracion y hardening: revision de configuraciones de sistemas, aplicaciones y cloud, con recomendaciones de endurecimiento y verificacion de remediaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo denso de 7.615 millones de parametros, las necesidades dependen de la cuantizacion. En Q4_K_M se situaria en torno a 4-5 GB de VRAM; en Q8_0 alrededor de 8-9 GB; en FP16 aproximadamente 15 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados por el autor.
- GPU recomendadas: para cuantizaciones altas (Q8_0 o FP16), GPU con 16-24 GB como RTX 4090, A100 40GB/H100 o RTX A6000. Para cuantizaciones Q4, GPU consumer con 8 GB como RTX 3060 Ti, RTX 4060 Ti o RTX 3070.
- Cabe en GPU consumer: si, en configuraciones Q4 y Q5 en GPUs de 8-12 GB; en Q8_0 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp (runtime nativo del formato GGUF), Ollama, LM Studio, o servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan conversion a safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa para un modelo denso de 7B en Q4 con llama.cpp sobre una RTX 4090, cabria esperar decenas de tokens por segundo, pero no se dispone de mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| SentraSec-7B-v5.1.3 | 7.615 M | no disponible | Ciberseguridad (red/blue team, RE) | other | GGUF |
| Qwen2.5-7B-Instruct (base) | 7.615 M | 32.768 tokens (segun documentacion de Qwen) | Generalista, instrucciones | Apache 2.0 (segun Qwen) | safetensors, GGUF |
| WhiteRabbitNeo / modelos de seguridad comparables | no disponible en la informacion proporcionada | no disponible | Ciberseguridad ofensiva/defensiva | no disponible | no disponible |

La comparativa con alternativas especializadas en ciberseguridad no puede completarse con rigor porque la informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables. El modelo base Qwen2.5-7B-Instruct es la referencia natural, con licencia Apache 2.0 y contexto documentado de 32.768 tokens, mientras que SentraSec hereda la arquitectura pero cambia la licencia a "other" y restringe el idioma a ingles.

## Limitaciones y advertencias

- Licencia "other": los terminos concretos no estan detallados en la informacion disponible; es imprescindible revisar el archivo de licencia del repositorio antes de cualquier uso comercial o redistribucion.
- Idioma: el modelo solo declara soporte para ingles, por lo que su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- Contexto: la longitud de contexto no esta confirmada por el autor; aunque el modelo base soporta 32.768 tokens, el fine-tune podria haber modificado este parametro, y no se documenta.
- Alucinacion: como todo modelo de lenguaje, puede generar referencias a CVE, CWE o tecnicas MITRE ATT&CK inexistentes o incorrectas; toda salida debe verificarse contra fuentes oficiales (NVD, MITRE, bases de datos de vulnerabilidades).
- Riesgo de uso ofensivo: el modelo esta disenado para pruebas autorizadas; su uso en sistemas sin permiso explicito es ilegal y contrario a las intenciones declaradas por el autor.
- Integracion con Ghidra en estado planificado: la model card describe la integracion como "planned", por lo que las capacidades de analisis binario pueden depender de la version de Ghidra instalada y de la orquestacion externa, no del modelo por si solo.
- Dependencia de herramientas externas: para bytecode DEX/Java el autor recomienda JADX en lugar de Ghidra; el modelo no es un parser universal de formatos.
- Datos de entrenamiento no documentados: se desconoce la composicion del dataset, el numero de tokens y si hubo RLHF/DPO, lo que dificulta evaluar sesgos y cobertura.
- Adopcion limitada: 297 descargas y 3 likes en el momento de la ficha, lo que implica poca validacion comunitaria y ausencia de benchmarks independientes.
- Modelo denso de 7B: no ofrece las ventajas de eficiencia de un MoE; el coste de inferencia es proporcional al total de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/ayoubelhariri/SentraSec-7B-v5.1.3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Contacto del autor: ayyoub_elhariri@um5.ac.ma
- Ghidra (herramienta de ingenieria inversa referenciada): https://ghidra-sre.org/
- JADX (herramienta de analisis Android referenciada): https://github.com/skylot/jadx
- llama.cpp (runtime de inferencia): https://github.com/ggerganov/llama.cpp
