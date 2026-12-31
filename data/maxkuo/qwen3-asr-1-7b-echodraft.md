# Maxkuo/Qwen3-ASR-1.7B-EchoDraft

## Resumen

EchoDraft para Qwen3-ASR-1.7B es un modelo borrador (*draft model*) de 71,3 millones de parámetros diseñado por el usuario Maxkuo para acelerar la decodificación de Qwen/Qwen3-ASR-1.7B mediante decodificación especulativa. No es un modelo de reconocimiento de voz: no puede transcribir por sí solo y solo funciona emparejado con los pesos oficiales de Qwen3-ASR-1.7B o con su cuantización MLX de 8 bits. El borrador propone varios tokens candidatos por ronda y Qwen los verifica en una sola pasada, de modo que cada token final lo decide siempre el modelo base.

El modelo emplea una arquitectura propia de un único bloque sin self-attention ni caché creciente: atiende a los estados que la capa 21 de 28 del decodificador de Qwen deja en las posiciones de audio y encadena predicciones mediante un estado portado que se normaliza entre conjeturas. Con 5 conjeturas por ronda logra una media de 3,99 tokens por ronda (4,90 con 8) y aceleraciones de decodificación de 2,1x en un Apple M5 (MLX, Qwen en 8 bits) y 2,6x en una NVIDIA RTX 3060 Ti (PyTorch, bfloat16).

Su relevancia es de nicho pero práctica: permite reducir la latencia de transcripción de Qwen3-ASR-1.7B en inglés y chino mandarín sin modificar el modelo base ni requerir datos etiquetados por humanos, ya que se entrenó sobre las propias salidas de Qwen congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque único tipo transformer sin self-attention ni caché creciente; atiende a estados del decodificador de Qwen3-ASR-1.7B (capa 21 de 28) y combina token previo, estado portado y capa feed-forward |
| Parametros totales | 71.406.666 (71,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda la ventana del modelo base; no se especifica) |
| Tipos de cuantizacion | No se publican cuantizaciones propias del borrador; el repo ocupa 0,1 GB. El modelo base admite 8 bits en MLX (Qwen3-ASR-1.7B-mlx-q8) y bfloat16 |
| Idiomas soportados | Chino mandarín (zh) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (PyTorch); los mismos pesos funcionan en PyTorch y MLX |

## Arquitectura y entrenamiento

El borrador es un único bloque que predice tokens de transcripción atendiendo a los estados ocultos del decodificador de Qwen3-ASR-1.7B en las posiciones de audio, concretamente los de la capa 21 de 28. Según el informe técnico, esos estados rinden mejor que la salida del encoder de audio: con los mismos datos y épocas, un 11 % más de tokens por ronda con 5 conjeturas y un 17 % más con 8 (medias de tres entrenamientos). Para cada conjetura, el bloque combina el token anterior con un estado portado de la conjetura previa, atiende a los estados de audio y aplica una capa feed-forward. El estado portado se inicializa a partir del estado oculto final de Qwen y de las salidas de las capas 7, 14 y 21, y se normaliza antes de pasarlo, lo que mantiene la precisión de las conjeturas sucesivas. Las conjeturas se puntúan con la matriz de embeddings del propio Qwen sobre unos 95.000 tokens (caracteres chinos, palabras inglesas y todo lo presente en las transcripciones de entrenamiento).

El modelo base permaneció congelado durante el entrenamiento: el borrador aprendió a imitar lo que Qwen escribe, sin usar transcripciones humanas. El conjunto de datos comprende 223 horas de inglés y mandarín procedentes de nueve corpus públicos, con 127.948 segmentos (1.185 reservados para validación) y 10 épocas de entrenamiento. Los datos, las salidas de Qwen y la licencia de cada corpus están en Maxkuo/Qwen3-ASR-draft-train. Ninguno de los conjuntos de test se incluyó en el entrenamiento. Requiere la versión 0.2.0 o superior del paquete `qwen3-asr-draft`.

## Capacidades

- Predicción especulativa de tokens de transcripción para Qwen3-ASR-1.7B en inglés y mandarín, con verificación por parte del modelo base.
- Aceleración de decodificación solo en la fase de decoder: 2,1x de media en Apple M5 (MLX, Qwen en 8 bits) y 2,6x en RTX 3060 Ti (PyTorch, bfloat16, CUDA Graphs), con 5 conjeturas.
- Soporte nativo en PyTorch/CUDA y en MLX para Apple Silicon con los mismos pesos.
- Integración con detección de actividad de voz (VAD) mediante el extra `[vad]` del paquete.
- No es un modelo ASR autónomo: no transcribe sin Qwen3-ASR-1.7B y no es un `assistant_model` directo para transformers ni vLLM.
- No cuenta con tool calling, modo de razonamiento, visión ni otras capacidades multimodales.

## Casos de uso

- Transcripción near-real-time en equipos Apple Silicon: con Qwen3-ASR-1.7B en 8 bits (MLX) y el borrador a 5 conjeturas se obtiene un 2,1x de aceleración media en decodificación, útil para subtitulado o dictado local en estaciones M5.
- Servicios de transcripción en GPU de gama media: en una RTX 3060 Ti con PyTorch y CUDA Graphs la decodificación se acelera 2,6x de media, lo que permite atender más segmentos por segundo en un despliegue de bajo coste.
- Procesado por lotes de corpus en inglés y mandarín (podcasts, reuniones): la ganancia es mayor con segmentos largos y aislados, donde el borrador encadena más conjeturas correctas por ronda.
- Evaluación de latencia en pipelines ASR: el comando `qwen3-asr-draft try` decodifica dos veces (con y sin borrador) e informa de tiempo, tokens por ronda, fragmentos idénticos y texto, lo que sirve para medir el beneficio antes de integrarlo.
- Mejora de la experiencia en aplicaciones de voz interactivas en chino mandarín o inglés: reducción del tiempo hasta el primer texto completo en transcripciones de reuniones (AliMeeting, AISHELL-4) o lectura (LibriSpeech, AISHELL-1).
- Investigación sobre decodificación especulativa: es un caso de referencia reproducible para estudiar el uso de estados intermedios del decodificador (capa 21) como fuente de atención en modelos borrador.

## Benchmarks y rendimiento

Tokens por ronda (medición offline de todos los segmentos de cada conjunto con este checkpoint):

| Conjunto de test | 1 conjetura | 2 | 3 | 5 | 8 |
|---|---|---|---|---|---|
| LibriSpeech test-clean (inglés, lectura) | 1,90 | 2,72 | 3,48 | 4,78 | 6,38 |
| LibriSpeech test-other (inglés, lectura) | 1,88 | 2,64 | 3,33 | 4,49 | 5,75 |
| AISHELL-1 test (mandarín, lectura) | 1,82 | 2,50 | 3,08 | 4,00 | 4,83 |
| AliMeeting (mandarín, reuniones) | 1,78 | 2,42 | 2,92 | 3,62 | 4,28 |
| AISHELL-4 test (mandarín, reunión) | 1,76 | 2,38 | 2,83 | 3,50 | 4,05 |
| AMI (inglés, reuniones) | 1,77 | 2,38 | 2,85 | 3,54 | 4,13 |
| Media | 1,82 | 2,51 | 3,08 | 3,99 | 4,90 |

Aceleración de decodificación con 5 conjeturas por ronda (40 segmentos por conjunto, tres mediciones; M5 con MLX y Qwen en 8 bits, RTX 3060 Ti con PyTorch, bfloat16 y CUDA Graphs):

| Conjunto de test | Apple M5 | RTX 3060 Ti |
|---|---|---|
| LibriSpeech test-clean | 2,53x | 3,11x |
| LibriSpeech test-other | 2,38x | 2,91x |
| AISHELL-1 test | 2,12x | 2,62x |
| AliMeeting | 1,96x | 2,35x |
| AISHELL-4 test | 1,79x | 2,32x |
| AMI | 1,91x | 2,32x |
| Media | 2,12x | 2,60x |

No se han publicado resultados de benchmarks ASR estándar (WER, MMLU, HumanEval, GSM8K) en la información disponible, ya que este checkout no es un modelo ASR autónomo. Las cifras de velocidad cubren solo la decodificación; el encoder de audio y el prompt consumen el mismo tiempo en ambos modos, y la ganancia se reduce cuando se decodifican varios segmentos a la vez. La salida puede diferir ligeramente del texto sin borrador: 2 de 240 segmentos en M5 y 12 en RTX 3060 Ti.

## Requisitos de hardware

- El borrador ocupa 0,1 GB en el repositorio (71,3 M de parámetros): cabe en cualquier GPU consumer y en CPU.
- El requisito real de VRAM lo marca Qwen3-ASR-1.7B (1.700 M de parámetros): el borrador añade una cantidad marginal.
- GPU recomendadas según las pruebas del autor: Apple M5 con MLX y Qwen en 8 bits, y NVIDIA RTX 3060 Ti con PyTorch, bfloat16 y CUDA Graphs.
- Despliegue: paquete `qwen3-asr-draft` (instalable con uv y `--torch-backend=auto`) para PyTorch/CUDA, y el script `examples/mlx_try.py` del repositorio echodraft para MLX en Apple Silicon. No es compatible como `assistant_model` con transformers ni Vitis/vLLM.
- Latencia y throughput de referencia: 2,12x de aceleración media de decodificación en M5 y 2,60x en RTX 3060 Ti con 5 conjeturas; 3,99 tokens por ronda de media.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoDraft para Qwen3-ASR-1.7B (este) | 71,3 M | No disponible | 3,99 tokens por ronda y 2,6x de aceleración (RTX 3060 Ti) | CC BY-SA 4.0 | Hugging Face, repo echodraft en GitHub |
| EchoDraft para Qwen3-ASR-1.7B-zh-TW (Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft) | No disponible | No disponible | Orientado al microafinado en mandarín de Taiwán; sin cifras en esta ficha | CC BY-SA 4.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B (modelo base sin borrador) | 1.700 M | No disponible | 1 token por ronda; línea base de velocidad | Su licencia propia | Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-mlx-q8 | 1.700 M cuantizado a 8 bits | No disponible | Qwen en 8 bits para MLX | Su licencia propia | Hugging Face |

No hay datos publicados para comparar con otros modelos borrador de ASR de terceros.

## Limitaciones y advertencias

- No es un modelo de reconocimiento de voz: no puede transcribir por separado y solo funciona con Qwen3-ASR-1.7B oficial o su versión MLX de 8 bits.
- Solo cubre inglés y chino mandarín; no se documenta soporte para otros idiomas.
- La salida puede diferir ligeramente de la decodificación sin borrador cuando dos tokens casi empatan (2 de 240 segmentos en M5, 12 en RTX 3060 Ti).
- La aceleración se refiere únicamente a la decodificación: el encoder de audio y el encoder de audio y el prompt no cambian, y la ganancia baja al decodificar varios segmentos en paralelo.
- No es compatible como `assistant_model` directo en transformers ni Vitis/vLLM; requiere el paquete `qwen3-asr-draft` >= 0.2.0 o el código del repositorio echodraft.
- Licencia CC BY-SA 4.0: exige atribución y compartir igual, lo que puede condicionar su uso en productos propietarios sin revisión legal.
- El borrador hereda los sesgos y riesgos de alucinación del modelo base; al estar entrenado sobre salidas de Qwen, puede reproducir sus errores de transcripción. No se incluyen transcripciones humanas en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-EchoDraft
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Versión MLX 8-bit de Qwen3-ASR-1.7B: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-mlx-q8
- Versión para mandarín de Taiwán: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-draft-train
- Repositorio del proyecto: https://github.com/maxkuo-gc/echodraft
- Informe técnico (PDF): https://github.com/maxkuo-gc/echodraft/blob/main/docs/EchoDraft-report.pdf
