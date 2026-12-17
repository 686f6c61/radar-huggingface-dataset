# autogluon/chronos-t5-base

## Resumen

Chronos-T5 (Base) es un modelo fundacional de predicción de series temporales desarrollado por Amazon Science y distribuido bajo el espacio `autogluon` en Hugging Face. Su planteamiento es inusual: trata una serie temporal como si fuera texto. La serie se escala y cuantiza en una secuencia de tokens discretos, y un transformer T5 se entrena con pérdida de entropía cruzada sobre esos tokens. En inferencia se muestrean múltiples trayectorias futuras de forma autorregresiva, lo que produce predicciones probabilísticas en lugar de una única estimación puntual.

El modelo tiene 201.374.976 parámetros (aproximadamente 200M), está basado en `t5-efficient-base` y se diferencia del T5 original en el tamaño del vocabulario: 4096 tokens frente a 32128, lo que reduce el número de parámetros. Se entrenó sobre un gran corpus de series temporales públicas más datos sintéticos generados con procesos gaussianos. Forma parte de una familia de cinco tamaños (tiny 8M, mini 20M, small 46M, base 200M y large 710M).

Es relevante porque permite hacer forecasting zero-shot sobre series nunca vistas, sin reentrenamiento específico por dominio, con licencia Apache 2.0 y 55.515 descargas acumuladas. No obstante, el propio autor recomienda migrar a Chronos-Bolt (hasta 250 veces más rápido y con un 5% menos de error) o a Chronos-3, más preciso y con contexto más largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (t5-efficient-base) con vocabulario reducido a 4096 tokens |
| Parametros totales | 201.374.976 (~200M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite bfloat16/float32 en carga) |
| Idiomas soportados | no aplica / no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Chronos-T5 se basa en la arquitectura T5 (encoder-decoder) descrita en el paper arXiv:1910.10683. La adaptacion clave es la tokenizacion de la serie temporal: los valores se escalan y se cuantizan en un vocabulario de 4096 bins, de modo que el modelo recibe una secuencia de tokens numericos equivalente a una frase. El entrenamiento usa pérdida de entropía cruzada estandar de lenguaje, lo que permite reutilizar infraestructura y recetas de entrenamiento de modelos de lenguaje.

El corpus de entrenamiento combina un gran conjunto de series temporales publicas con series sinteticas generadas mediante procesos gaussianos, lo que aporta diversidad de patrones (tendencias, estacionalidad, ruido) y mejora la generalizacion zero-shot. En inferencia, el modelo muestrea autorregresivamente varias trayectorias futuras y las mapea de vuelta a valores numericos; el conjunto de muestras constituye una distribucion predictiva de la que se extraen cuantiles (por ejemplo, intervalos del 80%). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Prediccion probabilistica de series temporales univariadas mediante muestreo de multiples trayectorias.
- Forecasting zero-shot sobre series no vistas durante el entrenamiento, sin ajuste fino.
- Extraccion de intervalos de prediccion (cuantiles 0.1, 0.5, 0.9 en el ejemplo oficial).
- Procesamiento por lotes: el pipeline acepta tensores 1D, listas de tensores 1D o tensores 2D con padding a la izquierda.
- Integracion con la libreria `transformers` y con el pipeline `time-series-forecasting`.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Soporte en AutoGluon-TimeSeries y despliegue en Amazon SageMaker JumpStart (tamanos small, base y large).
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas: es un modelo numerico especializado.

## Casos de uso

- Prediccion de demanda en retail: el modelo recibe el historial de ventas de un producto y devuelve una distribucion de demanda futura; los cuantiles permiten dimensionar stock con niveles de servicio objetivo sin entrenar un modelo por SKU.
- Planificacion de capacidad en infraestructura: series de uso de CPU, memoria o peticiones por minuto se pasan al pipeline para anticipar picos y programar escalado; el enfoque zero-shot evita reentrenar por cada servicio.
- Prevision de pasajeros y trafico: el ejemplo oficial usa el dataset AirPassengers con `prediction_length=12`; el mismo patron sirve para aforos, vuelos o trafico urbano con intervalos de confianza.
- Gestion energetica: prediccion de consumo electrico o generacion solar a partir de historicos horarios, usando los intervalos del 80% para reservas de capacidad y compra de energia.
- Monitorizacion de metricas de negocio: proyeccion de ingresos, churn o tickets de soporte por semana para alertas tempranas cuando la trayectoria muestreada se desvia del rango esperado.
- Investigacion en series temporales: linea base reproducible para comparar metodos de forecasting, gracias a la licencia Apache 2.0 y a la disponibilidad de cinco tamanos de la familia.
- Relleno y deteccion de anomalias: comparar la prediccion con el valor observado permite marcar desviaciones; util en sensores industriales o telemetria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper arXiv:2403.07815 para los resultados experimentales, pero no incluye tablas numericas en el contenido proporcionado. Como referencia cualitativa del propio autor, Chronos-Bolt reduce el error un 5% y es hasta 250 veces mas rapido que Chronos-T5.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en bfloat16 para los 200M de parametros, mas el coste de las muestras generadas (escala con `num_samples` y `prediction_length`).
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para series cortas y pocos samples.
- GPU recomendadas para produccion con lotes grandes: A10G, L4, A100 o H100; el cuello de botella suele ser el numero de trayectorias muestreadas, no el modelo.
- Opciones de despliegue: `ChronosPipeline` del repositorio `amazon-science/chronos-forecasting`, integracion en AutoGluon-TimeSeries, Amazon SageMaker JumpStart, y endpoints compatibles con text-generation-inference segun los tags del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente de `num_samples`, longitud de contexto y longitud de prediccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-t5-base | ~200M | no disponible | T5 encoder-decoder con tokenizacion de series | Apache 2.0 | Hugging Face (`autogluon/chronos-t5-base`) |
| chronos-t5-large | ~710M | no disponible | Igual, mayor capacidad | Apache 2.0 | Hugging Face (`amazon/chronos-t5-large`) |
| chronos-t5-small | ~46M | no disponible | Igual, menor coste | Apache 2.0 | Hugging Face (`amazon/chronos-t5-small`) |
| Chronos-Bolt | no disponible | no disponible | Variante mas rapida y precisa segun el autor | Apache 2.0 (familia Chronos) | Hugging Face / AutoGluon |
| Chronos-3 | no disponible | mayor que Chronos-T5 segun el autor | Version 2026 con condicionamiento opcional en texto | no disponible | Hugging Face (`amazon/chronos-3-base`) |

## Limitaciones y advertencias

- Modelo obsoleto por recomendacion del propio autor: la model card sugiere migrar a Chronos-Bolt o Chronos-3, mas precisos y eficientes.
- Solo series univariadas en el uso documentado; no se describe soporte multivariante en la informacion disponible.
- La cuantizacion en 4096 bins introduce error de discretizacion, especialmente en series con rangos dinamicos amplios o valores extremos.
- El forecasting es probabilistico por muestreo: los resultados varian entre ejecuciones y requieren fijar semilla para reproducibilidad.
- Riesgo de predicciones poco fiables en regimenes fuera de distribucion (cambios estructurales, shocks) no representados en el corpus de entrenamiento.
- La longitud de contexto no esta documentada en la informacion disponible; series muy largas pueden requerir truncado o ventaneo.
- No es un modelo linguistico: no procesa texto ni responde instrucciones, pese a los tags `text2text-generation` y `text-generation-inference`.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero conviene revisar el aviso de seguridad y las condiciones del repositorio companion.
- El repositorio ocupa 1,6 GB, mayor que el peso del modelo, por artefactos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autogluon/chronos-t5-base
- Version equivalente en el espacio de Amazon: https://huggingface.co/amazon/chronos-t5-base
- Chronos-3 (recomendado por el autor): https://huggingface.co/amazon/chronos-3-base
- Repositorio companion: https://github.com/amazon-science/chronos-forecasting
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Paper T5: https://arxiv.org/abs/1910.10683
- Documentacion AutoGluon-TimeSeries: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-chronos.html
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Mirror de terceros: https://huggingface.co/anchovy/autogluon-chronos-t5-base
