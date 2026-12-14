# arraypress/scribe-piano

## Resumen

scribe-piano es una conversión a formato Core AI (`.aimodel`) del modelo Transkun V2, un sistema de transcripción automática de piano desarrollado por Yujia Yan y Zhiyao Duan y publicado en ISMIR 2024. El modelo original está implementado en PyTorch y esta ficha distribuye el grafo exportado para su ejecución nativa en Apple Silicon mediante Core AI, junto con una librería Swift (`swift-music-transcriber`) que implementa todo el preprocesado y postprocesado en el host. El checkpoint es `checkpointMSimpler`, entrenado sobre MAESTRO v3 con notas extendidas por el pedal de sustain, y no el checkpoint por defecto del paquete pip de Transkun.

El modelo resuelve la transcripción audio-a-MIDI de un único instrumento (piano) con información de velocidad por nota y de los pedales de sustain (CC64) y soft (CC67). Frente a aproximaciones frame-level, emplea un Transformer no jerárquico que puntúa directamente intervalos temporales mediante un semi-Markov CRF, lo que evita la decodificación a nivel de frame y produce eventos con tiempos de inicio y fin precisos. Con 13,3 millones de parámetros, es un modelo muy compacto: el artefacto exportado en float32 ocupa 54 MB y el repositorio completo 0,2 GB.

Su relevancia actual radica en que demuestra que un modelo de transcripción musical de alta fidelidad puede ejecutarse localmente en un Mac con Apple Silicon, sin dependencias de Python ni de GPU dedicada, con una fidelidad verificada bit a bit frente a la implementación de referencia en PyTorch. Es una pieza de infraestructura para aplicaciones de práctica musical, edición de partituras y análisis, más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no jerárquico con scorer de intervalos y decodificación semi-Markov CRF (Viterbi) |
| Parametros totales | 13,3 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de audio de 16 s (44,1 kHz, hop 1024); entrada log-mel `[1, 691, 229, 6]` |
| Tipos de cuantizacion | float32 (único artefacto publicado) |
| Idiomas soportados | no aplica (modelo de audio; sin procesamiento de lenguaje) |
| Licencia | MIT (checkpoint entrenado sobre MAESTRO v3, CC BY-NC-SA 4.0) |
| Formato de pesos | `.aimodel` (Core AI, Apple), float32, 54 MB |
| Entradas | log-mel de 229 bandas HTK, 30–8000 Hz, seis ventanas de análisis |
| Salidas | 90 pistas (88 teclas + pedal de sustain + pedal soft) con `ctx`, `q`, `k` `[90, 691, 128]` y `diag` `[90, 691]` |
| Requisitos de plataforma | macOS 27, Apple Silicon |

## Arquitectura y entrenamiento

El modelo sigue la formulación de Yan y Duan (ISMIR 2024): un Transformer no jerárquico que, en lugar de clasificar frames, puntúa intervalos candidatos. Para cada una de las 90 pistas (las 88 teclas del piano más los pedales de sustain y soft) el backbone produce representaciones `ctx`, `q` y `k` de dimensión `[90, 691, 128]`, más una diagonal `diag` de `[90, 691]`. La puntuación de un intervalo es el producto escalar entre la consulta del frame final y la clave del frame inicial, multiplicado por la longitud del intervalo. La construcción de las matrices de 691 × 691 y la decodificación Viterbi del CRF semi-Markov se realizan en el host (Swift), no en el grafo exportado.

El checkpoint es `checkpointMSimpler`, entrenado sobre MAESTRO v3 con las notas extendidas por el pedal de sustain. El preprocesado incluye normalización de ganancia, FFTs y log-mel con 229 bandas HTK entre 30 y 8000 Hz, calculadas a través de seis ventanas de análisis (una Hann y cinco gaussianas aprendidas) cuyos parámetros se exportan como un vector plano junto con los MLP de velocidad y de refinamiento de onsets y offsets. La segmentación en ventanas de 16 s con solapamiento de 8 s y el stitching posterior también residen en `swift-music-transcriber`. No hubo reentrenamiento, poda ni reautoría: el módulo exportado se verificó igual al forward de PyTorch antes de la exportación.

## Capacidades

- Transcripción audio-a-MIDI de piano monofónico por pista, con 88 teclas independientes.
- Estimación de velocidad (velocity) para cada nota detectada.
- Detección y seguimiento del pedal de sustain (CC64) y del pedal soft (CC67).
- Refinamiento de onsets y offsets mediante MLPs dedicados, con precisión temporal verificada dentro de 0,03 ms frente a la referencia.
- Procesamiento de audio a 44,1 kHz y 48 kHz (dos de las seis piezas de validación se probaron a 48 kHz).
- Ejecución local en GPU de Apple Silicon vía Core AI, con compilación del grafo cacheada tras la primera carga.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo de audio especializado.

## Casos de uso

- Práctica musical en macOS: una aplicación nativa puede transcribir una grabación de piano a MIDI con velocidades y pedales, permitiendo al estudiante comparar su interpretación con la partitura y visualizar dinámicas. El modelo cabe en 54 MB y se ejecuta en la GPU integrada.
- Edición de partituras: conversión de grabaciones a MIDI editable para DAWs y software de notación, con información de pedal que la mayoría de transcriptores descartan. La fidelidad bit a bit frente a la referencia evita discrepancias entre la vista previa y el resultado final.
- Archivado y catalogación de grabaciones: procesamiento por lotes de colecciones de piano en un Mac para generar metadatos MIDI indexables (notas, velocidades, uso de pedal) sin enviar audio a la nube.
- Análisis musicológico: extracción de curvas de velocidad y patrones de pedal para estudios de interpretación, gracias a la salida estructurada por pista y a la precisión temporal sub-milisegundo.
- Herramientas de accesibilidad: generación de representaciones MIDI o visuales de piezas de piano para personas con discapacidad auditiva, ejecutándose localmente y sin coste por inferencia.
- Integración en pipelines de investigación: el CLI `scribe --engine piano` y la librería Swift permiten incorporar la transcripción a flujos automatizados de evaluación de modelos o de generación de datasets, con la garantía de que el resultado coincide con Transkun V2 en PyTorch.
- Aplicaciones de acompañamiento y corrección en tiempo casi real: la segmentación en ventanas de 16 s con solapamiento de 8 s permite procesar flujos de audio por bloques, adecuada para retroalimentación diferida durante el estudio.

## Benchmarks y rendimiento

Evaluación sobre seis piezas de test de MAESTRO v3 (25 minutos, dos a 48 kHz), métricas mir_eval con offsets extendidos por pedal:

| Metrica | scribe-piano (Transkun V2) | Modelo ByteDance (sustituido) |
|---|---|---|
| F1 de onset | 0,982 | 0,973 |
| F1 de onset + velocity | 0,979 | 0,961 |
| F1 de onset + offset | 0,933 | 0,863 |
| F1 de pedal (onset + offset) | 0,794 | 0,717 |

Fidelidad frente a la implementación de referencia en PyTorch (CPU): 10 678 notas idénticas, todas las velocidades y pulsaciones de pedal idénticas, tiempos dentro de 0,03 ms. Cada capa del encoder coincide a 133–146 dB PSNR en GPU vía Core AI; el front end Swift coincide a 140 dB.

## Requisitos de hardware

- Plataforma obligatoria: macOS 27 sobre Apple Silicon (M1 o posterior). No hay soporte para x86, Linux ni CUDA.
- VRAM/unified memory: el artefacto float32 ocupa 54 MB; la carga del grafo y las matrices de intervalos de 691 × 691 por 90 pistas requieren memoria adicional no cuantificada en la información disponible.
- GPU: cualquier SoC Apple Silicon; se ejecuta en la GPU integrada mediante Core AI. No se requieren A100, H100 ni RTX 4090, y el modelo no puede ejecutarse en ellos con este artefacto.
- Cabe en cualquier Mac con Apple Silicon; no hay versión para GPUs de consumo NVIDIA ni para CPU genérica con este formato.
- Despliegue: Core AI con el CLI `scribe` de `swift-music-transcriber`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada; la primera carga compila el grafo durante unos segundos y queda cacheada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | F1 onset | F1 onset+velocity | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| scribe-piano (Transkun V2) | 13,3 M | 16 s por segmento | 0,982 | 0,979 | MIT (checkpoint MAESTRO CC BY-NC-SA) | macOS / Apple Silicon |
| Modelo ByteDance (sustituido) | no disponible | no disponible | 0,973 | 0,961 | no disponible | no disponible |
| Transkun V2 original (PyTorch) | 13,3 M | 16 s por segmento | 0,982 | 0,979 | MIT | Python / CPU o GPU |

La comparativa se limita a los datos publicados en la model card; no se dispone de cifras de otros transcriptores de piano como Onsets and Frames o MT3 en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en piano: no transcribe otros instrumentos ni mezclas, y no separa fuentes.
- Requiere macOS 27 y Apple Silicon; no es desplegable en Linux, Windows ni GPUs NVIDIA con este artefacto.
- Solo se publica el peso en float32; no hay versiones cuantizadas ni alternativas de menor precisión.
- El checkpoint se entrenó sobre MAESTRO v3, distribuido bajo CC BY-NC-SA 4.0 (no comercial). Aunque el código y los pesos se declaran MIT, el uso comercial del modelo entrenado requiere evaluar la licencia del dataset de entrenamiento.
- Riesgo de degradación en grabaciones con ruido, reverberación intensa, piano preparado o afinaciones no estándar; no se documentan evaluaciones fuera de MAESTRO.
- La decodificación Viterbi y las matrices de 691 × 691 se ejecutan en el host, por lo que el consumo de memoria y CPU no se limita al grafo exportado.
- No hay información sobre sesgos musicales (estilos, épocas, géneros) ni sobre el rendimiento en repertorio ajeno a MAESTRO.
- El modelo no genera texto ni mantiene conversaciones: no debe evaluarse con métricas de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arraypress/scribe-piano
- Librería Swift: https://github.com/arraypress/swift-music-transcriber
- Repositorio original de Transkun: https://github.com/Yujia-Yan/Transkun
- Paper ISMIR 2024: Y. Yan and Z. Duan, "Scoring Time Intervals Using Non-Hierarchical Transformer for Automatic Piano Transcription"
- Paper NeurIPS 2021: Y. Yan, F. Cwitkowitz and Z. Duan, "Skipping the Frame-Level: Event-Based Piano Transcription With Neural Semi-CRFs"
- Dataset MAESTRO v3: no disponible en la información proporcionada (referenciado como origen del entrenamiento)
