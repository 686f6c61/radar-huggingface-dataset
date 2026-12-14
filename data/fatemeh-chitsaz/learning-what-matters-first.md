# fatemeh-chitsaz/learning-what-matters-first

## Resumen

Learning what matters first es un ajuste fino (fine-tuning) del modelo fundacional de series temporales TimesFM 1.0 200M de Google, desarrollado por Fatemeh Chitsaz y Saman Heratizadeh (Universidad de Teherán) y presentado en el 1st ICML Workshop on Foundation Models for Structured Data (Vancouver, 2025). No se trata de un modelo nuevo desde cero, sino de un checkpoint adaptado de TimesFM para prediccion de precios bursatiles, con una metodologia de entrenamiento secuencial por modulos que busca mejorar la generalizacion a acciones no vistas durante el entrenamiento.

El problema que aborda es concreto: el ajuste fino clasico de un modelo fundacional de series temporales sobre un conjunto de acciones mejora el error en esas acciones (in-domain) pero degrada el rendimiento en acciones nuevas (out-of-distribution). Los autores analizan internamente el proceso de fine-tuning midiendo como cada modulo (embedding de frecuencia, proyeccion de entrada, bloques del transformer y proyeccion de horizonte) contribuye al desplazamiento final de los pesos, y proponen entrenar un modulo cada vez en orden de entrada a salida.

El resultado es un checkpoint con MSE de 31,98 en el conjunto in-domain (S&P 100, test 2023-2024) y 20,67 en out-of-distribution (100 acciones del S&P 500 nunca vistas), frente a 39,76 y 24,12 del TimesFM zero-shot. La relevancia actual esta en que ofrece una receta de adaptacion eficiente en parametros para modelos fundacionales de series temporales en dominios financieros, con pesos publicados bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TimesFM 1.0), con embedding de frecuencia, proyeccion de entrada, 20 bloques transformer y proyeccion de horizonte |
| Parametros totales | 200M (heredados de google/timesfm-1.0-200m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los pesos se publican como estados de entrenamiento PAX/paxml, no como safetensors ni GGUF) |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | Estados de entrenamiento PAX (paxml); tamano del repo 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es TimesFM 1.0 200M de Google, un transformer decoder-only disenado para prediccion de series temporales. El modelo se compone de un embedding de frecuencia, una proyeccion de entrada (input_ff), una pila de 20 bloques transformer y una proyeccion de horizonte (horizon_ff). El checkpoint publicado corresponde al mejor estado de la ejecucion secuencial, que detuvo el entrenamiento tras el bloque transformer 2 al no mejorar la perdida de validacion.

La innovacion metodologica es la adaptacion secuencial modulo a modulo. Los autores definen el Normalized Tuning Progress (NTP) para medir cuanto contribuye cada modulo al desplazamiento total de pesos hacia el estado final ajustado. El NTP medio antes de la epoca objetivo es 0,356 para el embedding de frecuencia, 0,261 para la proyeccion de entrada, 0,253 para la pila transformer y 0,248 para la proyeccion de horizonte: los modulos tempranos impulsan la adaptacion util, mientras que los tardios se mueven sobre todo despues de la mejor epoca, es decir, ajustan ruido. El orden de entrenamiento es freq_emb, input_ff, transformer 0 a 19 y horizon_ff, entrenando solo el modulo activo en cada fase y deteniendose tras 5 epocas sin mejora sobre el mejor valor de validacion global. No se menciona uso de RLHF ni DPO; el entrenamiento es supervisado sobre precios de acciones.

## Capacidades

- Prediccion de series temporales univariadas y multivariadas en el pipeline time-series-forecasting.
- Forecasting de precios bursatiles a partir de ventanas historicas, con salida en espacio de precios.
- Generalizacion a acciones no vistas: el checkpoint secuencial obtiene 20,67 de MSE OOD, mejor que fine-tuning completo (20,79), LoRA rango 8 (20,97) y TimesFM zero-shot (24,12).
- Capacidad de few-shot / zero-shot heredada de TimesFM para series genericas, aunque el checkpoint esta especializado en finanzas.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de forecasting, no un LLM.
- No dispone de capacidades multilingues, vision ni audio.
- No dispone de modo de razonamiento extendido (thinking).

## Casos de uso

- Prediccion de precios de acciones del S&P 100: el checkpoint esta ajustado sobre este universo y puede generar pronosticos a corto plazo con un MSE esperado de 31,98 en el periodo 2023-2024, util como linea base en research cuantitativo.
- Evaluacion de generalizacion en acciones nuevas: para acciones del S&P 500 no vistas en entrenamiento, el modelo mantiene un MSE de 20,67, lo que lo hace adecuado para prototipos de senales sobre universos amplios sin reentrenar.
- Estudio de metodologias de adaptacion: sirve como referencia reproducible para comparar fine-tuning secuencial frente a LoRA, BitFit, LayerNorm tuning o Gradual Unfreezing en modelos fundacionales de series temporales.
- Investigacion academica en finanzas cuantitativas: la receta y los pesos permiten replicar los experimentos del paper y extenderlos a otros activos o frecuencias.
- Benchmarking de modelos fundacionales de series temporales: el checkpoint aporta un punto de comparacion OOD para evaluar nuevas tecnicas de adaptacion.
- Generacion de caracteristicas (features) para modelos de riesgo: los pronosticos del modelo pueden alimentar pipelines de deteccion de anomalias o estimacion de volatilidad, siempre con validacion adicional.
- No se recomienda como sistema de trading en produccion sin validacion externa, dado que el propio paper lo presenta como resultado de investigacion.

## Benchmarks y rendimiento

MSE en espacio de precios, promediado sobre acciones y 5 ejecuciones. ID: S&P 100 (test 2023-2024). OOD: 100 acciones del S&P 500 nunca vistas en entrenamiento.

| Metodo | MSE ID (menor mejor) | MSE OOD (menor mejor) |
|---|---:|---:|
| Sequential (este modelo) | 31,98 | 20,67 |
| Input-First Gradual Unfreezing | 32,48 | 20,74 |
| Full fine-tuning | 32,83 | 20,79 |
| LoRA (rango 8) | 31,68 | 20,97 |
| Residual-only | 33,04 | 21,02 |
| BitFit | 32,67 | 21,04 |
| LayerNorm tuning | 32,58 | 21,05 |
| Gradual Unfreezing (ULMFiT) | 35,27 | 22,08 |
| TimesFM zero-shot | 39,76 | 24,12 |

LoRA obtiene el mejor MSE ID (31,68) pero peor OOD (20,97); el metodo secuencial prioriza la generalizacion OOD. No se han publicado resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) porque el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 200M parametros, en fp32 serian aproximadamente 0,8 GB de pesos; en fp16 unos 0,4 GB, mas memoria para activaciones y el pipeline de forecasting.
- GPU recomendadas: no especificadas por los autores; por tamano, cualquier GPU con al menos 4-8 GB de VRAM deberia poder cargar el modelo.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay cifras publicadas.
- Opciones de despliegue: los pesos son estados PAX (paxml), por lo que requieren el codigo del repositorio de GitHub para cargarse; no se publican en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MSE OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Learning what matters first (este) | 200M | no disponible | 20,67 | Apache-2.0 | Pesos PAX en HF |
| TimesFM 1.0 200M (base) | 200M | no disponible | 24,12 | Apache-2.0 | Pesos en HF |
| Fine-tuning completo de TimesFM | 200M | no disponible | 20,79 | Apache-2.0 | Pesos en fatemeh-chitsaz/dual-adaptation-tsfm |
| LoRA rango 8 sobre TimesFM | 200M (adaptadores) | no disponible | 20,97 | Apache-2.0 | Pesos en fatemeh-chitsaz/dual-adaptation-tsfm |

Las alternativas comparadas son variantes del mismo modelo base, ya que el paper se centra en estrategias de adaptacion sobre TimesFM. No se comparan con otros modelos fundacionales de series temporales en la informacion disponible.

## Limitaciones y advertencias

- Es un resultado de investigacion presentado en un workshop, no un modelo validado para produccion financiera.
- El checkpoint se detuvo tras el bloque transformer 2; el resto de modulos conserva los pesos del modelo base, lo que limita la adaptacion en capas profundas.
- El rendimiento se evalua solo en acciones del S&P 100 y S&P 500; no hay evidencia sobre otros mercados, criptomonedas, divisas o series no financieras.
- Riesgo de sobreajuste al periodo 2023-2024 y al regimen de mercado de entrenamiento; el MSE puede degradarse en regimenes distintos.
- No se documentan sesgos especificos, pero al entrenar sobre precios historicos puede heredar sesgos de supervivencia del universo S&P.
- Riesgo de alucinacion en el sentido de pronosticos plausibles pero no fundamentados; no debe usarse como unica senal de decision.
- La licencia Apache-2.0 permite uso comercial, pero los autores no ofrecen garantias ni soporte.
- El formato PAX requiere el codigo del repositorio y dependencias de paxml; no es desplegable directamente en stacks de inferencia estandar.
- No hay informacion sobre cuantizaciones ni sobre el contexto maximo soportado.

## Enlaces

- Hugging Face: https://huggingface.co/fatemeh-chitsaz/learning-what-matters-first
- Paper (OpenReview): https://openreview.net/forum?id=HnUjWA1RCs
- Copia del PDF: https://github.com/fatemeh-chitsaz/learning-what-matters-first/blob/main/results/paper.pdf
- Pagina del poster en ICML 2025: https://icml.cc/virtual/2025/47515
- Poster (PDF): https://github.com/fatemeh-chitsaz/learning-what-matters-first/blob/main/results/poster.pdf
- Repositorio de codigo: https://github.com/fatemeh-chitsaz/learning-what-matters-first
- Pesos de las lineas base (fine-tuning completo y LoRA): https://huggingface.co/fatemeh-chitsaz/dual-adaptation-tsfm
- Modelo base: https://huggingface.co/google/timesfm-1.0-200m
