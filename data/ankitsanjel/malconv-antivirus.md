# AnkitSanjel/malconv-antivirus

## Resumen

MalConv Antivirus es una implementación en PyTorch del clasificador MalConv descrito por Raff et al. (2018) en el artículo "Malware Detection by Eating a Whole EXE". El modelo lee los bytes en bruto de un fichero ejecutable de Windows (PE, con extensiones `.exe` o `.dll`) y lo clasifica como malware o benigno, sin necesidad de extraer características manualmente ni de desempaquetar el binario. Lo desarrolla AnkitSanjel como proyecto de mitad de curso de la asignatura CSIS 582, y se publica con licencia MIT junto con los pesos entrenados, un manifiesto de hashes SHA-256 del conjunto de datos y una aplicación web Gradio para probarlo arrastrando un fichero.

Se trata de un modelo muy pequeno (1.042.953 parámetros entrenables) y de una arquitectura convolucional de una sola capa sobre embeddings de bytes, con una longitud máxima de entrada de 1 MB (1.048.576 bytes). No es un modelo de lenguaje: es un clasificador binario de seguridad. Su relevancia es didáctica y de referencia: muestra cómo un detector estático basado en bytes crudos puede alcanzar un ROC AUC de 0,9962 en un conjunto de prueba de 1.491 ficheros, y sirve como punto de partida reproducible para quien quiera experimentar con detección de malware mediante aprendizaje profundo.

El repositorio ocupa 0,0 GB y no incluye muestras de malware, solo código, el manifiesto de hashes y los pesos. El autor advierte de que el conjunto de datos original contiene malware vivo de Windows y que solo debe reconstruirse en Linux (por ejemplo, en Google Colab o una máquina virtual sin Wine). El modelo se publicó el 9 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MalConv: embedding de bytes + Conv1d con compuerta sigmoide (gated convolution) + max pooling global + capa densa |
| Parametros totales | 1.042.953 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.048.576 bytes (1 MB) de entrada máxima; truncado o rellenado con padding |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` como `state_dict` de PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (clasificador de bytes, no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`model/model.pt`) + `model/config.json` con umbral y `max_len` |

## Arquitectura y entrenamiento

La arquitectura sigue la sección 4 del artículo de Raff et al. (2018). Cada byte de entrada `b` se mapea al token `b + 1` (el 0 se reserva para padding), de modo que el vocabulario tiene 257 símbolos y la dimensión de embedding es 8. Sobre esa secuencia se aplican dos convoluciones 1D paralelas de 128 filtros con kernel 500 y stride 500; una de ellas pasa por una sigmoide que actúa como compuerta de la otra. Después se aplica un max pooling global sobre toda la secuencia, una capa totalmente conectada de 128 unidades con ReLU y una salida de un único logit que, tras la sigmoide, da la probabilidad de malware.

El entrenamiento usa `BCEWithLogitsLoss` con `pos_weight = n_benign / n_malware ≈ 0,108` para compensar el desequilibrio de clases, optimizador Adam con lr = 1e-3, tamaño de lote 16 y 5 épocas, seleccionando la mejor época por AUC de validación. Se ejecutó en Google Colab con una NVIDIA T4, a unos 3,5 minutos por época. El conjunto de datos es DikeDataset, descargado en un commit fijado (unos 2,4 GB), verificado por SHA-256 contra `dataset/manifest.csv` y dividido en 9.940 ficheros en `data/{train,val,test}/{benign,malware}/`. El umbral de decisión se fijó en 0,9565 sobre el conjunto de validación para mantener la tasa de falsos positivos en el 1 % o menos. No se menciona RLHF, DPO ni ninguna técnica de ajuste fino posterior; es un entrenamiento supervisado directo.

## Capacidades

- Clasificación binaria estática de ficheros PE de Windows (`.exe` y `.dll`) como malware o benigno a partir de sus bytes en bruto.
- Detección sin desempaquetado ni extracción manual de características: el modelo consume el binario tal cual, truncado o rellenado a 1 MB.
- Salida de una probabilidad de malware calibrada mediante un umbral fijado en validación (0,9565).
- Aplicación web Gradio para arrastrar y soltar un fichero y obtener veredicto y probabilidad; rechaza ficheros vacíos o que no sean PE.
- Procesamiento en memoria: los ficheros subidos solo se leen como bytes y nunca se guardan en disco ni se ejecutan.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni capacidades multilingües; no es un modelo generativo.

## Casos de uso

- Triaje rápido de ficheros sospechosos: dado un ejecutable recibido por correo o descarga, el modelo devuelve en una sola pasada una probabilidad de malware que permite priorizar la inspección manual. Es adecuado por su bajo coste computacional (1M de parámetros) y su AUC de 0,9962 en el conjunto de prueba.
- Filtro previo en una pasarela de correo o de descargas: integrado como paso anterior a un antivirus basado en firmas, puede marcar binarios desconocidos que las firmas no reconocen, ya que aprende patrones de bytes y no depende de hashes conocidos.
- Análisis en entornos aislados de muestras de malware: el modelo clasifica binarios sin ejecutarlos, lo que encaja en flujos de laboratorio donde no se quiere lanzar el ejecutable; el autor insiste en construir el conjunto de datos solo en Linux sin Wine.
- Docencia y experimentación en seguridad: al ser una implementación fiel y pequena del artículo original, sirve para que estudiantes reproduzcan el pipeline completo (descarga, verificación SHA-256, partición, entrenamiento y evaluación) en una T4 de Colab en menos de 20 minutos.
- Comparación de baselines: el repositorio incluye un Random Forest sobre histograma de bytes, entropía y tamaño, lo que permite contrastar un enfoque clásico con el aprendizaje profundo sobre el mismo conjunto de datos.
- Demostración interactiva para equipos de seguridad: la aplicación Gradio permite que analistas no técnicos prueben el modelo con ficheros concretos y vean la probabilidad asociada, sin necesidad de escribir código.
- Investigación sobre detección basada en bytes crudos: el modelo y los pesos publicados permiten estudiar la sensibilidad al truncado a 1 MB, al umbral de decisión o al desequilibrio de clases, y servir de punto de partida para variantes más profundas.

## Benchmarks y rendimiento

Conjunto de prueba: 1.491 ficheros (146 benignos, 1.345 de malware), evaluado una sola vez.

| Metrica | MalConv | Random Forest (baseline) |
|---|---|---|
| Accuracy | 0,9879 | no disponible |
| Balanced accuracy | 0,9841 | 0,9821 |
| ROC AUC | 0,9962 | 0,9995 |
| Precision (malware) | 0,9977 | no disponible |
| Recall (malware) | 0,9888 | no disponible |
| F1 (malware) | 0,9933 | no disponible |
| Falsos positivos | 3 | 5 |
| Falsos negativos | 15 | 2 |

Matriz de confusión de MalConv (filas = real, columnas = predicho):

| | Benigno | Malware |
|---|---|---|
| **Benigno** | 143 | 3 |
| **Malware** | 15 | 1.330 |

El autor senala que, en este conjunto de datos, el baseline de Random Forest rinde de forma parecida a MalConv (AUC 0,9995 frente a 0,9962), y remite a los cuadernos para la discusión. No se han publicado resultados en otros conjuntos ni comparaciones con modelos de la literatura más allá de esta.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,04 M de parámetros y una entrada de 1 MB, el modelo cabe holgadamente en cualquier GPU con 2 GB o más. No se publican cifras oficiales de VRAM.
- GPU recomendadas: NVIDIA T4 (la usada en el entrenamiento, unos 3,5 minutos por época), así como A100, H100 o RTX 4090 para inferencia por lotes; cualquier GPU consumer reciente es suficiente.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 2 GB de VRAM (GTX 1050, RTX 3050, etc.); también puede ejecutarse en CPU, aunque con mayor latencia por el tamaño de la entrada.
- Opciones de despliegue: la aplicación Gradio incluida (`app/app.py`), PyTorch nativo cargando `model/model.pt`, o exportación a TorchScript/ONNX para servir en producción; no se proporcionan configuraciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el coste dominante es la convolución sobre secuencias de hasta 1 MB, no el número de parámetros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MalConv (este repositorio) | 1.042.953 | 1 MB de bytes | 0,9962 | MIT | Pesos y código en Hugging Face |
| MalConv original (Raff et al., 2018) | no disponible en la información | 2 MB de bytes (según el artículo) | no disponible en la información | no disponible | Código de referencia de los autores |
| Random Forest sobre histograma de bytes (baseline del propio repo) | no aplica | 256 bins + entropía + tamaño | 0,9995 | MIT (incluido en el repo) | Incluido en los cuadernos del repositorio |
| Malware detection con transformers (p. ej. MalBERT) | no disponible | no disponible | no disponible | no disponible | No disponible en la información proporcionada |

La comparación se limita a lo que el autor documenta; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Todos los datos provienen de una única fuente (DikeDataset) y solo hay 970 ficheros benignos en total, de modo que la tasa de falsos positivos se estima con apenas 146 ficheros benignos de prueba; el rendimiento sobre software distinto al de DikeDataset no está garantizado.
- Riesgo de falsos positivos en producción: aunque el umbral se eligió para mantener la tasa de falsos positivos en el 1 % o menos, bloquear software legítimo erosiona la confianza del usuario; conviene revisar el umbral según el contexto.
- El modelo solo procesa ficheros PE de Windows (`.exe`, `.dll`); no cubre otros formatos (ELF, Mach-O, scripts, documentos) ni malware que no sea un PE.
- Truncado a 1 MB: los binarios mayores se recortan, por lo que la información situada más allá de ese límite no se considera.
- Detección estática únicamente: es vulnerable a ofuscación, empaquetado y polimorfismo, que alteran los bytes sin cambiar el comportamiento; el modelo puede fallar ante muestras evasivas.
- El conjunto de datos contiene malware vivo de Windows; debe reconstruirse solo en Linux (Colab, máquina de laboratorio o VM sin Wine) y nunca ejecutar las muestras.
- Sesgos conocidos: no se documentan análisis de sesgo más allá del desequilibrio de clases, corregido con `pos_weight`; la distribución de benignos es reducida y poco diversa.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el modelo se publica como proyecto académico, no como producto de seguridad.
- No hay versiones cuantizadas ni formatos GGUF/ONNX publicados, lo que limita el despliegue en entornos sin PyTorch.
- El repositorio no registra descargas ni validación externa; la evaluación es la del propio autor y no ha sido replicada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnkitSanjel/malconv-antivirus
- Artículo de referencia (Raff et al., 2018): https://arxiv.org/abs/1710.09435
- DikeDataset: https://github.com/iosifache/DikeDataset
