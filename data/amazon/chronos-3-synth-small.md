# amazon/chronos-3-synth-small

## Resumen

Chronos-3-Synth (Small) es una variante del modelo Chronos-3 (Small) de Amazon, especializada en forecasting de series temporales y entrenada exclusivamente con datos sinteticos, sin ningun dataset del mundo real. Forma parte de la familia Chronos-3, una coleccion de modelos fundacionales de prevision temporal publicados bajo licencia Apache 2.0 y distribuidos en formato safetensors a traves de la libreria `chronos-forecasting`.

El modelo cuenta con 155.645.134 parametros y un repositorio de 0,3 GB, lo que lo situa en la gama "small" de la familia (que incluye variantes tiny, mini, small, base y large). Su relevancia radica en que demuestra que un modelo entrenado unicamente con datos sinteticos puede igualar casi por completo el rendimiento de su equivalente entrenado con datos reales y sinteticos: la diferencia media en skill probabilistico frente a Chronos-3 (Small) es de apenas 0,3 a 1,2 puntos porcentuales en los benchmarks fev-bench, GIFT-Eval y TIME.

Este modelo resulta especialmente interesante para equipos que necesitan un forecasting fundacional sin dependencias de datos reales en el entrenamiento, por motivos de privacidad, licencias o reproducibilidad, y que quieren evaluar el impacto de la generacion sintetica en el rendimiento predictivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales, familia Chronos-3) |
| Parametros totales | 155.645.134 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo, mas alla de identificarlo como parte de la familia Chronos-3 de modelos fundacionales para forecasting de series temporales. El dato clave de entrenamiento es que esta variante "synth" se ha entrenado exclusivamente con datos sinteticos, sin ningun dataset del mundo real, a diferencia de Chronos-3 (Small), que combina datos reales y sinteticos.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset sintetico ni si se emplearon tecnicas de ajuste como RLHF o DPO (poco habituales en modelos de forecasting). La innovacion destacable es precisamente la validacion de que el entrenamiento puramente sintetico es viable para modelos fundacionales de series temporales, con una degradacion minima del rendimiento respecto a los modelos entrenados con datos reales.

## Capacidades

- Forecasting probabilistico de series temporales (skill probabilistico evaluado con SQL en fev-bench y WQL en GIFT-Eval y TIME).
- Forecasting puntual (point forecast) evaluado con MASE en fev-bench, GIFT-Eval y TIME.
- Modelo fundacional zero-shot: no requiere reentrenamiento especifico por serie, segun la naturaleza de la familia Chronos.
- Entrenamiento 100 % sintetico, lo que elimina dependencias de datos reales en la fase de entrenamiento.
- No es un modelo linguistico: no soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Forecasting de demanda en retail y logistica: el modelo puede generar previsiones probabilisticas zero-shot sobre series de ventas o inventario, util cuando no se dispone de datos historicos reales para entrenar un modelo propio y se quiere partir de un baseline fundacional.
- Prediccion de carga en infraestructuras cloud: uso del modelo para anticipar picos de trafico o consumo de recursos a partir de series temporales de metricas, aprovechando su evaluacion en benchmarks como GIFT-Eval.
- Planificacion energetica: prevision de produccion renovable o consumo electrico con intervalos de confianza, gracias a la salida probabilistica del modelo.
- Evaluacion de pipelines sinteticos de datos: este modelo sirve como referencia para medir cuanto rendimiento se pierde al entrenar solo con datos sinteticos, util para equipos que desarrollan generadores de series temporales sinteticas.
- Investigacion en forecasting fundacional: base para experimentos academicos sobre transferencia zero-shot y comparativas entre entrenamiento real frente a sintetico, con la ventaja de una licencia Apache 2.0 permisiva.
- Monitorizacion industrial y predictiva: prevision de variables de sensores (temperatura, vibracion, presion) para detectar desviaciones, con la ventaja de no requerir datos reales de la planta en el entrenamiento del modelo base.
- Benchmarking interno de modelos de series temporales: como baseline "small" de bajo coste computacional (0,3 GB de pesos) para comparar contra modelos propios en fev-bench, GIFT-Eval o TIME.

## Benchmarks y rendimiento

Skill probabilistico en % relativo al baseline Seasonal Naive (mayor es mejor); SQL en fev-bench, WQL en GIFT-Eval y TIME:

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-small` | 51.4 | 55.4 | 47.5 |
| `chronos-3-small` | 52.6 | 55.9 | 47.8 |
| Δ (synth − real) | −1.2 | −0.5 | −0.3 |

Skill de point forecast (MASE, %), todas las tallas de la variante synth:

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-large` | 41.5 (−1.5) | 35.3 (−1.0) | 37.9 (−0.5) |
| `chronos-3-synth-base` | 41.2 (−1.4) | 35.3 (−0.3) | 37.6 (−0.5) |
| `chronos-3-synth-small` | 40.7 (−1.2) | 34.4 (−0.5) | 37.5 (−0.2) |
| `chronos-3-synth-mini` | 39.3 (−1.0) | 32.7 (−0.8) | 36.5 (−0.2) |
| `chronos-3-synth-tiny` | 38.6 (−0.2) | 31.7 (−0.6) | 35.4 (−0.2) |

Skill probabilistico de todas las tallas synth (entre parentesis, delta frente a Chronos-3 de la misma talla):

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-large` | 52.2 (−1.3) | 56.3 (−0.7) | 47.6 (−0.7) |
| `chronos-3-synth-base` | 51.9 (−1.2) | 56.1 (−0.4) | 47.4 (−0.7) |
| `chronos-3-synth-small` | 51.4 (−1.2) | 55.4 (−0.5) | 47.5 (−0.3) |
| `chronos-3-synth-mini` | 50.2 (−1.0) | 54.3 (−0.7) | 46.4 (−0.5) |
| `chronos-3-synth-tiny` | 49.6 (−0.3) | 53.5 (−0.4) | 45.5 (−0.4) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 155,6 millones de parametros y pesos en safetensors (0,3 GB de repositorio), la huella en memoria es reducida y cabe con holgura en GPUs de consumo.
- GPU recomendadas: no se especifican. Por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) deberia poder ejecutar el modelo; para lotes grandes o series muy largas se recomiendan GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, por el tamano de pesos (0,3 GB) y el numero de parametros (155,6 M).
- Opciones de despliegue: la model card referencia la libreria `chronos-forecasting`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (poco habituales para modelos de series temporales).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (skill probabilistico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chronos-3-synth-small` | 155,6 M | no disponible | fev-bench 51.4 / GIFT-Eval 55.4 / TIME 47.5 | Apache 2.0 | Hugging Face (Amazon) |
| `chronos-3-small` | no disponible | no disponible | fev-bench 52.6 / GIFT-Eval 55.9 / TIME 47.8 | Apache 2.0 | Hugging Face (Amazon) |
| `chronos-3-synth-large` | no disponible | no disponible | fev-bench 52.2 / GIFT-Eval 56.3 / TIME 47.6 | Apache 2.0 | Hugging Face (Amazon) |
| `chronos-3-synth-tiny` | no disponible | no disponible | fev-bench 49.6 / GIFT-Eval 53.5 / TIME 45.5 | Apache 2.0 | Hugging Face (Amazon) |

La comparativa natural es dentro de la propia familia Chronos-3: la variante synth-small queda entre 0,3 y 1,2 puntos por debajo de chronos-3-small (con datos reales) segun el benchmark, y por encima de las variantes mini y tiny de la misma rama synth. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con datos sinteticos: aunque la degradacion frente a chronos-3-small es pequena (0,3 a 1,2 puntos), existe una perdida sistematica de rendimiento en los tres benchmarks evaluados.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse solo con datos sinteticos, los sesgos dependeran del generador sintetico utilizado, que no se documenta.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las previsiones probabilisticas pueden ser mal calibradas en dominios alejados de la distribucion sintetica de entrenamiento.
- Limitaciones de contexto o idioma: no disponible; al ser un modelo numerico de series temporales, la nocion de idioma no aplica. La longitud de contexto (ventana de entrada) no se especifica en la model card.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, modificacion y redistribucion, con atribucion.
- Caveats para produccion: la model card remite a `amazon/chronos-3-small` para detalles de uso; no se documentan requisitos de preprocesado, normalizacion ni limites de longitud de serie, por lo que conviene revisar la documentacion de la familia Chronos-3 antes de desplegar.
- Sin resultados publicados de latencia, throughput ni requisitos de hardware especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-synth-small
- Modelo de referencia Chronos-3 (Small): https://huggingface.co/amazon/chronos-3-small
- Coleccion Chronos-3: https://huggingface.co/collections/amazon/chronos-3-models
- Resultados de busqueda web: no se han encontrado enlaces relevantes (los resultados devueltos corresponden a paginas generales de Amazon y Prime Video, sin relacion con el modelo).
