# amazon/chronos-3-synth-base

## Resumen

Chronos-3-Synth (Base) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon, publicado en Hugging Face bajo el identificador `amazon/chronos-3-synth-base`. Se trata de una variante del modelo Chronos-3 (Base) entrenada exclusivamente con datos sinteticos, sin utilizar ningun conjunto de datos del mundo real durante el entrenamiento. El modelo resuelve el problema de la previsualizacion probabilistica de series temporales (forecasting) mediante un pipeline especifico (`time-series-forecasting`) y la libreria `chronos-forecasting`.

Con 473.358.766 parametros y un tamano de repositorio de 0,9 GB, el modelo se distribuye en formato safetensors y bajo licencia Apache 2.0. Su relevancia radica en que demuestra que un modelo entrenado unicamente con datos sinteticos puede alcanzar un rendimiento muy cercano al de su equivalente entrenado con datos reales y sinteticos (diferencias de entre 0,4 y 1,2 puntos porcentuales en las metricas evaluadas), lo que abre la puerta a modelos de forecasting libres de problemas de privacidad y de sesgos derivados de datasets reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 473.358.766 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (no se especifica si es un transformer, un modelo basado en atencion lineal u otra variante). Lo que si se indica explicitamente es que esta variante "Synth" ha sido entrenada unicamente con datos sinteticos, sin ningun dataset del mundo real. El modelo pertenece a la familia Chronos-3, que cuenta con variantes de distintos tamanos (tiny, mini, small, base y large) y dispone de una coleccion propia en Hugging Face.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset sintetico, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se describen innovaciones tecnicas concretas como decodificacion especulativa o mecanismos de atencion especificos. La unica informacion comparativa disponible es la evaluacion frente a Chronos-3 (Base), que fue entrenado con datos reales y sinteticos, mostrando que la variante sintetica pierde entre 0,4 y 1,2 puntos porcentuales de habilidad probabilistica segun el benchmark.

## Capacidades

- Prediccion probabilistica de series temporales (forecasting) mediante el pipeline `time-series-forecasting`.
- Evaluacion en benchmarks especializados de forecasting: fev-bench (metrica SQL), GIFT-Eval (metrica WQL) y TIME.
- Prediccion puntual (point forecast) medida con la metrica MASE.
- Integracion con la libreria `chronos-forecasting`.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modos de pensamiento, ya que el modelo no es un modelo de lenguaje general sino un modelo especializado en series temporales.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede generar pronosticos probabilisticos de ventas por producto y tienda a partir de series historicas, lo que permite planificar inventario con intervalos de confianza en lugar de una unica cifra puntual.
- Gestion de energia y carga electrica: forecasting de consumo electrico o de generacion renovable (solar, eolica) con distribuciones de probabilidad, util para programar reservas y reducir costes de desbalance.
- Monitorizacion de infraestructura: prediccion de metricas de sistemas (latencia, uso de CPU, trafico de red) para anticipar saturaciones y disparar alertas antes de que ocurran incidentes.
- Planificacion financiera y de tesoreria: proyeccion de flujos de caja o de indicadores economicos con cuantiles, adecuada para escenarios de riesgo donde importa la cola de la distribucion y no solo la media.
- Modelos entrenados solo con datos sinteticos: al no haberse entrenado con datos reales, resulta especialmente atractivo en entornos con restricciones de privacidad o regulatorias donde no se pueden usar series reales de clientes para entrenar.
- Comparacion y benchmarking interno: sirve como referencia para equipos que quieran evaluar su propio pipeline de forecasting frente a un modelo fundacional con metricas publicadas (fev-bench, GIFT-Eval, TIME) y resultados reproducibles.
- Investigacion en forecasting: util como base para experimentos sobre datos sinteticos, aumentacion de datos o estudio de sesgos introducidos por datasets reales en modelos de series temporales.

## Benchmarks y rendimiento

Habilidad de pronostico probabilistico en % relativo a la linea base Seasonal Naive (mayor es mejor). SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-base` | 51.9 | 56.1 | 47.4 |
| `chronos-3-base` | 53.1 | 56.5 | 48.1 |
| Delta (synth - real) | -1.2 | -0.4 | -0.7 |

Habilidad de pronostico puntual (MASE, %) para todos los tamanos de la variante sintetica:

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-large` | 41.5 (-1.5) | 35.3 (-1.0) | 37.9 (-0.5) |
| `chronos-3-synth-base` | 41.2 (-1.4) | 35.3 (-0.3) | 37.6 (-0.5) |
| `chronos-3-synth-small` | 40.7 (-1.2) | 34.4 (-0.5) | 37.5 (-0.2) |
| `chronos-3-synth-mini` | 39.3 (-1.0) | 32.7 (-0.8) | 36.5 (-0.2) |
| `chronos-3-synth-tiny` | 38.6 (-0.2) | 31.7 (-0.6) | 35.4 (-0.2) |

Habilidad probabilistica de todos los tamanos sinteticos (delta frente a Chronos-3 del mismo tamano):

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-large` | 52.2 (-1.3) | 56.3 (-0.7) | 47.6 (-0.7) |
| `chronos-3-synth-base` | 51.9 (-1.2) | 56.1 (-0.4) | 47.4 (-0.7) |
| `chronos-3-synth-small` | 51.4 (-1.2) | 55.4 (-0.5) | 47.5 (-0.3) |
| `chronos-3-synth-mini` | 50.2 (-1.0) | 54.3 (-0.7) | 46.4 (-0.5) |
| `chronos-3-synth-tiny` | 49.6 (-0.3) | 53.5 (-0.4) | 45.5 (-0.4) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de ~473 millones de parametros en precision FP16 requiere aproximadamente 1 GB para los pesos, y en FP32 unos 1,9 GB, sin contar el estado de inferencia ni los datos de entrada; estas cifras son estimaciones genericas y no estan confirmadas por la model card.
- GPU recomendadas: no disponible. Por el tamano del modelo, deberia poder ejecutarse en GPUs consumer de gama media-alta, pero no se aportan datos oficiales.
- Opciones de despliegue: la unica opcion documentada es la libreria `chronos-forecasting`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fev-bench / GIFT-Eval / TIME) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chronos-3-synth-base` | 473.358.766 | no disponible | 51.9 / 56.1 / 47.4 | Apache 2.0 | Hugging Face |
| `chronos-3-base` | no disponible | no disponible | 53.1 / 56.5 / 48.1 | no disponible | Hugging Face |
| `chronos-3-synth-large` | no disponible | no disponible | 52.2 / 56.3 / 47.6 | no disponible | Hugging Face |
| `chronos-3-synth-tiny` | no disponible | no disponible | 49.6 / 53.5 / 45.5 | no disponible | Hugging Face |

No se dispone de datos de otros modelos fundacionales de forecasting ajenos a la familia Chronos-3 en la informacion proporcionada, por lo que no se puede ampliar la comparativa con alternativas externas.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: al no haber visto datos reales, el modelo puede presentar sesgos derivados de la distribucion sintetica generada y no de la realidad; la model card muestra una perdida de entre 0,4 y 1,2 puntos porcentuales frente a Chronos-3 (Base) en los benchmarks evaluados.
- Riesgo de alucinacion: no disponible como tal, pero en forecasting existe riesgo de pronosticos mal calibrados si la serie de entrada se aleja de la distribucion sintetica de entrenamiento.
- Limitaciones de contexto e idioma: no disponibles. Al ser un modelo de series temporales, el concepto de idioma no aplica; la longitud de contexto (ventana de entrada) no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- Caveats para produccion: no se documentan requisitos de hardware, latencia ni protocolo de calibracion; conviene validar el rendimiento en las series concretas del caso de uso antes de desplegar, dado que el modelo no ha sido expuesto a datos reales durante el entrenamiento.
- No se proporciona informacion sobre cuantizacion, lo que limita las opciones de despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-synth-base
- Modelo de referencia Chronos-3 (Base): https://huggingface.co/amazon/chronos-3-base
- Coleccion Chronos-3: https://huggingface.co/collections/amazon/chronos-3-models
- Libreria chronos-forecasting: no se proporciona URL en la informacion disponible
- Paper, blog o demo: no disponibles en la informacion proporcionada
