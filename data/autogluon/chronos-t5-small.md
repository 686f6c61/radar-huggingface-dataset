# autogluon/chronos-t5-small

## Resumen

Chronos-T5 (Small) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon (repositorio `autogluon/chronos-t5-small`), que aborda el forecasting como un problema de modelado de lenguaje. La serie temporal se escala y cuantiza en una secuencia de tokens discretos y se entrena un modelo T5 con perdida de entropia cruzada; en inferencia se muestrean multiples trayectorias autoregresivas para obtener una distribucion predictiva.

Con 46,15 millones de parametros y arquitectura encoder-decoder derivada de `t5-efficient-small`, es la variante intermedia de la familia Chronos-T5 (8M, 20M, 46M, 200M y 710M). Su relevancia radica en que ofrece forecasting probabilista zero-shot sin entrenamiento especifico por serie, con licencia Apache 2.0 y un coste computacional muy bajo.

Nota: el autor recomienda migrar a Chronos-3 (`amazon/chronos-3-base`), presentado en diciembre de 2026 como mas preciso, mas eficiente y con contexto mas largo y condicionamiento opcional en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, variante efficient-small) |
| Parametros totales | 46.154.240 (46M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo oficial usa bfloat16) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5 (encoder-decoder) descrita en arXiv:1910.10683, con una unica modificacion: el vocabulario se reduce de 32.128 a 4.096 tokens, lo que disminuye el numero de parametros. El pipeline transforma la serie historica mediante escalado y cuantizacion en tokens discretos, y el modelo se entrena con perdida de entropia cruzada sobre esas secuencias. En inferencia, se muestrean multiples trayectorias futuras de forma autoregresiva y se reasignan a valores numericos, produciendo una distribucion predictiva (cuantiles 0,1 / 0,5 / 0,9 en el ejemplo oficial).

El entrenamiento combina un corpus amplio de series temporales publicas con datos sinteticos generados mediante procesos gaussianos. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma estandar a este tipo de modelo). Los detalles completos se remiten al paper arXiv:2403.07815.

## Capacidades

- Prediccion probabilista de series temporales univariadas zero-shot, sin reentrenamiento por serie.
- Generacion de multiples trayectorias muestreadas para estimar intervalos de prediccion (cuantiles).
- Procesamiento por lotes: acepta tensores 1D, listas de tensores 1D o tensores 2D con padding a la izquierda.
- Forecasting a distintos horizontes (`prediction_length` configurable).
- Integracion nativa con `transformers` y con el paquete `chronos-forecasting`.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: es un modelo numerico especializado.

## Casos de uso

- Planificacion de demanda en retail: introducir el historial de ventas por SKU como contexto y muestrear la distribucion de demanda futura para dimensionar stock y calcular niveles de servicio.
- Gestion de capacidad en infraestructura: predecir carga de CPU, memoria o trafico de red a partir de metricas historicas y usar los cuantiles para politicas de autoescalado.
- Prediccion de consumo energetico: forecasting horario o diario de consumo electrico para optimizar compra de energia y despacho.
- Monitorizacion industrial (mantenimiento predictivo): proyectar sensores de vibracion o temperatura y detectar desviaciones respecto al intervalo de prediccion.
- Planificacion financiera y de tesoreria: estimar flujos de caja o ingresos con intervalos de confianza para escenarios conservador y optimista.
- Forecasting en pipelines de AutoGluon TimeSeries: el modelo se integra como predictor base dentro de `autogluon.timeseries` para ensembles y comparativas.
- Despliegue gestionado en Amazon SageMaker JumpStart: uso como endpoint preconfigurado (`autogluon-forecasting-chronos-t5-small`) en arquitecturas AWS.
- Evaluacion rapida de series nuevas: al ser zero-shot y de 46M de parametros, sirve como linea base en prototipos antes de entrenar modelos especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper arXiv:2403.07815 para los resultados experimentales, pero no incluye tablas numericas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 para los pesos (46M de parametros, repo de 0,4 GB); el consumo real depende del tamano del lote y de la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `chronos-forecasting` (pipeline oficial), `transformers`, Amazon SageMaker JumpStart; los tags indican compatibilidad con text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-t5-small | 46M | no disponible | T5 encoder-decoder, tokens cuantizados | Apache 2.0 | Hugging Face (autogluon/amazon) |
| chronos-t5-mini | 20M | no disponible | T5 encoder-decoder | Apache 2.0 | Hugging Face |
| chronos-t5-base | 200M | no disponible | T5 encoder-decoder | Apache 2.0 | Hugging Face |
| chronos-t5-large | 710M | no disponible | T5 encoder-decoder | Apache 2.0 | Hugging Face |
| chronos-3-base | no disponible | mayor que Chronos-T5 (segun la model card) | no disponible | no disponible | Hugging Face (amazon) |

## Limitaciones y advertencias

- Modelo obsoleto respecto a Chronos-3: la propia model card recomienda actualizar a `amazon/chronos-3-base`.
- Solo forecasting univariado: no modela explicitamente covarianzas entre series ni variables exogenas.
- Riesgo de predicciones poco fiables fuera de la distribucion de datos de entrenamiento o con series muy cortas.
- La cuantizacion de la serie introduce error numerico, especialmente en series con rangos dinamicos amplios o valores atipicos.
- No soporta texto, codigo ni otras modalidades; los tags de `text-generation-inference` no implican capacidades linguisticas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar las obligaciones de distribucion si se modifica.
- No se han publicado en la informacion disponible detalles de sesgos, idiomas ni limites de contexto.
- El repo se actualizo por ultima vez en diciembre de 2026; conviene verificar la vigencia de la version antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/autogluon/chronos-t5-small
- Version recomendada (Chronos-3): https://huggingface.co/amazon/chronos-3-base
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Paper T5: https://arxiv.org/abs/1910.10683
- Repositorio chronos-forecasting: https://github.com/amazon-science/chronos-forecasting
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Variantes: https://huggingface.co/amazon/chronos-t5-tiny, https://huggingface.co/amazon/chronos-t5-mini, https://huggingface.co/amazon/chronos-t5-base, https://huggingface.co/amazon/chronos-t5-large
