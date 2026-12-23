# Hansda/Split5-Wide

## Resumen

Split5 Wide es un modelo de separación de fuentes de audio para mezclas monocanal (single-channel) desarrollado por Hansda. Su tarea consiste en estimar las voces individuales a partir de una única grabación mezclada, infiriendo automáticamente el número de hablantes directamente desde la forma de onda, sin necesidad de clips de enrolamiento, transcripciones ni etiquetas de idioma. Es un ajuste fino (finetune) del modelo base shinuh/sr-corrnet-ss-1ch-wsj-var-2-5spk.

La relevancia de esta publicación reside en que distribuye exportaciones cuantizadas Q8 y Q4 pensadas para inferencia en navegador mediante ONNX Runtime Web, WebGPU y WebAssembly, lo que permite ejecutar separación de voz en el cliente sin infraestructura de servidor. El repositorio ocupa aproximadamente 0,2 GB, trabaja sobre ventanas de 3,2 segundos a 16 kHz en mono y está orientado a escenarios de hasta cinco hablantes simultáneos.

Al tratarse de una publicación reciente con cero descargas y cero likes, la información disponible se limita a la model card del autor: no se han publicado detalles sobre arquitectura interna, número de parámetros, licencia ni idiomas soportados más allá de lo que se deduce de la evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de separación de fuentes derivado de sr-corrnet-ss-1ch-wsj-var-2-5spk; detalles internos no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no aplica; ventana de audio de 3,2 segundos, 16 kHz, mono |
| Tipos de cuantizacion | Q8 y Q4 (exportaciones para inferencia en navegador); pesos nativos en FP32 |
| Idiomas soportados | no disponibles como lista cerrada; la evaluación incluye inglés (LibriSpeech test-clean) y mandarín (AISHELL-1) |
| Licencia | no disponible |
| Formato de pesos | ONNX (exportaciones Q8/Q4 para WebGPU/WASM); pesos nativos FP32 referidos en la model card |
| Modelo base | shinuh/sr-corrnet-ss-1ch-wsj-var-2-5spk |
| Tarea (pipeline) | audio-to-audio / separación de hablantes |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo. Se sabe que Split5 Wide es un ajuste fino de shinuh/sr-corrnet-ss-1ch-wsj-var-2-5spk, un sistema de separación de fuentes monocanal entrenado sobre WSJ (según el identificador del modelo base), y que la variante "Wide" se distribuye en dos formatos cuantizados, Q8 y Q4, para ejecución en navegador con ONNX Runtime Web sobre WebGPU y WebAssembly. El modelo opera con ventanas de 3,2 segundos a 16 kHz en mono y reconstruye las formas de onda estimadas con corrección de banda superior y preprocesado nativo.

En cuanto al entrenamiento, no se especifican el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de audio). La evaluación publicada utiliza mezclas sintéticas construidas con habla real de LibriSpeech test-clean y una cohorte de AISHELL-1 reservada solo para evaluación: 16 mezclas con 44 hablantes distintos, con condiciones de 1, 2, 3 y 5 hablantes y clips de 3,2 segundos. En la comparación FP32 frente a cuantizaciones, el modelo obtiene un SI-SDRi medio de 12,33 dB en FP32, 12,40 dB en Q8 y 12,28 dB en Q4, con intervalos de confianza al 95 % que incluyen el cero, por lo que el test no establece ventaja de calidad para ninguna cuantización.

## Capacidades

- Separación de voces a partir de una mezcla monocanal, sin clips de enrolamiento, transcripciones ni etiquetas de idioma.
- Estimación automática del número de hablantes a partir de la forma de onda.
- Manejo de escenarios de 1, 2, 3 y hasta 5 hablantes simultáneos (el ejemplo de cinco voces se resolvió con Q8; Q4 detectó cuatro en esa misma mezcla).
- Inferencia en navegador mediante exportaciones ONNX Q8 y Q4 con WebGPU y WebAssembly.
- Procesamiento por ventanas de 3,2 segundos a 16 kHz en mono, con posibilidad de concatenar estimaciones de ventanas consecutivas en el orden devuelto.
- Evaluación sobre habla limpia, habla con ruido añadido, música sintetizada y mezclas bilingües inglés/mandarín.
- No se documentan capacidades de reconocimiento de voz, traducción, diálogo ni tool calling: el modelo es exclusivamente de separación de fuentes.

## Casos de uso

- Transcripción de reuniones multipartícipe: separar una grabación mono de una sala en pistas por voz antes de pasar cada pista a un sistema ASR, lo que reduce errores de atribución de hablante en reuniones de hasta cinco personas.
- Edición de pódcasts y entrevistas: aislar las voces de una mezcla estéreo colapsada a mono para reequilibrar niveles o eliminar solapamientos, usando ventanas de 3,2 segundos procesadas en lote.
- Herramientas web en el cliente: integrar las exportaciones Q8/Q4 con ONNX Runtime Web y WebGPU para ofrecer separación de voz directamente en el navegador, sin enviar audio a servidores y con un repositorio de 0,2 GB.
- Accesibilidad y audición asistida: generar pistas individuales de cada interlocutor para que usuarios con dificultades de comprensión en entornos ruidosos puedan escuchar una voz aislada.
- Preprocesado para diarización: usar las estimaciones separadas como entrada de un sistema de diarización o de identificación de hablante, evitando la necesidad de un paso previo de segmentación manual.
- Análisis forense y de archivo: separar grabaciones antiguas o de baja calidad (mezclas con ruido añadido, donde el modelo obtiene 6,81-8,00 dB de SI-SDRi) para recuperar voces inteligibles antes de su análisis.
- Prototipado de aplicaciones de audio en el borde: validar flujos de separación en dispositivos sin GPU dedicada gracias a la ruta WASM, antes de decidir un despliegue en servidor.

## Benchmarks y rendimiento

Los únicos datos publicados proceden de la evaluación propia del autor sobre 16 mezclas sintéticas con 44 hablantes reservados (LibriSpeech test-clean y AISHELL-1), clips de 3,2 segundos, una ventana fija por clip y emparejamiento húngaro uno a uno tras la inferencia.

| Variante nativa Wide | SI-SDRi medio | Diferencia frente a FP32 | Recuerdo de hablantes | Salidas falsas / energéticas |
|---|---:|---:|---:|---:|
| FP32 | 12,33 dB | — | 39/44 (88,6 %) | 15/54 |
| Q8 | 12,40 dB | +0,07 dB | 40/44 (90,9 %) | 15/55 |
| Q4 | 12,28 dB | −0,04 dB | 40/44 (90,9 %) | 12/52 |

| Condición | FP32 | Q8 | Q4 |
|---|---:|---:|---:|
| Habla limpia | 18,43 dB | 18,42 dB | 17,64 dB |
| Ruido añadido | 6,81 dB | 7,13 dB | 8,00 dB |
| Música sintetizada | 14,59 dB | 14,57 dB | 14,34 dB |
| Inglés y mandarín | 9,49 dB | 9,48 dB | 9,15 dB |

Los intervalos de confianza al 95 % obtenidos por bootstrap emparejado (5.000 remuestreos) son de −0,03 a +0,25 dB para Q8 y de −0,66 a +0,76 dB para Q4 respecto a FP32; ambos incluyen el cero, por lo que la prueba no demuestra ventaja de calidad de ninguna cuantización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo, ni comparaciones con sistemas externos de separación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 0,2 GB, por lo que las exportaciones Q8 y Q4 son de tamaño reducido y compatibles con memoria de GPU de consumo, pero el autor no publica cifras de consumo.
- GPU recomendadas: no especificadas por el autor. Al estar orientado a WebGPU, el objetivo declarado es la ejecución en navegador sobre la GPU del cliente.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,2 GB) y las cuantizaciones Q8/Q4, aunque no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime Web con WebGPU y WebAssembly (ruta principal documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor advierte explícitamente que la demo de vídeo demuestra separación con búfer y no mide latencia de streaming ni seguimiento de hablante a largo plazo.

## Comparativa con modelos similares

| Modelo | Tipo | Ventana / contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Split5 Wide (Hansda) | Separación de fuentes monocanal, 1-5 hablantes | 3,2 s, 16 kHz mono | SI-SDRi 12,33-12,40 dB en test propio de 16 mezclas | no disponible | Hugging Face, exportaciones ONNX Q8/Q4 |
| shinuh/sr-corrnet-ss-1ch-wsj-var-2-5spk | Modelo base de separación monocanal | no disponible | no disponible en esta ficha | no disponible | Hugging Face (referenciado como base) |
| Alternativas de separación de fuentes (p. ej. familia SepFormer, Demucs, MossFormer) | Separación de fuentes | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría; la única referencia interna es el modelo base del que deriva este ajuste fino.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- Evaluación muy reducida: 16 mezclas sintéticas y 44 hablantes; los intervalos de confianza incluyen el cero, por lo que no hay evidencia estadística de superioridad de Q8 o Q4 frente a FP32.
- Ventana fija de 3,2 segundos y una sola ventana por clip en la evaluación: el comportamiento en grabaciones largas con cambio de hablantes no está medido, y el autor indica que la demo no mide latencia de streaming ni seguimiento de hablante a largo plazo.
- Conteo de hablantes imperfecto: el recuerdo es de 39/44 (88,6 %) en FP32 y 40/44 (90,9 %) en Q8/Q4, con 12-15 salidas falsas o energéticas sobre 52-55 totales; el modelo puede sobreestimar o infraestimar el número de voces (en el ejemplo de cinco voces, Q4 detectó cuatro).
- Dependencia de la calidad de la mezcla: el rendimiento cae a 6,81-8,00 dB de SI-SDRi con ruido añadido, frente a 17,64-18,43 dB en habla limpia.
- Idiomas: solo se ha evaluado explícitamente inglés y mandarín (9,15-9,49 dB); el comportamiento en otras lenguas no está documentado.
- Sesgos: no se han publicado análisis de sesgos por género, edad, acento o idioma.
- Riesgo de alucinación en el sentido de voces espurias: la métrica de salidas falsas (15/54 en FP32) indica que el modelo puede generar pistas estimadas sin correspondencia real con un hablante.
- No es un modelo de reconocimiento de voz ni de diálogo: no transcribe ni comprende el contenido, solo separa formas de onda.
- Publicación con cero descargas y cero likes y creada el 2026-12-23: no existe validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hansda/Split5-Wide
- Modelo base: https://huggingface.co/shinuh/sr-corrnet-ss-1ch-wsj-var-2-5spk
- Paper referenciado (arXiv:2603.29097): https://arxiv.org/abs/2603.29097
- Vídeo de demostración: https://huggingface.co/Hansda/Split5-Wide/resolve/main/demo/Split5-Wide-Train.mp4
- Ejemplos de audio (dos voces): https://huggingface.co/Hansda/Split5-Wide/resolve/main/samples/pair/mix.wav
- Ejemplos de audio (tres voces): https://huggingface.co/Hansda/Split5-Wide/resolve/main/samples/trio/mix.wav
- Ejemplos de audio (cinco voces): https://huggingface.co/Hansda/Split5-Wide/resolve/main/samples/five/mix.wav
- Kokoro v1.0 (voces usadas en los ejemplos): https://huggingface.co/hexgrad/Kokoro-82M
- LibriSpeech (test-clean): https://www.openslr.org/12/
- AISHELL-1: https://www.openslr.org/33/
- Música de la demo (CC BY 4.0): https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1500054
