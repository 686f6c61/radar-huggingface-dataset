# alejandrog-alt/promoter-models

## Resumen

`alejandrog-alt/promoter-models` es un repositorio de modelos de clasificación binaria de secuencias de ADN humano para la detección de promotores. No se trata de un único modelo, sino de una colección de 38 configuraciones entrenadas por tres estudiantes (Alejandro Gómez, Dan Kerchner e Ilgaz Kuscu) en el marco del proyecto de clase "Tokenizers and Models for Human Promoter Detection" (DATS 6312, Universidad George Washington). Cada modelo recibe una secuencia de 300 nucleótidos (A, C, G, T) y predice si corresponde a un promotor.

Las arquitecturas empleadas abarcan desde regresión logística con características TF-IDF de k-mers hasta BiLSTM sobre caracteres individuales y ajuste fino de DNABERT-2 (117M parámetros), un transformer preentrenado específicamente para genómica. El mejor resultado reportado es un MCC de test de 0,880 con DNABERT-2 ajustado, seguido de un BiLSTM con MCC de 0,833 y una regresión logística sobre embeddings congelados de DNABERT-2 con MCC de 0,787.

El interés del repositorio es fundamentalmente educativo y metodológico: ilustra una comparativa sistemática entre enfoques clásicos y neuronales sobre el benchmark GUE (`prom_300_all`), e incluye una copia modificada de DNABERT-2 que funciona sin Triton, lo que permite ejecución en Windows y CPU. El repositorio ocupa 3,2 GB, principalmente por los pesos de los modelos DNABERT-2 y los embeddings cacheados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: regresión logística (TF-IDF de k-mers), BiLSTM, DNABERT-2 (transformer encoder) congelado + cabeza logística, y DNABERT-2 ajustado |
| Parametros totales | DNABERT-2 base: 117M; BiLSTM y regresión logística: no disponible (dependen de la configuración) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 300 nucleótidos (longitud fija de entrada) |
| Tipos de cuantizacion | no disponible (pesos en joblib y safetensors/PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrada no lingüística: secuencias de ADN) |
| Licencia | no disponible |
| Formato de pesos | joblib (modelos clásicos y BiLSTM), pesos PyTorch/Transformers para DNABERT-2, `.npz` para embeddings cacheados |

## Arquitectura y entrenamiento

El repositorio agrupa varias familias de modelos. La regresión logística se entrena sobre representaciones TF-IDF de 6-mers de la secuencia. El BiLSTM procesa la secuencia como caracteres individuales (cuatro tokens posibles) o mediante tokenizadores alternativos en la carpeta de Dan. Los modelos basados en DNABERT-2 emplean el encoder preentrenado de 117M parámetros: en la variante congelada se extraen embeddings y se entrena una regresión logística encima; en la variante ajustada se entrena el modelo completo con una tasa de aprendizaje de 3e-5 (Alejandro) o 2e-5 (Dan).

Los datos provienen de `prom_300_all`, parte del benchmark GUE del artículo de DNABERT-2, limpiados por el equipo. Cada configuración se seleccionó sobre el conjunto de desarrollo, y los resultados reportados corresponden a una única ejecución con semilla 0, no a una media sobre varias ejecuciones. No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la fuente citada. La innovación técnica destacable es la inclusión de `dnabert2_hf/`, una copia de DNABERT-2 que evita la dependencia de Triton y funciona en Windows y CPU.

## Capacidades

- Clasificación binaria de secuencias de ADN de 300 nucleótidos: promotor (1) o no promotor (0).
- Salida de probabilidad asociada a la predicción.
- Múltiples tokenizadores para el BiLSTM (caracteres individuales y alternativas incluidas en la carpeta de Dan).
- Extracción de embeddings de DNABERT-2 para uso como características en modelos posteriores (archivos `.npz` cacheados).
- Ejecución en CPU y Windows mediante la copia modificada de DNABERT-2.
- API de carga y predicción en Python (`load_alejandro_models`).
- Aplicación web de demostración en Streamlit.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Anotación preliminar de genomas: el modelo puede clasificar fragmentos de 300 nucleótidos como candidatos a promotor antes de una validación experimental, reduciendo el espacio de búsqueda en estudios de regulación génica.
- Docencia y formación en bioinformática: el repositorio sirve como ejemplo completo de comparación entre métodos clásicos (TF-IDF + regresión logística) y neuronales (BiLSTM, transformers) sobre el mismo conjunto de datos.
- Reproducción de experimentos del benchmark GUE: permite replicar la tarea `prom_300_all` con configuraciones documentadas y puntuaciones MCC de referencia.
- Extracción de embeddings genómicos: los embeddings de DNABERT-2 cacheados y la variante congelada permiten entrenar clasificadores ligeros sobre representaciones preentrenadas sin GPU.
- Prototipado rápido en entornos sin GPU: la copia de DNABERT-2 sin Triton y los modelos joblib permiten ejecutar inferencia en CPU y Windows para pruebas de concepto.
- Filtrado previo en pipelines de secuenciación: como paso de cribado barato antes de análisis más costosos, siempre que se valide sobre secuencias genómicas reales.

## Benchmarks y rendimiento

Resultados reportados por el autor (MCC, una ejecución con semilla 0):

| Modelo | MCC desarrollo | MCC test |
|---|---|---|
| DNABERT-2 ajustado (lr 3e-5) | 0,895 | 0,880 |
| BiLSTM, letras individuales (lr 5e-4) | 0,855 | 0,833 |
| DNABERT-2 congelado + regresión logística (C = 0,01) | 0,804 | 0,787 |
| Regresión logística, TF-IDF 6-mers (C = 0,01) | 0,787 | 0,760 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general, ya que el modelo no es un modelo de lenguaje. No se proporcionan comparaciones con modelos externos de detección de promotores.

## Requisitos de hardware

- VRAM estimada: los modelos de regresión logística y BiLSTM son ligeros y caben en CPU; DNABERT-2 ajustado (117M parámetros) requiere aproximadamente 0,5-1 GB en FP32 para inferencia, más memoria para el grafo de cómputo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para DNABERT-2; RTX 3060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; también funciona en CPU gracias a la copia sin Triton.
- Opciones de despliegue: scripts Python propios (`alejandro_models.py`), PyTorch + Transformers, joblib para los modelos clásicos, Streamlit para la demo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alejandrog-alt/promoter-models` | 117M (DNABERT-2) + modelos ligeros | 300 nt | Detección de promotores | no disponible | Hugging Face |
| DNABERT-2 (`zhihan1996/DNABERT-2-117M`) | 117M | 512 nt (configuración original) | Genómica general | no disponible en la información | Hugging Face |
| Nucleotide Transformer (InstaDeep) | 500M-2,5B | hasta 12 kb | Genómica general | no disponible en la información | Hugging Face |
| DNABERT original | 117M | 512 nt | Genómica general | no disponible en la información | Hugging Face |

La comparación se limita a modelos base de genómica; no se dispone de datos de rendimiento comparables en la misma tarea para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de construcción del dataset: la mayoría de los no promotores se generaron a partir de promotores reales con partes aleatorizadas, por lo que las métricas miden en parte "ADN real frente a ADN parcialmente aleatorio" y no discriminación en secuencias genómicas reales.
- Los modelos no se han evaluado sobre secuencias genómicas reales, lo que limita su validez en producción.
- Cada puntuación proviene de una única ejecución (semilla 0), sin media ni desviación sobre múltiples semillas.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Proyecto de clase sin mantenimiento documentado ni versionado formal; descargas y likes nulos en el momento de la consulta.
- Entrada restringida a secuencias de 300 nucleótidos; no admite longitudes variables.
- Sin soporte multilingüe, tool calling ni capacidades de agente; no es un modelo de lenguaje.
- Riesgo de sobreajuste al dataset limpiado por el propio equipo, sin validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/alejandrog-alt/promoter-models
- Modelo base DNABERT-2: https://huggingface.co/zhihan1996/DNABERT-2-117M
- Demo Streamlit: https://promoter-detector-group4.streamlit.app
- Código del proyecto: https://github.com/kerchner/Final-Project-Group4
