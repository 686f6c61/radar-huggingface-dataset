# JoshPola96/racism-detection-hybrid

## Resumen

Racism Detection Hybrid (BERT + CNN-BiLSTM) es un clasificador binario de texto en inglés que estima la probabilidad de que un tuit contenga contenido racista. Lo desarrolla JoshPola96 como parte de su tesis de máster en Letterkenny Institute of Technology (actualmente ATU, 2021), corregido y reentrenado en 2026. El modelo combina una rama textual con BERT-large congelado (salida a 64 tokens), capas CNN y BiLSTM, y una rama de 25 características numéricas del tuit (sentimiento, estilo, longitud) fusionadas mediante capas densas.

Es relevante como ejemplo reproducible de arquitectura híbrida para detección de discurso de odio, con código abierto, umbral de decisión calibrado (0,879) y evaluación honesta sobre un conjunto de test de 3.383 tuits. No es un modelo generativo ni un LLM: es un pipeline de clasificación supervisada pensado para investigación, no para moderación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: BERT-large uncased congelado (salida a 64 tokens) + CNN + BiLSTM + rama densa de 25 características numéricas |
| Parametros totales | No disponible (los pesos entrenados tras BERT ocupan 4,7 MB; BERT-large congelado, 1,3 GB, no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (secuencia de salida de BERT usada por CNN y BiLSTM) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (código y capas entrenadas; los tuits de entrenamiento no se distribuyen) |
| Formato de pesos | Keras 2 (`hybrid.keras`), scaler de scikit-learn (`feature_scaler.pkl`), umbral en `hybrid.json` |

## Arquitectura y entrenamiento

El modelo tiene dos ramas. La rama textual toma BERT-large uncased desde TensorFlow Hub en modo congelado y utiliza su `sequence_output` truncado a 64 tokens, que alimenta capas CNN y BiLSTM. La rama de características procesa 25 variables numéricas del tuit (sentimiento, estilo, longitud) escaladas por cuantiles y pasa por dos capas densas de 256 unidades. Las representaciones ocultas de ambas ramas se fusionan y producen la probabilidad final de racismo, con umbral de decisión de 0,879 elegido sobre el conjunto de validación.

Los datos de entrenamiento son tuits en inglés anotados por Waseem y Hovy (2016), complementados con tuits no racistas de un segundo archivo público de Kaggle. Se usó una única partición estratificada con semilla fija para todos los modelos comparados. No se menciona RLHF, DPO ni ajuste fino de BERT; el entrenamiento se limita a las capas posteriores a BERT y a la rama de características.

## Capacidades

- Clasificación binaria de texto en inglés: devuelve probabilidad de racismo y etiqueta `racist` si supera 0,879.
- Procesamiento de tuits con limpieza previa y extracción automática de 25 características (sentimiento, estilo, longitud) mediante `predict.py`.
- Integración con ecosistema TensorFlow/Keras y TensorFlow Hub.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación académica en detección de discurso de odio: reproducible con notebook y código público para comparar arquitecturas híbridas frente a BERT ajustado o TF-IDF + regresión logística.
- Evaluación de pipelines de clasificación de texto: sirve como baseline con métricas publicadas (PR-AUC 0,817; F1 0,777; recall 0,824) sobre un test fijo de 3.383 tuits.
- Docencia en NLP: ejemplo didáctico de fusión de ramas textuales y numéricas con BERT congelado, útil en cursos de deep learning.
- Análisis exploratorio de conjuntos de tuits: clasificación por lotes de un corpus en inglés para estudiar prevalencia de contenido racista en muestras controladas.
- Desarrollo de datasets derivados: el autor propone HateAtlas como base más amplia para reentrenar el modelo y cubrir grupos distintos al de la muestra original.
- Prototipado de sistemas de alerta temprana en entornos de investigación: con umbral ajustable, permite calibrar precisión/recall según el estudio, siempre fuera de producción.

## Benchmarks y rendimiento

Evaluación sobre 3.383 tuits de test (289 racistas), puntuada una sola vez tras fijar todas las decisiones en validación:

| Modelo | PR-AUC (IC 95 %) | F1 | Recall |
|---|---|---|---|
| Este híbrido | 0,817 (0,769–0,861) | 0,777 | 0,824 |
| BERT ajustado solo (rama textual) | 0,805 (0,754–0,849) | 0,766 | 0,820 |
| TF-IDF + regresión logística | 0,776 (0,728–0,818) | 0,717 | 0,727 |

El azar puntúa 0,085 en PR-AUC. El autor indica que una prueba pareada no separa estadísticamente los tres modelos; el techo lo marcan los datos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. BERT-large congelado ocupa 1,3 GB en pesos; el repo solo contiene 4,7 MB de capas entrenadas.
- GPU recomendadas: no especificadas. El autor señala que BERT-large es unas 50 veces más lento en CPU que en GPU.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 4 GB o más de VRAM para inferencia de BERT-large en fp32, aunque no hay cifras publicadas.
- Despliegue: TensorFlow, `tf-keras`, `tensorflow-hub` y `tensorflow-text`; también requiere `ekphrasis`, `emoji`, `textstat` y `vaderSentiment` para el preprocesado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo la indicación cualitativa de que en CPU es viable para pocas frases.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PR-AUC / F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Racism Detection Hybrid | BERT-large congelado + capas propias (4,7 MB entrenados) | 64 tokens | 0,817 / 0,777 | MIT | Hugging Face (repo de 0,0 GB + descarga de BERT-large) |
| BERT ajustado (rama textual del mismo trabajo) | BERT-large | 64 tokens | 0,805 / 0,766 | No disponible | No disponible como artefacto separado |
| TF-IDF + regresión logística | No aplica | No aplica | 0,776 / 0,717 | No disponible | No disponible |

No se han identificado otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de muestra: los tuits racistas de entrenamiento fueron escritos por nueve personas, mayoritariamente sobre islam; el modelo falla en la mayoría de racismos dirigidos a otros grupos.
- Rendimiento inferior en tuits de autores nuevos no vistos en entrenamiento.
- Riesgo de falsos positivos y negativos derivado del umbral fijo de 0,879 y de la limitación de contexto a 64 tokens.
- Solo inglés; no cubre otros idiomas ni variantes dialectales.
- Licencia MIT para código y capas entrenadas, pero los tuits de entrenamiento quedan sujetos a los términos de sus fuentes y no se distribuyen.
- No apto para moderación de personas en producción; el autor lo restringe a investigación sobre detección de discurso de odio.
- Dependencia de versiones concretas de TensorFlow, `tf-keras`, `tensorflow-hub` y `tensorflow-text`; scikit-learn emite avisos de versión al cargar el scaler guardado con 1.9.1.
- Repo con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento comunitario conocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoshPola96/racism-detection-hybrid
- Código y memoria: https://github.com/JoshPola96/dissertation-racism-detection-bert-cnn-bilstm
- Notebook de entrenamiento en Kaggle: https://www.kaggle.com/code/joshpeter96/racism-detection-in-tweets-bert-vs-cnn-bilstm
- Dataset HateAtlas: https://huggingface.co/datasets/JoshPola96/HateAtlas
