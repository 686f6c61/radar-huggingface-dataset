# autogluon/chronos-bolt-tiny

## Resumen

Chronos-Bolt Tiny es un modelo fundacional de prediccion de series temporales desarrollado por Amazon (bajo la organizacion autogluon en Hugging Face). Se trata de un modelo de 9 millones de parametros basado en la arquitectura T5 encoder-decoder, entrenado sobre casi 100.000 millones de observaciones de series temporales, y disenado para realizar predicciones zero-shot sin necesidad de ajuste previo en el dominio objetivo.

Su relevancia radica en que combina una precision superior a los modelos estadisticos clasicos y a los modelos de deep learning entrenados especificamente en cada dataset, con una eficiencia computacional notable: es hasta 250 veces mas rapido y 20 veces mas eficiente en memoria que los modelos Chronos originales del mismo tamano. El modelo trocea el contexto historico en parches de multiples observaciones que alimentan al encoder, y el decoder genera directamente pronosticos por cuantiles en multiples pasos futuros (prediccion directa multi-paso).

La version Tiny es la mas pequena de la familia Chronos-Bolt, que incluye tambien variantes Mini (21M), Small (48M) y Base (205M). Existe una version posterior, Chronos-3, que el autor recomienda como sustituta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (basada en t5-efficient-tiny) |
| Parametros totales | 8.652.672 (aproximadamente 9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de rendimiento usa contexto de 512 observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-Bolt Tiny emplea la arquitectura T5 encoder-decoder, concretamente la variante t5-efficient-tiny. El modelo divide el contexto historico de la serie temporal en parches de multiples observaciones, que se introducen en el encoder. El decoder utiliza esas representaciones para generar directamente pronosticos por cuantiles a traves de multiples pasos futuros, una tecnica conocida como prediccion directa multi-paso (direct multi-step forecasting).

El entrenamiento se realizo sobre casi 100.000 millones de observaciones de series temporales. No se proporciona en la informacion disponible el detalle de la composicion del dataset, el numero exacto de tokens ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion tecnica destacable es el enfoque de parcheo y prediccion directa multi-paso, que permite que los modelos Chronos-Bolt sean hasta 250 veces mas rapidos y 20 veces mas eficientes en memoria que los Chronos originales del mismo tamano, manteniendo o mejorando la precision.

## Capacidades

- Prediccion de series temporales zero-shot sin ajuste previo en el dominio objetivo.
- Generacion de pronosticos probabilistas mediante cuantiles.
- Prediccion directa multi-paso (multi-step forecasting).
- Soporte de forecasting con covariables (segun la model card).
- Posibilidad de fine-tuning para dominios especificos (mencionado en la documentacion de AutoGluon).
- Integracion con AutoGluon TimeSeries y despliegue en Amazon SageMaker.
- No es un modelo de texto: no soporta generacion de lenguaje, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede pronosticar ventas futuras por producto o tienda sin entrenamiento especifico, usando el historico como contexto y generando cuantiles para planificar inventario con margenes de seguridad.
- Gestion de energia y prevision de carga: util para predecir consumo electrico horario o diario en redes de distribucion, aprovechando su capacidad zero-shot y su bajo coste computacional para ejecutarse en CPU.
- Monitorizacion de infraestructura: prediccion de metricas de sistemas (uso de CPU, latencia, trafico de red) para detectar anomalias y planificar capacidad, con despliegue ligero en entornos de produccion.
- Prevision financiera de series cortas: estimacion de ingresos, flujos de caja o indicadores economicos mensuales con intervalos de confianza derivados de los cuantiles generados.
- Planificacion de recursos humanos: prediccion de volumen de llamadas o tickets de soporte por franja horaria para dimensionar turnos de atencion.
- Investigacion academica en series temporales: uso como baseline zero-shot en benchmarks de forecasting, dado su bajo coste de inferencia y su disponibilidad bajo licencia Apache 2.0.
- Despliegue en SageMaker: la model card documenta el despliegue como endpoint de inferencia en instancias CPU o GPU, adecuado para integraciones empresariales con datos en formato JSON.

## Benchmarks y rendimiento

La model card indica que Chronos-Bolt supera en precision (WQL y MASE agregados sobre 27 datasets) a modelos estadisticos clasicos, a modelos de deep learning entrenados en esos datasets y a otros modelos fundacionales, y que Chronos-Bolt Base supera a Chronos Large siendo mas de 600 veces mas rapido. Sin embargo, no se proporcionan cifras numericas concretas de benchmarks en la informacion disponible.

No se han publicado resultados de benchmarks numericos detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 9M de parametros, el peso en precision completa (fp32) ocupa alrededor de 35 MB; en fp16 aproximadamente 17 MB. La memoria adicional depende del tamano del lote y del contexto, pero es muy reducida.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo puede ejecutarse incluso en CPU. No se requieren A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU.
- Opciones de despliegue: AutoGluon TimeSeries, Amazon SageMaker (JumpStart), y el paquete chronos-forecasting de amazon-science. No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: la model card indica que Chronos-Bolt es hasta 250 veces mas rapido que Chronos original del mismo tamano, pero no se proporcionan cifras absolutas de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-bolt-tiny | 9M | no disponible (ejemplo con 512 obs.) | Zero-shot; supera a modelos estadisticos y DL segun la model card | Apache 2.0 | Hugging Face |
| chronos-bolt-mini | 21M | no disponible | Mayor precision que Tiny segun la familia | Apache 2.0 | Hugging Face |
| chronos-bolt-small | 48M | no disponible | Mayor precision que Mini segun la familia | Apache 2.0 | Hugging Face |
| chronos-bolt-base | 205M | no disponible | Supera a Chronos Large siendo >600x mas rapido | Apache 2.0 | Hugging Face |
| Chronos original (Large) | no disponible | no disponible | Inferior a Chronos-Bolt Base y mucho mas lento | Apache 2.0 | Hugging Face |
| Chronos-3 Base | no disponible | mayor que Chronos-Bolt | Version recomendada por el autor, mas precisa y eficiente | no disponible | Hugging Face (amazon/chronos-3-base) |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en series temporales: no soporta texto, codigo, vision ni otras modalidades.
- Riesgo de alucinacion en el sentido de pronosticos poco fiables cuando el historico es atipico, muy corto o contiene cambios de regimen no vistos en entrenamiento.
- No se dispone de informacion sobre sesgos especificos ni sobre la composicion del dataset de entrenamiento, lo que limita la evaluacion de su comportamiento en dominios concretos.
- La longitud de contexto no esta documentada en la informacion disponible; el ejemplo de rendimiento usa 512 observaciones, pero no se confirma como limite maximo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del proyecto Chronos y de AutoGluon para integraciones en produccion.
- El autor recomienda migrar a Chronos-3 (amazon/chronos-3-base) por ser mas preciso, eficiente y con contexto mas largo y condicionamiento opcional en texto.
- Al ser un modelo de 9M de parametros, su capacidad de representacion es limitada en comparacion con las variantes mayores de la familia; para series complejas o contextos largos puede ser preferible Mini, Small o Base.

## Enlaces

- Hugging Face: https://huggingface.co/autogluon/chronos-bolt-tiny
- Chronos-3 Base (version recomendada): https://huggingface.co/amazon/chronos-3-base
- Paper Chronos (arXiv:2403.07815): https://arxiv.org/abs/2403.07815
- Paper T5 (arXiv:1910.10683): https://arxiv.org/abs/1910.10683
- Repositorio chronos-forecasting: https://github.com/amazon-science/chronos-forecasting
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Tutorial de AutoGluon para Chronos: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-chronos.html
- Metrica WQL en AutoGluon: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-metrics.html#autogluon.timeseries.metrics.WQL
- Metrica MASE en AutoGluon: https://auto.gluon.ai/stable/tutorials/timeseries/forecasting-metrics.html#autogluon.timeseries.metrics.MASE
- Grafico de velocidad: https://autogluon.s3.amazonaws.com/images/chronos_bolt_speed.svg
- Grafico de precision: https://autogluon.s3.amazonaws.com/images/chronos_bolt_accuracy.svg
