# autogluon/chronos-bolt-small

## Resumen

Chronos-Bolt Small es un modelo fundacional de prediccion de series temporales desarrollado por Amazon (equipo AutoGluon), disenado para realizar forecasting zero-shot sin necesidad de entrenamiento especifico en el dominio objetivo. Se basa en la arquitectura encoder-decoder de T5 (t5-efficient-small) y ha sido entrenado sobre cerca de 100.000 millones de observaciones de series temporales. Con 47,7 millones de parametros, es la tercera variante de la familia Chronos-Bolt, entre mini (21M) y base (205M).

El modelo resuelve el problema del forecasting de series temporales mediante un enfoque de parcheado (patching): divide el contexto historico en fragmentos de multiples observaciones que alimentan al encoder, y el decoder genera directamente pronosticos cuantilicos multi-paso (direct multi-step forecasting). Frente a los Chronos originales del mismo tamano, Chronos-Bolt es hasta 250 veces mas rapido, 20 veces mas eficiente en memoria y mas preciso, lo que lo hace especialmente adecuado para entornos de produccion con alto volumen de series.

Su relevancia actual radica en que ofrece rendimiento competitivo o superior a modelos estadisticos clasicos y modelos de deep learning entrenados especificamente en cada dataset, sin necesidad de reentrenamiento. No obstante, el autor recomienda migrar a Chronos-3 (amazon/chronos-3-base), lanzado en diciembre de 2026, por su mayor precision, eficiencia y contexto ampliado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (t5-efficient-small) |
| Parametros totales | 47.718.016 (~48M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de rendimiento usa contexto de 512 observaciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-Bolt emplea la arquitectura T5 encoder-decoder en su variante eficiente t5-efficient-small. El mecanismo clave consiste en dividir la serie temporal historica en parches de multiples observaciones consecutivas, que se proyectan como tokens de entrada al encoder. El decoder genera de forma directa los pronosticos cuantilicos para multiples pasos futuros, evitando la generacion autoregresiva paso a paso que caracteriza a los Chronos originales. Este diseno de forecasting directo multi-paso es la causa principal de la mejora de velocidad (hasta 250x) y eficiencia de memoria (hasta 20x) respecto a los Chronos originales del mismo tamano.

El entrenamiento se realizo sobre aproximadamente 100.000 millones de observaciones de series temporales, lo que permite al modelo generalizar a dominios no vistos durante el entrenamiento (zero-shot). La model card no detalla la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, que en cualquier caso no resultan directamente aplicables a un modelo de forecasting numerico. La innovacion tecnica destacable es el enfoque de parcheado combinado con decodificacion directa multi-paso con cuantiles.

## Capacidades

- Prediccion zero-shot de series temporales sin entrenamiento especifico en el dominio.
- Forecasting probabilistico mediante prediccion de cuantiles (no solo punto).
- Forecasting multi-paso directo (multiples pasos futuros en una sola pasada del decoder).
- Soporte de forecasting con covariables (variables exogenas) segun la documentacion de AutoGluon.
- Capacidad de fine-tuning sobre datos propios (documentado en el tutorial de AutoGluon).
- Procesamiento por lotes de multiples series (el benchmark de velocidad usa 1.024 series simultaneas).
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento conversacional: es un modelo exclusivamente numerico para series temporales.

## Casos de uso

- Prediccion de demanda en retail y logistica: el modelo puede generar pronosticos de ventas por producto y tienda en modo zero-shot, procesando lotes de miles de series en paralelo gracias a su eficiencia computacional, sin necesidad de entrenar un modelo por SKU.
- Gestion de energia y prevision de carga electrica: util para predecir consumo horario o diario en redes electricas, con cuantiles que permiten dimensionar reservas y margenes de seguridad ante incertidumbre.
- Monitorizacion de infraestructuras y metricas de sistemas: prediccion de metricas de CPU, memoria, latencia o trafico de red para anticipar saturaciones y activar escalado preventivo en pipelines de observabilidad.
- Planificacion financiera y presupuestaria: generacion de escenarios de ingresos, gastos o flujos de caja con intervalos de confianza derivados de los cuantiles, adecuado para analisis de sensibilidad.
- Mantenimiento predictivo industrial: prevision de lecturas de sensores (vibracion, temperatura, presion) para detectar desviaciones antes de que se conviertan en fallos, aprovechando el soporte de covariables para incorporar variables de contexto.
- Despliegue en produccion via SageMaker o AutoGluon: el modelo puede servirse como endpoint en instancias CPU (por ejemplo ml.c5.2xlarge) o GPU, recibiendo series en JSON y devolviendo pronosticos, lo que facilita su integracion en arquitecturas de microservicios.
- Forecasting en movilidad y trafico: prediccion de afluencia de pasajeros o congestion viaria a partir de series historicas, con capacidad de manejar multiples horizontes temporales en una sola inferencia.

## Benchmarks y rendimiento

La model card reporta que Chronos-Bolt supera en precision (WQL para probabilistico y MASE para punto) a modelos estadisticos clasicos y modelos de deep learning entrenados especificamente en los datasets del benchmark, agregado sobre 27 datasets. Tambien indica que Chronos-Bolt (Base) supera al Chronos original (Large) en precision siendo mas de 600 veces mas rapido. Sin embargo, no se proporcionan cifras numericas concretas de WQL ni MASE en la informacion disponible, solo graficas referenciadas externamente.

| Metrica | Resultado |
|---|---|
| WQL (agregado 27 datasets) | No disponible en cifras; se reporta superior a modelos estadisticos y deep learning entrenados en dominio |
| MASE (agregado 27 datasets) | No disponible en cifras; se reporta superior a modelos estadisticos y deep learning entrenados en dominio |
| Velocidad vs Chronos original | Hasta 250x mas rapido (mismo tamano) |
| Memoria vs Chronos original | Hasta 20x mas eficiente |
| Benchmark de velocidad | 1.024 series, contexto 512, horizonte 64 pasos |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~48M de parametros en safetensors (repo de 0,2 GB), la inferencia en precision completa requiere aproximadamente 0,2-0,5 GB de memoria, y menos aun con cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100, etc. No requiere GPU de gama alta.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: AutoGluon (TimeSeriesPredictor), Amazon SageMaker (JumpStartModel, instancias CPU como ml.c5.2xlarge o GPU), y despliegue directo con la libreria chronos-forecasting de Amazon Science.
- Latencia y throughput estimados: no se proporcionan cifras absolutas en la informacion disponible; se indica que es hasta 250x mas rapido que Chronos original del mismo tamano en el benchmark de 1.024 series con contexto 512 y horizonte 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-bolt-small | 48M | No disponible (ejemplo con 512) | Superior a modelos estadisticos y DL en dominio; 250x mas rapido que Chronos original | Apache 2.0 | Hugging Face (autogluon/chronos-bolt-small) |
| chronos-bolt-mini | 21M | No disponible | Menor capacidad que small; misma familia | Apache 2.0 | Hugging Face |
| chronos-bolt-base | 205M | No disponible | Supera a Chronos original Large con >600x velocidad | Apache 2.0 | Hugging Face |
| Chronos original (Large) | Mayor que Bolt | No disponible | Inferior en precision a Bolt Base; mucho mas lento | Apache 2.0 | Hugging Face |
| amazon/chronos-3-base | No disponible | Mayor que Bolt (contexto ampliado) | Mas preciso y eficiente; condicionamiento opcional en texto | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo exclusivamente numerico para series temporales: no procesa texto, imagenes ni codigo; no debe evaluarse como un LLM.
- Riesgo de alucinacion en el sentido de pronosticos poco fiables cuando la serie presenta regimenes no vistos, cambios estructurales o datos atipicos; el forecasting zero-shot no garantiza calibracion en dominios muy alejados del entrenamiento.
- Limitacion de contexto: la longitud maxima de contexto no esta documentada en la informacion disponible; el ejemplo de rendimiento usa 512 observaciones, por lo que series muy largas pueden requerir truncado o ventaneo.
- El autor recomienda explicitamente migrar a Chronos-3 (amazon/chronos-3-base) por mayor precision, eficiencia y contexto; Chronos-Bolt puede considerarse una generacion anterior.
- Sin datos de sesgos: al ser un modelo numerico, no aplican sesgos linguisticos, pero si posibles sesgos derivados de la distribucion del dataset de entrenamiento (dominios sobrerrepresentados).
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, con obligacion de incluir aviso de licencia y atribucion.
- Caveat de produccion: no se documentan cifras absolutas de latencia ni de calibracion de cuantiles; conviene validar el rendimiento en el dominio concreto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/autogluon/chronos-bolt-small
- Chronos-3 (version recomendada): https://huggingface.co/amazon/chronos-3-base
- chronos-bolt-tiny: https://huggingface.co/autogluon/chronos-bolt-tiny
- chronos-bolt-mini: https://huggingface.co/autogluon/chronos-bolt-mini
- chronos-bolt-base: https://huggingface.co/autogluon/chronos-bolt-base
- Paper T5: https://arxiv.org/abs/1910.10683
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Tutorial AutoGluon forecasting con Chronos: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-chronos.html
- Repositorio chronos-forecasting: https://github.com/amazon-science/chronos-forecasting
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Documentacion de metricas WQL y MASE: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-metrics.html
