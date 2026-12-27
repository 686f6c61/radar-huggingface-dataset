# cyttic/optionb-crnn-lc-hhdonly-aug-n100-fixed70-s43

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n100-fixed70-s43` es un modelo de reconocimiento optico de caracteres (OCR) a nivel de linea basado en una red neuronal recurrente convolucional (CRNN) con capa de salida CTC, seguido del estilo clasico de PyLaia. Lo desarrolla el usuario `cyttic` como parte de un experimento de curva de aprendizaje (learning curve) sobre el conjunto de datos HHD, en su particion "Option-B" (`cyttic/hhd-optionb-split`), con el objetivo de medir que calidad de OCR se alcanza entrenando unicamente con 100 lineas de texto procedentes de 11 escritores.

El modelo tiene 5.329.926 parametros y una arquitectura de 5 bloques convolucionales seguidos de una BiLSTM de 3 capas. Se ha entrenado desde cero ("from scratch") durante un esquema fijo de 70 epocas con aumento de datos activado, sin reutilizar los escritores de desarrollo. Sobre un conjunto de test de 955 lineas, con entrada sometida a estirado de contraste y decodificacion voraz (greedy), obtiene un CER de 0,2158 y un WER de 0,7354.

Su relevancia es metodologica: sirve para caracterizar la degradacion de un sistema de transcripcion de lineas manuscritas cuando los datos de entrenamiento son muy escasos (100 lineas), y esta publicado en safetensors con licencia MIT, lo que permite reproducir o reutilizar el checkpoint en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR por linea, no decoder de secuencia) |
| Tipos de cuantizacion | no disponible; pesos en safetensors en precision nativa (no se indican los dtypes de los tensores) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo incluye `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica de transcripcion de lineas: 5 bloques convolucionales que extraen mapas de caracteristicas de la imagen de la linea, seguidos de una BiLSTM de 3 capas que modela la secuencia y una cabeza CTC para alinear la salida con la transcripcion, en la linea de los trabajos de reconocimiento de texto manuscrito tipo PyLaia/Laia. El entrenamiento parte de cero (sin inicializacion desde checkpoint preentrenado), con el identificador de run `lc_hhdonly_n100_fixed70_s43`, semilla 43 y un esquema fijo de 70 epocas.

El dataset de entrenamiento consta de 100 lineas de 11 escritores, obtenidas mediante subconjuntos anidados de escritores (con semilla `SUBSET_SEED 42`), de modo que los escritores del split de desarrollo no se emplean. El aumento de datos esta activado (`exp42_pinkas/pinkas_augment.py`). La evaluacion se realiza en modo greedy sobre 955 lineas de test con entrada sometida a estirado de contraste, arrojando CER 0,2158 y WER 0,7354.

## Capacidades

- Transcripcion de lineas de texto manuscrito a nivel de caracter mediante CRNN + CTC.
- Produccion de secuencias de etiquetas con alineacion CTC y decodificacion voraz (greedy) en inferencia.
- Interfaz de evaluacion a nivel de linea (el repo incluye `test_predictions.tsv` con predicciones sobre test y `results.json` con metricas).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision semantica (VQA/descripcion) ni audio.
- Idiomas soportados: no disponible en la model card.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion de curvas de aprendizaje en OCR: el checkpoint sirve como punto de control para studiar como evoluciona el CER/WER de una CRNN a medida que se anaden lineas de entrenamiento (100 lineas, 11 escritores) frente al modelo completo del split Option-B.
- Reproduccion de baselines de reconocimiento manuscrito: al publicarse con semilla, esquema de epocas y logs, permite replicar exactamente la configuracion `lc_hhdonly_n100_fixed70_s43` y comparar variantes futuras (mas datos, mas epocas, otro augment).
- Analisis de sensibilidad al preprocesado: el experimento usa entrada con estirado de contraste y decodificacion greedy; el modelo puede usarse para medir la caida de calidad cuando no se aplica ese preprocesado o cuando se cambia el decodificador.
- Auditoria de error de transcripcion a nivel de palabra: el `test_predictions.tsv` y las metricas CER/WER permiten estudiar patrones de confusion, especialmente con un WER de 0,7354 que indica un escenario drastico de baja supervision.
- Generacion de datos sinteticos de evaluacion: por su tamano reducido (5,3 M parametros) puede ejecutarse en CPU/GPU modesta para prototipar pipelines de evaluación de OCR en entornos academicos.
- Comparacion de particiones de escritores: concebido como la variante "hhdonly" de un estudio de splits, sirve para contrastar resultados con variantes de otros splits siempre que se respete la misma configuracion de test (955 lineas, greedy, contraste).

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,2158 | Test de 955 lineas, decodificacion greedy, contraste estirado |
| WER | 0,7354 | Test de 955 lineas, decodificacion greedy, contraste estirado |
| Parametros | 5.329.926 | Metadatos del Hub |
| Epocas | 70 | Esquema fijo |
| Lineas de entrenamiento | 100 (11 escritores) | Subconjuntos anidados, `SUBSET_SEED 42`, seed 43 |

No se han publicado resultados comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de decenas a centenas de MB para pesos en fp32 (5,33 M parametros ≈ 21 MB solo en pesos); no se indican dtypes de los tensores ni consumo de activaciones, por lo que no se da una cifra exacta.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU CUDA con >= 1 GB de VRAM es suficiente en la practica (p. ej. RTX 3060, RTX 4090, A100, H100 sobran).
- Cabe sobradamente en GPU consumer y en CPU; el modelo es de 5,3 M de parametros.
- Opciones de despliegue: no documentadas en la model card. Los pesos estan en safetensors con lo que se requiere cargar con el framework original (PyTorch/Laia) y reconstruir la arquitectura; no se ofrecen exportaciones GGUF, ONNX ni pesos cuantizados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Metricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-hhdonly-aug-n100-fixed70-s43` | 5.329.926 | Linea de imagen con contraste estirado | CER 0,2158 / WER 0,7354 en test de 955 lineas | MIT | Hugging Face (safetensors) |
| Modelos PyLaia/Laia (referencia arquitectonica) | no disponible | Linea de imagen | no disponible en la informacion | no disponible | repositorios upstream |
| Otros checkpoints del mismo autor en el split `cyttic/hhd-optionb-split` | no disponible | Linea de imagen | no disponible | no disponible | Hugging Face (referencia nominal) |

No hay datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas; los modelos comparables directos serian otras CRNN/Laia entrenadas sobre el mismo split, cuyas cifras no se detallan aqui.

## Limitaciones y advertencias

- Calidad baja: WER 0,7354 y CER 0,2158 indican una tasa de error muy alta, coherente con el entrenamiento con solo 100 lineas de 11 escritores; no es apto para produccion.
- Riesgo alto de alucinacion de caracteres: en un CRNN con CTC sobre muy pocos datos, el modelo tiende a predecir secuencias plausibles del vocabulario visto, con confusiones frecuentes y posible insercion/supresion de caracteres.
- Dependencia del preprocesado: las metricas se han obtenido con entrada con estirado de contraste y decodificacion greedy; cambios de normalizacion o de decodificador pueden degradar aun mas el resultado.
- Sesgo de escritor: entrenado con solo 11 escritores, la generalizacion a otras manos o estilos es limitada.
- Idiomas no declarados: la model card no indica conjuntos de caracteres ni idiomas soportados; no se garantiza cobertura de alfabetos concretos.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el autor no documenta las condiciones de los datos de entrenamiento subyacentes (HHD/HHD Option-B); conviene revisar las condiciones del dataset antes de usos derivados.
- Repositorio de 0,0 GB y 0 descargas/0 likes: no hay evidencia de validacion comunitaria ni de mantenimiento.
- No disponibilidad de cuantizaciones oficiales, configuracion de despliegue ni benchmarks comparativos; los datos de arquitectura provienen de la model card y de los metadatos del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-fixed70-s43
- Dataset referenciado en la model card: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Archivos mencionados en la model card: `model.safetensors`, `results.json`, `test_predictions.tsv`, logs de entrenamiento y `exp42_pinkas/pinkas_augment.py` (sin URL directa en la informacion proporcionada)
- Otros enlaces (paper, blog, repositorio de codigo, demo): no disponibles
