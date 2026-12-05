# iaac-maai/2627-t1-aim1-g05-quiet-bright-apartment-autoencoder

## Resumen

El modelo `iaac-maai/2627-t1-aim1-g05-quiet-bright-apartment-autoencoder` es un autoencoder denso desarrollado por el equipo 5 (Breno Sader, Diego Alpizar, Sindhuja Davuluri, Soumyajyoti Datta) para el curso AI Methods I del programa MaAI del IAAC (Instituto de Arquitectura Avanzada de Cataluña) durante el curso 2026/27. No es un modelo de lenguaje: es un detector de anomalías sobre datos tabulares de viviendas residenciales suizas, entrenado para identificar combinaciones inusuales de características de apartamentos (ruido, soleamiento, vistas y distribución) y para generar una huella numérica compacta que permite búsquedas de similitud entre viviendas.

El modelo parte de 26.248 apartamentos residenciales del dataset Swiss Dwellings v3.0.0 (Archilyse AG, Zenodo DOI 10.5281/zenodo.7788422) clasificados como "normales" mediante reglas de ruido. La entrada es un vector de 24 características agregadas a nivel de vivienda (8 de ruido, 6 de sol, 5 de vistas, 5 de distribución), que se comprime a una huella latente de 8 dimensiones y se reconstruye. La puntuación de anomalía es el error cuadrático medio de reconstrucción sobre las características estandarizadas, con un umbral fijado en 0,179895 (percentil 95 de los errores de validación sobre apartamentos normales).

Su relevancia es acotada pero concreta: ofrece una herramienta ligera y desplegable vía ONNX (sin dependencia de PyTorch en inferencia) para el análisis del entorno construido, la detección de perfiles atípicos de vivienda y la búsqueda de "gemelos" arquitectónicos por similitud en el espacio latente. El repositorio pesa 0,0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica que es un artefacto académico recién publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder denso (MLP): 24 → 64 → 32 → 8 (latente) → 32 → 64 → 24 |
| Parametros totales | no disponible (no se indica el recuento en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (exportado en ONNX float32; se proporciona también state dict de PyTorch) |
| Idiomas soportados | no aplica (modelo numérico, sin procesamiento de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`anomaly_ae.onnx`) y state dict de PyTorch |

## Arquitectura y entrenamiento

El modelo es un autoencoder denso simétrico con cuello de botella de 8 dimensiones. La capa de entrada recibe 24 características agregadas de vivienda, que se proyectan a 64 y 32 neuronas en el codificador, se comprimen a la huella latente de 8 números y se expanden de nuevo a 32, 64 y 24 en el decodificador. La salida incluye dos tensores: `reconstruction` (24 valores reconstruidos) y `latent` (la huella de 8 dimensiones). El preprocesado es obligatorio: las características deben estandarizarse con la media y la escala guardadas en `anomaly_ae_config.json` mediante `(valor - media) / escala`, y deben respetar el orden exacto de `feature_names` sin valores faltantes ni no finitos.

El entrenamiento se realizó sobre 26.248 apartamentos residenciales del dataset Swiss Dwellings v3.0.0, previamente agregados desde registros de habitaciones a 44.195 viviendas completas con al menos dos registros de área, y filtrados con reglas de ruido para quedarse solo con perfiles "normales". La model card menciona tres configuraciones de autoencoder comparadas mediante curvas de pérdida de entrenamiento y validación, aunque no detalla hiperparámetros, número de épocas, función de pérdida exacta ni si hubo regularización. Las etiquetas de anomalía empleadas en la evaluación provienen de reglas de ruido y, según el propio autor, no son ground truth verificado de forma independiente.

## Capacidades

- Detección de anomalías en perfiles de vivienda: calcula un error de reconstrucción (MSE sobre características estandarizadas) y lo compara con el umbral 0,179895 para emitir una bandera de anomalía.
- Generación de huellas numéricas: produce un vector latente de 8 dimensiones que actúa como fingerprint compacto de cada apartamento.
- Búsqueda de similitud ("twin finder"): permite comparar la huella de una vivienda consulta contra un catálogo de referencia para encontrar apartamentos similares.
- Descomposición del error por características: la diferencia entre entrada y reconstrucción puede analizarse por dominio (ruido, sol, vistas, distribución) para explicar qué rasgo dispara la anomalía.
- Inferencia ligera en CPU: el modelo ONNX se ejecuta con `onnxruntime` y el proveedor `CPUExecutionProvider`, sin necesidad de GPU ni del dataset original.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; es un modelo puramente numérico y tabular.

## Casos de uso

- Detección de viviendas atípicas en catálogos inmobiliarios: puntuar cada apartamento con el error de reconstrucción y marcar como anomalía aquellos que superan 0,179895, útil para revisar fichas con combinaciones raras de ruido, soleamiento o distribución antes de publicarlas.
- Búsqueda de "gemelos" arquitectónicos: dada una vivienda de referencia, comparar su huella latente de 8 dimensiones contra un catálogo para recomendar apartamentos con perfil similar a un comprador o inquilino.
- Control de calidad de datos de entorno construido: usar el error de reconstrucción como señal de registros mal agregados o inconsistentes en pipelines de datos de vivienda, ya que el modelo se entrenó solo con perfiles normales.
- Análisis de confort residencial: identificar viviendas con perfiles acústicos o de soleamiento extremos descomponiendo el error por dominio (ruido, sol, vistas, layout) y priorizar intervenciones.
- Segmentación exploratoria de parques de vivienda: agrupar apartamentos por proximidad en el espacio latente de 8 dimensiones para estudios urbanos o de planificación, sin depender de etiquetas manuales.
- Prototipado rápido en investigación académica: al ser un ONNX de tamaño reducido y ejecutable en CPU, sirve como baseline reproducible en cursos y papers sobre detección de anomalías tabulares en el dominio del entorno construido.
- Integración en aplicaciones web o móviles de recomendación inmobiliaria: el modelo no requiere PyTorch ni GPU en producción, lo que simplifica el despliegue en entornos con recursos limitados.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de evaluación sobre un conjunto balanceado con etiquetas derivadas de reglas de ruido:

| Metrica | Valor |
|---|---|
| ROC AUC | 0,7418 |
| Precision | 0,8138 |
| Recall | 0,2144 |
| Umbral de anomalia | 0,179895 (percentil 95 de validacion) |

No se han publicado comparaciones con otros modelos de detección de anomalías tabulares en la información disponible. El recall bajo (0,2144) indica que el modelo es conservador: solo marca como anomalía una fracción pequeña de los casos positivos, lo que debe tenerse en cuenta en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo cabe en memoria RAM de cualquier equipo (repo de 0,0 GB, red de 24-64-32-8-32-64-24).
- GPU recomendadas: no necesarias; el autor ejecuta con `CPUExecutionProvider` de `onnxruntime`.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU de portátil, aunque no se aprovecha aceleración por hardware.
- Opciones de despliegue: `onnxruntime` (Python), y en general cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño de la red se espera latencia de microsegundos a milisegundos por muestra en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La model card no compara con otros detectores de anomalías tabulares (por ejemplo, Isolation Forest, One-Class SVM o autoencoders tabulares de referencia) ni se han encontrado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas de anomalía usadas en la evaluación provienen de reglas de ruido y no son ground truth verificado de forma independiente; las métricas deben interpretarse con cautela.
- Recall bajo (0,2144): el modelo deja pasar la mayoría de anomalías reales si se usa con el umbral por defecto; conviene ajustar el umbral según el coste de falsos negativos.
- Dependencia estricta del preprocesado: orden exacto de las 24 características, estandarización con la media y escala guardadas, y prohibición de valores faltantes o no finitos. Cualquier desviación invalida la salida.
- Solo acepta características agregadas a nivel de vivienda; no se pueden introducir filas de habitaciones individuales directamente.
- Dominio restringido a vivienda residencial suiza (Swiss Dwellings v3.0.0); la generalización a otros países, tipologías o escalas urbanas no está validada.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas ni soporta instrucciones.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar a los autores y respetar la licencia del dataset de origen (también CC BY 4.0).
- Repositorio sin descargas ni likes y de creación reciente (noviembre de 2026): no hay evidencia de uso en producción ni validación externa.
- Una de las figuras de reconstrucción procede de una exportación anterior del modelo y no refleja la evaluación actual, según advierte el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g05-quiet-bright-apartment-autoencoder
- Repositorio del proyecto en GitHub: https://github.com/iaac-maai/hackathon_team5_swiss_dwellings
- Notebook del autoencoder: https://github.com/iaac-maai/hackathon_team5_swiss_dwellings/blob/main/01_autoencoder/notebook/autoencoder.ipynb
- Dataset Swiss Dwellings v3.0.0 (Zenodo): https://zenodo.org/records/7788422
- DOI del dataset: https://doi.org/10.5281/zenodo.7788422
- Repositorio alternativo citado en la model card: https://huggingface.co/iaac-maai/hackathon-team5-swiss-dwellings-quiet-twin-finder-ae
