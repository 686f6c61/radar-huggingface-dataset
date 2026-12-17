# amazon/chronos-t5-base

## Resumen

Chronos-T5 (Base) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon Science. A diferencia de los enfoques clasicos de forecasting estadistico (ARIMA, ETS, Prophet), Chronos trata la serie temporal como si fuera texto: escala y cuantiza los valores numericos en una secuencia de tokens discretos y entrena un modelo de lenguaje T5 con perdida de entropia cruzada sobre esos tokens. En inferencia, se muestrean multiples trayectorias autoregresivas para obtener una distribucion predictiva probabilistica.

El modelo tiene aproximadamente 200 millones de parametros (201.374.976 segun los metadatos del Hub) y se basa en la arquitectura T5 encoder-decoder, con la particularidad de que su vocabulario se reduce a 4096 tokens frente a los 32128 del T5 original, lo que reduce el numero de parametros. Se distribuye bajo licencia Apache 2.0 y forma parte de una familia de cinco tamanos (tiny de 8M, mini de 20M, small de 46M, base de 200M y large de 710M).

Su relevancia radica en que ofrece forecasting zero-shot sobre series nunca vistas, sin necesidad de reentrenamiento por dominio, y con capacidad de producir intervalos de prediccion. En diciembre de 2026 el autor publico Chronos-3 (amazon/chronos-3-base) como version recomendada, con mayor precision, eficiencia, contexto mas largo y condicionamiento opcional sobre texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (variante t5-efficient-base) con vocabulario reducido a 4096 tokens |
| Parametros totales | 201.374.976 (~200M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, inferencia en bfloat16 en el ejemplo oficial) |
| Idiomas soportados | No aplica (modelo numerico de series temporales; el campo de idiomas aparece como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-T5 utiliza la arquitectura T5 (paper arXiv:1910.10683), un transformer encoder-decoder. La unica modificacion respecto al T5 original es el tamano del vocabulario: 4096 tokens en lugar de 32128, lo que reduce el numero de parametros del modelo. El pipeline de tokenizacion escala la serie temporal y la cuantiza en tokens discretos; el modelo se entrena con perdida de entropia cruzada sobre esa secuencia de tokens, exactamente como un modelo de lenguaje. En inferencia se muestrean de forma autorregresiva varias trayectorias futuras que se mapean de vuelta a valores numericos, generando una distribucion predictiva.

El entrenamiento se realizo sobre un corpus amplio de series temporales publicas junto con datos sinteticos generados mediante procesos gaussianos. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset; esa informacion se remite al paper "Chronos: Learning the Language of Time Series" (arXiv:2403.07815). No se menciona en la informacion disponible el uso de RLHF o DPO, algo esperable en un modelo de forecasting y no de generacion de texto.

## Capacidades

- Prediccion probabilistica de series temporales: genera multiples trayectorias muestreadas, permitiendo calcular cuantiles e intervalos de prediccion (en el ejemplo oficial se usan los cuantiles 0.1, 0.5 y 0.9).
- Forecasting zero-shot: al ser un modelo fundacional preentrenado, puede predecir series de dominios no vistos durante el entrenamiento sin reentrenamiento.
- Soporte de multiples series en batch: la API `predict` acepta un tensor 1D, una lista de tensores 1D o un tensor 2D con padding a la izquierda y el batch en la primera dimension.
- Control de horizonte de prediccion mediante el parametro `prediction_length`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multimodales de texto, vision o audio.
- No dispone de capacidades multilingues en el sentido habitual; el modelo opera sobre valores numericos tokenizados.

## Casos de uso

- Planificacion de demanda en retail: usar el modelo para generar pronosticos probabilisticos de ventas por producto y tienda a partir del historico, aprovechando los intervalos de prediccion para dimensionar stock de seguridad.
- Gestion de capacidad en infraestructura: predecir consumo de CPU, memoria o trafico de red a partir de metricas historicas, con cuantiles que permiten aprovisionar recursos con margen de error controlado.
- Prediccion de demanda energetica: estimar consumo electrico horario o diario en subestaciones o edificios, usando el modelo en modo zero-shot sobre series de contadores.
- Forecasting financiero y de tesoreria: proyectar flujos de caja o volumen de transacciones por sucursal, con bandas de incertidumbre para escenarios conservador y agresivo.
- Monitorizacion industrial y mantenimiento predictivo: predecir la evolucion de variables de sensores (temperatura, vibracion, presion) y detectar desviaciones respecto a la banda de prediccion como senal de anomalia.
- Planificacion de plantillas y turnos: pronosticar afluencia de clientes o volumen de tickets por franja horaria para ajustar turnos, usando el modelo sobre historicos de atencion.
- Evaluacion comparativa de metodos de forecasting: servir como baseline fundacional frente a ARIMA, ETS o Prophet en estudios internos, gracias a su naturaleza zero-shot y a su licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper arXiv:2403.07815 para los resultados experimentales, pero no incluye tablas de metricas (MASE, WQL, etc.) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~200M de parametros, los pesos en bfloat16 ocupan aproximadamente 0,4 GB; en la practica el consumo total con buffers y lotes de varias series se situa en torno a 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; el ejemplo oficial usa `device_map="cuda"` con `torch_dtype=torch.bfloat16`. GPU de datacenter como A100, H100 o L4 y consumer como RTX 3060, RTX 4070 o RTX 4090 son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer reciente; tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: paquete oficial `chronos-forecasting` (instalable desde el repositorio de GitHub de amazon-science), con `ChronosPipeline.from_pretrained`; despliegue gestionado en Amazon SageMaker mediante SageMaker JumpStart (por ejemplo, `autogluon-forecasting-chronos-t5-small`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amazon/chronos-t5-base | ~200M | No disponible | T5 encoder-decoder sobre tokens de serie temporal | Apache 2.0 | Hugging Face, SageMaker JumpStart |
| amazon/chronos-t5-large | ~710M | No disponible | Igual que base, mayor tamano | Apache 2.0 | Hugging Face |
| amazon/chronos-t5-small | ~46M | No disponible | Igual que base, menor tamano | Apache 2.0 | Hugging Face |
| amazon/chronos-3-base | No disponible | Mayor que Chronos-T5 (segun la model card) | Version sucesora con condicionamiento opcional sobre texto | No disponible en la informacion | Hugging Face |

Dentro de la propia familia Chronos, la eleccion entre tiny, mini, small, base y large es un compromiso entre precision y coste computacional. La model card recomienda migrar a Chronos-3, que se presenta como mas preciso, mas eficiente y con contexto mas largo. No se dispone de datos en la informacion proporcionada para comparar con otros modelos fundacionales de series temporales de terceros.

## Limitaciones y advertencias

- Riesgo de alucinacion en el sentido de predicciones poco fiables: al ser un modelo probabilistico zero-shot, la calidad del pronostico depende de la similitud entre la serie de entrada y los datos de preentrenamiento; series con estacionalidades o regimenes atipicos pueden producir forecasts pobres.
- Sensibilidad al escalado y a la cuantizacion: el pipeline transforma los valores en tokens discretos, por lo que series con rangos extremos o valores atipicos pueden perder resolucion.
- Longitud de contexto no documentada en la informacion disponible: no se puede garantizar el comportamiento con historicos muy largos.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no obstante, conviene revisar las condiciones del paquete `chronos-forecasting` y las dependencias asociadas.
- Modelo superado: la model card indica explicitamente que Chronos-3 es la version recomendada, por lo que Chronos-T5 Base debe considerarse una opcion heredada para nuevos desarrollos.
- No apto para tareas de generacion de texto, codigo, razonamiento o vision: es un modelo especifico de forecasting numerico.
- No se documentan sesgos especificos en la informacion disponible, pero al entrenarse con series publicas y sinteticas puede heredar sesgos de dominio (por ejemplo, mayor cobertura de ciertos sectores o frecuencias de muestreo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-t5-base
- Version recomendada (Chronos-3): https://huggingface.co/amazon/chronos-3-base
- Repositorio companion: https://github.com/amazon-science/chronos-forecasting
- Paper Chronos: https://arxiv.org/abs/2403.07815
- Paper T5: https://arxiv.org/abs/1910.10683
- Notebook de despliegue en SageMaker: https://github.com/amazon-science/chronos-forecasting/blob/v1.5.3/notebooks/deploy-chronos-bolt-to-amazon-sagemaker.ipynb
- Modelos de la familia: https://huggingface.co/amazon/chronos-t5-tiny, https://huggingface.co/amazon/chronos-t5-mini, https://huggingface.co/amazon/chronos-t5-small, https://huggingface.co/amazon/chronos-t5-large
