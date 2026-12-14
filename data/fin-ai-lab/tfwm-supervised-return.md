# fin-ai-lab/tfwm-supervised-return

## Resumen

TFWM encoder — Supervised (return) es un codificador (encoder) de series temporales financieras desarrollado por fin-ai-lab, diseñado para extraer representaciones latentes de datos de mercado de alta frecuencia. Forma parte de la familia TFWM (*Towards Financial World Modeling*), un conjunto de 18 codificadores que comparten exactamente la misma arquitectura backbone y el mismo régimen de entrenamiento (12 pasadas sobre los mismos periodos de seis meses), diferenciándose únicamente en el objetivo de entrenamiento. Este checkpoint concreto se entrena de forma supervisada de extremo a extremo con una cabeza MLP para ordenar la sección cruzada de acciones según el retorno VWAP futuro a 900 segundos, usando una pérdida de ranking por pares.

El modelo resuelve un problema concreto: producir embeddings de mercado que capturen estructura predictiva sobre retornos futuros a corto plazo, sirviendo como extractor de características para tareas posteriores de investigación cuantitativa. La arquitectura es un transformer de 12 capas, anchura 384, 6 cabezas de atención y MLP de 1536, con parches de 8 pasos y posiciones sinusoidales, sumando aproximadamente 22 millones de parámetros. La entrada son datos de acciones estadounidenses en sesión regular a 1 Hz, con 9 canales de mercado más 11 canales de información de vista calculados en tiempo de carga.

Su relevancia radica en que se publica junto a un conjunto de datos de mercado masivo (Market-1T, cobertura 2019-07 a 2020-12) y un repositorio de código que permite reproducir el entrenamiento, algo poco habitual en modelos financieros. El modelo se distribuye como pesos PyTorch simples (state dicts) con un checkpoint por mes de evaluación, cada uno entrenado sobre los seis meses inmediatamente anteriores y nunca expuesto al mes evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas, MLP 1536, parche 8, posiciones sinusoidales |
| Parametros totales | ~22 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (parches de 8 pasos a 1 Hz; ventana exacta no especificada) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en coma flotante) |
| Idiomas soportados | no disponible (modelo de series temporales, no de lenguaje) |
| Licencia | other / derived-market-data |
| Formato de pesos | PyTorch state dicts (`backbone.pt`, `head.pt`) |

## Arquitectura y entrenamiento

El backbone es un transformer estándar de 12 capas con anchura 384, 6 cabezas de atención, MLP de 1536 y parches de 8 pasos temporales, con codificación posicional sinusoidal, totalizando aproximadamente 22 millones de parámetros. La entrada combina 9 canales de mercado a 1 Hz (bid_price, vwap_all, high, low, ask_price, bid_size, ask_size, volume y n) con 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de ventana), sumando 20 canales por paso temporal.

El entrenamiento es supervisado de extremo a extremo: se acopla una cabeza MLP al backbone y se optimiza con una pérdida de ranking por pares para ordenar la sección cruzada de acciones según el retorno VWAP futuro a 900 segundos. Cada celda de entrenamiento corresponde a un par (día, ancla de 5 minutos) con 16 acciones extraídas de la misma sección cruzada, y el objetivo se calcula estrictamente con datos posteriores al ancla. El régimen es de 12 pasadas sobre el periodo de seis meses, con LR base de 0,0002, weight decay de 0,05 y batch efectivo de 256. El pooling configurado en entrenamiento es `last` (último parche).

Una innovación destacable es la separación entre dos modos de lectura: las sondas de forecasting usan el embedding del último parche (`pool="last"`, el estado en el momento de decisión), mientras que los análisis latentes usan la media sobre parches (`pool="mean"`). Los checkpoints supervisados no incluyen `config.json`, por lo que es necesario fijar `.pool` manualmente en cada sub-backbone tras la carga.

## Capacidades

- Extracción de características (feature extraction) sobre series temporales de mercado a 1 Hz.
- Producción de embeddings de sección cruzada de acciones orientados a la predicción de retorno VWAP a 900 segundos.
- Ranking por pares de activos dentro de una misma sección cruzada.
- Soporte de dos modos de lectura del embedding: último parche y media de parches.
- Entrenamiento supervisado con cabeza MLP acoplada (los pesos de la cabeza se incluyen como `head.pt`).
- Evaluación de IC (information coefficient) de sección cruzada mediante `xs_ic.json`.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación cuantitativa de señales: el encoder produce embeddings que pueden alimentar modelos de ranking de acciones para construir carteras long-short; su objetivo de entrenamiento (retorno VWAP a 900 s) está alineado directamente con horizontes intradía.
- Extracción de características para modelos posteriores: los embeddings de 22M parámetros sirven como entrada a clasificadores o regresores ligeros en pipelines de research, reduciendo la necesidad de ingeniería manual de factores.
- Análisis latente de microestructura: con `pool="mean"` se obtienen representaciones agregadas de ventana útiles para estudiar regímenes de mercado o clustering de días de trading.
- Validación de señales con control temporal estricto: los checkpoints por mes (entrenados sobre los seis meses previos) permiten backtesting out-of-sample sin fuga de información, adecuado para protocolos de validación walk-forward.
- Reproducción de experimentos académicos: el repositorio `fin-ai-lab/tfwm` y sus ejemplos permiten reentrenar desde cero y comparar contra estos pesos, útil para investigación reproducible en financial world modeling.
- Benchmarking de objetivos de entrenamiento: al ser uno de 18 encoders con el mismo backbone, permite aislar el efecto del objetivo supervisado frente a objetivos autocontrativos en estudios comparativos.
- Prototipado de sistemas de ejecución: los embeddings del último parche en el momento de decisión pueden integrarse en lógica de enrutamiento de órdenes o estimación de presión de precio a corto plazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que cada checkpoint incluye un archivo `xs_ic.json` con el IC de sección cruzada de la cabeza sobre el mes de evaluación, pero no se proporcionan los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, en torno a 100-200 MB para los pesos (~22M parámetros) más el estado de activaciones; el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama media son más que suficientes.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, etc.) e incluso podría ejecutarse en CPU para inferencia por lotes.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`) o mediante el helper `load_encoder` del repositorio `fin-ai-lab/tfwm`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM supervised-return | ~22M | no disponible | Ranking de retorno VWAP a 900 s (supervisado) | derived-market-data | Hugging Face |
| Otros encoders TFWM (17 restantes) | ~22M | no disponible | Distintos objetivos (autocontrativos, etc.) | derived-market-data | Hugging Face (colección TFWM) |
| TS2Vec (referenciado en la card) | no disponible | no disponible | Autocontrativo temporal | no disponible | no disponible |
| TF-C (referenciado en la card) | no disponible | no disponible | Contraste tiempo-frecuencia | no disponible | no disponible |

La model card menciona explícitamente TS2Vec y TF-C como parte de la comparación de 18 encoders del paper TFWM, pero no se proporcionan sus especificaciones numéricas en la información disponible.

## Limitaciones y advertencias

- Licencia `other` con nombre `derived-market-data`: los pesos derivan de datos de mercado, lo que puede imponer restricciones adicionales al uso comercial. Es necesario revisar los términos exactos antes de cualquier despliegue en producción.
- El checkpoint `2019-09` se entrenó sobre un periodo (2019-03 a 2019-08) fuera del conjunto de datos publicado, por lo que no puede reentrenarse desde Market-1T; esto limita la reproducibilidad completa.
- Los checkpoints supervisados no incluyen `config.json`, lo que complica la carga automática y exige fijar manualmente el modo de pooling.
- Riesgo de sobreajuste a un régimen de mercado concreto: cada checkpoint cubre solo seis meses de entrenamiento y un mes de evaluación, en un periodo (2019-2020) que incluye la crisis de la COVID-19; la generalización a otros regímenes no está documentada.
- El modelo está entrenado exclusivamente con acciones estadounidenses en sesión regular a 1 Hz; no se documenta soporte para otros mercados, otros horarios o frecuencias distintas.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta instrucciones; cualquier uso conversacional es inadecuado.
- Sesgos conocidos: no documentados en la información disponible, pero al entrenarse sobre una sección cruzada de 16 acciones por celda, la cobertura del universo puede ser limitada.
- Riesgo de alucinación: no aplica en el sentido habitual, pero las predicciones de retorno son inherentemente ruidosas y no deben interpretarse como garantías.
- Los datos de mercado subyacentes tienen fecha de actualización 2026-09 en el repositorio, pero el contenido cubre 2019-2020; verificar la vigencia antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-supervised-return
- Repositorio de código: https://github.com/fin-ai-lab/tfwm
- Dataset: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-daystore
- Directorio del dataset 1Hz: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-daystore/tree/main/1Hz_daystore
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
- Paper *Towards Financial World Modeling* (TFWM): no disponible el enlace directo en la información proporcionada
