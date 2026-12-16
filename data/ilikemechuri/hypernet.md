# Ilikemechuri/hypernet

## Resumen

NWG-Net es un prototipo de hiperred desarrollado por el usuario Ilikemechuri y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje: se trata de una red condicionada por un conjunto de soporte (support set) que funciona como desnoisificador de pesos de una ResNet-50. Es decir, dado un conjunto de imágenes de soporte de 224x224 con sus etiquetas, un timestep escalar y una asignación de parámetros ruidosos de ResNet-50, predice el ruido correspondiente a cada tensor de parámetros.

La propuesta es relevante en el campo de los hiperredes y del metaaprendizaje aplicado a la generación de pesos: el repositorio incluye un bucle de entrenamiento que desenrolla una cadena inversa DDIM determinista y retropropaga la pérdida de clasificación a través de todos los pasos de desnoisificado, lo que permite optimizar la hiperred de extremo a extremo contra una ResNet-50 diferenciable. El repositorio ocupa 0,4 GB e incluye checkpoints de demostración y un pequeño conjunto de datos sintético.

El modelo está en una fase muy temprana de prototipo: no tiene pipeline declarado, no declara idiomas soportados, no registra descargas ni likes, y su model card describe únicamente experimentos de demostración sobre tareas sintéticas. No debe confundirse con un modelo generativo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred de desnoisificado de pesos condicionada por dataset, con encoder de conjunto de soporte, latentes por etapa y atención sobre tokens de contexto; cadena inversa DDIM determinista |
| Parametros totales | No disponible (el repositorio pesa 0,4 GB, pero no se desglosa el número de parámetros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica como ventana de tokens de lenguaje; el contexto lo forman `34 * N` tokens para un conjunto de soporte de N muestras (CLS, token de etiqueta y 32 tokens de lectura aprendidos por muestra por defecto) |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en formato PyTorch `.pt`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`); código Python en el repositorio |

Parámetros internos relevantes del prototipo:

| Componente | Valor por defecto |
|---|---|
| Dimensión latente | 256 |
| Tamaño de chunk escalar | 4096 |
| Cuello de botella por chunk | rango 64 |
| Tokens de lectura por muestra | 32 (configurable a 8 con `--image-tokens 8`) |
| Tokens de contexto totales | `34 * N` (o `10 * N` con 8 lecturas) |
| Pasos de difusión | 10 por defecto (`--diffusion-steps`) |
| Tamaño de imagen de entrada | 224x224 RGB |

## Arquitectura y entrenamiento

NWG-Net es una hiperred que condiciona la predicción de ruido sobre los parámetros entrenables de una ResNet-50 a partir de un conjunto de soporte. La entrada la componen un conjunto de imágenes RGB de 224x224 con etiquetas enteras, un timestep escalar y un diccionario de parámetros ruidosos de ResNet-50; la salida es un diccionario con los mismos nombres de parámetros y tensores de ruido de formas coincidentes. Las estadísticas de ejecución de BatchNorm se tratan como buffers y quedan excluidas de la entrada y la salida de difusión.

El encoder de dataset conserva la salida CLS, la salida del token de etiqueta y 32 tokens de lectura aprendidos por muestra, lo que da `34 * N` tokens de contexto. Los latentes de cada etapa atienden directamente a esos tokens, preservando el contexto a nivel de muestra a cambio de un coste de memoria y atención que crece con el tamaño del conjunto de soporte. El modelo usa un latente de 256 dimensiones, chunks de 4096 escalares y un cuello de botella de rango 64 por chunk; se puede reducir `dim` o fijar `hierarchy_depth=1` para obtener una versión más pequeña.

El entrenamiento de demostración (`train_reward_demo.py`) desenrolla una cadena inversa DDIM determinista de 10 pasos y retropropaga la pérdida de entropía cruzada a través de toda la cadena, equivalente a maximizar la recompensa `-CE`. Cada actualización del optimizador promedia gradientes de 16 microrrondas por defecto; cada microrronda se condiciona a las 500 muestras del conjunto sintético y elige un nuevo lote de clasificación de 50 ejemplos. Se aplica un escalado de ruido por tensor para tener en cuenta las distintas magnitudes de los parámetros de ResNet-50. El repositorio incluye dos checkpoints: `checkpoints/nwg_reward_demo.pt` (100 actualizaciones con acumulación de 16 rondas) y `checkpoints/nwg_reward_t10_recursive_1step.pt` (una actualización tras una cadena DDIM T=10 diferenciable con acumulación de gradiente 1).

## Capacidades

- Predicción de ruido sobre los parámetros entrenables de una ResNet-50 condicionada por un conjunto de soporte de imágenes y etiquetas.
- Desnoisificado de pesos en una cadena inversa DDIM determinista de 10 pasos.
- Entrenamiento de extremo a extremo a través de una ResNet-50 diferenciable, con pérdida de clasificación propagada por todos los pasos de desnoisificado.
- Condicionamiento por dataset con atención directa de los latentes de etapa sobre los tokens de contexto del conjunto de soporte.
- Configuración de tamaño reducido mediante `--image-tokens 8`, `dim` menor o `hierarchy_depth=1`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, soporte de agentes ni capacidades multilingües: no es un modelo de lenguaje.
- El repositorio incluye además un autoencoder de tokens independiente (`token_autoencoder.py`) con transformada de Fourier global sobre 8192 posiciones de token y latente `[64, 64, 64]`, entrenado sobre secuencias aleatorias de un vocabulario de 50 257 tokens.

## Casos de uso

- Investigación en hiperredes para generación de pesos: NWG-Net sirve como banco de pruebas para estudiar si una red condicionada por dataset puede predecir ruido de pesos de forma útil, usando el conjunto sintético de 500 imágenes como caso controlado.
- Metaaprendizaje de clasificadores: el flujo de entrenamiento desenrolla la cadena DDIM y optimiza la hiperred contra la pérdida de clasificación de una ResNet-50, lo que permite experimentar con metaobjetivos diferenciables sin entrenar la red base desde cero.
- Estudio de inicializaciones condicionadas por tarea: dado un conjunto de soporte pequeño, la hiperred puede generar pesos iniciales específicos del dataset para una ResNet-50, un escenario útil para few-shot learning y adaptación rápida.
- Experimentación con difusión en el espacio de parámetros: el prototipo permite comparar cadenas DDIM deterministas de distinta longitud (por ejemplo T=10) y medir el efecto en la precisión de la red resultante.
- Autoencoder de tokens como utilidad auxiliar: el script `token_autoencoder.py` sirve para probar compresión de secuencias de 512 tokens con mezcla global mediante Fourier, útil en experimentos de tokenización y reconstrucción.
- Reproducción de diagnósticos de entrenamiento de ResNet-50: las comprobaciones incluidas (entrenar solo `conv1`, `layer4`, `fc` o todos los parámetros con BatchNorm o LayerNorm) permiten validar pipelines de entrenamiento y normalización sobre la misma tarea sintética.
- Docencia y divulgación: el repositorio es un ejemplo autocontenido de hiperred condicionada por dataset con código ejecutable, checkpoints y dataset sintético, adecuado para explicar difusión en espacios de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card incluye únicamente comprobaciones de precisión de entrenamiento de una ResNet-50 inicializada aleatoriamente sobre el conjunto sintético de 500 imágenes, entrenada 10 épocas con AdamW y tasa de aprendizaje `1e-3`:

| Parametros entrenables | Normalizacion | Batch size | Precision final de entrenamiento |
|---|---|---:|---:|
| `conv1` | BatchNorm en modo eval | 32 | 10,2 % |
| `conv1` | LayerNorm | 32 | 10,0 % |
| `layer4` (ResNet `conv5_x`) | LayerNorm | 32 | 11,4 % |
| `fc` | LayerNorm | 32 | 10,0 % |
| Todos los parametros de ResNet-50 | LayerNorm | 16 | 11,4 % |

La ejecución con solo `fc` alcanzó un 12,2 % de precisión de entrenamiento en la época 8 y terminó en un 10,0 %. La etiqueta de la tarea se calcula como el bucket de píxeles módulo 10 con más unos, por lo que depende de posiciones de píxel muy finas; la tabla recoge precisión de entrenamiento en esta configuración de diagnóstico. No se proporcionan métricas de la hiperred NWG-Net frente a la línea base de ResNet con pesos ruidosos aleatorios, más allá de que el script `generate_sparse_demo.py` mide esa línea base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,4 GB y el prototipo usa un latente de 256 dimensiones con chunks de 4096 escalares; el coste de memoria de atención crece con el tamaño del conjunto de soporte (`34 * N` tokens de contexto).
- GPU recomendadas: no disponibles. El script del autoencoder de tokens admite `--device cuda`, lo que indica que se ha ejecutado en GPU, pero no se especifica el modelo.
- Cabe en GPU de consumo: no disponible; no se indica si se ha probado en tarjetas como RTX 4090.
- Opciones de despliegue: no aplica un servidor de inferencia estándar (vLLM, TGI, llama.cpp u Ollama no son relevantes). La ejecución es mediante scripts Python del repositorio (`generate_sparse_demo.py`, `train_reward_demo.py`, `token_autoencoder.py`) con checkpoints `.pt` de PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de hiperredes condicionadas por dataset para desnoisificado de pesos de ResNet-50, ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un prototipo de investigación: no tiene pipeline declarado, no declara idiomas y no registra descargas ni likes; no está pensado para uso en producción.
- Las tareas incluidas son sintéticas (500 imágenes de 224x224 con 5018 unos colocados aleatoriamente y etiqueta por bucket de píxeles módulo 10), con precisión de entrenamiento en torno al 10-12 %, cercana al azar para 10 clases; no hay evidencia de rendimiento en datos reales.
- El coste de memoria y de atención crece linealmente con el tamaño del conjunto de soporte, lo que limita el número de muestras de contexto manejables.
- Las estadísticas de ejecución de BatchNorm se excluyen de la entrada y la salida de difusión, lo que restringe el conjunto de parámetros que la hiperred puede predecir.
- El proceso de reanudación de 1000 actualizaciones se terminó y sus actualizaciones no guardadas no están en ninguno de los checkpoints incluidos.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe porque el modelo no genera texto.
- La licencia Apache 2.0 permite uso comercial, pero el estado de prototipo y la ausencia de evaluaciones hacen desaconsejable su uso fuera de experimentación.
- El autoencoder de tokens incluido se entrenó sobre secuencias aleatorias de token IDs, no sobre texto real, por lo que su utilidad fuera de ese entorno de prueba no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/Ilikemechuri/hypernet
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
