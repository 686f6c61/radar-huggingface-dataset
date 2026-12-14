# fin-ai-lab/tfwm-supervised-vol

## Resumen

TFWM encoder — Supervised (vol) es un codificador de series temporales financieras desarrollado por fin-ai-lab, publicado como parte del trabajo *Towards Financial World Modeling* (TFWM). Se trata de un transformer de 12 capas y unos 22 millones de parámetros que procesa datos de renta variable estadounidense a 1 Hz y produce representaciones latentes (embeddings) utilizables como extractor de características para tareas posteriores de predicción financiera.

El modelo resuelve un problema concreto: obtener embeddings de mercado que capturen la estructura transversal de un conjunto de acciones en un instante dado. Concretamente, este checkpoint se entrenó de forma supervisada de extremo a extremo con una cabeza MLP para ordenar la sección cruzada de acciones según el cambio de volatilidad realizada en los siguientes 900 segundos, usando una pérdida de ranking por pares. Cada celda de entrenamiento corresponde a un día y un ancla de 5 minutos con 16 acciones de la misma sección cruzada.

Es relevante porque forma parte de una familia de 18 codificadores comparados en el mismo artículo, todos con la misma arquitectura base y entrenados durante 12 pasadas sobre los mismos seis meses de datos, de modo que las diferencias entre ellos se deben principalmente al objetivo de entrenamiento. El repositorio incluye cinco checkpoints, uno por mes de evaluación, cada uno entrenado sobre los seis meses inmediatamente anteriores y sin haber visto nunca el mes de evaluación. La licencia es derivada de datos de mercado y no es de código abierto convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 12 capas, anchura 384, 6 cabezas de atención, MLP de 1536, patch de 8, posiciones sinusoidales |
| Parametros totales | Aproximadamente 22 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (patch de 8 sobre datos a 1 Hz; la ventana exacta no se especifica) |
| Tipos de cuantizacion | No disponible (se distribuyen state dicts en PyTorch, no cuantizaciones) |
| Idiomas soportados | No aplica (modelo numérico de series temporales, no lingüístico) |
| Licencia | other, license_name: derived-market-data |
| Formato de pesos | PyTorch state dicts (`backbone.pt` + `head.pt`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es un transformer estándar de 12 capas con anchura 384, 6 cabezas de atención, MLP de 1536 y posiciones sinusoidales, que opera sobre parches de 8 muestras. La entrada son datos de renta variable estadounidense en sesión regular a 1 Hz con 9 canales de mercado (bid_price, vwap_all, high, low, ask_price, bid_size, ask_size, volume, n) más 11 canales de información de vista calculados en tiempo de carga (estadísticas de normalización por vista y geometría de ventana), lo que da 20 canales en total.

El entrenamiento es supervisado de extremo a extremo con una cabeza MLP que aprende a ordenar la sección cruzada de acciones según el cambio de volatilidad realizada en los siguientes 900 segundos mediante una pérdida de ranking por pares. Los datos provienen del dataset fin-ai-lab/Market-1T-1Hz-2019H2-2020-daystore, organizado por día (un día de negociación por registro, con todos los tickers y objetivos precalculados). El calendario es de 12 pasadas sobre el tramo de seis meses, con LR base de 0,0002, weight decay de 0,05 y batch efectivo de 256. El pooling configurado en entrenamiento es `last`. No se menciona RLHF, DPO ni decodificación especulativa; el modelo es un codificador, no un generador.

## Capacidades

- Extracción de características (feature extraction) sobre series temporales financieras a 1 Hz.
- Generación de embeddings por parche y agregación configurable (`last` para el estado en el momento de decisión, `mean` para análisis latentes).
- Ranking de la sección cruzada de acciones por cambio de volatilidad realizada a 900 segundos.
- Procesamiento de secciones cruzadas de 16 acciones por celda de entrenamiento.
- Uso como backbone congelado o ajustable para sondas de predicción posteriores.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües: es un codificador numérico especializado.

## Casos de uso

- Investigación en modelado de mundo financiero: usar los embeddings como representación del estado de mercado para estudiar dinámicas latentes y comparar objetivos de entrenamiento entre los 18 codificadores de la familia TFWM.
- Predicción de volatilidad realizada: entrenar una sonda ligera sobre el embedding del último parche para estimar el cambio de volatilidad a 900 segundos en una sección cruzada de acciones.
- Ranking transversal de activos: emplear la cabeza entrenada o una sonda propia para ordenar acciones por volatilidad esperada y construir carteras long-short de investigación.
- Aprendizaje por transferencia en finanzas cuantitativas: congelar el backbone y ajustar solo una cabeza para tareas relacionadas (retorno, volumen, liquidez) con pocos datos etiquetados.
- Análisis de regímenes de mercado: proyectar los embeddings medios por día o por ventana para agrupar periodos con estructura de volatilidad similar.
- Validación de pipelines de datos de alta frecuencia: usar los cinco checkpoints con ventanas temporales disjuntas para comprobar la robustez de un pipeline de features ante cambios de periodo.
- Reproducibilidad de investigación: los ejemplos del repositorio de código reentrenan dos codificadores desde cero y comparan el resultado con estos pesos, lo que permite verificar configuraciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que cada carpeta de checkpoint incluye un archivo `xs_ic.json` con el IC transversal de la cabeza en el mes de evaluación, pero no se proporcionan los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB para los aproximadamente 22 millones de parámetros en fp32 (unos 88 MB de pesos) más activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias salvo para procesar grandes volúmenes en paralelo.
- Cabe en GPU consumer: sí, en cualquier modelo moderno (RTX 3060 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo. El despliegue se realiza cargando los state dicts de PyTorch con el código del proyecto (`market_jepa.eval.checkpoints.load_encoder`) o directamente con `torch.load`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFWM supervised (vol) | ~22 M | No disponible | Ranking de volatilidad realizada | derived-market-data | Hugging Face (fin-ai-lab/tfwm-supervised-vol) |
| Otros codificadores TFWM (17 restantes) | ~22 M | No disponible | Distintos objetivos de entrenamiento | derived-market-data | Colección TFWM Pre-Trained Encoders |
| Alternativas de codificación de series temporales financieras | No disponible | No disponible | No disponible | No disponible | No disponible |

Los 17 codificadores restantes de la familia TFWM comparten backbone y calendario de entrenamiento, por lo que son la comparación más directa; difieren únicamente en el objetivo. No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado exclusivamente con renta variable estadounidense en sesión regular durante 2019-2020, un periodo con condiciones de mercado muy específicas; puede no generalizar a otros mercados, horarios o regímenes.
- Riesgo de sobreajuste temporal: cada checkpoint se evalúa en un único mes; los resultados pueden ser sensibles a las condiciones de ese mes concreto.
- El checkpoint `2019-09` se entrenó sobre un tramo (2019-03 a 2019-08) fuera de los datos liberados, por lo que no puede reentrenarse desde el dataset público.
- Limitación de contexto e idioma: no es un modelo lingüístico; no procesa texto ni soporta instrucciones en lenguaje natural.
- Restricciones de licencia: la licencia es `other` con nombre `derived-market-data`; el uso comercial está sujeto a las condiciones de los datos de mercado subyacentes y debe revisarse antes de cualquier despliegue en producción.
- Caveat de producción: los checkpoints supervisados no incluyen `config.json`, por lo que el pooling debe fijarse manualmente (`.pool = "last"` o `"mean"`) en cada sub-backbone tras la carga; ignorar este detalle altera la lectura de los embeddings.
- No se han publicado métricas de benchmarks ni análisis de robustez fuera de muestra más allá del IC transversal por mes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fin-ai-lab/tfwm-supervised-vol
- Repositorio de código: https://github.com/fin-ai-lab/tfwm
- Dataset de entrenamiento: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-daystore
- Subcarpeta del dataset usada: https://huggingface.co/datasets/fin-ai-lab/Market-1T-1Hz-2019H2-2020-daystore/tree/main/1Hz_daystore
- Colección TFWM Pre-Trained Encoders: https://huggingface.co/collections/fin-ai-lab/tfwm-pre-trained-encoders-6ab871e942535b9c6041698d
