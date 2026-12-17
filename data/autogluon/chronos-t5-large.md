# autogluon/chronos-t5-large

## Resumen

Chronos-T5 (Large) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon Science y distribuido bajo el espacio de nombres `autogluon` en Hugging Face. Su planteamiento consiste en tokenizar la serie temporal mediante escalado y cuantizacion, y entrenar un modelo de lenguaje de arquitectura T5 sobre esos tokens con perdida de entropia cruzada. En inferencia, el modelo muestrea trayectorias futuras de forma autorregresiva, lo que permite obtener distribuciones predictivas probabilisticas en lugar de una unica prediccion puntual.

Con 710 millones de parametros, es la variante mas grande de la familia Chronos-T5, que abarca desde 8M (tiny) hasta 710M (large). El modelo se entreno sobre un corpus amplio de series temporales publicas combinado con datos sinteticos generados mediante procesos gaussianos. Su relevancia practica radica en que ofrece prediccion zero-shot sin reentrenamiento especifico por dominio, algo poco comun en forecasting clasico, donde habitualmente se requiere ajustar un modelo por serie o por familia de series.

Es importante senalar que el autor ha publicado una actualizacion en diciembre de 2026 recomendando migrar a Chronos-3 (`amazon/chronos-3-base`), que segun la model card es mas preciso, mas eficiente, con mayor contexto y condicionamiento opcional sobre texto. Chronos-T5 Large sigue disponible y es util como referencia o para reproducir resultados del paper original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) con vocabulario reducido de 4096 tokens |
| Parametros totales | 708.963.328 (~710M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; la model card usa bfloat16 en el ejemplo) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Chronos-T5 Large se basa en la arquitectura T5, en concreto en `t5-efficient-large`. La unica modificacion respecto al T5 original es el tamano del vocabulario: 4096 tokens en lugar de 32128, lo que reduce el numero de parametros. El pipeline de preprocesamiento escala la serie temporal y la cuantiza en una secuencia de tokens discretos; el modelo se entrena con perdida de entropia cruzada sobre esos tokens, igual que un modelo de lenguaje estandar.

El entrenamiento combina un corpus grande de series temporales de acceso publico con series sinteticas generadas mediante procesos gaussianos, lo que aporta diversidad de patrones y regularizacion. En inferencia, el modelo muestrea autorregresivamente multiples trayectorias futuras a partir del contexto historico; esas muestras se mapean de vuelta a valores numericos y permiten construir intervalos de prediccion (por ejemplo, cuantiles 0.1, 0.5 y 0.9). La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Prediccion probabilistica de series temporales univariadas mediante muestreo de trayectorias futuras.
- Prediccion zero-shot sin ajuste especifico por dominio, gracias al entrenamiento sobre un corpus amplio y diverso de series.
- Generacion de intervalos de prediccion a partir de los cuantiles de las muestras.
- Procesamiento por lotes de multiples series (la API acepta tensor 1D, lista de tensores 1D o tensor 2D con padding a la izquierda).
- Integracion con la libreria `transformers` y con el pipeline `time-series-forecasting`.
- Compatibilidad con endpoints y con text-generation-inference segun los tags del repositorio.
- Despliegue en Amazon SageMaker JumpStart para las variantes small, base y large.
- No dispone de capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso; es un modelo puramente numerico de forecasting.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede generar distribuciones de demanda futura a partir del historial de ventas por producto, y los cuantiles permiten dimensionar stock de seguridad sin entrenar un modelo por referencia.
- Planificacion de capacidad en infraestructura: series de uso de CPU, memoria o peticiones por minuto se pueden predecir zero-shot para anticipar escalado, usando el intervalo de prediccion como margen operativo.
- Forecasting financiero de series cortas: para series con poco historial, donde los modelos estadisticos clasicos tienen problemas, Chronos-T5 Large aporta una linea base razonable sin ajuste.
- Monitorizacion industrial y mantenimiento predictivo: series de sensores (temperatura, vibracion, presion) pueden proyectarse para detectar desviaciones respecto al intervalo esperado.
- Gestion energetica: prediccion de consumo electrico o generacion renovable a partir de series historicas, con intervalos que reflejan la incertidumbre del pronostico.
- Evaluacion comparativa de metodos de forecasting: al ser un modelo fundacional con resultados publicados en el paper, sirve como baseline para comparar pipelines propios.
- Prototipado rapido en AutoGluon: el modelo se integra en AutoGluon TimeSeries como predictor preentrenado, lo que permite incorporar forecasting zero-shot en pipelines existentes con pocas lineas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper "Chronos: Learning the Language of Time Series" (arXiv:2403.07815) para los resultados experimentales, pero las cifras concretas no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 710M de parametros ocupan aproximadamente 1,4 GB de pesos; sumando activaciones y buffers, el uso realista se situa en torno a 2-4 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en bfloat16 o float16; A100, H100, L40S o RTX 4090 ofrecen margen amplio para lotes grandes y muchas muestras por serie.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070 o superiores. En GPUs con 6-8 GB puede requerir float16 y lotes reducidos.
- Opciones de despliegue: `ChronosPipeline` del repositorio `amazon-science/chronos-forecasting`, libreria `transformers` (pipeline `time-series-forecasting`), Amazon SageMaker JumpStart y endpoints compatibles con text-generation-inference segun los tags del Hub.
- Latencia y throughput: no disponible en la informacion proporcionada. El coste depende del numero de muestras solicitadas, ya que el modelo muestrea trayectorias autorregresivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-t5-large | 710M | no disponible | T5 encoder-decoder tokenizado | Apache 2.0 | Hugging Face (autogluon/amazon) |
| chronos-t5-base | 200M | no disponible | T5 encoder-decoder tokenizado | Apache 2.0 | Hugging Face |
| chronos-t5-small | 46M | no disponible | T5 encoder-decoder tokenizado | Apache 2.0 | Hugging Face |
| chronos-3-base | no disponible | mayor que Chronos-T5 segun la model card | evolucion de Chronos con condicionamiento textual opcional | no disponible en la informacion | Hugging Face (amazon/chronos-3-base) |

La comparativa con modelos de otras familias (por ejemplo, enfoques estadisticos como ARIMA o ETS, o modelos fundacionales de forecasting de otros autores) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo superado por su propia evolucion: la model card recomienda explicitamente migrar a Chronos-3 (`amazon/chronos-3-base`) por mayor precision, eficiencia y contexto.
- Riesgo de alucinacion en sentido estadistico: al muestrear trayectorias, las predicciones tienen varianza; con pocas muestras los intervalos pueden ser inestables.
- Sin ajuste por dominio: el rendimiento zero-shot puede ser inferior al de un modelo ajustado especificamente para una serie concreta y patrones muy particulares.
- Limitaciones de contexto: la longitud maxima de contexto no esta documentada en la informacion disponible, lo que dificulta planificar series muy largas.
- Sesgos de los datos: el corpus de entrenamiento combina series publicas y sinteticas; puede estar sesgado hacia dominios con mayor representacion en datos abiertos (energia, trafico, finanzas) y rendir peor en dominios poco representados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveat de produccion: el muestreo autorregresivo implica coste computacional proporcional al numero de muestras; para series de alta frecuencia y muchos horizontes conviene evaluar el throughput antes de desplegar.
- El repositorio tiene 5,7 GB, lo que incluye pesos y artefactos; conviene revisar el contenido antes de descargarlo en entornos con espacio limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autogluon/chronos-t5-large
- Version recomendada (Chronos-3): https://huggingface.co/amazon/chronos-3-base
- Repositorio companion: https://github.com/amazon-science/chronos-forecasting
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Paper T5: https://arxiv.org/abs/1910.10683
- Variantes de la familia: https://huggingface.co/amazon/chronos-t5-tiny, https://huggingface.co/amazon/chronos-t5-mini, https://huggingface.co/amazon/chronos-t5-small, https://huggingface.co/amazon/chronos-t5-base
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
