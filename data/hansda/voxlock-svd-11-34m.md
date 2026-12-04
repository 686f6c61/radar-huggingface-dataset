# Hansda/VoxLock-SVD-11.34M

## Resumen

VoxLock-SVD-11.34M es una compresión por descomposición en valores singulares (SVD) del modelo VoxLock de Arbaz Siddiqui, orientada a la extracción de un hablante objetivo (target-speaker extraction) a partir de una mezcla de audio y una referencia de tres segundos de la voz que se desea aislar. Lo publica el usuario Hansda como un derivado de pesos finos sobre el checkpoint base `arbazsiddiqui/voxlock`, sin ningún paso adicional de entrenamiento: los parámetros se obtienen directamente del profesor mediante factorización de proyecciones.

El modelo resuelve un problema concreto de separación de fuentes: dado un audio mezclado con varias voces, aislar la voz de una persona concreta usando una muestra de inscripción (enrollment) separada. Frente al profesor de 27,24 M de parámetros, esta versión reduce el tamaño a 11,35 M manteniendo los seis bloques recurrentes del separador y las cuatro capas ECAPA de características de hablante, con una pérdida de calidad medida en torno a 0,6 dB de mejora SI-SDR en mezclas multilingües.

Es relevante para desarrolladores que necesitan ejecutar separación de hablante en CPU o en hardware modesto, ya que el modelo completo en precisión nativa ocupa 45,54 MB y el código de inferencia funciona localmente con PyTorch. La licencia Apache-2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Separador recurrente de seis bloques con capas ECAPA para características de hablante a nivel de trama; proyecciones de máscara por banda y de enrollment factorizadas por SVD |
| Parametros totales | 11.350.002 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa la mezcla completa; la memoria crece con la duración) |
| Tipos de cuantizacion | No disponible (pesos en precisión completa; 45,54 MB) |
| Idiomas soportados | No especificado de forma explícita; evaluación con mezclas en bengalí, guyaratí, hindi, malabar y telugu, además de inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (carga directa con PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un separador de hablante con seis bloques recurrentes y cuatro capas ECAPA que generan características de hablante a nivel de trama. Sobre esa base, esta release aplica una descomposición en valores singulares truncada: las proyecciones de máscara por banda se factorizan a rango 10 y las proyecciones de enrollment a rango 12, únicamente donde la factorización reduce el número de parámetros. No hay actualizaciones de optimizador: los pesos proceden directamente del profesor.

El modelo base VoxLock se entrenó con LibriSpeech y AMI según la receta upstream, y construye sobre REAL-TSE, WeSep y WeSpeaker. Esta compresión no añade entrenamiento ni ajuste fino, por lo que hereda las características del profesor con la degradación introducida por el truncamiento de rango. El pipeline es audio-a-audio: entrada de mezcla mono a 16 kHz más una referencia de tres segundos, salida de un WAV float de 16 kHz con la misma duración.

## Capacidades

- Extracción de hablante objetivo a partir de una referencia de voz de tres segundos.
- Separación de mezclas con dos hablantes y con ruido de multitud (crowd noise).
- Funcionamiento multilingüe: evaluación con bengalí, guyaratí, hindi, malabar y telugu, además de inglés.
- Procesamiento de la mezcla completa en una sola pasada, con salida de la misma duración que la entrada.
- Ejecución en CPU con PyTorch (el ejemplo incluido fija dos hilos).
- Reutilización del modelo para un segundo hablante conocido ejecutándolo de nuevo con otra referencia.
- No soporta tool calling, agentes, visión ni generación de texto: es exclusivamente audio-a-audio.

## Casos de uso

- Limpieza de grabaciones de entrevistas: dado un audio con entrevistador y entrevistado solapados, se aísla la voz del entrevistado usando tres segundos de una grabación limpia previa, lo que permite transcribir después con menos interferencias.
- Postproducción de pódcasts y vídeos: separar la voz del locutor principal de ruido de fondo o de otras voces en una toma con micrófono compartido, aprovechando que el modelo procesa la mezcla completa y devuelve la misma duración.
- Preparación de datasets de ASR: aislar hablantes concretos en corpus multilingües (hindi, telugu, bengalí, etc.) para reducir la contaminación entre voces antes del etiquetado.
- Análisis forense de audio: extraer la voz de una persona concreta de una grabación con varias voces, usando una referencia de su voz obtenida de otra fuente, con la advertencia de que el rendimiento en entornos de cafetería distante es limitado.
- Transcripción de reuniones: separar por hablante conocido antes de pasar el audio a un motor de ASR, ejecutando el modelo en CPU en el propio equipo del usuario.
- Filtrado de ruido de multitud: en grabaciones con ruido de fondo denso, aislar la voz objetivo para mejorar la inteligibilidad en sistemas de comunicación o accesibilidad.
- Prototipado en dispositivos con recursos limitados: al ocupar 45,54 MB en precisión completa y 11,35 M de parámetros, cabe en entornos de CPU y en GPUs de consumo para pruebas de concepto.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación en PyTorch sobre la mezcla completa):

| Evaluación | VoxLock profesor | Esta release |
|---|---:|---:|
| Mezclas multilingües, mediana de mejora SI-SDR (296 clips) | 5,18 dB | 4,55 dB |
| Voz correcta en los mismos 296 clips | 221/296 | 226/296 |
| Solapamiento inglés de dos hablantes, mediana de mejora (4 clips) | 12,83 dB | 11,52 dB |
| Ruido de multitud en inglés, mediana de mejora (4 clips) | 6,97 dB | 6,70 dB |
| Subconjunto de cafetería distante, voz correcta | 14/60 | 15/60 |

Las mezclas multilingües provienen de IndicContextEval y NISP; la prueba inglesa usa cuatro hablantes de LibriSpeech test-clean. No se han publicado resultados de WER ni de tasas de fuga del estudiante en el benchmark completo de Krisp.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos en precisión completa ocupan 45,54 MB, por lo que la inferencia cabe holgadamente en cualquier GPU moderna. El consumo de memoria crece con la duración del audio.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB libres; el modelo es viable incluso sin GPU.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente; también funciona en CPU (el ejemplo oficial usa `device="cpu"` y `torch.set_num_threads(2)`).
- Opciones de despliegue: PyTorch con torchaudio (versiones 2.11.0 en el ejemplo), carga directa mediante `VoxLockSVD.from_directory`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen de la duración del audio y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Mejora SI-SDR multilingüe (mediana) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| VoxLock (profesor) | 27.242.122 | No disponible | 5,18 dB | No disponible en la información | Hugging Face (`arbazsiddiqui/voxlock`) |
| VoxLock-SVD-11.34M (esta release) | 11.350.002 | No disponible | 4,55 dB | Apache-2.0 | Hugging Face (`Hansda/VoxLock-SVD-11.34M`) |
| Alternativas de separación de hablante (p. ej. REAL-TSE, WeSep) | No disponible | No disponible | No disponible | No disponible | Repositorios upstream citados |

## Limitaciones y advertencias

- Solo realiza extracción de hablante conocido; la descubierta automática de hablantes no está soportada ni evaluada.
- No hay seguimiento persistente de hablantes ni evaluación de latencia en streaming; el modelo procesa la mezcla completa de una vez.
- El rendimiento en entornos de cafetería distante es bajo: solo 15 de 60 clips con la voz correcta en el subconjunto evaluado.
- La evaluación inglesa se basa en solo cuatro clips, por lo que las cifras de 11,52 dB y 6,70 dB tienen escasa significación estadística.
- La compresión SVD introduce una degradación medible frente al profesor (aproximadamente 0,6 dB de mediana en multilingüe).
- No se han evaluado las tasas de error de palabra ni de fuga del estudiante en el benchmark completo de Krisp.
- El consumo de memoria crece con la duración del audio, lo que puede limitar grabaciones muy largas en equipos modestos.
- Requiere audio mono a 16 kHz; la referencia se trunca a los primeros tres segundos, por lo que conviene usar un clip separado con habla clara.
- Riesgo de seleccionar la voz equivocada en mezclas con hablantes de timbre similar o con ruido intenso.
- La licencia Apache-2.0 cubre pesos y código de inferencia; los audios de ejemplo se distribuyen aparte bajo CC BY 4.0 y deben atribuirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hansda/VoxLock-SVD-11.34M
- Pesos base del profesor: https://huggingface.co/arbazsiddiqui/voxlock/tree/1df3074af3359070ec1c08d9627f3a28d711b9b9
- Paper de VoxLock: https://arxiv.org/abs/2610.40727
- Repositorio upstream y receta de entrenamiento: https://github.com/arbazsiddiqui/voxlock
- Código fuente de VoxLock (revisión): https://github.com/arbazsiddiqui/voxlock/tree/ece71a250e31c13b9a02700d51f65c0b8a8eae1e
- Código fuente de WeSpeaker (revisión): https://github.com/wenet-e2e/wespeaker/tree/8f53b6485d9f88a207bd17e7f8dba899495ec794
- IndicContextEval: https://github.com/AI4Bharat/IndicContextEval
- NISP Dataset: https://github.com/iiscleap/NISP-Dataset
