# fin-ai-lab/tfwm-lejepa-gaussian-noise

## Resumen

TFWM encoder — LeJEPA Gaussian Noising es un codificador auto-supervisado para series temporales financieras de alta frecuencia, desarrollado por fin-ai-lab. Forma parte de un conjunto de 18 codificadores comparados en el trabajo *Towards Financial World Modeling* (TFWM), todos ellos con el mismo backbone transformer y entrenados durante 12 pasadas sobre los mismos periodos de seis meses, de modo que las diferencias entre ellos se deben principalmente al objetivo de entrenamiento.

El modelo aplica LeJEPA, una arquitectura predictiva de embeddings conjuntos (JEPA) con el regularizador isotrópico-gaussiano SIGReg, usando dos vistas globales y seis locales por muestra, donde las vistas son copias con ruido gaussiano de una misma ventana. El objetivo es aprender representaciones latentes útiles de la microestructura del mercado a partir de datos de renta variable estadounidense a 1 Hz, sin etiquetas.

La relevancia es doble: por un lado, propone un enfoque de modelado del mundo financiero (world model) entrenado de forma auto-supervisada sobre datos de mercado densos; por otro, publica checkpoints por mes de evaluación con separación temporal estricta (cada checkpoint se entrena con los seis meses previos y nunca ve el mes evaluado), lo que permite reproducir protocolos de evaluación sin fuga de información. El backbone tiene unos 22M parámetros, lo que lo sitúa en un rango ligero y desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas, MLP 1536, patch 8, posiciones sinusoidales (LeJEPA con SIGReg) |
| Parametros totales | ~22M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de 1 Hz con patch 8; longitud exacta no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de series temporales, no de lenguaje) |
| Licencia | other (`derived-market-data`) |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.json` + `train_meta.json` |

## Arquitectura y entrenamiento

El backbone es un transformer de 12 capas con anchura 384, 6 cabezas de atención, MLP de 1536 y patch de 8, con codificación posicional sinusoidal, sumando aproximadamente 22M parámetros. La entrada son datos de renta variable estadounidense en sesión regular a 1 Hz, con 9 canales de mercado (`bid_price`, `vwap_all`, `high`, `low`, `ask_price`, `bid_size`, `ask_size`, `volume`, `n`) más 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de ventana), totalizando 20 canales.

El objetivo LeJEPA combina una arquitectura predictiva de embeddings conjuntos con el regularizador SIGReg, que impone una distribución isotrópica gaussiana sobre los embeddings. Se generan dos vistas globales y seis locales por muestra mediante ruido gaussiano sobre una misma ventana. El entrenamiento usa 12 pasadas sobre un periodo de seis meses, LR base 6e-05, weight decay 0.05 y batch 256. Los datos provienen del dataset `fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense`, carpeta `1Hz_mosaic_mnth/`, con un ticker-día por registro sobre la rejilla de 1 Hz rellenada y mezclado dentro de cada mes. El pooling configurado en `config.json` es `mean`.

## Capacidades

- Extracción de características (feature extraction) de series temporales financieras a 1 Hz.
- Aprendizaje auto-supervisado sin etiquetas sobre datos de microestructura de mercado.
- Generación de embeddings por ventana, con dos modos de lectura: `pool="last"` (último patch, estado en el momento de decisión) y `pool="mean"` (media sobre patches).
- Soporte de sondas de forecasting: el embedding del último patch se usa como estado para tareas predictivas posteriores.
- Análisis latente: la media sobre patches se emplea en análisis del espacio latente.
- Checkpoints por mes de evaluación con separación temporal estricta para protocolos sin fuga.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües: es un codificador de series temporales, no un modelo generativo de lenguaje.

## Casos de uso

- Investigación en modelado del mundo financiero: usar los embeddings como representación de estado del mercado para entrenar world models o políticas de decisión sobre datos de alta frecuencia, aprovechando el entrenamiento auto-supervisado sobre 1 Hz.
- Sondas de forecasting a corto plazo: cargar el checkpoint con `pool="last"` y entrenar una cabeza lineal sobre el embedding del último patch para predecir retornos o volatilidad en el siguiente intervalo, con separación temporal entre entrenamiento y evaluación.
- Análisis de régimen de mercado: agrupar embeddings con `pool="mean"` para detectar cambios de régimen (liquidez, volatilidad) en la microestructura a partir de los 9 canales de mercado.
- Detección de anomalías en microestructura: comparar la distancia de embeddings de ventanas consecutivas para señalar desviaciones en el libro de órdenes (bid/ask, tamaños, volumen).
- Benchmarking de objetivos de entrenamiento: al compartir backbone y datos con los otros 17 codificadores de la colección TFWM, sirve como referencia para aislar el efecto del objetivo LeJEPA frente a alternativas en tareas downstream.
- Reproducción de experimentos: los ejemplos del repositorio `fin-ai-lab/tfwm` reentrenan dos codificadores desde cero y comparan el resultado con estos pesos, útil para validar pipelines de investigación.
- Extracción de features para modelos aguas abajo: generar embeddings de ventanas y alimentar clasificadores o regresores ligeros en lugar de usar las series brutas de 20 canales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que este codificador es uno de los 18 comparados en *Towards Financial World Modeling* (TFWM) y que todos comparten backbone y presupuesto de entrenamiento, pero no incluye cifras de rendimiento en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~22M parámetros, el peso en fp32 ocupa aproximadamente 88 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 4090 o superior es más que suficiente, y también tarjetas de gama baja o incluso CPU para inferencia puntual.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño de ~22M parámetros.
- Opciones de despliegue: el modelo se carga como state dict de PyTorch (`torch.load` con `weights_only=True`) o mediante `load_encoder` del proyecto `fin-ai-lab/tfwm`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM LeJEPA Gaussian Noising (este) | ~22M | No disponible | LeJEPA + SIGReg con vistas gaussianas | other (`derived-market-data`) | Hugging Face, 5 checkpoints |
| Otros 17 codificadores TFWM | Mismo backbone (~22M) | No disponible | Distintos objetivos auto-supervisados | No disponible en la informacion | Colección TFWM Pre-Trained Encoders |
| Alternativas externas de series temporales financieras | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación con los otros codificadores TFWM se limita a la igualdad de backbone y presupuesto de entrenamiento descrita en la model card.

## Limitaciones y advertencias

- Licencia `other` con nombre `derived-market-data`: los pesos derivan de datos de mercado, por lo que el uso comercial puede estar restringido o condicionado; conviene revisar los términos antes de producción.
- El checkpoint `2019-09/` se entrenó con un periodo (2019-03 a 2019-08) fuera del dataset publicado (que cubre 2019-07 a 2020-12), por lo que no puede reentrenarse desde los datos liberados.
- El pooling configurado es `mean`; para obtener la lectura del último patch hay que fijar `.pool = "last"` manualmente en cada sub-backbone tras la carga, lo que es una fuente habitual de error.
- El modelo está entrenado exclusivamente con renta variable estadounidense en sesión regular a 1 Hz; no se documenta generalización a otros mercados, frecuencias o clases de activo.
- No es un modelo generativo de lenguaje ni soporta instrucciones, tool calling o agentes; su uso es exclusivamente como extractor de características.
- Riesgo de sobreajuste a los periodos de entrenamiento y de degradación fuera de la distribución de 2019-2020; la separación temporal de los checkpoints mitiga la fuga en evaluación, pero no garantiza robustez futura.
- Sesgos conocidos: no documentados en la información disponible; al entrenar con datos de mercado, puede heredar sesgos de cobertura de tickers y de condiciones de mercado concretas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir señales espurias si se usan fuera de las sondas para las que fueron validados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-lejepa-gaussian-noise
- Repositorio de código: https://github.com/fin-ai-lab/tfwm
- Dataset de entrenamiento: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense
- Carpeta del dataset usada: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-dense/tree/main/1Hz_mosaic_mnth
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
