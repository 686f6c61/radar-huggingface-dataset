# desert-ant-labs/who

## Resumen

Who es un modelo de diarización de hablantes (speaker diarization) desarrollado por Desert Ant Labs, diseñado para etiquetar quién habla y cuándo en grabaciones de audio y vídeo. El modelo produce turnos por persona con marcas de tiempo, numerando a los hablantes en el orden en que aparecen por primera vez y marcando solapamientos cuando dos personas hablan a la vez. Su propuesta diferencial es la ejecución íntegra en el dispositivo (on-device): funciona en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, sin depender de la nube.

La arquitectura y el número de parámetros no están detallados en la información disponible; lo que sí se conoce es que se distribuye en formatos LiteRT (TFLite), ONNX y Core ML, con un tamaño de repositorio de 0,4 GB y un build Core ML de 81 MB en float16 o 42 MB con pesos de 8 bits. El modelo procesa secciones de cinco minutos en una sola pasada y empareja voces entre secciones, lo que le permite manejar grabaciones de cualquier duración.

Es relevante ahora porque cubre un caso de uso clásico (transcripción etiquetada por hablante en pódcasts, entrevistas, llamadas y reuniones) con un enfoque de privacidad y latencia: según el autor, una entrevista de 50 minutos se procesa en 3 segundos en un MacBook Pro, enteramente en local. El modelo está en estado Beta y su licencia es source-available, no open source plena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa secciones de 5 minutos en una pasada) |
| Tipos de cuantizacion | float16 y pesos de 8 bits (build Core ML); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | desert-ant-labs-source-available (source-available, no open source plena) |
| Formato de pesos | Core ML, LiteRT/TFLite, ONNX, WebAssembly |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo (tipo de red, número de parámetros, composición del dataset de entrenamiento ni si se empleó RLHF o ajuste fino supervisado). Lo que sí se documenta es el diseño de inferencia: Who procesa cada sección de cinco minutos en una sola pasada y luego empareja las voces entre secciones, lo que le permite etiquetar grabaciones de longitud arbitraria manteniendo la coherencia de identidad de los hablantes.

La innovación técnica destacable es la portabilidad y el rendimiento en dispositivo: el modelo se ejecuta en el Neural Engine en plataformas Apple, mediante LiteRT en Linux, Windows y Android, y mediante WebAssembly en navegador y Node, además de existir un build ONNX. El autor indica que los builds Core ML en float16 (81 MB) y con pesos de 8 bits (42 MB) obtienen la misma tasa de error en AMI (12,6%), lo que sugiere que la cuantización a 8 bits no degrada la calidad en ese conjunto.

## Capacidades

- Diarización de hablantes: identifica quién habla y cuándo, con turnos por persona y marcas de tiempo de inicio y fin.
- Numeración de hablantes en orden de primera aparición.
- Detección de solapamientos: cuando dos personas hablan a la vez, marca a ambas.
- Procesamiento de grabaciones de cualquier duración mediante secciones de cinco minutos con emparejamiento de voces entre secciones.
- Entrada de audio decodificado en mono a cualquier frecuencia de muestreo (por ejemplo, 48 kHz en el ejemplo de Swift).
- Ejecución on-device multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Aceleración por hardware: Neural Engine en Apple, LiteRT en Linux/Windows/Android, WebAssembly en navegador y Node, y build ONNX.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo específico de audio.

## Casos de uso

- Etiquetado de transcripciones por hablante: el modelo devuelve turnos con marcas de tiempo que permiten asignar cada fragmento de una transcripción al hablante correcto, útil en pódcasts, entrevistas y reuniones.
- Navegación por entrevistas: usar los timestamps para saltar al siguiente turno de un invitado concreto o para cortar automáticamente cada vez que cambia el hablante en la edición de vídeo o audio.
- Reuniones y llamadas: procesar grabaciones de meetings (el autor evalúa en AMI y NOTSOFAR-1) para obtener un registro de quién intervino y cuándo, con soporte de solapamientos.
- Procesamiento en local con privacidad: al ejecutarse íntegramente en el dispositivo, es adecuado para audio sensible (llamadas de atención al cliente, entrevistas médicas o legales) que no debe salir del terminal.
- Aplicaciones móviles y de escritorio: los SDK de Swift y Kotlin permiten integrar la diarización en apps iOS, macOS y Android sin backend, reutilizando una instancia de `Who` para evitar descargas y cargas repetidas.
- Herramientas web y Node: el build WebAssembly y el paquete npm permiten diarizar en el navegador o en servicios Node sin infraestructura GPU.
- Análisis de grabaciones largas: gracias al procesamiento por secciones de cinco minutos con emparejamiento de voces, encaja en la indexación de archivos de audio de horas de duración (archivos de reuniones, soporte, medios).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). La métrica es la tasa de error de diarización (DER), donde menor es mejor.

| Conjunto de datos | Condiciones | Muestras | DER |
|---|---|---|---|
| AMI meetings | headset mix, reuniones completas | 16 | 0,126 |
| VoxConverse | grabaciones completas, hasta 4 hablantes | 86 | 0,084 |
| VoxConverse | grabaciones completas, 2-21 hablantes | 232 | 0,175 |
| NOTSOFAR-1 meetings | campo lejano, reuniones completas, hasta 4 hablantes | 65 | 0,162 |
| NOTSOFAR-1 meetings | campo lejano, reuniones completas, 3-8 hablantes | 129 | 0,243 |
| Earnings-21 calls | llamadas completas, 2-20 hablantes | 44 | 0,277 |
| DiPCo dinner parties | campo lejano, sesiones completas | 10 | 0,411 |
| CHiME-6 dinner parties | campo lejano, sesiones completas | 2 | 0,399 |

No se han publicado en la información disponible resultados de benchmarks de otros modelos comparables ni métricas de latencia o throughput más allá de la indicación cualitativa del autor (entrevista de 50 minutos en 3 segundos en un MacBook Pro).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en dispositivo, no en GPU de servidor.
- Tamaño de los artefactos: build Core ML de 81 MB en float16 y 42 MB con pesos de 8 bits; repositorio completo de 0,4 GB.
- GPU recomendadas: no aplica en el sentido habitual; el modelo usa Neural Engine en Apple y aceleración LiteRT en Linux, Windows y Android.
- Cabe en hardware de consumo: sí, por diseño; se ejecuta en MacBook Pro (ejemplo del autor), dispositivos iOS/Android y navegador.
- Opciones de despliegue: SDK Swift (paquete `desert-ant-core`), SDK Kotlin (`ai.desertant:who`), paquete npm `@desert-ant-labs/who` con `@litertjs/core` para navegador y core nativo precompilado para Node; build ONNX adicional.
- Latencia y throughput: el autor indica 3 segundos para una entrevista de 50 minutos en un MacBook Pro; no se ofrecen más cifras de latencia o throughput.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de diarización comparables (parámetros, contexto, rendimiento, licencia y disponibilidad). Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | DER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Who (desert-ant-labs) | no disponible | secciones de 5 min | 0,126 en AMI (declarado) | source-available | Hugging Face, SDK Swift/Kotlin/npm, ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado Beta: el propio autor marca el modelo como Beta, lo que implica posibles cambios de API y de comportamiento entre versiones.
- Licencia source-available: no es open source plena; el uso comercial y la redistribución están sujetos a los términos de `desert-ant-labs-source-available`, que deben revisarse antes de integrar en producción.
- Resultados no verificados: los DER publicados son declarados por el autor y no han sido verificados de forma independiente.
- Idiomas no especificados: no se documenta qué idiomas cubre el modelo ni si el rendimiento varía por idioma.
- Degradación en escenarios difíciles: los DER empeoran notablemente en campo lejano y fiestas (DiPCo 0,411; CHiME-6 0,399), por lo que no es adecuado sin validación en entornos muy ruidosos o con muchos hablantes solapados.
- Sin datos de sesgo: no se publica información sobre sesgos por acento, género, edad o idioma.
- Riesgo de confusión de hablantes: el emparejamiento de voces entre secciones de cinco minutos puede fallar en grabaciones con voces muy similares o cambios de canal; conviene validar en el dominio concreto.
- Sin métricas de latencia detalladas: solo se ofrece un dato cualitativo, insuficiente para dimensionar un despliegue en producción.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento ni tool calling; debe combinarse con un ASR para obtener transcripciones etiquetadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/who
- Pesos v0.3.4: https://huggingface.co/desert-ant-labs/who/tree/v0.3.4
- Demo: https://desertant.com/models/who/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
