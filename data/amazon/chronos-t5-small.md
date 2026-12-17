# amazon/chronos-t5-small

## Resumen

Chronos-T5 (Small) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon Science. Aplica una idea poco habitual: tratar una serie temporal como si fuera texto. El historial se escala y se cuantiza en una secuencia de tokens discretos (vocabulario de 4096 valores), y un modelo de lenguaje de arquitectura T5 se entrena con perdida de entropia cruzada para predecir el siguiente token. En inferencia, se muestrean multiples trayectorias autoregresivas que, al desmapearse a valores numericos, forman una distribucion predictiva probabilistica.

Con 46 millones de parametros y un repositorio de 0,4 GB, es la variante intermedia de la familia Chronos-T5 (que va de 8M a 710M). Su relevancia practica radica en que ofrece prediccion zero-shot sobre series nunca vistas, sin reentrenamiento, con una licencia Apache 2.0 permisiva y despliegue sencillo en GPU de consumo. Amazon ha publicado una version posterior, Chronos-3, que recomienda como sustituta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) con vocabulario reducido a 4096 tokens |
| Parametros totales | 46.154.240 (~46M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo oficial usa bfloat16) |
| Idiomas soportados | no aplica (modelo numerico de series temporales); campo de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `t5-efficient-small` de Google. La unica modificacion estructural respecto al T5 original es el tamano del vocabulario: 4096 tokens en lugar de 32128, lo que reduce el numero de parametros. El pipeline de tokenizacion escala la serie (normalizacion) y la cuantiza en bins uniformes; cada bin es un token. El modelo se entrena con entropia cruzada sobre la prediccion del siguiente token, de forma analoga a un modelo de lenguaje.

Los datos de entrenamiento combinan un corpus amplio de series temporales publicas junto con datos sinteticos generados mediante procesos gaussianos. La model card no detalla el numero exacto de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (no aplicables en este dominio). La innovacion clave es el propio enfoque de "lenguaje de series temporales": permite prediccion probabilistica zero-shot mediante muestreo de trayectorias, sin ajuste especifico por serie.

## Capacidades

- Prediccion probabilistica de series temporales univariadas zero-shot, sin reentrenamiento.
- Generacion de intervalos de prediccion mediante cuantiles de las trayectorias muestreadas (por ejemplo, intervalos del 80 %).
- Procesamiento por lotes de multiples series (entrada como tensor 1D, lista de tensores 1D o tensor 2D con padding a la izquierda).
- Prediccion multi-horizonte configurable mediante `prediction_length`.
- Integracion con el pipeline oficial `ChronosPipeline` de la libreria `chronos-forecasting`.
- Despliegue gestionado en Amazon SageMaker JumpStart (`autogluon-forecasting-chronos-t5-small`).
- No dispone de tool calling, modo thinking, vision, audio ni capacidades de agente: es un modelo puramente numerico de forecasting.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede generar pronosticos probabilisticos de ventas por producto o tienda a partir del historial, sin entrenar un modelo por serie, lo que simplifica la operacion cuando hay miles de SKU.
- Planificacion de capacidad en infraestructura: predecir carga de CPU, trafico de red o consumo energetico con intervalos de confianza que permitan dimensionar recursos con margen.
- Gestion de inventario y cadena de suministro: estimar la distribucion de demanda futura para fijar niveles de stock de seguridad a partir de cuantiles.
- Monitorizacion de series industriales: detectar desviaciones comparando las observaciones reales con los intervalos predichos por el modelo.
- Pronostico financiero y de negocio: generar escenarios (pesimista, mediano, optimista) a partir de las trayectorias muestreadas para presupuestos y previsiones.
- Prediccion de series con datos escasos: al ser zero-shot, es adecuado para series nuevas o con poco historial donde no es viable entrenar un modelo especifico.
- Prototipado rapido en notebooks: su tamano (46M, 0,4 GB) permite experimentar en una GPU de consumo o incluso en CPU con tiempos razonables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper "Chronos: Learning the Language of Time Series" (arXiv:2403.07815) para los resultados experimentales, pero las cifras concretas no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bfloat16 para los 46M de parametros; en la practica cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100, etc.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer actuales e incluso en CPU.
- Opciones de despliegue: `chronos-forecasting` (ChronosPipeline con PyTorch), Amazon SageMaker JumpStart. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chronos-t5-small | 46M | no disponible | Apache 2.0 | Hugging Face, SageMaker |
| chronos-t5-mini | 20M | no disponible | Apache 2.0 | Hugging Face |
| chronos-t5-base | 200M | no disponible | Apache 2.0 | Hugging Face, SageMaker |
| chronos-t5-large | 710M | no disponible | Apache 2.0 | Hugging Face, SageMaker |
| chronos-3-base | no disponible | mayor que Chronos-T5 (segun la model card) | no disponible | Hugging Face |

La model card indica que Chronos-3 es "mas preciso, mas eficiente, con contexto mas largo y condicionamiento opcional en texto", y recomienda migrar a `amazon/chronos-3-base`. No se proporcionan cifras de rendimiento comparativas.

## Limitaciones y advertencias

- Modelo sustituido: la propia model card recomienda migrar a Chronos-3 por mejor precision y eficiencia.
- Riesgo de alucinacion en sentido estadistico: al muestrear trayectorias, las predicciones son estocasticas; sin fijar semilla los resultados varian entre ejecuciones.
- La cuantizacion en 4096 bins introduce error de discretizacion en los valores predichos.
- No se especifica la longitud de contexto maxima en la informacion disponible; series muy largas pueden requerir truncado o ventanas.
- Es un modelo univariado segun la model card (no se menciona soporte multivariante explicito).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento publicos subyacentes.
- No apto para tareas de lenguaje natural, vision ni agentes; su uso esta restringido a forecasting numerico.

## Enlaces

- Hugging Face: https://huggingface.co/amazon/chronos-t5-small
- Repositorio companion: https://github.com/amazon-science/chronos-forecasting
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Paper T5: https://arxiv.org/abs/1910.10683
- Modelo recomendado: https://huggingface.co/amazon/chronos-3-base
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Variantes: https://huggingface.co/amazon/chronos-t5-tiny, https://huggingface.co/amazon/chronos-t5-mini, https://huggingface.co/amazon/chronos-t5-base, https://huggingface.co/amazon/chronos-t5-large
