# AxonPod/voxalign-xlsr-53-persian

## Resumen

voxalign-xlsr-53-persian es un modelo de alineamiento forzado (forced alignment) para persa, derivado de jonatasgrosman/wav2vec2-large-xlsr-53-persian y convertido por AxonPod para ejecutarse con voxalign, un programa y biblioteca en Rust que calcula los tiempos de inicio y fin de cada palabra a partir de un audio y su transcripcion. No transcribe: requiere el texto de antemano y devuelve las marcas temporales por palabra.

El modelo se apoya en la arquitectura wav2vec2-large-xlsr-53, un transformer convolucional de reconocimiento de voz con 24 capas y aproximadamente 317 millones de parametros, preentrenado en 53 idiomas y ajustado para persa. AxonPod lo ha convertido a pesos Burn de 16 bits sin reentrenamiento adicional, manteniendo la licencia Apache-2.0 del original.

Su relevancia practica esta en el despliegue: al ejecutarse sobre Burn, funciona en GPU (Metal, Vulkan, CUDA) o CPU sin dependencia de Python ni de servicios en la nube, lo que simplifica la integracion en pipelines de subtitulado, audiolibros o preparacion de datasets de voz. El repositorio ocupa 0,6 GB y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large-xlsr-53 (transformer convolucional para reconocimiento de voz) |
| Parametros totales | aproximadamente 317 millones (heredados del modelo base wav2vec2-large) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo acustico de ventana por frames, no generativo) |
| Tipos de cuantizacion | pesos Burn de 16 bits (unica variante publicada) |
| Idiomas soportados | persa (fa) |
| Licencia | Apache-2.0 |
| Formato de pesos | Burn (16 bits); no se publican safetensors ni GGUF |
| Tamano del repositorio | 0,6 GB |
| Tarea | alineamiento forzado a nivel de palabra (no transcripcion) |
| Modelo base | jonatasgrosman/wav2vec2-large-xlsr-53-persian |
| Libreria | voxalign |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura wav2vec2-large, un extractor convolucional de caracteristicas acusticas seguido de un transformer con atencion por contextos que produce representaciones latentes por frame. Sobre esa base, el modelo original de Jonatas Grosman fue ajustado para reconocimiento de voz en persa; voxalign lo reutiliza como modelo acustico para alineamiento forzado, emparejando los frames de audio con la secuencia de fonemas o caracteres derivada del texto de entrada mediante un alineamiento tipo CTC.

AxonPod no ha realizado entrenamiento adicional: la model card indica explicitamente que el modelo se ha convertido a pesos Burn de 16 bits "without further training". Por tanto, no hay datos publicados sobre volumen de tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO, y tampoco innovaciones propias mas alla de la conversion de formato y la integracion en el runtime de voxalign.

## Capacidades

- Alineamiento forzado a nivel de palabra: dado un audio y su transcripcion, devuelve el tiempo de inicio y fin de cada palabra.
- Sincronizacion de subtitulos con dialogos ya transcritos.
- Resaltado de texto sincronizado para audiolibros o canciones.
- Segmentacion de grabaciones largas en frases o palabras, util para construir datasets de voz.
- Ejecucion local en GPU (Metal, Vulkan, CUDA) o CPU mediante el runtime en Rust de voxalign, sin Python ni servicios en la nube.
- No realiza transcripcion automatica: el texto debe aportarse externamente.
- No soporta tool calling, agentes, vision, audio generativo ni modo de razonamiento; es un modelo acustico especializado.
- Cobertura limitada al persa; no es multilingue.

## Casos de uso

- Subtitulado de cine y video: con el guion o la transcripcion disponible, el modelo calcula los tiempos exactos de cada palabra para generar subtitulos sincronizados sin intervencion manual.
- Audiolibros con resaltado: permite iluminar la palabra que se esta leyendo en el texto mientras suena el audio, mejorando la accesibilidad y el seguimiento de la lectura.
- Karaoke y letras sincronizadas: alineando la letra de una cancion con la grabacion se obtienen marcas temporales por palabra para animaciones o visualizaciones.
- Preparacion de datasets de voz: cortar horas de grabacion en segmentos por frase o palabra para entrenar modelos de reconocimiento de voz o de texto a voz en persa.
- Analisis forense o de archivo: localizar en una grabacion larga el momento exacto en que se pronuncia una palabra concreta a partir de una transcripcion de referencia.
- Herramientas de aprendizaje de idiomas: comparar la pronunciacion del estudiante con un texto objetivo y senalar en que palabra se desvia, usando las marcas temporales para feedback visual.
- Integracion en aplicaciones de escritorio o moviles: al compilarse como biblioteca Rust con soporte Metal y Vulkan, puede embeberse en aplicaciones nativas sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con pesos de 16 bits y unos 317 millones de parametros, el modelo ronda los 0,6 GB en memoria, mas el overhead del runtime y de los buffers de audio.
- GPU recomendadas: cualquier GPU compatible con CUDA, Vulkan o Metal; no se especifican modelos concretos.
- Cabe en GPU de consumo: por tamano, si, en practicamente cualquier GPU moderna con al menos 2 GB de memoria, aunque no hay cifras oficiales de rendimiento.
- Opciones de despliegue: exclusivamente el runtime voxalign (CLI o biblioteca Rust). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voxalign-xlsr-53-persian | aproximadamente 317 M | no aplica | Alineamiento forzado en persa | Apache-2.0 | Hugging Face, runtime Rust |
| jonatasgrosman/wav2vec2-large-xlsr-53-persian | aproximadamente 317 M | no aplica | Reconocimiento de voz en persa (modelo base) | Apache-2.0 | Hugging Face, transformers |
| voxalign-mms-300m | aproximadamente 300 M | no aplica | Alineamiento forzado multilingue | CC-BY-NC-4.0 | Hugging Face, runtime Rust |

El modelo base de Grosman realiza transcripcion, no alineamiento, por lo que no es un sustituto directo. La alternativa multilingue de AxonPod cubre mas idiomas pero con licencia no comercial, lo que la descarta para productos propietarios.

## Limitaciones y advertencias

- Solo persa: no admite otros idiomas ni cambios de idioma dentro del audio.
- Requiere la transcripcion exacta del audio; errores u omisiones en el texto degradan el alineamiento.
- No transcribe ni genera texto: no puede usarse como ASR autonomo.
- Riesgo de alineamiento incorrecto en audio con ruido, musica de fondo, solapamiento de hablantes o pronunciaciones muy alejadas del estandar.
- No hay benchmarks publicados que permitan estimar la precision temporal en produccion.
- Sesgos: al derivar de un modelo ajustado con datos de habla persa, puede rendir peor con acentos regionales, habla infantil o registros coloquiales poco representados.
- Licencia Apache-2.0, permisiva para uso comercial, heredada del modelo original; conviene revisar las condiciones del modelo base.
- Dependencia del ecosistema voxalign y del formato Burn: no es portable a otros runtimes sin conversion.
- Repositorio sin descargas ni validacion comunitaria en el momento de la consulta; tratar como modelo reciente y poco probado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxonPod/voxalign-xlsr-53-persian
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-persian
- Repositorio de voxalign: https://github.com/AxonPod/voxalign
- Runtime Burn: https://burn.dev
- Modelo multilingue relacionado: https://huggingface.co/AxonPod/voxalign-mms-300m
- Modelo en espanol de la misma familia: https://huggingface.co/AxonPod/voxalign-xlsr-53-spanish
