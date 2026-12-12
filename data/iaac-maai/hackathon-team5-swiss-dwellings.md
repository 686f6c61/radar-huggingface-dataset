# iaac-maai/hackathon-team5-swiss-dwellings

## Resumen

Swiss Dwellings es un autoencoder denso entrenado para detectar anomalías en perfiles de viviendas residenciales suizas y generar una huella numérica compacta que permite búsquedas de similitud entre apartamentos. Lo desarrolla el equipo 5 (Breno Sader, Diego Alpizar, Sindhuja Davuluri y Soumyajyoti Datta) en el marco del curso AI Methods I del máster MaAI del IAAC (Institut d'Arquitectura Avançada de Catalunya), edición 2026/27. No es un modelo de lenguaje: es un detector de anomalías tabular sobre 24 características agregadas por vivienda (ruido, sol, vistas y distribución).

El modelo comprime 24 entradas estandarizadas a una representación latente de 8 dimensiones y las reconstruye; el error de reconstrucción cuadrático medio actúa como puntuación de anomalía, con un umbral fijado en 0,179895 (percentil 95 de los errores de validación sobre viviendas normales). Además, el vector latente sirve como "huella" para comparar apartamentos entre sí y localizar gemelos arquitectónicos.

Es relevante porque aplica técnicas de deep learning a datos del entorno construido, un dominio con pocos modelos públicos de este tipo, y porque se distribuye en formato ONNX con pesos PyTorch, lo que permite inferencia en CPU sin dependencias de frameworks de deep learning pesados. El repositorio es de tamaño mínimo (0,0 GB) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder denso (24 → 64 → 32 → 8 → 32 → 64 → 24) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular fija de 24 características) |
| Tipos de cuantizacion | no disponible (exportación ONNX en float32) |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`anomaly_ae.onnx`) y state dict de PyTorch |

## Arquitectura y entrenamiento

El modelo es un autoencoder denso simétrico con cuello de botella de 8 dimensiones. La capa de entrada recibe 24 características agregadas por vivienda: 8 de ruido, 6 de sol, 5 de vistas y 5 de distribución. Las capas ocultas tienen 64 y 32 neuronas en el codificador y las mismas en el decodificador. La salida incluye dos tensores: `reconstruction` (24 valores estandarizados reconstruidos) y `latent` (la huella de 8 números). Las características deben estandarizarse con la media y la escala guardadas en `anomaly_ae_config.json` mediante `(valor - media) / escala`, y deben respetar el orden exacto de `feature_names`.

El entrenamiento se realizó sobre 26.248 apartamentos residenciales del dataset Swiss Dwellings v3.0.0 (Standfest et al. / Archilyse AG, Zenodo DOI 10.5281/zenodo.7788422), etiquetados como normales mediante reglas de ruido. El notebook de entrenamiento agregó registros de habitaciones en 44.195 apartamentos completos con al menos dos registros de área. La puntuación de anomalía es el error cuadrático medio entre la entrada estandarizada y su reconstrucción, con umbral 0,179895 (percentil 95 de los errores de validación sobre viviendas normales). No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo tabular de este tipo.

## Capacidades

- Detección de anomalías en perfiles de vivienda: identifica combinaciones inusuales de características (ruido, sol, vistas, distribución) respecto a la distribución de entrenamiento.
- Puntuación continua de anomalía basada en error de reconstrucción cuadrático medio, con umbral calibrado.
- Generación de huellas latentes de 8 dimensiones para búsqueda de similitud entre apartamentos ("twin finder").
- Descomposición del error de reconstrucción por característica, lo que permite interpretar qué dimensión concreta contribuye a la anomalía.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad del dataset original ni de PyTorch.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente tabular.

## Casos de uso

- Auditoría de carteras inmobiliarias: puntuar cada vivienda de una cartera con el error de reconstrucción y marcar como atípicas aquellas por encima de 0,179895, útil para detectar registros erróneos o perfiles singulares antes de valoraciones.
- Búsqueda de inmuebles comparables: usar la huella latente de 8 dimensiones para localizar en un catálogo de referencia los apartamentos más próximos a una consulta, sustituyendo búsquedas manuales por similitud vectorial.
- Control de calidad de datos de sensores o encuestas: el error de reconstrucción elevado señala combinaciones incoherentes de ruido, sol, vistas y distribución, lo que permite priorizar revisiones de registros.
- Análisis de confort acústico y lumínico: dado que 14 de las 24 características cubren ruido y sol, el modelo puede señalar viviendas con perfiles extremos en estas dimensiones para estudios de confort.
- Segmentación exploratoria de un parque residencial: agrupar viviendas por proximidad de huellas latentes para identificar tipologías recurrentes sin etiquetas previas.
- Investigación en entorno construido: servir como línea base reproducible (ONNX + configuración + umbral) para comparar futuros detectores de anomalías sobre Swiss Dwellings v3.0.0.
- Integración en pipelines de datos: al ejecutarse con ONNX Runtime en CPU y requerir solo el modelo, la configuración y 24 valores, puede incorporarse a procesos batch de validación sin infraestructura GPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ROC AUC (conjunto equilibrado, etiquetas por reglas de ruido) | 0,7418 |
| Precision | 0,8138 |
| Recall | 0,2144 |
| Umbral de anomalía | 0,179895 (percentil 95 de validación) |

Las etiquetas de evaluación provienen de reglas de ruido del dataset y, según la propia model card, no son ground truth verificado de forma independiente. El recall bajo (0,2144) indica que el modelo es conservador: con el umbral fijado, detecta solo una fracción de las anomalías etiquetadas. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es tabular y de tamaño mínimo, ejecutable en CPU.
- GPU recomendadas: no son necesarias; cualquier CPU sirve para inferencia con ONNX Runtime (`CPUExecutionProvider`).
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (documentado en la model card), PyTorch mediante el state dict proporcionado.
- Latencia y throughput: no disponibles en la información proporcionada; por la arquitectura (24 → 64 → 32 → 8 → 32 → 64 → 24) se espera latencia de milisegundos por muestra en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de detección de anomalías tabular sobre el dataset Swiss Dwellings ni alternativas publicadas con las que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El recall es bajo (0,2144): con el umbral por defecto se pierden muchas anomalías etiquetadas; para uso en producción conviene recalibrar el umbral según el coste de falsos negativos.
- Las etiquetas de evaluación derivan de reglas de ruido del dataset y no de verificación independiente, por lo que las métricas deben interpretarse con cautela.
- El modelo solo acepta agregados por vivienda en el orden exacto de `feature_names`; no admite registros individuales de habitaciones ni valores faltantes o no finitos.
- Depende de la estandarización con la media y escala guardadas; usar otras escalas invalida las puntuaciones y el umbral.
- Dominio restringido a vivienda residencial suiza del dataset Swiss Dwellings v3.0.0; la generalización a otros países o tipologías no está validada.
- No procesa texto ni imágenes, por lo que no ofrece capacidades de lenguaje, visión ni agentes.
- Licencia CC BY 4.0: permite uso comercial con atribución; debe citarse a los autores y el dataset de origen (Standfest et al. / Archilyse AG).
- La figura de reconstrucciones de la model card procede de una exportación anterior y no refleja la evaluación del modelo actual, según advierte el propio autor.
- Repositorio sin descargas ni likes y de tamaño 0,0 GB: conviene verificar la disponibilidad real de los artefactos (`anomaly_ae.onnx`, `anomaly_ae_config.json`, ejemplos) antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/hackathon-team5-swiss-dwellings
- Repositorio del modelo citado en la model card: https://huggingface.co/iaac-maai/hackathon-team5-swiss-dwellings-quiet-twin-finder-ae
- Repositorio GitHub del proyecto: https://github.com/iaac-maai/hackathon_team5_swiss_dwellings
- Notebook de entrenamiento: https://github.com/iaac-maai/hackathon_team5_swiss_dwellings/blob/main/01_autoencoder/notebook/autoencoder.ipynb
- Dataset Swiss Dwellings v3.0.0 (Zenodo): https://zenodo.org/records/7788422
- DOI del dataset: https://doi.org/10.5281/zenodo.7788422
