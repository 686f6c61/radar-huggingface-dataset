# autogluon/chronos-t5-mini

## Resumen

Chronos-T5 (Mini) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon Science y distribuido a traves de AutoGluon. Aplica una idea poco convencional: transformar una serie temporal en una secuencia de tokens mediante escalado y cuantizacion, y entrenar un modelo de lenguaje T5 sobre esos tokens con perdida de entropia cruzada. En inferencia, el modelo muestrea trayectorias futuras autoregresivamente y las mapea de vuelta a valores numericos, produciendo pronosticos probabilisticos.

Con 20,4 millones de parametros, es la segunda variante mas pequena de la familia Chronos-T5 (que va de 8M a 710M). Su interes radica en que permite pronosticar series temporales sin entrenamiento especifico por dominio (zero-shot), algo historicamente reservado a modelos estadisticos ajustados por serie o a arquitecturas especializadas. La model card recomienda migrar a Chronos-3 (amazon/chronos-3-base), publicado en diciembre de 2026, por ser mas preciso, eficiente y con contexto mas largo y condicionamiento opcional en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (variante t5-efficient-mini) |
| Parametros totales | 20.456.192 (20M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card usa bfloat16 en el ejemplo) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Chronos-T5 se basa en la arquitectura T5 (paper arXiv:1910.10683) con una unica modificacion estructural: el vocabulario se reduce de 32.128 tokens a 4.096, lo que disminuye el numero de parametros respecto al T5 equivalente. El pipeline completo consiste en escalar la serie temporal, cuantizarla en 4.096 bins y alimentar la secuencia de tokens al encoder-decoder, que se entrena con perdida de entropia cruzada. En inferencia se muestrean multiples trayectorias futuras, lo que da lugar a una distribucion predictiva en lugar de una prediccion puntual.

El entrenamiento se realizo sobre un corpus amplio de series temporales publicas combinado con datos sinteticos generados mediante procesos gaussianos. La model card no detalla el numero exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplicables en este dominio). La innovacion clave es el propio enfoque de "lenguaje de series temporales": reutilizar el paradigma de modelado de lenguaje para obtener un predictor generalista que funciona zero-shot sobre dominios no vistos.

## Capacidades

- Pronostico probabilista de series temporales univariadas: devuelve `num_samples` trayectorias por serie, de las que se pueden extraer medianas e intervalos de prediccion (por ejemplo, cuantiles 0,1 / 0,5 / 0,9 para un intervalo del 80 %).
- Procesamiento por lotes: acepta un tensor 1D, una lista de tensores 1D o un tensor 2D con padding a la izquierda y el lote en la primera dimension.
- Prediccion zero-shot sin ajuste por serie, gracias al preentrenamiento sobre corpus heterogeneo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje generativo.
- No tiene capacidades multilingues ni de vision o audio.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Planificacion de demanda en retail: alimentar el historial de ventas diarias o semanales de cada SKU y obtener intervalos de prediccion para gestionar stock de seguridad; el modelo funciona sin entrenamiento por producto, lo que reduce el coste de onboarding de catalogos grandes.
- Pronostico de carga en infraestructura: predecir consumo de CPU, memoria o trafico de red a partir de metricas historicas para activar autoescalado con antelacion; los cuantiles permiten dimensionar con margen probabilistico.
- Prediccion de demanda energetica: estimar consumo horario de electricidad por subestacion o edificio, usando los intervalos de prediccion para programar compras de energia o reservas de capacidad.
- Monitorizacion industrial y mantenimiento predictivo: proyectar sensores de vibracion, temperatura o presion y detectar desviaciones respecto al intervalo esperado como senal temprana de anomalia.
- Series financieras y de tesoreria: generar escenarios de flujo de caja o de indicadores economicos con bandas de incertidumbre para analisis de riesgo, aprovechando el muestreo de trayectorias multiples.
- Relleno y extension de series en pipelines de analitica: completar huecos o extender series cortas en cuadros de mando, con un modelo de 20M que cabe en cualquier entorno y se ejecuta en CPU o GPU modesta.
- Benchmark interno de modelos de forecasting: servir como linea base rapida y barata frente a modelos estadisticos clasicos (ARIMA, ETS) en experimentos de comparacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper "Chronos: Learning the Language of Time Series" (arXiv:2403.07815) para los resultados experimentales, pero no incluye cifras en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (20,4M de parametros, ~41 MB de pesos en bf16, mas activaciones y buffers de muestreo); el tamano del repositorio es de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU sin problema para lotes pequenos.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `ChronosPipeline` del repositorio `amazon-science/chronos-forecasting` (instalacion via pip desde GitHub), integracion con AutoGluon TimeSeries, y despliegue en Amazon SageMaker JumpStart para las variantes Small, Base y Large (la model card no confirma explicitamente Mini en JumpStart). El tag `text-generation-inference` y `endpoints_compatible` aparece en los metadatos del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del numero de muestras (`num_samples`), la longitud de contexto y el `prediction_length`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-t5-mini | 20M | no disponible | T5 encoder-decoder sobre tokens cuantizados | Apache 2.0 | Hugging Face (autogluon/chronos-t5-mini) |
| chronos-t5-tiny | 8M | no disponible | Igual, basado en t5-efficient-tiny | Apache 2.0 | Hugging Face (amazon/chronos-t5-tiny) |
| chronos-t5-small | 46M | no disponible | Igual, basado en t5-efficient-small | Apache 2.0 | Hugging Face (amazon/chronos-t5-small) |
| chronos-t5-base | 200M | no disponible | Igual, basado en t5-efficient-base | Apache 2.0 | Hugging Face (amazon/chronos-t5-base) |
| chronos-3-base | no disponible | mayor que Chronos-T5 segun la model card | Sucesor recomendado, con condicionamiento opcional en texto | no disponible | Hugging Face (amazon/chronos-3-base) |

La model card no incluye comparativas con modelos de terceros (por ejemplo, modelos estadisticos o de otras familias de foundation models para series temporales); esos datos solo estarian en el paper.

## Limitaciones y advertencias

- Modelo obsoleto respecto a su propia familia: la model card recomienda explicitamente actualizar a Chronos-3 (amazon/chronos-3-base), que segun el autor es mas preciso, mas eficiente y admite contexto mas largo y condicionamiento en texto.
- Solo series univariadas: el pipeline de ejemplo y la descripcion no contemplan covariables exogenas ni series multivariadas.
- Riesgo de pronosticos poco fiables fuera de la distribucion de entrenamiento: al ser zero-shot, series con estacionalidades o regimenes atipicos pueden producir intervalos mal calibrados.
- La cuantizacion en 4.096 bins introduce error de discretizacion, especialmente en series con rangos muy amplios o valores extremos.
- El muestreo de trayectorias anade coste computacional proporcional a `num_samples`; con muchas muestras y series largas el coste crece.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo ni tareas de razonamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del repositorio `chronos-forecasting` y de las dependencias.
- El identificador del repositorio es `autogluon/chronos-t5-mini`, mientras que la model card enlaza a `amazon/chronos-t5-mini`; verificar cual es la fuente canonica antes de fijar una version en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/autogluon/chronos-t5-mini
- Repositorio companion: https://github.com/amazon-science/chronos-forecasting
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Paper T5: https://arxiv.org/abs/1910.10683
- Sucesor recomendado: https://huggingface.co/amazon/chronos-3-base
- Variantes de la familia: https://huggingface.co/amazon/chronos-t5-tiny, https://huggingface.co/amazon/chronos-t5-small, https://huggingface.co/amazon/chronos-t5-base, https://huggingface.co/amazon/chronos-t5-large
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
