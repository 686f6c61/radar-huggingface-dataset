# amazon/chronos-t5-large

## Resumen

Chronos-T5 (Large) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon Science. A diferencia de los modelos de forecasting clasicos, Chronos trata una serie temporal como si fuera texto: escala y cuantiza los valores numericos en una secuencia de tokens y entrena un transformer T5 para predecir la continuacion, lo que permite obtener pronosticos probabilisticos mediante muestreo autoregresivo de multiples trayectorias.

El modelo se basa en la arquitectura T5 encoder-decoder con un vocabulario reducido de 4096 tokens (frente a los 32128 del T5 original) y cuenta con aproximadamente 710 millones de parametros. Se ha entrenado sobre un corpus masivo de series temporales publicas y datos sinteticos generados con procesos gaussianos, lo que le permite funcionar como modelo zero-shot sin necesidad de reentrenamiento especifico por dominio.

Es relevante ahora porque ofrece una alternativa unificada a los metodos estadisticos tradicionales (ARIMA, ETS) y a los modelos especificos por tarea, con capacidad de generalizacion a dominios no vistos. No obstante, el autor recomienda migrar a Chronos-3 (amazon/chronos-3-base), publicado en diciembre de 2026, que mejora precision, eficiencia y longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer T5 encoder-decoder (variante t5-efficient-large) |
| Parametros totales | 708.963.328 (~710M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-T5 utiliza la arquitectura T5 (encoder-decoder) con una modificacion clave: el vocabulario se reduce a 4096 tokens para representar valores numericos cuantizados. El pipeline de preprocesado escala la serie temporal y la discretiza en tokens; el modelo se entrena con perdida de entropia cruzada sobre esos tokens, igual que un modelo de lenguaje. En inferencia, se muestrean multiples trayectorias de forma autoregresiva y se remapean a valores numericos, produciendo una distribucion predictiva en lugar de una unica prediccion puntual.

El entrenamiento se realizo sobre una gran coleccion de series temporales publicas y datos sinteticos generados mediante procesos gaussianos, lo que aporta diversidad de patrones y estacionalidades. La model card no detalla el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no disponible). La innovacion principal es el enfoque de "tokenizar" series temporales para reutilizar la infraestructura y el conocimiento de los modelos de lenguaje, habilitando prediccion zero-shot y probabilistica de forma nativa.

## Capacidades

- Prediccion probabilistica de series temporales mediante muestreo de multiples trayectorias.
- Funcionamiento zero-shot en dominios no vistos durante el entrenamiento.
- Generacion de intervalos de prediccion (cuantiles) a partir de las muestras.
- Soporte de prediccion multivariante y por lotes (batch) mediante tensores 2D con padding.
- Capacidad de manejar distintos horizontes de prediccion configurables (prediction_length).
- Integracion con el ecosistema chronos-forecasting (ChronosPipeline) y con Amazon SageMaker JumpStart.
- No es un modelo de texto: no soporta generacion de lenguaje, codigo, tool calling ni agentes.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede pronosticar ventas futuras por producto o tienda usando el historico como contexto, generando intervalos de confianza utiles para gestion de inventario.
- Planificacion de capacidad en infraestructura: estimar carga de servidores o consumo de recursos a partir de series historicas, aprovechando la capacidad zero-shot para metricas nuevas sin reentrenar.
- Prevision de trafico y afluencia: modelar series de trafico web o afluencia de pasajeros con intervalos de prediccion para dimensionar recursos.
- Gestion energetica: pronosticar consumo electrico o generacion renovable para optimizar despacho y almacenamiento.
- Series financieras y de negocio: generar escenarios probabilisticos de KPIs (ingresos, churn) para analisis de riesgo, usando las muestras como escenarios.
- Monitorizacion industrial: predecir valores de sensores (temperatura, presion) y detectar desviaciones frente a los intervalos esperados.
- Investigacion en forecasting: servir como baseline fundacional en estudios comparativos frente a metodos estadisticos o modelos especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper "Chronos: Learning the Language of Time Series" (arXiv:2403.07815) para resultados experimentales, pero los valores concretos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4-1,5 GB en bfloat16/fp16 para los 710M de parametros, mas memoria adicional para el contexto y el numero de muestras. En fp32 rondaria 2,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o L4 para despliegues de produccion con lotes grandes.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: libreria chronos-forecasting (ChronosPipeline), Amazon SageMaker JumpStart (autogluon-forecasting-chronos-t5-large). No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del numero de muestras y del horizonte de prediccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| chronos-t5-large | ~710M | No disponible | Apache 2.0 | Modelo de este analisis |
| chronos-t5-base | 200M | No disponible | Apache 2.0 | Misma familia, menor coste |
| chronos-t5-small | 46M | No disponible | Apache 2.0 | Misma familia, muy ligero |
| amazon/chronos-3-base | No disponible | Mayor que Chronos-T5 (segun model card) | No disponible en la informacion | Version recomendada por el autor |

La model card indica que Chronos-3 es "mucho mas preciso, mas eficiente, con contexto mas largo y condicionamiento opcional en texto", pero no se proporcionan cifras concretas en la informacion disponible.

## Limitaciones y advertencias

- Modelo obsoleto respecto a Chronos-3: el propio autor recomienda migrar a amazon/chronos-3-base.
- Longitud de contexto no documentada en la informacion disponible; series muy largas pueden requerir truncado o ventanas.
- Es un modelo numerico: no procesa texto ni proporciona explicaciones; no sirve para tareas de lenguaje.
- Riesgo de predicciones poco fiables en dominios muy alejados de los datos de entrenamiento (zero-shot no garantiza precision).
- La cuantizacion en 4096 tokens introduce error de discretizacion en los valores.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos completos del repositorio.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion proporcionada.
- El muestreo probabilistico requiere fijar el numero de muestras y la semilla para reproducibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-t5-large
- Repositorio companion: https://github.com/amazon-science/chronos-forecasting
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Paper T5: https://arxiv.org/abs/1910.10683
- Version recomendada: https://huggingface.co/amazon/chronos-3-base
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Modelos hermanos: https://huggingface.co/amazon/chronos-t5-tiny, https://huggingface.co/amazon/chronos-t5-mini, https://huggingface.co/amazon/chronos-t5-small, https://huggingface.co/amazon/chronos-t5-base
