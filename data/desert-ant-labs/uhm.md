# desert-ant-labs/uhm

## Resumen

Uhm es un modelo de clasificación de audio desarrollado por desert-ant-labs, especializado en la detección de muletillas y disfluencias del habla ("uh", "um", "hmm") con precisión de frame de 20 ms. A diferencia de los enfoques basados en transcripción, Uhm opera directamente sobre la señal de audio, sin necesidad de ASR previo, lo que lo hace adecuado para procesamiento en dispositivo (on-device) en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.

El modelo se distribuye en formato propietario Ant Kernels (pesos int8, 25 MB) para las builds de Core ML y Ant Kernels multiplataforma, junto con un clasificador Core ML auxiliar (13 KB) que etiqueta el tipo de muletilla en plataformas Apple. Está entrenado en inglés con transferencia acústica a español, francés, alemán y neerlandés, y se integra mediante SDKs en Swift, Kotlin y JavaScript.

Su relevancia actual radica en que resuelve un problema de edición de audio y vídeo (limpieza de entrevistas, podcasts, grabaciones) sin depender de la nube ni de transcripciones, con control fino de precisión/recall y reconciliación de palabras con transcripciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio por frames; detalles de arquitectura no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de audio de hasta 30 s por inferencia; frames de 20 ms |
| Tipos de cuantizacion | int8 (pesos del formato Ant Kernels) |
| Idiomas soportados | de, en, es, fr, nl (entrenado en inglés con transferencia acústica al resto) |
| Licencia | desert-ant-labs-source-available (licencia de código disponible con condiciones) |
| Formato de pesos | Ant Kernels (`ant/uhm.antk`, int8, 25 MB) y Core ML (`UhmLabel.mlmodel`, 13 KB) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna (tipo de red, número de capas, parámetros) en la información disponible. Se sabe que el modelo procesa audio mono a 16 kHz en ventanas de hasta 30 segundos y produce, para cada frame de 20 ms, una distribución softmax sobre 6 clases. La salida principal son intervalos (inicio, fin, confianza) de muletillas detectadas.

El entrenamiento se realizó en inglés, con transferencia acústica a español, francés, alemán y neerlandés. No se especifican en la información disponible el número de tokens/horas de audio, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El etiquetado del tipo de muletilla (uh, um, hmm, and, other) se delega en un clasificador Core ML separado que utiliza el framework SoundAnalysis de Apple, disponible únicamente en plataformas Apple.

## Capacidades

- Detección de muletillas y disfluencias ("uh", "um", "hmm") con precisión de frame de 20 ms.
- Funcionamiento sin transcripción: opera directamente sobre la señal de audio.
- Procesamiento on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Control configurable de precisión/recall mediante presets de sesgo (`.precision` 0.75, `.balanced` 0.65, `.recall` 0.50).
- Duración mínima de span configurable (0.12 s por defecto).
- Clasificación del tipo de muletilla (uh, um, hmm, and, other) en plataformas Apple mediante SoundAnalysis.
- Reconciliación con transcripciones: ajusta rangos de palabras para recortar muletillas sin cortar palabras reales.
- Soporte multilingüe (5 idiomas) mediante transferencia acústica.
- API con callback de progreso y cancelación de tareas.

## Casos de uso

- Edición automática de entrevistas y podcasts: el modelo localiza cada muletilla con precisión de 20 ms y permite recortarlas automáticamente usando el preset `.precision` para evitar cortes erróneos en palabras reales.
- Limpieza de grabaciones para vídeo corporativo: integrado en un pipeline de postproducción, detecta disfluencias en bruto antes de la transcripción, reduciendo el tiempo manual de revisión.
- Reconciliación con transcripciones existentes: al pasar las palabras del transcriptor, Uhm devuelve rangos de palabras ajustados, eliminando palabras que corresponden a la muletilla y dividiendo palabras que la contienen, de modo que el corte no daña el audio de palabras reales.
- Aplicaciones móviles de práctica de oratoria: en iOS/Android, el SDK on-device permite feedback en tiempo real sobre la frecuencia de muletillas sin enviar audio a la nube.
- Análisis de calidad de locución en plataformas de formación: métricas objetivas de densidad de muletillas por minuto en grabaciones de alumnos o profesionales.
- Procesamiento por lotes en servidor (Node/Linux): el subpath `/native` con builds precompiladas para linux-x64, linux-arm64 y darwin-arm64 permite limpiar grandes volúmenes de audio en pipelines backend.
- Filtrado previo en sistemas de ASR: eliminar o marcar muletillas antes de la transcripción mejora la calidad del texto resultante en aplicaciones de subtitulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo pesa 25 MB en int8 y está diseñado para ejecución on-device, por lo que cabe en memoria de móviles y navegadores.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en WebAssembly (Ant Kernels) en navegador.
- Cabe en cualquier dispositivo consumer: móviles iOS/Android, portátiles, navegadores y Node en Linux/macOS.
- Opciones de despliegue: SDKs oficiales en Swift (iOS/macOS/tvOS/visionOS), Kotlin (Android), JavaScript (navegador vía WebAssembly y Node vía `/native` con builds para linux-x64, linux-arm64 y darwin-arm64). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el SDK expone `phaseTimings.inferenceSec` para medir el tiempo de inferencia en cada ejecución.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Uhm se posiciona como una herramienta especializada de detección de muletillas on-device, categoría en la que no se detallan alternativas en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uhm (desert-ant-labs) | no disponible | Ventana de audio de 30 s | no disponible | source-available | Hugging Face + SDKs |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado en inglés con transferencia acústica a otros idiomas: el rendimiento en español, francés, alemán y neerlandés puede ser inferior al de inglés.
- La clasificación del tipo de muletilla (uh, um, hmm, and, other) solo está disponible en plataformas Apple mediante SoundAnalysis; en JavaScript y Kotlin el campo `type` es `null`.
- El modelo detecta muletillas acústicas; no realiza transcripción ni comprensión semántica del contenido.
- Licencia source-available con condiciones: es necesario revisar los términos en https://license.desertant.com/ antes de uso comercial.
- Riesgo de falsos positivos en audio con ruido, música o voces superpuestas; el ajuste de `bias` y `minDurationSec` mitiga este riesgo pero requiere calibración por caso de uso.
- La ventana máxima de 30 s implica procesamiento por segmentos en archivos largos; la gestión de bordes entre segmentos no se detalla en la información disponible.
- No se han publicado benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/uhm
- Pesos v1.2.1: https://huggingface.co/desert-ant-labs/uhm/tree/v1.2.1
- Demo: https://desertant.com/models/uhm/
- Repositorio SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
