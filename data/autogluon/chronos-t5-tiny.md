# autogluon/chronos-t5-tiny

## Resumen

Chronos-T5 (Tiny) es un modelo fundacional de predicción de series temporales desarrollado por Amazon (equipo de AutoGluon) que trata el forecasting como una tarea de generación de texto. La serie temporal se escala y cuantiza en una secuencia de tokens discretos, y un modelo de lenguaje basado en la arquitectura T5 se entrena para predecir la continuación de esa secuencia mediante entropía cruzada. Es el miembro más pequeño de la familia Chronos-T5, con 8,39 millones de parámetros.

El modelo resuelve el problema de la predicción de series temporales sin necesidad de entrenamiento específico por dominio: funciona como modelo zero-shot sobre series arbitrarias (ventas, tráfico, demanda energética, sensores), proporcionando además distribuciones predictivas probabilísticas mediante muestreo de múltiples trayectorias. Su relevancia radica en que un modelo de apenas 8M de parámetros puede ejecutarse en CPU y en GPUs de consumo, integrándose en pipelines de AutoGluon y en despliegues de Amazon SageMaker.

La versión aquí descrita corresponde a Chronos-T5 Tiny; el autor recomienda migrar a Chronos-3 (amazon/chronos-3-base), presentado en diciembre de 2026 como más preciso, eficiente y con contexto más largo y condicionamiento opcional por texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (t5-efficient-tiny) con vocabulario reducido de 4096 tokens |
| Parametros totales | 8.394.496 (8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se puede cuantizar con herramientas estandar de PyTorch/transformers) |
| Idiomas soportados | No disponible (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-T5 Tiny se basa en la arquitectura T5 (paper arXiv:1910.10683), en concreto en la variante t5-efficient-tiny. La única modificación respecto al T5 original es el tamaño del vocabulario: 4096 tokens en lugar de 32128, lo que reduce el número de parámetros. El pipeline transforma la serie temporal en tokens mediante escalado y cuantizacion, y el modelo se entrena con pérdida de entropía cruzada sobre esas secuencias tokenizadas. En inferencia, se muestrean autorregresivamente múltiples trayectorias futuras que se mapean de vuelta a valores numéricos, obteniendo una distribución predictiva.

El entrenamiento se realizó sobre un corpus amplio de series temporales públicas junto con datos sintéticos generados mediante procesos gaussianos, según se detalla en el paper "Chronos: Learning the Language of Time Series" (arXiv:2403.07815). No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio de forecasting).

## Capacidades

- Predicción de series temporales univariadas en modo zero-shot, sin reentrenamiento por dominio.
- Generación de pronósticos probabilísticos mediante muestreo de múltiples trayectorias (distribución predictiva, intervalos de confianza).
- Procesamiento por lotes de múltiples series (tensores 1D, listas de tensores 1D o tensores 2D con padding).
- Integración con la librería `chronos-forecasting` (ChronosPipeline) y con AutoGluon.
- Compatible con text-generation-inference y endpoints de Hugging Face (tags del Hub).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Predicción de demanda y ventas: el modelo puede pronosticar series de ventas históricas por producto o tienda sin entrenamiento específico, generando intervalos de predicción del 80 % que ayudan a dimensionar inventario y stock de seguridad.
- Planificación de capacidad en infraestructura: forecasting de métricas de uso de CPU, memoria o tráfico de red para anticipar picos y escalar recursos con antelación, aprovechando el muestreo de trayectorias para estimar escenarios pesimistas y optimistas.
- Mantenimiento predictivo de sensores industriales: con 8M de parámetros puede ejecutarse en dispositivos edge o en CPU, detectando desviaciones frente al pronóstico mediano en series de temperatura, vibración o consumo.
- Previsión energética: predicción de consumo eléctrico o generación renovable a partir de series históricas, con cuantiles que permiten gestionar riesgos en mercados de energía.
- Análisis financiero y de tráfico: pronóstico de series de tráfico web, conversiones o indicadores económicos en pipelines analíticos, integrándose como componente de AutoGluon TimeSeries.
- Prototipado rápido y evaluación comparativa: al ser el modelo más pequeño de la familia, sirve para validar pipelines de forecasting en entornos con recursos limitados antes de escalar a chronos-t5-base o chronos-3-base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper asociado (arXiv:2403.07815) contiene resultados experimentales de la familia Chronos, pero no se han incluido cifras concretas en la información proporcionada para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (8,39M de parámetros); en bfloat16 o fp16, aproximadamente 17 MB de pesos más overhead de activaciones.
- GPU recomendadas: cualquier GPU moderna; funciona en RTX 3060, RTX 4090, A100, H100 sin limitaciones. También es viable en CPU.
- Cabe en cualquier GPU de consumo e incluso en Raspberry Pi o dispositivos edge.
- Opciones de despliegue: `chronos-forecasting` (ChronosPipeline con device_map="cuda" o "cpu"), transformers, Amazon SageMaker JumpStart (para variantes Small, Base y Large), text-generation-inference y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por serie en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chronos-t5-tiny | 8M | No disponible | Apache 2.0 | Hugging Face (autogluon/chronos-t5-tiny) |
| chronos-t5-mini | 20M | No disponible | Apache 2.0 | Hugging Face (amazon/chronos-t5-mini) |
| chronos-t5-small | 46M | No disponible | Apache 2.0 | Hugging Face (amazon/chronos-t5-small) |
| chronos-t5-base | 200M | No disponible | Apache 2.0 | Hugging Face (amazon/chronos-t5-base) |
| chronos-3-base | No disponible | Mayor que Chronos-T5 (segun model card) | No disponible | Hugging Face (amazon/chronos-3-base) |

La familia Chronos-T5 escala en cinco tamaños (8M, 20M, 46M, 200M y 710M) con la misma arquitectura y licencia Apache 2.0. Chronos-3-base se presenta como sucesor recomendado con mayor precisión, eficiencia, contexto más largo y condicionamiento opcional por texto.

## Limitaciones y advertencias

- El modelo es un forecasting numérico: no procesa lenguaje natural ni mantiene conversaciones, por lo que no debe evaluarse con benchmarks de texto.
- Riesgo de alucinación en el sentido de pronósticos poco realistas cuando la serie de entrada está fuera de la distribución de entrenamiento o tiene patrones atípicos.
- La cuantizacion en 4096 tokens introduce error de discretizacion en los valores; series con rangos muy amplios o dinámicas extremas pueden perder precisión.
- La longitud de contexto máxima no está documentada en la información disponible; series muy largas pueden requerir truncado o ventanas deslizantes.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no obstante, el autor recomienda migrar a Chronos-3, por lo que esta versión puede quedar obsoleta.
- En producción, el muestreo de múltiples trayectorias añade coste computacional proporcional al número de muestras; conviene calibrar `num_samples` según el caso de uso.
- No se dispone de información sobre sesgos específicos del modelo; al entrenarse con datos públicos y sintéticos, puede heredar sesgos de las series de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/autogluon/chronos-t5-tiny
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Paper T5: https://arxiv.org/abs/1910.10683
- Repositorio companion: https://github.com/amazon-science/chronos-forecasting
- Modelo sucesor: https://huggingface.co/amazon/chronos-3-base
- Variante t5-efficient-tiny: https://huggingface.co/google/t5-efficient-tiny
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
