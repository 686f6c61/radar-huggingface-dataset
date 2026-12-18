# desert-ant-labs/who

## Resumen

Who es un modelo de diarizacion de hablantes (speaker diarization) desarrollado por Desert Ant Labs, disenado para etiquetar quien habla y cuando en grabaciones de audio y video. El modelo identifica los turnos de cada persona con marcas de tiempo, numera los hablantes en orden de primera aparicion y marca simultaneamente a ambos interlocutores cuando dos personas hablan a la vez. Esta orientado a podcasts, entrevistas, llamadas y reuniones, y procesa grabaciones de cualquier duracion dividiendolas en secciones de cinco minutos que luego empareja entre si.

La propuesta diferencial es la inferencia completamente on-device: el SDK descarga 32 MB de pesos en 8 bits y ejecuta el modelo en el Neural Engine en plataformas Apple (iOS, macOS, tvOS, visionOS) y sobre Ant Kernels en Android, Linux, Windows, navegador y Node. Segun el autor, una entrevista de 50 minutos se procesa en 3 segundos en un MacBook Pro. El modelo se distribuye bajo licencia source-available propia de Desert Ant Labs y su estado actual es beta.

La relevancia actual reside en que cubre una tarea de diarizacion con requisitos de privacidad y latencia propios de aplicaciones en tiempo real o de procesamiento local, sin depender de servicios en la nube, y con soporte multiplataforma mediante Core ML, ONNX y los kernels propios del fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de diarizacion de hablantes; el autor no detalla la arquitectura interna) |
| Parametros totales | no disponible (pesos de 32 MB en 8 bits) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa secciones de 5 minutos con emparejamiento entre secciones; soporta grabaciones de cualquier duracion) |
| Tipos de cuantizacion | 8 bits (pesos distribuidos en 8 bits) |
| Idiomas soportados | no disponible (el modelo opera sobre audio, no sobre texto) |
| Licencia | desert-ant-labs-source-available (licencia propia source-available) |
| Formato de pesos | Core ML (programas generados en dispositivo), ONNX, Ant Kernels; repositorio de 0.4 GB |

## Arquitectura y entrenamiento

El autor no publica detalles sobre la arquitectura interna del modelo ni sobre el dataset de entrenamiento, el numero de tokens o las tecnicas de optimizacion empleadas. La informacion disponible indica que Who procesa cada seccion de cinco minutos en una sola pasada y luego empareja las voces entre secciones para mantener la coherencia de identidad de los hablantes a lo largo de grabaciones largas. El modelo numera a los hablantes por orden de primera aparicion y detecta solapamientos, marcando a ambos hablantes cuando hablan simultaneamente.

La ejecucion se reparte entre el Neural Engine en plataformas Apple (donde el SDK de Swift compila cinco programas Core ML en el dispositivo) y los Ant Kernels en Android, Linux, Windows y navegador; en Node se usa Core ML en macOS y los Ant Kernels en Linux. El SDK descarga 32 MB de pesos en 8 bits junto con los ficheros de soporte. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino o destilacion.

## Capacidades

- Diarizacion de hablantes con marcas de tiempo de inicio y fin por turno.
- Numeracion de hablantes en orden de primera aparicion.
- Deteccion de solapamientos: cuando dos personas hablan a la vez, se marcan ambos hablantes.
- Procesamiento de grabaciones de cualquier duracion mediante secciones de cinco minutos con emparejamiento de voces entre secciones.
- Inferencia completamente on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Entrada de audio decodificado mono a cualquier frecuencia de muestreo (el ejemplo de Swift muestra 48 kHz; el de Kotlin, 16 kHz).
- Ejecucion en Neural Engine en Apple y en Ant Kernels en el resto de plataformas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el modelo es exclusivamente de audio.

## Casos de uso

- Etiquetado de transcripciones por hablante: los turnos con marcas de tiempo permiten asignar cada fragmento de una transcripcion al hablante correspondiente, lo que resulta util en podcasts, entrevistas y reuniones transcritas.
- Edicion de audio basada en cambios de hablante: los timestamps permiten cortar automaticamente cada vez que cambia el hablante, facilitando la produccion de clips por intervencion.
- Navegacion por entrevistas: con los turnos identificados se puede saltar al siguiente momento en que habla un invitado concreto dentro de una grabacion larga.
- Analisis de reuniones y llamadas: la diarizacion permite medir tiempos de intervencion por participante y detectar solapamientos en llamadas de ventas, soporte o reuniones de equipo.
- Procesamiento local con requisitos de privacidad: al ejecutarse integramente en el dispositivo, es adecuado para aplicaciones que no pueden enviar audio a la nube, como grabaciones medicas, legales o corporativas confidenciales.
- Aplicaciones moviles y de escritorio multiplataforma: el SDK cubre Swift, Kotlin y JavaScript/TypeScript, lo que permite integrar la diarizacion en apps iOS, Android, escritorio y web con la misma API.
- Procesamiento por lotes de archivos largos: el modelo maneja grabaciones de cualquier duracion y, segun el autor, procesa una entrevista de 50 minutos en 3 segundos en un MacBook Pro, lo que lo hace viable para pipelines de catalogacion de archivo audiovisual.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor del modelo (no verificados) y corresponden a la metrica Diarization Error Rate (DER), donde valores mas bajos son mejores.

| Dataset | Condiciones | Muestras | DER |
|---|---|---|---|
| AMI meetings | headset mix, reuniones completas | 16 | 0.126 |
| VoxConverse | grabaciones completas, hasta 4 hablantes | 86 | 0.084 |
| VoxConverse | grabaciones completas, 2-21 hablantes | 232 | 0.175 |
| NOTSOFAR-1 meetings | far-field, reuniones completas, hasta 4 hablantes | 65 | 0.162 |
| NOTSOFAR-1 meetings | far-field, reuniones completas, 3-8 hablantes | 129 | 0.243 |
| Earnings-21 calls | llamadas completas, 2-20 hablantes | 44 | 0.277 |
| DiPCo dinner parties | far-field, sesiones completas | 10 | 0.411 |
| CHiME-6 dinner parties | far-field, sesiones completas | 2 | 0.399 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos frente a otros modelos de diarizacion, ni metricas de latencia o throughput mas alla de la afirmacion del autor sobre los 3 segundos para una entrevista de 50 minutos en un MacBook Pro.

## Requisitos de hardware

- VRAM estimada: no disponible; el SDK descarga 32 MB de pesos en 8 bits, lo que sugiere un consumo de memoria muy reducido, aunque el autor no publica cifras de RAM o VRAM en inferencia.
- GPU recomendadas: no se especifican GPU dedicadas; el modelo esta pensado para ejecutarse en Neural Engine en Apple y en CPU/kernels propios (Ant Kernels) en el resto de plataformas.
- Compatibilidad con GPU de consumo: no aplica en el sentido habitual; el modelo esta disenado para ejecucion on-device en dispositivos de consumo (iPhone, Mac, Android, PC) y no requiere GPU dedicada.
- Opciones de despliegue: SDK de Desert Ant Labs para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android) y JavaScript/TypeScript (navegador y Node); formatos Core ML y ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el autor indica que una entrevista de 50 minutos se procesa en 3 segundos en un MacBook Pro; no se publican cifras adicionales de latencia por seccion ni throughput en otras plataformas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de diarizacion (parametros, contexto, DER en los mismos datasets o licencia) que permitan construir una comparativa rigurosa. Los resultados DER del autor pueden compararse cualitativamente con los publicados habitualmente para sistemas de diarizacion en VoxConverse, AMI, NOTSOFAR-1, Earnings-21, DiPCo y CHiME-6, pero esta ficha no incluye cifras de terceros porque no estaban en la informacion disponible.

## Limitaciones y advertencias

- Estado beta: el propio autor marca el modelo como beta, por lo que la API y el comportamiento pueden cambiar.
- Resultados no verificados: todos los valores DER del model-index estan marcados como `verified: false`; proceden del autor y no han sido replicados de forma independiente.
- Rendimiento degradado en escenarios far-field y con muchos hablantes: el DER empeora notablemente en DiPCo (0.411) y CHiME-6 (0.399), y aumenta al pasar de hasta 4 hablantes a 3-8 hablantes en NOTSOFAR-1 (de 0.162 a 0.243) y de hasta 4 a 2-21 hablantes en VoxConverse (de 0.084 a 0.175).
- Muestras pequenas en algunos benchmarks: CHiME-6 cuenta con solo 2 muestras y DiPCo con 10, AMI con 16, lo que limita la fiabilidad estadistica de esas cifras.
- Licencia source-available: no es una licencia open source estandar; las condiciones de uso comercial, redistribucion y modificacion deben consultarse en https://license.desertant.com/ antes de integrar el modelo en produccion.
- Dependencia del SDK del fabricante: el uso en dispositivo pasa por el SDK de Desert Ant Labs (Swift, Kotlin, JavaScript), lo que introduce dependencia de un proveedor y de sus kernels propios en plataformas no Apple.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de error especificas por acento, idioma, edad o genero; al ser un modelo de audio, el riesgo de "alucinacion" se traduce en errores de asignacion de hablante o de deteccion de voz, no en texto generado.
- Idiomas: no se especifica que idiomas o acentos se han evaluado; los datasets de benchmark son mayoritariamente en ingles.
- Cobertura de plataformas: aunque se anuncian muchas plataformas, la model card solo detalla ejemplos de uso en Swift y Kotlin, y la descripcion de JavaScript queda truncada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/who
- Pesos v0.3.5: https://huggingface.co/desert-ant-labs/who/tree/v0.3.5
- Demo: https://desertant.com/models/who/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion de requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Documentacion de requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentacion de requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
