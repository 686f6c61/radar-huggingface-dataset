# fin-ai-lab/tfwm-lejepa-cross-stock

## Resumen

TFWM encoder — LeJEPA Cross Stock es un codificador (encoder) de series temporales financieras desarrollado por fin-ai-lab, diseñado para extraer representaciones latentes de datos de mercado de renta variable estadounidense a 1 Hz. Se enmarca en el proyecto *Towards Financial World Modeling* (TFWM), que compara 18 encoders con el mismo backbone y distintos objetivos de entrenamiento; este es el variante LeJEPA, una arquitectura predictiva de joint-embedding con regularizador isotrópico-gaussiano (SIGReg).

El modelo emplea un backbone Transformer de 12 capas y anchura 384 (~22 millones de parámetros) que procesa 20 canales por patch (9 canales de mercado más 11 canales de información de vista calculados en carga). Se entrena de forma auto-supervisada con dos vistas globales y seis locales por muestra, tomando las vistas de dos acciones distintas en el mismo instante del mismo día (de ahí "cross-stock").

Su relevancia radica en que se publica como un conjunto de checkpoints por mes de evaluación (2019-09, 2020-01, 2020-08, 2020-09 y 2020-12), cada uno entrenado con los seis meses inmediatamente anteriores, lo que permite evaluaciones sin fuga de información temporal en tareas de forecasting y análisis latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas, MLP 1536, patch 8, posiciones sinusoidales |
| Parametros totales | ~22 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | other / derived-market-data |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.json` + `train_meta.json` |

## Arquitectura y entrenamiento

El backbone es un Transformer estándar de 12 capas con anchura 384, 6 cabezas de atención, MLP de 1536 y tamaño de patch 8, con codificación posicional sinusoidal, sumando aproximadamente 22 millones de parámetros. La entrada son datos de renta variable estadounidense en horario regular a 1 Hz: 9 canales de mercado (`bid_price, vwap_all, high, low, ask_price, bid_size, ask_size, volume, n`) más 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de ventana), totalizando 20 canales.

El objetivo de entrenamiento es LeJEPA: una arquitectura predictiva de joint-embedding con el regularizador SIGReg (isotropic-Gaussian). Cada muestra genera dos vistas globales y seis locales, tomadas de dos acciones diferentes en el mismo instante del mismo día. El entrenamiento usa el dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense` (un ticker-día por registro sobre rejilla de 1 Hz rellenada, barajado dentro de cada mes), con 12 pasadas sobre el tramo de seis meses, LR base 6e-05, weight decay 0.05 y batch 256. El pooling configurado es `mean`.

Los checkpoints se publican por mes de evaluación, cada uno entrenado con los seis meses inmediatamente anteriores y sin haber visto el mes de evaluación. El checkpoint `2019-09` se entrenó con datos fuera del dataset liberado (2019-03 a 2019-08), por lo que no es reproducible desde el dataset público.

## Capacidades

- Extracción de características (feature extraction) de series temporales de mercado a 1 Hz mediante embeddings por patch.
- Dos modos de lectura: pooling `mean` sobre todos los patches (para análisis latente) y pooling `last` sobre el último patch (para sondas de forecasting, esto es, el estado en el instante de decisión).
- Aprendizaje auto-supervisado con vistas cross-stock, lo que permite comparar representaciones entre dos acciones en el mismo instante.
- Compatible con el código del proyecto TFWM (`market_jepa.eval.checkpoints.load_encoder`) o con carga directa como state dict de PyTorch.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües: es un encoder de series temporales, no un modelo de lenguaje.

## Casos de uso

- Sondas de forecasting financiero: usar el embedding del último patch (`pool="last"`) como entrada de un modelo ligero de predicción de retornos o volatilidad a corto plazo, aprovechando que el checkpoint no ha visto el mes de evaluación.
- Análisis latente de regímenes de mercado: aplicar `pool="mean"` sobre ventanas de un día y agrupar los embeddings para detectar cambios de régimen o clusters de comportamiento entre acciones.
- Búsqueda de acciones similares: comparar embeddings cross-stock del mismo instante para recuperar acciones con dinámica de microestructura parecida (similitud en espacio latente).
- Detección de anomalías en microestructura: embeddings de ventanas de 1 Hz pueden alimentar un detector de anomalías (por ejemplo, cambios bruscos de spread o volumen) entrenado sobre representaciones normales.
- Señales de entrada para estrategias cuantitativas: integrar el encoder en un pipeline de investigación como extractor de features previo a un modelo supervisado de ranking de activos.
- Evaluación comparativa de objetivos de entrenamiento: servir como referencia LeJEPA dentro del conjunto de 18 encoders TFWM para contrastar objetivos (por ejemplo, frente a TS2Vec o TF-C) en las mismas tareas de sonda.
- Análisis de correlación cross-stock: explotar las vistas cross-stock del entrenamiento para estudiar relaciones contemporáneas entre dos tickers en el mismo instante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~22 millones de parámetros en precisión completa (fp32) el peso ocupa aproximadamente 88 MB, y el tamaño del repo es de 0.5 GB (incluye varios checkpoints y metadatos).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM, dado el tamaño del modelo.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` del `model.pt`) o mediante el código del proyecto `fin-ai-lab/tfwm`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de series temporales).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM LeJEPA Cross Stock (este) | ~22M | no disponible | LeJEPA con SIGReg, vistas cross-stock | other / derived-market-data | Hugging Face (fin-ai-lab) |
| Otros encoders TFWM (17 restantes) | mismo backbone (~22M) | no disponible | Distintos objetivos (p. ej. TS2Vec, TF-C) | no disponible en la información | Colección TFWM en Hugging Face |
| Alternativas fuera de TFWM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con modelos de la misma categoría fuera del proyecto TFWM no está disponible en la información proporcionada. Dentro del proyecto, los 18 encoders comparten backbone y presupuesto de entrenamiento (12 pasadas sobre los mismos tramos de seis meses), diferenciándose únicamente en el objetivo de entrenamiento.

## Limitaciones y advertencias

- Licencia `other` con nombre `derived-market-data`: las condiciones exactas de uso comercial no están detalladas en la información disponible; conviene revisar el texto completo de la licencia antes de un uso en producción.
- El checkpoint `2019-09` se entrenó con datos (2019-03 a 2019-08) fuera del dataset liberado, por lo que no puede reproducirse desde `Market-1T-1Hz-2019H2-2020-dense`.
- El pooling configurado por defecto es `mean`; para sondas de forecasting hay que cambiar explícitamente `.pool = "last"` en cada sub-backbone tras la carga (incluidos `swa_backbone` y `freq_backbone` en los modelos que los tengan).
- Es un encoder de series temporales, no un modelo de lenguaje: no genera texto ni soporta instrucciones, tool calling o agentes.
- Los datos de entrada son de renta variable estadounidense en horario regular a 1 Hz; el rendimiento fuera de ese dominio (otros mercados, otras frecuencias) no está documentado.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible, por lo que no es posible evaluar su calidad predictiva sin ejecutar las sondas del proyecto.
- Riesgo de sesgo derivado de los datos de mercado del periodo 2019-2020 (incluye la crisis de marzo de 2020), que puede no representar regímenes posteriores.
- No se documentan riesgos de alucinación en el sentido de modelos generativos, pero sí la posibilidad de que los embeddings no generalicen fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-lejepa-cross-stock
- Repositorio de código: https://github.com/fin-ai-lab/tfwm
- Dataset: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Subcarpeta del dataset: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
