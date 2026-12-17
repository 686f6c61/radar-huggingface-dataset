# autogluon/chronos-bolt-base

## Resumen

Chronos-Bolt (Base) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon (repositorio autogluon) y publicado en noviembre de 2024. Se basa en la arquitectura T5 encoder-decoder (t5-efficient-base) y esta disenado para forecasting zero-shot: predice directamente sobre series que no ha visto durante el entrenamiento, sin necesidad de reentrenamiento. Cuenta con 205 millones de parametros y fue entrenado con casi 100.000 millones de observaciones de series temporales.

Su relevancia radica en la eficiencia: la variante Bolt es hasta 250 veces mas rapida y 20 veces mas eficiente en memoria que los modelos Chronos originales del mismo tamano, gracias a la tokenizacion por parches (patching) y al forecasting multi-paso directo. Ademas, Chronos-Bolt (Base) supera en precision al Chronos (Large) original siendo mas de 600 veces mas rapido, lo que lo convierte en una opcion practica para produccion. Se distribuye bajo licencia Apache 2.0 y esta integrado en AutoGluon y Amazon SageMaker JumpStart.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (t5-efficient-base) |
| Parametros totales | 205.292.928 (~205M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita en la model card; los ejemplos usan contextos de 512 observaciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-Bolt emplea una arquitectura T5 encoder-decoder. El contexto historico de la serie temporal se divide en parches de multiples observaciones que se introducen en el encoder; el decoder utiliza esas representaciones para generar directamente pronosticos por cuantiles en multiples pasos futuros (forecasting multi-paso directo). Esta aproximacion sustituye la generacion autoregresiva token a token de los Chronos originales, lo que explica la mejora de velocidad y memoria.

El entrenamiento se realizo sobre casi 100.000 millones de observaciones de series temporales. La model card no detalla la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). Los modelos de la familia se construyen sobre las variantes t5-efficient (tiny, mini, small, base). La innovacion destacable es el chunking en parches combinado con prediccion directa de cuantiles, que reduce drasticamente el coste de inferencia frente a los Chronos originales.

## Capacidades

- Prediccion de series temporales zero-shot sin reentrenamiento.
- Forecasting probabilistico mediante cuantiles (no solo prediccion puntual).
- Forecasting multi-paso directo (varios horizontes en una sola pasada).
- Soporte de forecasting con covariables (segun la documentacion de AutoGluon).
- Posibilidad de fine-tuning sobre datos propios (documentado en el tutorial de AutoGluon).
- Despliegue como endpoint en Amazon SageMaker JumpStart (CPU y GPU).
- Integracion nativa con AutoGluon TimeSeriesPredictor.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede pronosticar ventas futuras por producto y tienda sin entrenamiento previo, aprovechando su capacidad zero-shot y el forecasting probabilistico por cuantiles para gestionar inventario con intervalos de confianza.
- Planificacion de capacidad en infraestructura: forecasting de metricas de uso (CPU, red, peticiones) con horizontes de decenas de pasos, integrado en pipelines de AutoGluon para anticipar escalado.
- Gestion energetica: prediccion de consumo electrico o produccion renovable a partir de series historicas, con soporte de covariables para incorporar variables exogenas como temperatura o calendario.
- Monitorizacion financiera: proyeccion de series de ingresos, transacciones o indicadores operativos con cuantiles que permiten escenarios pesimista y optimista.
- Mantenimiento predictivo: forecasting de metricas de sensores (vibracion, temperatura) para detectar desviaciones respecto a la prediccion esperada.
- Despliegue en produccion via SageMaker: publicacion de un endpoint de inferencia que recibe series en JSON y devuelve pronosticos, con instancias CPU como ml.c5.2xlarge, adecuado para cargas moderadas sin GPU.
- Evaluacion rapida de series en exploracion de datos: uso en notebooks con AutoGluon para obtener una linea base de forecasting antes de invertir en modelos especificos.

## Benchmarks y rendimiento

La model card no presenta una tabla numerica de benchmarks, sino graficas comparativas (WQL y MASE agregados sobre 27 datasets del paper de Chronos). Los datos cualitativos reportados son:

| Aspecto | Resultado reportado |
|---|---|
| Precision frente a Chronos original | Chronos-Bolt (Base) supera a Chronos (Large) original |
| Velocidad frente a Chronos original | Hasta 250x mas rapido (mismo tamano); mas de 600x frente a Chronos (Large) |
| Eficiencia de memoria | Hasta 20x mas eficiente que Chronos original del mismo tamano |
| Comparacion con modelos estadisticos y deep learning entrenados | Zero-shot Chronos-Bolt supera a modelos entrenados en esos datasets |
| Comparacion con otras foundation models | Supera a otras FMs (algunas preentrenadas en datasets del benchmark) |

No se han publicado valores numericos concretos de WQL o MASE en la informacion disponible; las cifras exactas solo aparecen en las graficas enlazadas de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 205M de parametros, en precision completa (fp32) rondaria ~0,8 GB de pesos; en fp16/bf16 ~0,4 GB. La memoria real depende del tamano de lote y de la longitud de contexto y horizonte.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4090 o superiores. Para cargas de alto throughput se pueden usar A100 o H100, aunque el modelo es pequeno.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: AutoGluon (TimeSeriesPredictor), Amazon SageMaker JumpStart (endpoint gestionado, CPU o GPU), y uso directo con la libreria chronos-forecasting de Amazon Science. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de forecasting).
- Latencia y throughput: la model card reporta que Chronos-Bolt es hasta 250x mas rapido que Chronos original y mas de 600x frente a Chronos (Large) en el escenario de 1024 series, contexto de 512 observaciones y horizonte de 64 pasos; no se dan tiempos absolutos en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-bolt-base | 205M | No disponible (ejemplos con 512 obs.) | Supera a Chronos (Large) original; 250x mas rapido que Chronos mismo tamano | Apache 2.0 | Hugging Face, AutoGluon, SageMaker |
| chronos-bolt-small | 48M | No disponible | Menor capacidad que base; misma familia | Apache 2.0 | Hugging Face |
| chronos-bolt-mini | 21M | No disponible | Menor capacidad; misma familia | Apache 2.0 | Hugging Face |
| chronos-bolt-tiny | 9M | No disponible | Menor capacidad; misma familia | Apache 2.0 | Hugging Face |
| Chronos original (Large) | No disponible en la info | No disponible | Inferior a Chronos-Bolt (Base) en precision y mas de 600x mas lento | Apache 2.0 (segun repo) | Hugging Face |
| amazon/chronos-3-base | No disponible | Mayor que Chronos-Bolt (segun la model card) | Mas preciso y eficiente que Chronos-Bolt; admite condicionamiento por texto | No disponible en la info | Hugging Face |

## Limitaciones y advertencias

- Modelo obsoleto recomendado a migrar: la model card indica que Chronos-3 (amazon/chronos-3-base) es mas preciso, mas eficiente, con mayor contexto y condicionamiento opcional por texto; se recomienda actualizar.
- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un modelo entrenado sobre casi 100.000 millones de observaciones de series temporales, su rendimiento puede degradarse en dominios muy alejados de la distribucion de entrenamiento.
- Riesgo de alucinacion: en forecasting, el riesgo se traduce en pronosticos poco fiables fuera de distribucion o con series con patrones atipicos; el uso de cuantiles ayuda a cuantificar la incertidumbre.
- Limitaciones de contexto o idioma: no aplica el concepto de idioma (modelo numerico); la longitud de contexto no se especifica de forma explicita en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos de la licencia.
- Caveats para produccion: las cifras de velocidad (250x, 600x) corresponden a un escenario concreto (1024 series, contexto 512, horizonte 64) y no deben extrapolarse sin medir; el soporte de covariables y fine-tuning requiere seguir la API de AutoGluon; no es un modelo de lenguaje y no debe usarse para tareas de texto.

## Enlaces

- Hugging Face: https://huggingface.co/autogluon/chronos-bolt-base
- Chronos-3 (sucesor recomendado): https://huggingface.co/amazon/chronos-3-base
- chronos-bolt-tiny: https://huggingface.co/autogluon/chronos-bolt-tiny
- chronos-bolt-mini: https://huggingface.co/autogluon/chronos-bolt-mini
- chronos-bolt-small: https://huggingface.co/autogluon/chronos-bolt-small
- Paper T5: https://arxiv.org/abs/1910.10683
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Tutorial AutoGluon (fine-tuning y covariables): https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-chronos.html
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Repositorio chronos-forecasting: https://github.com/amazon-science/chronos-forecasting
- Grafica de velocidad: https://autogluon.s3.amazonaws.com/images/chronos_bolt_speed.svg
- Grafica de precision: https://autogluon.s3.amazonaws.com/images/chronos_bolt_accuracy.svg
