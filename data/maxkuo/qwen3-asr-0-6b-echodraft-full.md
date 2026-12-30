# Maxkuo/Qwen3-ASR-0.6B-EchoDraft-Full

## Resumen

Qwen3-ASR-0.6B-EchoDraft-Full es una cabeza ligera de 31,5 millones de parámetros diseñada para acelerar la decodificación del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B mediante decodificación especulativa. El modelo lo publica el usuario Maxkuo bajo el nombre de técnica EchoDraft y no es un modelo de ASR autónomo: no puede transcribir por sí solo y solo funciona acoplado a Qwen3-ASR-0.6B, cuyos estados internos lee para generar borradores de borrador.

La propuesta consiste en que la cabeza lea los estados que la capa 21 de 28 de Qwen3-ASR-0.6B deja en las posiciones de audio, bloques que ven todo el segmento y una salida CTC puntuada con el propio embedding de Qwen, y emita de una sola vez una frase borrador completa. Qwen verifica hasta 63 tokens por pasada y se queda con lo que acepta, de modo que la decisión final de cada token sigue siendo del modelo base y la salida es filologicamente consistente con él.

Es relevante porque reporta 2,34x de aceleración extremo a extremo en una NVIDIA RTX 3060 Ti y 2,44x en un Apple M5, promediando seis conjuntos de prueba en inglés y mandarín, con ventajas de entre el 12% y el 40% sobre EAGLE-3 según el conjunto y el hardware. Al ser un diferencial de decodificación, no afecta a la calidad nominal del reconocedor salvo redondeos numéricos, y reduce el coste de despliegue de ASR en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza ligera de decodificación especulativa (dos bloques) sobre estados de la capa 21 de Qwen3-ASR-0.6B, con salida CTC |
| Parametros totales | 31.497.728 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; verifica hasta 63 tokens de borrador por pasada del modelo base |
| Tipos de cuantizacion | Float16 en los pesos publicados; el modelo base puede usar la versión 8-bit MLX de Qwen3-ASR-0.6B |
| Idiomas soportados | Chino (mandarín) e inglés |
| Licencia | CC BY-SA 4.0 para los pesos; Apache 2.0 para el código |
| Formato de pesos | safetensors (63.063.378 bytes, SHA-256 41e0f979c159995c2f9560303ebb5b00390f92e43a7e058dc4249fee20023efa) |

## Arquitectura y entrenamiento

La cabeza se sitúa sobre los estados que la capa 21 de las 28 de Qwen3-ASR-0.6B produce en las posiciones de audio, que el modelo base ya calcula. Dos bloques que observan el segmento completo y una salida CTC puntuada con el embedding de Qwen transforman esos estados en un borrador completo. Cuando Qwen escribe algo distinto, el texto emitido hasta ese momento se alinea con las probabilidades de la cabeza para localizar en qué punto del audio empieza el último token, y el borrador continúa con el token siguiente. Los bloques parten de copias de las últimas capas decodificadoras de Qwen.

El entrenamiento mantiene Qwen congelado: la cabeza aprende a predecir lo que Qwen escribía, por lo que no se emplearon transcripciones humanas. Los datos son 223 horas de inglés y mandarín procedentes de nueve corpus públicos, registrados junto con las salidas de Qwen y la licencia de cada corpus en Maxkuo/Qwen3-ASR-draft-train. Se entrenó durante 10 épocas. La misma vez de pesos funciona en PyTorch y en MLX, y la evaluación se hizo con PyTorch con CUDA Graphs en bfloat16 y MLX con Qwen en 8 bits.

## Capacidades

- Decodificación especulativa de una frase completa por ronda, verificada por Qwen3-ASR-0.6B.
- Verificación de hasta 63 tokens de borrador por pasada, con alineación automática cuando el modelo base se aparta del borrador.
- Reconocimiento de voz (heredado del modelo base) en inglés y mandarín, en lectura y en reuniones multi-hablante.
- No realiza ASR por sí mismo: requiere cargar Qwen3-ASR-0.6B o su variante MLX de 8 bits.
- Sin soporte de tool calling, agentes ni razonamiento de múltiples pasos: se trata de un diferencial de decodificación.
- Compatible con decodificación por segmentos en Apple Silicon (MLX) y en NVIDIA GPU (PyTorch).

## Casos de uso

- Transcripción en tiempo casi real en equipos de sobremesa: con 2,34x de aceleración extremo a extremo en una RTX 3060 Ti sobre LibriSpeech, permite mantener un canal de ASR al día en una GPU de consumo en lugar de requerir hardware de centro de datos.
- Subtitulado y actas sobre Apple Silicon: el modelo divide la carga entre MLX y Qwen en 8 bits, con 3,36x en LibriSpeech test-clean y 2,91x en test-other, idóneo para portátiles sin GPU dedicada.
- Reuniones corporativas multitalante en mandarín: AISHELL-4 y AliMeeting registran 2,20x y 1,98x en la 3060 Ti, por lo que el coste por hora de reunión se reduce manteniendo la salida del modelo base.
- Procesamiento por lotes de archivos de audio largos: la latencia acumulada por segmento baja de forma proporcional a los factores de la tabla, lo que acorta los trabajos nocturnos de transcripción.
- Integración en cadenas de evaluación de ASR: sirve como diferencial de referencia para experimentar con la variante zh-TW (Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft-Full) o con cabezas EAGLE-3 entrenadas sobre los mismos datos.
- Despliegue en entornos con límites de presupuesto de latencia: se puede comparecer simultáneamente sin y con borrador (los scripts `torch_try.py` y `mlx_try.py` lo hacen) para medir la ganancia real antes de fijar la configuración de producción.
- Investigación en decodificación especulativa: la alineación por probabilidades CTC es un componente reutilizable para estudiar decodificadores borrador en modelos grandes.

## Benchmarks y rendimiento

| Conjunto de prueba | RTX 3060 Ti | Sobre EAGLE-3 | Apple M5 | Sobre EAGLE-3 |
|---|---|---|---|---|
| LibriSpeech test-clean (inglés, lectura) | 3,25x | +29% | 3,36x | +40% |
| LibriSpeech test-other (inglés, lectura) | 2,79x | +22% | 2,91x | +33% |
| AISHELL-1 (mandarín, lectura) | 1,84x | +12% | 2,02x | +22% |
| AliMeeting (mandarín, reuniones) | 1,98x | +14% | 2,13x | +23% |
| AISHELL-4 (mandarín, reuniones) | 2,20x | +18% | 2,02x | +20% |
| AMI (inglés, reuniones) | 1,99x | +12% | 2,18x | +25% |
| **Promedio** | **2,34x** | **+18%** | **2,44x** | **+27%** |

La línea base es EAGLE-3 con post-norm (Maxkuo/Qwen3-ASR-0.6B-eagle3-postnorm), entrenado con los mismos datos y el mismo número de épocas, con 32.768 tokens candidatos y 9 o 8 tokens por ronda en sus ajustes más rápidos. La medición cubre 1.171 segmentos y dos ejecuciones, sin material de los conjuntos de prueba en los datos de entrenamiento. Los datos comparativos disponibles son de velocidad, no de precisión (WER) ni de benchmarks de conocimiento.

## Requisitos de hardware

- VRAM de la cabeza: los pesos suman 63 MB en float16, por lo que el peso propio es despreciable; el consumo real lo marcan Qwen3-ASR-0.6B y el codificador de audio.
- GPU probadas: NVIDIA RTX 3060 Ti (PyTorch, CUDA y CUDA Graphs, bfloat16) y Apple M5 (MLX con Qwen en 8 bits).
- Encaje en GPU de consumo: sí, una RTX 3060 Ti es suficiente; también funciona en Apple Silicon con la versión 8-bit MLX.
- Despliegue: inferencia con PyTorch vía el paquete `qwen3-asr-draft` del repositorio `maxkuo-gc/echodraft`, o con MLX mediante `mlx-qwen3-asr`. El README indica explícitamente que no es un `assistant_model` compatible con transformers ni con vLLM.
- Latencia y rendimiento: se reportan de 1,84x a 3,36x de aceleración según conjunto y dispositivo; el script `torch_try.py` usa PyTorch sin CUDA Graphs y es más lento que las cifras publicadas. No se ha medido la ganancia con varios segmentos decodificados a la vez.
- Requisitos de software: Python 3.12 con entorno gestionado por `uv`; la descarga del modelo base y del diferencial se hace con `hf download`.

## Comparativa con modelos similares

| Modelo | Función | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-ASR-0.6B-EchoDraft-Full | Diferencial de decodificación especulativa | 31,5 M | CC BY-SA 4.0 (pesos), Apache 2.0 (código) | Hugging Face |
| Qwen3-ASR-0.6B | Modelo ASR base, 28 capas, 4/2/28 | 0,6 B | Apache 2.0 | Hugging Face (Qwen) |
| EAGLE-3 con post-norm (Maxkuo) | Diferencial alternativo, entrenado con los mismos datos | no disponible | no disponible | Hugging Face |
| Qwen3-ASR-0.6B-zh-TW-EchoDraft-Full | Diferencial para la variante de mandarín de Taiwán | no disponible | no disponible | Hugging Face |
| Qwen3-ASR-0.6B-mlx-q8 | Versión 8-bit del ASR base para MLX | no disponible | Apache 2.0 (heredada) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de ASR: no puede transcribir por su cuenta y solo funciona con Qwen3-ASR-0.6B o su versión 8-bit MLX.
- No es un `assistant_model` directamente sustituible en transformers ni en vLLM.
- Cubre solo chino mandarín e inglés; para mandarín de Taiwán existe una variante específica.
- El texto puede diferir ligeramente del emitido sin borrador, porque verificar varios tokens a la vez cambia el redondeo numérico.
- Las ganancias publicadas se basan en decodificación segmento a segmento; con varios segmentos en paralelo la ventaja será menor y no está cuantificada.
- El bucle con CUDA Graphs no está en el código publicado: `torch_try.py` es más lento que las cifras de la tabla.
- La licencia CC BY-SA 4.0 obliga a compartir modificaciones bajo la misma licencia y a citar la fuente en usos derivados; los bloques provienen de Qwen3-ASR bajo Apache 2.0.
- Riesgo de alucinación heredado del modelo base en audio ruidoso o segmentos largos; no hay métricas de WER publicadas para esta variante.

## Enlaces

- Ficha del modelo: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-EchoDraft-Full
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Versión 8-bit MLX del modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-mlx-q8
- Variante zh-TW: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft-Full
- EAGLE-3 con post-norm (línea base): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-eagle3-postnorm
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-draft-train
- Informe técnico: https://huggingface.co/spaces/Maxkuo/echodraft-full
- Repositorio de código: https://github.com/maxkuo-gc/echodraft-full
- Paquete de entrenamiento e inferencia: https://github.com/maxkuo-gc/echodraft
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
