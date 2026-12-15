# desert-ant-labs/who

## Resumen

Who es un modelo de diarizacion de hablantes (speaker diarization) desarrollado por Desert Ant Labs, disenado para etiquetar quien habla y cuando en grabaciones de audio y video. A diferencia de los modelos de diarizacion basados en LLM o en pipelines de embeddings, Who esta optimizado para ejecucion en dispositivo (on-device) en plataformas Apple (Neural Engine via Core ML), Android, Linux, Windows, navegador y Node, con un SDK que descarga solo 32 MB de pesos en 8 bits y archivos de soporte.

El modelo procesa secciones de cinco minutos en una sola pasada y empareja voces entre secciones para manejar grabaciones de cualquier duracion. Numera a los hablantes en orden de primera aparicion y marca simultaneamente a ambos cuando dos personas hablan a la vez. Su caso de uso principal son podcasts, entrevistas, llamadas y reuniones, con un rendimiento reportado de 3 segundos para un audio de 50 minutos en un MacBook Pro.

El repositorio de Hugging Face ocupa 0,4 GB e incluye pesos y artefactos de despliegue. La libreria asociada es `litert` y el pipeline declarado es `voice-activity-detection`. El estado del proyecto es beta y la licencia es source-available propietaria de Desert Ant Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de diarizacion de hablantes; se ejecuta via Core ML y Ant Kernels) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa secciones de 5 minutos en una pasada, con emparejamiento de voces entre secciones) |
| Tipos de cuantizacion | 8 bits (pesos de 8 bits, 32 MB descargados por el SDK) |
| Idiomas soportados | no disponible (independiente del idioma; tarea acustica) |
| Licencia | desert-ant-labs-source-available (licencia propietaria source-available) |
| Formato de pesos | no disponible (artefactos Core ML y Ant Kernels; el repo pesa 0,4 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la informacion disponible. La model card indica que Who procesa cada seccion de cinco minutos en una sola pasada y realiza emparejamiento de voces entre secciones para mantener la consistencia de identidades en grabaciones largas. En plataformas Apple el modelo se ejecuta en el Neural Engine mediante programas Core ML que el SDK Swift compila en el dispositivo (cinco programas). En Android, Linux, Windows y navegador se ejecuta sobre los Ant Kernels propios de Desert Ant Labs; en Node usa Core ML en macOS y Ant Kernels en Linux.

No se dispone de datos sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste fino o refuerzo. Tampoco se detallan innovaciones tecnicas concretas mas alla del esquema de procesamiento por secciones con emparejamiento entre ellas y la deteccion de solapamiento (marca a ambos hablantes cuando hablan a la vez).

## Capacidades

- Diarizacion de hablantes: etiqueta quien habla en cada momento con marcas de inicio y fin por turno.
- Numeracion de hablantes en orden de primera aparicion.
- Deteccion de solapamiento: cuando dos personas hablan simultaneamente, marca a ambas.
- Procesamiento de grabaciones de cualquier duracion mediante secciones de cinco minutos con emparejamiento de voces entre secciones.
- Ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Acepta audio decodificado en mono a cualquier frecuencia de muestreo (ejemplo en la documentacion con 48 kHz y 16 kHz).
- No es un modelo generativo: no genera texto, codigo ni razonamiento; su salida son turnos con hablante, inicio y fin.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues especificas (la tarea es acustica e independiente del idioma).

## Casos de uso

- Etiquetado de transcripciones por hablante en podcasts y entrevistas: los turnos con marcas de inicio y fin permiten asignar cada segmento de transcripcion a un hablante concreto, lo que facilita la revision editorial y la generacion de subtitulos diferenciados.
- Edicion automatica de audio y video por cambios de hablante: los timestamps permiten cortar en cada cambio de turno o saltar al siguiente momento en que habla un invitado concreto, util en flujos de postproduccion.
- Analisis de reuniones y llamadas: al numerar hablantes y detectar solapamientos, permite medir tiempos de habla por participante y detectar interrupciones en grabaciones de reuniones (evaluado en AMI y NOTSOFAR-1).
- Procesamiento en dispositivo con privacidad: al ejecutarse on-device en iOS, Android, macOS, Windows o navegador, el audio no necesita salir del dispositivo, lo que es adecuado para grabaciones confidenciales o entornos sin conectividad.
- Integracion en aplicaciones moviles nativas: los SDK de Swift y Kotlin permiten incorporar diarizacion en apps iOS y Android con una descarga inicial de 32 MB de pesos en 8 bits.
- Procesamiento en servidor ligero o edge: en Linux y Windows mediante Ant Kernels, o en Node (Core ML en macOS, Ant Kernels en Linux), permite desplegar diarizacion sin GPU dedicada en entornos de recursos limitados.
- Analisis de llamadas de atencion al cliente o earnings calls: la evaluacion en Earnings-21 (DER 0,277) indica que el modelo esta pensado tambien para llamadas con multiples participantes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados; `verified: false` en el model-index). Metrica: Diarization Error Rate (DER), menor es mejor.

| Dataset | Condiciones | Muestras | DER |
|---|---|---|---|
| AMI meetings (headset mix) | Reuniones completas | 16 | 0,126 |
| VoxConverse | Grabaciones completas, hasta 4 hablantes | 86 | 0,084 |
| VoxConverse | Grabaciones completas, 2-21 hablantes | 232 | 0,175 |
| NOTSOFAR-1 meetings | Far-field, reuniones completas, hasta 4 hablantes | 65 | 0,162 |
| NOTSOFAR-1 meetings | Far-field, reuniones completas, 3-8 hablantes | 129 | 0,243 |
| Earnings-21 calls | Llamadas completas, 2-20 hablantes | 44 | 0,277 |
| DiPCo dinner parties | Far-field, sesiones completas | 10 | 0,411 |
| CHiME-6 dinner parties | Far-field, sesiones completas | 2 | 0,399 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el SDK descarga 32 MB de pesos en 8 bits, lo que sugiere una huella de memoria muy reducida y apta para ejecucion en dispositivo.
- GPU recomendadas: no se requieren GPU dedicadas; en Apple se usa el Neural Engine (Core ML), en el resto de plataformas los Ant Kernels (CPU/acceleradores del dispositivo).
- Compatibilidad con GPU de consumo: el modelo esta disenado para ejecutarse en hardware de consumo (moviles, portatiles, navegador); no se documentan requisitos de GPU de escritorio.
- Opciones de despliegue: SDK Swift (iOS, macOS, tvOS, visionOS), SDK Kotlin (Android), paquete npm `@desert-ant-labs/who` (JavaScript/TypeScript, Node y navegador), y ejecucion en Linux y Windows via Ant Kernels. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: segun la model card, un audio de 50 minutos se procesa en 3 segundos en un MacBook Pro, totalmente en dispositivo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos de diarizacion (parametros, contexto, DER en los mismos conjuntos, licencia) para establecer una comparativa rigurosa. Los modelos de referencia habituales en diarizacion (por ejemplo, pipelines basados en pyannote) no aparecen citados en la model card con resultados comparables, por lo que la comparativa se considera no disponible.

## Limitaciones y advertencias

- Estado beta: la model card declara explicitamente el estado "Beta", por lo que la API y el comportamiento pueden cambiar.
- Resultados no verificados: todos los valores de DER del model-index tienen `verified: false`; son cifras declaradas por el autor.
- Rendimiento degradado en entornos far-field y con muchos hablantes: el DER sube a 0,411 en DiPCo y 0,399 en CHiME-6 (dinner parties, far-field), y a 0,175-0,243 cuando el numero de hablantes crece.
- Muestras pequenas en algunos conjuntos: CHiME-6 con 2 muestras, DiPCo con 10 y AMI con 16; la varianza de esas cifras puede ser alta.
- Licencia source-available propietaria: no es una licencia open source; el uso comercial y la redistribucion estan sujetos a los terminos de https://license.desertant.com/, que deben revisarse antes de integrar el modelo en produccion.
- Dependencia de SDK propietario: el despliegue fuera de Apple requiere los Ant Kernels de Desert Ant Labs; no se documentan formatos abiertos alternativos (GGUF, ONNX exportado, etc.) en la informacion disponible.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos ni evaluaciones por idioma, genero o acento.
- Idiomas no declarados: la model card no lista idiomas soportados; al ser una tarea acustica deberia ser independiente del idioma, pero no hay evaluacion que lo respalde en la informacion disponible.
- Sin datos de entrenamiento: no se conoce la composicion del dataset ni posibles sesgos derivados de el.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/who
- Pesos v0.3.5: https://huggingface.co/desert-ant-labs/who/tree/v0.3.5
- Demo: https://desertant.com/models/who/
- Licencia: https://license.desertant.com/
- Repositorio SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/who.md
