# amazon/chronos-t5-mini

## Resumen

Chronos-T5 (Mini) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon Science. A diferencia de los modelos de forecasting clasicos, Chronos trata la prediccion como una tarea de modelado de lenguaje: la serie temporal se escala y cuantiza en una secuencia de tokens discretos, y un transformer encoder-decoder de arquitectura T5 se entrena con perdida de entropia cruzada para predecir la continuacion de esa secuencia. En inferencia, se muestrean multiples trayectorias de forma autorregresiva para obtener una distribucion predictiva probabilistica.

Con 20,4 millones de parametros, es la segunda variante mas pequena de la familia Chronos-T5 (que va de 8M a 710M). Su reducido tamano lo hace adecuado para despliegue en CPU, dispositivos con recursos limitados y escenarios de forecasting masivo donde el coste de inferencia importa. El modelo se entreno sobre un gran corpus de series temporales publicas y datos sinteticos generados con procesos gaussianos, lo que le permite generalizar a dominios no vistos sin reentrenamiento.

Es relevante ahora porque los modelos fundacionales de series temporales estan desplazando a los metodos estadisticos tradicionales (ARIMA, ETS) y a los modelos especificos por dominio en tareas de prediccion zero-shot. Ademas, el autor ha publicado una actualizacion (Chronos-3) que recomienda como sustituta para nuevas implementaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (transformer) con vocabulario reducido de 4096 tokens |
| Parametros totales | 20.456.192 (aprox. 20M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | no aplica (modelo numerico de series temporales; el campo de idiomas no esta disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-T5-Mini se basa en la arquitectura T5 (paper arXiv:1910.10683), en concreto en la variante t5-efficient-mini de Google. La unica modificacion respecto al T5 original es el tamano del vocabulario: 4096 tokens en lugar de 32128, lo que reduce el numero de parametros del modelo. El pipeline de tokenizacion escala la serie temporal y la cuantiza en bins discretos; el modelo se entrena con perdida de entropia cruzada sobre esas secuencias de tokens, de forma analoga a un modelo de lenguaje.

Los datos de entrenamiento combinan un corpus grande de series temporales publicas con datos sinteticos generados mediante procesos gaussianos. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables habitualmente a este tipo de modelo). La innovacion principal es el propio enfoque de "lenguaje de series temporales": permite obtener predicciones probabilisticas muestreando multiples trayectorias autorregresivas y calcular intervalos de prediccion directamente a partir de las muestras.

## Capacidades

- Prediccion probabilistica de series temporales univariadas mediante muestreo de multiples trayectorias.
- Forecasting zero-shot sobre dominios no vistos, sin necesidad de reentrenamiento.
- Generacion de intervalos de prediccion (por ejemplo, percentiles 10, 50 y 90 a partir de las muestras).
- Procesamiento por lotes de multiples series (el pipeline acepta tensores 1D, listas de tensores 1D o tensores 2D con padding).
- Integracion con el ecosistema `chronos-forecasting` (clase `ChronosPipeline`).
- Soporte de precision reducida (bfloat16) para inferencia.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo puramente numerico de forecasting.

## Casos de uso

- Prediccion de demanda y planificacion de inventario: el modelo puede generar forecasts probabilisticos por producto o region a partir del historico de ventas, y los intervalos de prediccion permiten dimensionar stock de seguridad con niveles de confianza explicitos.
- Monitorizacion de infraestructura y capacidad: prediccion de metricas como uso de CPU, latencia o trafico de red para alimentar sistemas de autoescalado, aprovechando el bajo coste de inferencia del modelo de 20M.
- Forecasting energetico: prediccion de consumo electrico o generacion renovable a partir de series historicas, con distribuciones predictivas utiles para gestion de reservas.
- Prediccion financiera y de series de negocio: proyeccion de KPIs (ingresos, churn, tickets de soporte) con cuantiles para analisis de riesgo.
- Forecasting masivo en produccion: al ser un modelo pequeno, permite ejecutar predicciones para miles de series en paralelo en CPU o GPU modestas, algo inviable con modelos de cientos de millones de parametros.
- Prototipado e investigacion en modelos fundacionales de series temporales: referencia ligera para comparar metodos de tokenizacion, cuantizacion o estrategias de muestreo.
- Despliegue en entornos edge o sin GPU: su tamano (repo de 0,2 GB) facilita la inferencia en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 20M de parametros, los pesos en bfloat16 ocupan aproximadamente 40 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el modelo sin problemas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer (y en CPU).
- Opciones de despliegue: `chronos-forecasting` (ChronosPipeline), Amazon SageMaker JumpStart (documentado para las variantes Small, Base y Large), y despliegue estandar con PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chronos-t5-tiny | 8M | no disponible | Apache 2.0 | Hugging Face |
| chronos-t5-mini (este) | 20M | no disponible | Apache 2.0 | Hugging Face |
| chronos-t5-small | 46M | no disponible | Apache 2.0 | Hugging Face |
| chronos-t5-base | 200M | no disponible | Apache 2.0 | Hugging Face |
| chronos-t5-large | 710M | no disponible | Apache 2.0 | Hugging Face |
| chronos-3-base | no disponible | mayor que Chronos-T5 (segun la model card) | no disponible | Hugging Face |

La model card recomienda migrar a `amazon/chronos-3-base`, descrito como mas preciso, mas eficiente, con contexto mas largo y condicionamiento opcional en texto. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en el sentido de predicciones poco fiables cuando la serie historica es muy corta, ruidosa o tiene cambios de regimen no representados en el entrenamiento.
- El modelo es univariado; no modela explicitamente covariable s ni relaciones entre series.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar ventanas de historial largas.
- Sesgos potenciales derivados de la composicion del corpus de entrenamiento (series publicas y sinteticas); dominios poco representados pueden degradar la calidad del forecast.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del repositorio y del paquete `chronos-forecasting`.
- La model card marca este modelo como version anterior y recomienda usar Chronos-3 para nuevas implementaciones; mantener Chronos-T5-Mini puede implicar quedarse atras en precision y eficiencia.
- No es un modelo de proposito general: no genera texto, codigo ni soporta conversacion; cualquier uso fuera de series temporales no es adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-t5-mini
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Paper T5: https://arxiv.org/abs/1910.10683
- Repositorio companion: https://github.com/amazon-science/chronos-forecasting
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Version recomendada (Chronos-3): https://huggingface.co/amazon/chronos-3-base
- Variantes de la familia: https://huggingface.co/amazon/chronos-t5-tiny, https://huggingface.co/amazon/chronos-t5-small, https://huggingface.co/amazon/chronos-t5-base, https://huggingface.co/amazon/chronos-t5-large
- Modelo base T5-efficient-mini: https://huggingface.co/google/t5-efficient-mini
