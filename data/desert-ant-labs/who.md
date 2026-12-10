# desert-ant-labs/who

## Resumen

Who es un modelo de diarización de hablantes (speaker diarization) desarrollado por Desert Ant Labs, diseñado para etiquetar quién habla y cuándo en grabaciones de audio y vídeo, enteramente en el dispositivo. El modelo resuelve el problema de segmentar una grabación en turnos de habla atribuidos a personas concretas, devolviendo marcas temporales de inicio y fin para cada intervención. Es relevante porque combina una calidad competitiva en benchmarks estándar (DER de 8,4% en VoxConverse hasta 4 hablantes) con un despliegue totalmente local en plataformas muy diversas: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

La arquitectura subyacente no está detallada en la información disponible; el modelo se distribuye como artefactos compilados para LiteRT (TFLite), Core ML y ONNX, con pesos en float16 (81 MB) u 8 bits (42 MB) para la build de Core ML. Procesa secciones de cinco minutos en una pasada y empareja voces entre secciones, lo que le permite manejar grabaciones de cualquier duración manteniendo la coherencia de identidad de hablante. Está en estado beta y su licencia es source-available, no open source plena.

El modelo se posiciona para podcasts, entrevistas, llamadas y reuniones, con un rendimiento notable: una entrevista de 50 minutos se procesa en unos 3 segundos en un MacBook Pro usando el Neural Engine. Numera a los hablantes por orden de primera aparición y marca simultáneamente a ambos interlocutores cuando hablan a la vez.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (se distribuye como artefactos compilados LiteRT/TFLite, Core ML y ONNX) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (procesa secciones de 5 minutos en una pasada) |
| Tipos de cuantización | Float16 (81 MB) y 8 bits (42 MB) en Core ML |
| Idiomas soportados | No disponible |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | LiteRT/TFLite, Core ML, ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención ni diseño del encoder de audio). Lo que sí se documenta es su estrategia de procesamiento: el modelo divide la entrada en secciones de cinco minutos que procesa en una sola pasada, y posteriormente empareja las voces detectadas entre secciones para mantener una identidad de hablante consistente a lo largo de grabaciones largas. Esta segmentación por bloques con re-identificación posterior es lo que le permite escalar a grabaciones de duración arbitraria sin una ventana de contexto fija.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o ajuste fino supervisado. El modelo se distribuye exclusivamente como artefactos compilados para inferencia (LiteRT, Core ML, ONNX), sin pesos en safetensors ni acceso a los parámetros originales, lo que impide inspeccionar la arquitectura. La build de Core ML en 8 bits mantiene el mismo error que la de float16 en AMI (12,6% DER), lo que sugiere una cuantización robusta.

## Capacidades

- Diarización de hablantes con marcas temporales de inicio y fin por turno de habla.
- Numeración de hablantes por orden de primera aparición (0, 1, 2...).
- Detección y marcado de solapamiento: cuando dos personas hablan a la vez, marca a ambas.
- Procesamiento de grabaciones de cualquier duración mediante secciones de cinco minutos con emparejamiento de voces entre secciones.
- Entrada desde fichero de audio/vídeo o desde muestras mono decodificadas a cualquier frecuencia de muestreo.
- Ejecución totalmente en el dispositivo: Neural Engine en Apple, LiteRT en Linux/Windows/Android, WebAssembly en navegador y Node, y build ONNX.
- API multiplataforma con SDK en Swift, Kotlin y JavaScript/TypeScript.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo especializado exclusivamente en audio.

## Casos de uso

- Transcripción etiquetada por hablante en podcasts y entrevistas: el modelo devuelve turnos con timestamps que se pueden cruzar con la salida de un sistema ASR para atribuir cada frase a su interlocutor, aprovechando que procesa grabaciones de cualquier longitud.
- Reuniones y actas automáticas: en grabaciones de sala (AMI, NOTSOFAR) el modelo identifica cuántas personas intervienen y cuándo, lo que permite generar resúmenes con atribución de intervenciones y métricas de participación por persona.
- Análisis de llamadas de atención al cliente: sobre grabaciones de call center (Earnings-21) se pueden medir tiempos de habla de agente y cliente, detectar solapamientos e incidencias, y alimentar analítica de calidad sin enviar audio a la nube.
- Edición de audio y vídeo asistida: los timestamps permiten saltar a la siguiente intervención de un invitado concreto o cortar automáticamente en cada cambio de hablante, integrándose en herramientas de edición locales.
- Aplicaciones móviles de accesibilidad y notas de voz: al ejecutarse en el Neural Engine de iOS/macOS y en LiteRT en Android, permite etiquetar notas de voz y grabaciones en el propio dispositivo, sin conectividad ni costes de servidor.
- Procesamiento por lotes en servidor o CI: la build ONNX y el soporte en Linux/Node permiten integrar la diarización en pipelines de post-proceso de audio de forma reproducible y sin dependencia de GPU dedicada.
- Herramientas en navegador: mediante WebAssembly, se puede ofrecer diarización en una web app sin backend, útil para demos o para procesar audio sensible que no debe salir del cliente.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), métrica Diarization error rate (DER, menor es mejor):

| Dataset | Condiciones | Muestras | DER |
|---|---|---|---|
| AMI meetings | Headset mix, reuniones completas | 16 | 0,126 |
| VoxConverse | Grabaciones completas, hasta 4 hablantes | 86 | 0,084 |
| VoxConverse | Grabaciones completas, 2-21 hablantes | 232 | 0,175 |
| NOTSOFAR-1 | Far-field, reuniones completas, hasta 4 hablantes | 65 | 0,162 |
| NOTSOFAR-1 | Far-field, reuniones completas, 3-8 hablantes | 129 | 0,243 |
| Earnings-21 | Llamadas completas, 2-20 hablantes | 44 | 0,277 |
| DiPCo | Cenas far-field, sesiones completas | 10 | 0,411 |
| CHiME-6 | Cenas far-field, sesiones completas | 2 | 0,399 |

El rendimiento es sólido en audio cercano y limpio (VoxConverse hasta 4 hablantes, 8,4% DER) y se degrada de forma esperable en escenarios far-field con muchos hablantes y solapamiento (DiPCo 41,1%, CHiME-6 39,9%). El autor indica que la build de 8 bits iguala el DER de la de float16 en AMI (12,6%).

## Requisitos de hardware

- Inferencia totalmente en dispositivo; no requiere GPU de servidor.
- Tamaño de pesos: 81 MB en float16 y 42 MB en 8 bits (Core ML).
- Apple: ejecuta en el Neural Engine (iOS, macOS, tvOS, visionOS); ejemplo documentado de 50 minutos de audio procesados en unos 3 segundos en un MacBook Pro.
- Linux, Windows y Android: mediante LiteRT (TFLite).
- Navegador y Node: mediante WebAssembly; también hay build ONNX.
- Al ser un modelo de decenas de MB, cabe holgadamente en cualquier dispositivo de consumo moderno; no se especifican requisitos mínimos de RAM ni de VRAM.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo); el despliegue se realiza a través de los SDK oficiales (Swift, Kotlin, JavaScript/TypeScript) y de los runtimes LiteRT, Core ML y ONNX.
- No se publican cifras de latencia o throughput más allá del ejemplo de 3 segundos para 50 minutos de audio en MacBook Pro.

## Comparativa con modelos similares

La información proporcionada no incluye comparativas con otros modelos de diarización ni sus métricas, por lo que no es posible construir una tabla comparativa fiable sin inventar datos.

| Modelo | Parámetros | Contexto | DER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Who (desert-ant-labs) | No disponible | Secciones de 5 min | 0,084 (VoxConverse ≤4 hablantes) | Source-available | LiteRT, Core ML, ONNX, WASM |
| Alternativas de diarización | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado beta: el propio autor marca el modelo como beta, por lo que la API y el comportamiento pueden cambiar.
- Licencia source-available, no open source: el uso comercial está sujeto a los términos de la licencia desert-ant-labs-source-available; es necesario revisar el enlace de licencia antes de usarlo en producción.
- No se distribuyen pesos en formato abierto inspeccionable (solo artefactos compilados), lo que limita la auditoría, el ajuste fino y la reproducibilidad.
- Degradación notable en escenarios far-field y con muchos hablantes: DER de 0,411 en DiPCo y 0,399 en CHiME-6 frente a 0,084 en VoxConverse con pocos hablantes.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- No se documentan idiomas soportados; no se puede asumir cobertura multilingüe.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica generación de texto, pero sí posibles errores de atribución de hablante).
- El emparejamiento de voces entre secciones de cinco minutos puede fallar en grabaciones con voces muy similares o cambios de canal, afectando la consistencia de la numeración de hablantes.
- No se especifican requisitos mínimos de hardware ni límites de duración máxima documentados más allá de la afirmación de "cualquier duración".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/who
- Pesos v0.3.4: https://huggingface.co/desert-ant-labs/who/tree/v0.3.4
- Demo: https://desertant.com/models/who/
- Licencia: https://license.desertant.com/
- Repositorio del SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación de requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Documentación de requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentación de requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
