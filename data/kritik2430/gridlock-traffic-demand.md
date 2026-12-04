# kritik2430/gridlock-traffic-demand

## Resumen

Gridlock traffic-demand es un modelo de regresión tabular basado en CatBoost que predice la demanda de tráfico normalizada (en el rango 0–1) para un segmento de vía identificado por un geohash de 6 caracteres, en franjas temporales de 15 minutos. Lo desarrolla Kriti Kumari (IIT Roorkee) bajo el perfil kritik2430 como solución para el hackathon Flipkart GRiD *Gridlock*, centrado en la predicción de tráfico en Bengaluru. No es un modelo de lenguaje ni una red neuronal: es un conjunto de cinco regresores de gradient boosting sobre árboles de decisión.

El modelo combina contexto viario (tipo de vía, número de carriles, acceso de vehículos grandes, presencia de puntos de referencia) con variables meteorológicas (temperatura y condición climática) y codificaciones temporales y geográficas. La salida es una demanda relativa, no un recuento absoluto de vehículos, lo que limita su interpretación directa en producción.

Su relevancia es acotada: se trata de un artefacto de competición con licencia MIT, entrenado sobre dos días de datos anonimizados del reto. Resulta útil como referencia metodológica para feature engineering geoespacial y temporal con CatBoost, pero no como componente listo para producción sin reentrenamiento sobre datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre árboles de decisión (CatBoost, 5-fold ensemble) |
| Parametros totales | no disponible (5 modelos `.cbm`; tamaño del repo 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada de una fila de features por predicción) |
| Tipos de cuantizacion | no disponible (modelos CatBoost en formato `.cbm`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto libre; entradas categóricas en inglés: `Allowed`, `Sunny`, `Highway`, etc.) |
| Licencia | MIT |
| Formato de pesos | `.cbm` (CatBoost binary model), más `preprocess.json` y `metrics.json` |

## Arquitectura y entrenamiento

El modelo es un ensemble de cinco regresores CatBoost entrenados con validación cruzada de 5 folds y semilla 42. CatBoost emplea *ordered target statistics* para codificar las columnas categóricas, lo que evita el sesgo de target leakage típico en boosting con variables categóricas de alta cardinalidad (como el geohash). Las features incluyen hora, minuto y franja de 15 minutos en forma cruda y con codificación seno/coseno, coordenadas decodificadas del geohash, prefijos de geohash de 4 y 5 caracteres, tipo de vía, carriles, acceso de vehículos grandes, puntos de referencia, temperatura y clima. La predicción final promedia los cinco folds y recorta el resultado al intervalo [0, 1].

El entrenamiento se realizó sobre 77.299 pares segmento-franja provenientes de dos días de datos del reto. La imputación de temperatura usa medianas almacenadas en `preprocess.json`, que también contiene los 1.249 geohashes conocidos. No se documenta uso de RLHF, DPO ni técnicas de ajuste fino; es un pipeline supervisado clásico de regresión tabular.

## Capacidades

- Predicción de demanda de tráfico normalizada (0–1) por segmento de vía y franja de 15 minutos.
- Codificación automática de geohashes mediante coordenadas decodificadas y prefijos de 4 y 5 caracteres.
- Manejo de variables categóricas de alta cardinalidad mediante ordered target statistics de CatBoost.
- Codificación cíclica de variables temporales (seno/coseno) para capturar periodicidad horaria.
- Imputación de temperatura con medianas precalculadas.
- Ensemble de 5 folds con promediado y recorte a [0, 1].
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No procesa texto, imágenes ni audio.

## Casos de uso

- Predicción de demanda relativa en un segmento concreto: dado un geohash, una hora y condiciones viarias y meteorológicas, el modelo devuelve un valor 0–1 que puede usarse como señal comparativa entre segmentos y franjas.
- Priorización de recursos de gestión de tráfico: ordenar segmentos por demanda predicha para asignar patrullas o agentes en franjas punta, usando la salida normalizada como ranking.
- Simulación de escenarios what-if: variar carriles, tipo de vía o clima en la entrada y observar el efecto sobre la demanda predicha, útil para análisis exploratorio de sensibilidad.
- Baseline para pipelines de forecasting urbano: servir como referencia de rendimiento (R² 0,9431 en validación cruzada) frente a la que comparar modelos más complejos (GNN espacio-temporales, LSTMs).
- Feature engineering reutilizable: el código de decodificación de geohash, codificación cíclica temporal y tratamiento de categóricas sirve como plantilla para otros problemas de regresión geoespacial.
- Docencia y prototipado rápido: por su licencia MIT y su API simple (`predict_one`), es adecuado para demostrar pipelines de boosting tabular en cursos o pruebas de concepto.
- Análisis de impacto meteorológico: cuantificar cómo varía la demanda predicha entre condiciones `Sunny`, `Cloudy`, `Rainy` y `Snowy` sobre un mismo segmento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| R² (validación cruzada 5-fold) | 0,9431 |
| R² por fold | 0,940–0,944 |
| MAE | 0,0218 |
| Conjunto de evaluación | 77.299 pares segmento-franja |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: CatBoost con cinco modelos `.cbm` de tamaño moderado (repo de 0,3 GB) se ejecuta en CPU sin GPU.
- VRAM estimada: no aplica; no requiere GPU para inferencia.
- GPU recomendadas: no aplica; CatBoost puede usar GPU para entrenamiento, pero la inferencia de este ensemble es viable en CPU.
- Cabe en cualquier máquina consumer: portátil estándar con unos pocos GB de RAM.
- Opciones de despliegue: librería `catboost` (versión 1.2.10 según la model card), más `pandas`, `geohash2` y `huggingface_hub`; el autor proporciona el wrapper `TrafficDemandModel.from_hub`.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (árboles de decisión, cinco folds), se espera latencia de milisegundos por predicción en CPU, aunque no se documenta una cifra concreta.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gridlock traffic-demand (este) | CatBoost tabular | no disponible | no aplica | R² 0,9431 (CV) | MIT | Hugging Face |
| LightGBM / XGBoost (baselines genéricos) | Gradient boosting tabular | no disponible | no aplica | no disponible | MIT / Apache 2.0 | Bibliotecas estándar |
| Modelos GNN espacio-temporales para tráfico (p. ej. STGCN, DCRNN) | Red neuronal grafos | no disponible | secuencias temporales | no disponible | varía | Repos académicos |

La comparación directa no está disponible en la información proporcionada; los alternativos se citan como categorías genéricas, no como resultados medidos frente a este modelo.

## Limitaciones y advertencias

- Entrenado sobre solo dos días de datos del reto; la generalización temporal es muy limitada.
- La salida es demanda relativa normalizada, no recuento de vehículos; no debe interpretarse como volumen absoluto.
- Los geohashes del dataset están anonimizados; geohashes no vistos en entrenamiento reciben efectos de localización extrapolados, con fiabilidad incierta.
- Solo cubre 1.249 geohashes conocidos; fuera de ese conjunto la predicción es especulativa.
- El modelo asume el esquema de features exacto del reto; cambios en la definición de variables (tipo de vía, clima) requieren reentrenamiento.
- Riesgo de sobreajuste a la distribución específica de Bengaluru y del periodo de captura.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta interacción conversacional.
- Licencia MIT permite uso comercial, pero la calidad del artefacto no está validada fuera del contexto del hackathon; se recomienda reentrenar antes de cualquier despliegue en producción.
- No se documentan sesgos demográficos ni de otro tipo, pero la anonimización de geohashes impide auditar equidad geográfica.

## Enlaces

- Hugging Face: https://huggingface.co/kritik2430/gridlock-traffic-demand
- Repositorio de código: https://github.com/kriti1730-30/flipkart-gridlock-traffic-demand
- Documentación de CatBoost: https://catboost.ai/docs/
- Flipkart GRiD (contexto del hackathon): no disponible en la información proporcionada.
