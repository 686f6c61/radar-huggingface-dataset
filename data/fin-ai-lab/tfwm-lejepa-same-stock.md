# fin-ai-lab/tfwm-lejepa-same-stock

## Resumen

TFWM LeJEPA Same Stock es un codificador (encoder) de series temporales financieras desarrollado por fin-ai-lab dentro del proyecto *Towards Financial World Modeling* (TFWM). Se trata de un transformer de aproximadamente 22 millones de parámetros, con 12 capas, anchura 384, 6 cabezas de atención y parches de 8 posiciones, entrenado de forma auto-supervisada sobre datos de acciones estadounidenses a 1 Hz (resolución de un segundo). Su función es producir representaciones latentes de alta calidad para tareas posteriores de predicción y análisis de mercado, en lugar de generar texto o responder instrucciones.

El modelo aplica LeJEPA (joint-embedding predictive architecture con regularizador isotrópico-gaussiano SIGReg) usando dos vistas globales y seis locales por muestra, generadas como recortes aleatorios redimensionados del mismo día bursátil de una acción. Forma parte de una comparativa de 18 codificadores con el mismo backbone y el mismo presupuesto de entrenamiento (12 pasadas sobre ventanas de seis meses), por lo que las diferencias entre ellos se deben principalmente al objetivo de entrenamiento. El repositorio incluye cinco checkpoints, uno por mes de evaluación, cada uno entrenado con los seis meses inmediatamente anteriores sin ver el mes evaluado.

Es relevante porque propone una metodología reproducible y con separación temporal estricta (sin fuga de información) para construir representaciones financieras auto-supervisadas, un área donde la mayoría de publicaciones carecen de protocolos de evaluación rigurosos. El modelo está pensado como extractor de características (pipeline `feature-extraction`) y no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas, MLP 1536, patch 8, posiciones sinusoidales |
| Parametros totales | ~22M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (parche de 8 sobre rejilla de 1 Hz; longitud de secuencia no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `model.pt`) |
| Idiomas soportados | no aplica / no disponibles (modelo de series temporales, no de lenguaje) |
| Licencia | other — `derived-market-data` |
| Formato de pesos | PyTorch state dict (`model.pt`), acompañado de `config.json` y `train_meta.json` |

## Arquitectura y entrenamiento

El backbone es un transformer estándar de 12 capas con anchura 384, 6 cabezas de atención, MLP de 1536 y codificación posicional sinusoidal. La entrada se tokeniza en parches de 8 pasos sobre una rejilla regular de 1 Hz de datos de renta variable estadounidense en horario regular: 9 canales de mercado (`bid_price`, `vwap_all`, `high`, `low`, `ask_price`, `bid_size`, `ask_size`, `volume`, `n`) más 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de ventana), para un total de 20 canales.

El objetivo de entrenamiento es LeJEPA: una arquitectura predictiva de embeddings conjuntos con regularizador SIGReg que fuerza una distribución isotrópica-gaussiana en el espacio latente, evitando el colapso de representaciones. Cada muestra genera dos vistas globales y seis locales mediante recortes aleatorios redimensionados del mismo día-acción. El entrenamiento se realiza con 12 pasadas sobre una ventana de seis meses, LR base 6e-05, weight decay 0.05 y batch 256, sobre el dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense` (un ticker-día por registro sobre rejilla de 1 Hz rellenada, mezclado dentro de cada mes). El pooling configurado y usado en entrenamiento es `mean`.

Los cinco checkpoints disponibles corresponden a los meses de evaluación `2019-09`, `2020-01`, `2020-08`, `2020-09` y `2020-12`. Cada uno se entrenó con los seis meses previos al mes evaluado, sin exponerlo a datos del mes de evaluación. El checkpoint `2019-09` se entrenó con datos (2019-03 a 2019-08) que quedan fuera del dataset liberado (que cubre 2019-07 a 2020-12), por lo que no puede reentrenarse a partir de los datos públicos.

## Capacidades

- Extracción de características (embeddings) de series temporales financieras de alta frecuencia (1 Hz) mediante el pipeline `feature-extraction`.
- Representación de estado de mercado a partir de 20 canales (precio bid/ask, VWAP, máximo, mínimo, tamaños de bid/ask, volumen y número de operaciones, más estadísticas de normalización por vista).
- Dos modos de lectura (readout): embedding del último parche (`pool="last"`), pensado para sondas de predicción en el instante de decisión, y media sobre parches (`pool="mean"`), pensado para análisis latentes.
- Aprendizaje auto-supervisado sin etiquetas, lo que permite entrenar sobre grandes volúmenes de datos de mercado sin anotaciones.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües, ni visión, ni audio.

## Casos de uso

- Predicción de retornos a corto plazo: usar el embedding del último parche (`pool="last"`) como entrada a una sonda lineal o a un modelo ligero para predecir el movimiento del precio en un horizonte definido, aprovechando que el estado codifica la información disponible en el instante de decisión.
- Detección de regímenes de mercado: aplicar `pool="mean"` sobre la secuencia del día para obtener una firma latente del día-acción y agrupar días por similitud (clustering) para identificar regímenes de volatilidad o liquidez.
- Búsqueda de activos análogos: indexar los embeddings diarios de todas las acciones y recuperar los días históricos más similares a un día dado, útil para análisis de eventos y estudio de contagio entre activos.
- Filtrado de señales y control de calidad de datos: comparar la distancia en el espacio latente entre días consecutivos para detectar anomalías, huecos o errores en la rejilla de 1 Hz antes de alimentar otros modelos.
- Investigación académica en modelado financiero auto-supervisado: usar los cinco checkpoints con separación temporal estricta para reproducir experimentos de la comparativa TFWM y evaluar objetivos de entrenamiento alternativos bajo el mismo backbone.
- Construcción de features para modelos de riesgo: sustituir features manuales (medias móviles, spreads, ratios de volumen) por embeddings preentrenados como entrada a modelos de scoring de riesgo o liquidez, reduciendo la ingeniería de características.
- Análisis de microestructura: explotar los canales de bid/ask y tamaños para estudios de liquidez y spread, usando el encoder como extractor de representaciones que resumen la dinámica intradía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card remite al artículo *Towards Financial World Modeling* (TFWM) para la comparativa de los 18 encoders, pero no incluye cifras concretas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con ~22M parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 88 MB; el repositorio completo ocupa 0.5 GB por incluir cinco checkpoints. La memoria adicional depende de la longitud de secuencia procesada.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090. En entornos de servidor, A100 o H100 no son necesarias para inferencia, aunque pueden usarse para procesar lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM libre para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un state dict de PyTorch, se carga directamente con `torch.load` o mediante el código del proyecto (`market_jepa.eval.checkpoints.load_encoder`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un encoder de series temporales).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

El propio repositorio indica que este encoder es uno de 18 comparados en TFWM, todos con el mismo backbone y el mismo presupuesto de entrenamiento (12 pasadas sobre seis meses), diferenciándose solo en el objetivo de entrenamiento. La model card menciona explícitamente dos de esos métodos alternativos (TS2Vec y TF-C, por los nombres de sus sub-backbones `swa_backbone` y `freq_backbone`), pero no ofrece sus especificaciones ni resultados en el contenido disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM LeJEPA Same Stock | ~22M | no disponible | no disponible | derived-market-data | Hugging Face (5 checkpoints) |
| TFWM TS2Vec (mismo backbone) | ~22M (mismo backbone) | no disponible | no disponible | no disponible | colección TFWM Pre-Trained Encoders |
| TFWM TF-C (mismo backbone) | ~22M (mismo backbone) | no disponible | no disponible | no disponible | colección TFWM Pre-Trained Encoders |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other` con nombre `derived-market-data`: los pesos derivan de datos de mercado y las condiciones de uso comercial no están detalladas en la model card; es imprescindible revisar los términos antes de cualquier uso en producción.
- El checkpoint `2019-09` se entrenó con datos (2019-03 a 2019-08) fuera del dataset público liberado, por lo que no es reproducible desde los datos disponibles.
- El modelo está entrenado exclusivamente con datos de renta variable estadounidense en horario regular a 1 Hz; su comportamiento fuera de ese dominio (otros mercados, otros horarios, otras frecuencias) no está documentado.
- Es un extractor de características, no un predictor: cualquier tarea de predicción requiere una sonda o cabecera entrenada aparte, y el rendimiento final depende de esa sonda.
- El modo de pooling por defecto es `mean`; para sondas de predicción hay que cambiar explícitamente a `pool="last"` tras la carga, y la model card advierte de que el pool pasado en una configuración separada se ignora.
- No hay información sobre sesgos, riesgo de alucinación (no aplica a un encoder) ni evaluación de robustez ante datos anómalos o cambios de régimen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación externa muy limitada.
- No se documentan requisitos de longitud de secuencia ni comportamiento ante secuencias más largas o más cortas que las usadas en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-lejepa-same-stock
- Código del proyecto: https://github.com/fin-ai-lab/tfwm
- Dataset de entrenamiento: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Directorio de datos usado: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
