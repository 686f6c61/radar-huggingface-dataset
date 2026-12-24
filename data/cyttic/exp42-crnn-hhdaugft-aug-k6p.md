# cyttic/exp42-crnn-hhdaugft-aug-k6p

## Resumen

`exp42-crnn-hhdaugft-aug-k6p` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC. Lo publica el usuario `cyttic` dentro de una serie de experimentos denominada "Pinkas pilot (exp42)", y corresponde a la ejecución `crnn_k6p_hhdaugft_aug_s42` con semilla 42. El modelo se obtiene por ajuste fino (*finetune*) del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` sobre 136 líneas manuscritas reales procedentes de 6 páginas del conjunto Pinkas.

El propósito concreto es transcribir texto manuscrito de documentos históricos del corpus Pinkas, un conjunto de manuscritos anotados a nivel de línea publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019). El modelo incorpora aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, lo que es relevante porque los conjuntos de HTR históricos suelen tener muy pocas líneas anotadas y el ajuste fino sobre un pequeño subconjunto exige regularización agresiva.

Con 5.329.926 parámetros y un repositorio prácticamente vacío en tamaño de descarga (`0.0 GB` reportado por el Hub), el modelo es un artefacto de investigación pequeño y experimental, sin uso en producción y con licencia no comercial. Su interés radica en documentar el efecto de la aumentación sobre un ajuste fino limitado, no en ofrecer un lector genérico de manuscritos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico CRNN: una pila de capas convolucionales que extrae características de la imagen de línea, seguida de una componente recurrente que modela la secuencia temporal y una cabeza de salida entrenada con pérdida CTC. La decodificación utilizada en la evaluación es *greedy* (sin búsqueda de haz), tal como se indica en la model card. No se detallan en la información disponible el número de capas convolucionales, el tipo de capa recurrente (LSTM o GRU), la dimensión oculta ni la alfabetización objetivo.

El entrenamiento consistió en un ajuste fino del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 42 sobre 136 líneas reales del corpus Pinkas extraídas de 6 páginas del conjunto de adaptación. Se activó aumentación de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`; los conjuntos de desarrollo evaluados son 3 páginas (108 líneas) con estirado de contraste (*contrast-stretched*) y decodificación greedy. No se informa de número de épocas, tasa de aprendizaje, optimizador ni de uso de RLHF o DPO, que no aplican a una tarea de reconocimiento con CTC.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes de documentos históricos del corpus Pinkas.
- Salida de secuencia de caracteres mediante decodificación CTC greedy.
- Aumentación de datos incorporada al proceso de entrenamiento (no como capacidad de inferencia).
- No consta soporte de *tool calling*, *function calling*, agentes ni razonamiento multi-paso.
- No consta capacidad multilingüe declarada; el Hub no lista idiomas.
- No consta modo de razonamiento (*thinking*) ni capacidades de visión general más allá de la lectura de texto en imagen.
- No consta generación de texto libre, código ni matemáticas.

## Casos de uso

- Transcripción de líneas manuscritas del corpus Pinkas: el modelo se aplicaría sobre recortes de línea de páginas Pinkas para obtener una secuencia de caracteres mediante CTC greedy, aprovechando que el ajuste se ha hecho específicamente sobre ese estilo de escritura.
- Reproducción de experimentos de HTR con pocos datos: sirve como referencia de partida (semilla 42, 136 líneas, aumentación activa) para comparar el efecto de la aumentación frente a otros ajustes finos sobre el mismo checkpoint base.
- Evaluación de pipelines de preprocesado: dado que la evaluación usa estirado de contraste, el modelo es un banco de pruebas para medir cómo afectan transformaciones de imagen a la tasa de error de carácter.
- Estudio de degradación con vocabulario reducido: con CER 0.1657 y WER 0.5138 en desarrollo, es útil para analizar la brecha entre error de carácter y error de palabra en modelos pequeños con datos escasos.
- Prototipado de digitalización de archivos históricos en entornos de investigación: se puede integrar como etapa de lectura en un pipeline que segmente líneas y postprocese las salidas, siempre en ámbito no comercial.
- Análisis de sensibilidad a semilla y tamaño de conjunto de adaptación: al estar identificada la semilla (42) y el número de páginas (6), el artefacto permite estudiar la varianza entre ejecuciones del mismo experimento.
- Documentación de resultados experimentales: los ficheros `results.json` y `dev_predictions.tsv` permiten auditar predicciones línea a línea frente a las métricas agregadas.

## Benchmarks y rendimiento

Métricas publicadas por el autor en el conjunto de desarrollo (3 páginas, 108 líneas, estirado de contraste, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0.1657 |
| WER (word error rate) | 0.5138 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a una tarea de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,33 M de parámetros el peso en fp32 sería de aproximadamente 21 MB, por lo que es previsible que quepa en cualquier GPU consumer, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí, por tamaño de parámetros; no confirmado en documentación.
- Opciones de despliegue: no disponible; el repositorio solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, sin configuraciones de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-hhdaugft-aug-k6p | 5.329.926 | no disponible | CC BY-NC-SA 4.0 | CER 0.1657 / WER 0.5138 en dev Pinkas | Hub, 0 descargas |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no disponible | no disponible | no disponible (checkpoint base del finetune) | Hub |
| Otros modelos CRNN-CTC para HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del checkpoint base citado por el autor.

## Limitaciones y advertencias

- Entrenado con solo 136 líneas reales de 6 páginas: riesgo alto de sobreajuste y de generalización pobre a otras manos, épocas o colecciones.
- WER de 0,5138 en desarrollo indica que aproximadamente una de cada dos palabras contiene algún error, lo que limita su uso fuera de investigación.
- Las métricas proceden de 3 páginas de desarrollo (108 líneas) con estirado de contraste y decodificación greedy; no hay conjunto de test independiente reportado.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- El corpus Pinkas subyacente tiene licencia CC BY 4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), con obligación de atribución.
- No se declaran idiomas soportados en el Hub, por lo que no se puede asumir cobertura multilingüe.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres propias de CTC con modelos pequeños y datos escasos.
- Modelo experimental sin pipeline declarado, sin descargas ni validación de terceros; no apto para producción.
- El tamaño del repositorio reportado es 0.0 GB, lo que puede indicar que el fichero de pesos no está correctamente subido o que el Hub no lo ha contabilizado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k6p
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información proporcionada.
