# amazon/chronos-t5-tiny

## Resumen

Chronos-T5 (Tiny) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon Science y publicado en Hugging Face bajo el identificador `amazon/chronos-t5-tiny`. Pertenece a la familia Chronos, que reformula el problema de forecasting como una tarea de modelado de lenguaje: la serie temporal se escala y cuantiza en una secuencia de tokens discretos, y un modelo tipo T5 se entrena con perdida de entropia cruzada para predecir la continuacion de esa secuencia. En inferencia se muestrean multiples trayectorias futuras que conforman una distribucion predictiva probabilistica.

La version Tiny cuenta con 8.394.496 parametros y se basa en la arquitectura T5-efficient-tiny, con un vocabulario reducido de 4096 tokens (frente a los 32128 del T5 original). Es el miembro mas pequeno de la familia Chronos-T5, que incluye variantes de 8M, 20M, 46M, 200M y 710M de parametros. Su reducido tamano lo hace adecuado para entornos con recursos limitados, inferencia en CPU y despliegues de bajo coste.

El modelo es relevante porque demuestra que las arquitecturas de lenguaje pueden transferirse con exito a la prediccion de series temporales sin entrenamiento especifico por dominio, y porque su licencia Apache 2.0 permite uso comercial sin restricciones. La model card indica que en diciembre de 2026 se publico Chronos-3, que recomienda como sustituto mas preciso y eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder) basada en t5-efficient-tiny |
| Parametros totales | 8.394.496 (8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-T5 utiliza la arquitectura T5 (encoder-decoder) con una unica modificacion respecto al T5 original: el vocabulario se reduce a 4096 tokens, lo que disminuye el numero de parametros. El pipeline transforma la serie temporal mediante escalado y cuantizacion en tokens discretos, que se introducen en el modelo de lenguaje. El entrenamiento emplea perdida de entropia cruzada sobre esos tokens, y en inferencia se muestrean autoregresivamente multiples trayectorias que se mapean de vuelta a valores numericos para obtener una distribucion predictiva.

El entrenamiento se realizo sobre un corpus amplio de series temporales publicas junto con datos sinteticos generados mediante procesos gaussianos. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el enfoque de "lenguaje de series temporales": tratar la prediccion como generacion de tokens permite aprovechar arquitecturas y tecnicas de entrenamiento probadas en modelos de lenguaje.

## Capacidades

- Prediccion probabilistica de series temporales: genera multiples trayectorias futuras para construir intervalos de prediccion (por ejemplo, percentiles 10, 50 y 90).
- Forecasting zero-shot: al ser un modelo fundacional preentrenado, puede predecir series de dominios no vistos durante el entrenamiento sin ajuste fino.
- Soporte de multiples series en batch: el pipeline acepta tensores 1D, listas de tensores 1D o tensores 2D con padding a la izquierda.
- Manejo de contexto historico variable: la longitud de la serie de entrada puede variar segun la aplicacion.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes; es un modelo exclusivamente numerico de forecasting.
- No dispone de capacidades multilingues ni de modos especiales como thinking mode.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede estimar la demanda futura de productos a partir del historial de ventas, generando intervalos de prediccion que permiten planificar inventario con margen de seguridad.
- Planificacion de capacidad en infraestructura: forecasting de metricas como uso de CPU, trafico de red o consumo de energia para anticipar picos y dimensionar recursos.
- Prediccion de series financieras: estimacion de tendencias y rangos de variacion en indicadores economicos o financieros con incertidumbre cuantificada.
- Monitorizacion industrial: prediccion de variables de sensores (temperatura, presion, vibracion) para detectar desviaciones y programar mantenimiento predictivo.
- Gestion energetica: prevision de consumo electrico o generacion renovable (solar, eolica) para optimizar el despacho y el almacenamiento.
- Forecasting en salud publica: prediccion de series como ingresos hospitalarios o incidencia de enfermedades a partir de datos historicos agregados.
- Analisis de series con recursos limitados: gracias a sus 8M de parametros, puede ejecutarse en CPU o en GPUs de gama baja para prototipado rapido y aplicaciones embebidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8M de parametros en bfloat16 el modelo ocupa aproximadamente 16 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, GPUs integradas y CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: libreria `chronos-forecasting` (ChronosPipeline con PyTorch y device_map); despliegue en Amazon SageMaker JumpStart para las variantes Small, Base y Large (la model card no menciona Tiny para JumpStart).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chronos-t5-tiny | 8M | no disponible | Apache 2.0 | Hugging Face |
| chronos-t5-mini | 20M | no disponible | Apache 2.0 | Hugging Face |
| chronos-t5-small | 46M | no disponible | Apache 2.0 | Hugging Face |
| chronos-t5-base | 200M | no disponible | Apache 2.0 | Hugging Face |
| chronos-t5-large | 710M | no disponible | Apache 2.0 | Hugging Face |

La model card tambien menciona `amazon/chronos-3-base` como version recomendada (Chronos-3, publicada en diciembre de 2026) con mayor precision, eficiencia, contexto mas largo y condicionamiento opcional en texto. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card recomienda migrar a Chronos-3 (`amazon/chronos-3-base`) por ser mas preciso y eficiente; Chronos-T5 Tiny puede considerarse una version anterior.
- Al ser un modelo de 8M de parametros, su capacidad de representacion es limitada frente a variantes mayores de la misma familia; puede tener menor precision en series complejas o de alta dimensionalidad.
- Riesgo de alucinacion en sentido numerico: las predicciones son muestras de una distribucion y pueden alejarse de la realidad en regimenes no vistos durante el entrenamiento.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar entradas muy largas.
- No se dispone de informacion sobre sesgos en los datos de entrenamiento ni sobre su composicion exacta.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero conviene revisar el archivo CONTRIBUTING y la seccion Security de la model card para detalles adicionales.
- Para produccion, la model card solo documenta despliegue en SageMaker JumpStart para las variantes Small, Base y Large; el despliegue de Tiny en SageMaker no esta cubierto en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-t5-tiny
- Chronos-3 (version recomendada): https://huggingface.co/amazon/chronos-3-base
- Repositorio companion: https://github.com/amazon-science/chronos-forecasting
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Paper T5: https://arxiv.org/abs/1910.10683
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Publicacion en OpenReview: https://openreview.net/forum?id=gerNCVqqtR
