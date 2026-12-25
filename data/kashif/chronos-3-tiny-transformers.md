# kashif/chronos-3-tiny-transformers

## Resumen

Chronos-3 Tiny es el miembro mas pequeno de la familia Chronos-3, un conjunto de modelos fundacionales de prediccion de series temporales desarrollados por Amazon Science. Este repositorio concreto (`kashif/chronos-3-tiny-transformers`) contiene los pesos de `amazon/chronos-3-tiny` convertidos al formato nativo de `transformers`, con el objetivo de probar la integracion de la arquitectura en la libreria (PR huggingface/transformers#52400).

El modelo resuelve el problema de la prediccion de series temporales en modo zero-shot, sin necesidad de reentrenamiento por serie. A diferencia de su predecesor Chronos-2, amplia la longitud de contexto maxima de 8.192 a 32.768 tokens, incrementa el numero de niveles de cuantil de 21 a 103 (de 0,001 a 0,999) y anade predicciones agregadas (suma, maximo y minimo) y condicionamiento mediante texto a traves de embeddings precalculados de `Qwen/Qwen3-Embedding-0.6B`.

Con 24.742.254 parametros y un tamano de repositorio de 0,1 GB, es la variante mas ligera de una familia de cinco tamanos (de 25M a 1.5B). Su relevancia actual radica en que permite pronosticos probabilisticos de alta resolucion en entornos con recursos muy limitados, manteniendo la compatibilidad con el ecosistema `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales basado en transformer (familia Chronos-3); detalles internos no disponibles |
| Parametros totales | 24.742.254 (aproximadamente 25M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones especificas) |
| Idiomas soportados | No disponible (modelo numerico de series temporales; el condicionamiento por texto usa embeddings de Qwen3-Embedding-0.6B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chronos-3 es una familia de modelos fundacionales preentrenados para prediccion de series temporales. La model card no detalla la arquitectura interna (tipo de transformer, mecanismo de atencion o tokenizacion de series), pero si documenta capacidades clave: prediccion zero-shot univariante, multivariante y con covariables, niveles de cuantil de 0,001 a 0,999 (103 niveles), predicciones agregadas (suma, maximo y minimo) y condicionamiento mediante texto. La longitud de contexto maxima es de 32.768, cuatro veces la de Chronos-2 (8.192).

El preentrenamiento utiliza varios conjuntos de datos: `autogluon/chronos_datasets`, `Salesforce/GiftEvalPretrain`, `Datadog/BOOM`, `Dingdong-Inc/FreshRetailNet-50K` y `hq-bench/quito-corpus`. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Como innovacion destacable, el modelo acepta embeddings de texto precalculados con `Qwen/Qwen3-Embedding-0.6B` para guiar el pronostico mediante lenguaje natural (por ejemplo, indicar un pico alcista esperado en una variate concreta). Soporta tres backends de atencion: `eager`, `sdpa` (por defecto) y `flex_attention` para aceleracion con `BlockMask` en contextos largos.

## Capacidades

- Prediccion de series temporales zero-shot en modo univariante, multivariante y con covariables.
- Prediccion probabilistica con 103 niveles de cuantil (0,001 a 0,999).
- Predicciones agregadas opcionales: suma, maximo y minimo sobre el horizonte.
- Condicionamiento mediante texto a traves de embeddings precalculados de `Qwen/Qwen3-Embedding-0.6B` (el codificador de texto no esta incluido en el checkpoint).
- Manejo de valores faltantes mediante `NaN` en la serie de entrada.
- Agrupacion de series relacionadas mediante `group_ids`, de modo que las filas con el mismo identificador se atienden entre si.
- Soporte de entrenamiento y ajuste fino con funcion de perdida (`outputs.loss` y retropropagacion).
- Backends de atencion seleccionables: `eager`, `sdpa` y `flex_attention`.
- No disponible: capacidades de generacion de texto, codigo, matematicas o vision.

## Casos de uso

- Pronostico de demanda en retail: con 32.768 puntos de contexto, el modelo puede capturar estacionalidades anuales y efectos de calendario en series de ventas diarias o por hora, generando intervalos de prediccion de alta resolucion (103 cuantiles) para planificacion de inventario.
- Monitorizacion de infraestructura y metricas de sistemas: prediccion de latencia, uso de CPU o trafico de red con cuantiles extremos (0,001 y 0,999) para detectar anomalias y configurar alertas tempranas en pipelines de observabilidad.
- Planificacion energetica: pronostico multivariante de produccion renovable y consumo electrico, usando covariables como temperatura o calendario, con predicciones agregadas (suma) para estimar demanda total de una region.
- Gestion de tesoreria y flujos de caja: prediccion de ingresos y gastos con series agrupadas por cuenta (`group_ids`) y agregacion por suma para obtener el flujo neto agregado de una organizacion.
- Ajuste fino en dominio especifico: el soporte de entrenamiento con `future_values` y retropropagacion permite adaptar el modelo a series propias (por ejemplo, telemetria industrial) con un coste computacional bajo dado su tamano de 25M de parametros.
- Condicionamiento por eventos conocidos: mediante embeddings de texto generados con `Qwen/Qwen3-Embedding-0.6B`, se puede incorporar informacion cualitativa (promociones, picos esperados, cambios de regimen) para ajustar el pronostico sin reentrenar.
- Evaluacion comparativa de modelos de forecasting: por su ligereza, es adecuado como linea base rapida en entornos de investigacion y en los leaderboards GIFT-Eval, fev-bench y TIME.

## Benchmarks y rendimiento

Resultados publicados para el checkpoint original `amazon/chronos-3-tiny`. Se muestra la habilidad de pronostico probabilistico en porcentaje relativo a la linea base Seasonal Naive (mayor es mejor): SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-large` | 53.5 | 57.0 | 48.3 |
| `chronos-3-base` | 53.1 | 56.5 | 48.1 |
| `chronos-3-small` | 52.6 | 55.9 | 47.8 |
| `chronos-3-mini` | 51.2 | 55.0 | 46.9 |
| `chronos-3-tiny` | 49.9 | 53.9 | 45.9 |
| `chronos-2` | 47.3 | 51.5 | 44.4 |

La model card menciona tambien una tabla de habilidad de pronostico puntual (MASE, %) que no aparece completa en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 25M de parametros (24.742.254), los pesos en precision completa ocupan del orden de 100 MB; el repositorio completo pesa 0,1 GB. La VRAM real dependera del tamano de lote y de la longitud de contexto (hasta 32.768), por lo que no se dispone de cifras exactas publicadas.
- GPU recomendadas: no se especifican en la documentacion; por tamano, el modelo cabe con holgura en cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque no se documentan requisitos minimos oficiales.
- Opciones de despliegue: la integracion nativa es via `transformers` con `AutoModelForTimeSeriesPrediction`; no se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Niveles de cuantil | Agregacion | Texto | Licencia |
|---|---|---|---|---|---|---|
| `chronos-3-tiny` | ~25M | 32.768 | 103 | Si | Si | Apache-2.0 |
| `chronos-3-mini` | No disponible | 32.768 | 103 | Si | Si | Apache-2.0 |
| `chronos-3-small` | No disponible | 32.768 | 103 | Si | Si | Apache-2.0 |
| `chronos-3-base` | No disponible | 32.768 | 103 | Si | Si | Apache-2.0 |
| `chronos-3-large` | Hasta 1.5B (familia) | 32.768 | 103 | Si | Si | Apache-2.0 |
| `chronos-2` | 28M y 120M | 8.192 | 21 | No | No | No disponible en la informacion |

En habilidad de pronostico probabilistico, `chronos-3-tiny` supera a `chronos-2` en los tres benchmarks (49.9 frente a 47.3 en fev-bench; 53.9 frente a 51.5 en GIFT-Eval; 45.9 frente a 44.4 en TIME), aunque queda por debajo del resto de variantes de Chronos-3 de mayor tamano.

## Limitaciones y advertencias

- El codificador de texto (`Qwen/Qwen3-Embedding-0.6B`) no esta incluido en el checkpoint; el condicionamiento por texto requiere generarlo por separado.
- Este repositorio es una conversion de pesos para pruebas de `transformers` (PR huggingface/transformers#52400), no el checkpoint oficial de Amazon; para uso en produccion conviene evaluar el original `amazon/chronos-3-tiny`.
- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones especificas de dominio; al ser un modelo numerico, el riesgo se centra en pronosticos erroneos ante regimenes no vistos.
- El rendimiento de `chronos-3-tiny` es el mas bajo de la familia Chronos-3 en los tres benchmarks publicados; para tareas con requisitos de precision altos puede ser preferible una variante mayor.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta estimar costes de despliegue sin mediciones propias.
- La licencia Apache-2.0 permite uso comercial, pero deben revisarse las condiciones de los conjuntos de datos de entrenamiento si se redistribuye el modelo.
- La model card no detalla la arquitectura interna ni el numero de tokens de entrenamiento, lo que limita el analisis tecnico en profundidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kashif/chronos-3-tiny-transformers
- Checkpoint original: https://huggingface.co/amazon/chronos-3-tiny
- Documentacion: https://amazon-science.github.io/chronos-forecasting/latest/
- Repositorio GitHub original: https://github.com/amazon-science/chronos-forecasting
- Blog de Amazon Science: https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language
- Pull request de transformers: https://github.com/huggingface/transformers/pull/52400
- Codificador de texto: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
