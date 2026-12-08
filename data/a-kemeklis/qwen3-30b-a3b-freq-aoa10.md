# a-kemeklis/qwen3-30b-a3b-freq-aoa10

## Resumen

`qwen3-30b-a3b-freq-aoa10` es una familia de variantes podadas por expertos del modelo base Qwen/Qwen3-30B-A3B-Base, publicada por el usuario a-kemeklis. El modelo original es un transformer MoE de Qwen con 48 capas MoE, 128 expertos por capa y enrutamiento top-8, y un total de 30,53 mil millones de parametros con aproximadamente 3,3 mil millones activos por token. La poda elimina, en cada capa, los expertos que reciben menos enrutamientos sobre texto en ingles calibrado con edad de adquisicion (AoA) inferior a 10, es decir, texto linguisticamente sencillo.

El objetivo declarado es obtener un modelo mas pequeno especializado en ese registro linguistico con un coste computacional minimo: no hay fine-tuning, solo se eliminan pesos de expertos y filas del router, y se renumeran los expertos supervivientes. El repositorio incluye ocho variantes con entre el 12,5 % y el 87,5 % de expertos eliminados, lo que reduce el total de parametros desde 26,91 hasta 5,15 mil millones, manteniendo los parametros activos en torno a 3,3 mil millones.

La relevancia de esta publicacion es metodologica: compara la poda por frecuencia de enrutamiento frente a REAP sobre un dominio estrecho, y demuestra que la seleccion por frecuencia conserva mejor el rendimiento en ese dominio hasta cierto umbral. Es un experimento de investigacion, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 capas MoE, 128 expertos por capa, top-8 |
| Parametros totales | 30,53B (base); variantes de 26,91B a 5,15B |
| Parametros activos | ~3,3B por token en todas las variantes |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-30B-A3B-Base: un transformer con mezcla de expertos en 48 capas, 128 expertos por capa y enrutamiento top-8, con atencion, embeddings y normalizaciones sin modificar respecto al modelo original. El proceso de poda no incluye entrenamiento adicional: se calcula, para cada experto, el numero de tokens de calibracion cuyo top-8 lo incluye, y se conservan los K expertos con mayor conteo en cada capa. Los pesos de los expertos descartados y sus filas del router se eliminan, y los supervivientes se renumeran de 0 a K-1 manteniendo el orden original. El top-k de enrutamiento permanece en 8 en todas las variantes.

La calibracion usa 1.024 secuencias de 2.048 tokens empaquetados (2,1 millones de tokens) del dataset `a-kemeklis/nemotron-cc-hq-aoa10-2pct-ascii`, con el mismo protocolo que el repositorio REAP companero. Los checkpoints se exportaron con `export_reap.py` usando el criterio `freq`, y cada subcarpeta incluye un `reap_info.json` con los indices originales de los expertos conservados por capa. No se aplico RLHF, DPO ni ninguna otra fase de alineamiento adicional sobre el modelo base.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3-30B-A3B-Base.
- Razonamiento de sentido comun en registro linguistico sencillo (evaluado con CommonsenseQA en formato cloze).
- Capacidad de codigo, matematicas y otros idiomas reducida deliberadamente: los expertos especializados en esos dominios son precisamente los que la poda elimina.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el modelo base Qwen3 lo soporta, pero no se verifica en estas variantes).
- Capacidades de agente y razonamiento multi-paso: no evaluadas en esta publicacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre poda de MoE: comparar la seleccion por frecuencia de enrutamiento frente a REAP en dominios estrechos, usando las ocho variantes como escalera de tamanos y el conjunto de evaluacion CSQA-cloze como referencia reproducible.
- Experimentos de eficiencia en inferencia: desplegar la variante `freq-aoa10-50` (16,03B totales, ~3,3B activos) para medir el ahorro de memoria frente al modelo sin podar manteniendo una precision casi identica en el dominio calibrado.
- Clasificacion y respuesta a preguntas sobre texto infantil o de lectura temprana: el modelo esta calibrado sobre texto AoA<10, por lo que es adecuado para tareas de comprension de frases sencillas en ingles.
- Generacion de material educativo de nivel basico: redaccion de textos con vocabulario y estructuras simples, aprovechando la especializacion del modelo en ese registro.
- Base para estudios de destilacion o fine-tuning posterior: las variantes pequenas (por ejemplo `freq-aoa10-75`, 8,78B totales) sirven como punto de partida de bajo coste para ajuste en tareas concretas de dominio sencillo.
- Analisis de robustez de modelos podados: evaluar como degrada la precision al cruzar el umbral de 64 a 48 expertos por capa, util para disenar politicas de poda en produccion.
- Prototipado de evaluacion con lm-eval: el repositorio documenta el protocolo exacto (lm-eval 0.4.13, transformers 4.51.3, bf16, 0-shot, batch 32, seed 1234, una H200), lo que facilita reproducir y extender los resultados.

## Benchmarks y rendimiento

Resultados en CommonsenseQA en formato cloze, conjunto de validacion filtrado AoA<10 (n = 512, 5 opciones, azar 20 %). Delta es la diferencia por item emparejada frente al modelo sin podar, con error estandar.

| Variante | Expertos eliminados | Expertos/capa | Parametros totales | CSQA-cl acc | Delta vs sin podar | REAP-aoa10 al mismo tamano |
|---|---|---|---|---|---|---|
| sin podar | 0 % | 128 | 30,53B | 62,1 | – | – |
| `freq-aoa10-12p5` | 12,5 % | 112 | 26,91B | 62,3 | +0,2 ± 0,8 | – |
| `freq-aoa10-25` | 25 % | 96 | 23,28B | 62,5 | +0,4 ± 1,4 | 57,4 |
| `freq-aoa10-37p5` | 37,5 % | 80 | 19,66B | 61,1 | −1,0 ± 1,6 | – |
| `freq-aoa10-50` | 50 % | 64 | 16,03B | 61,5 | −0,6 ± 1,8 | 51,2 |
| `freq-aoa10-62p5` | 62,5 % | 48 | 12,40B | 35,4 | −26,8 ± 2,5 | 43,6 |
| `freq-aoa10-75` | 75 % | 32 | 8,78B | 28,9 | −33,2 ± 2,6 | 28,1 |
| `freq-aoa10-81p25` | 81,25 % | 24 | 6,97B | 19,3 | −42,8 ± 2,6 | – |
| `freq-aoa10-87p5` | 87,5 % | 16 | 5,15B | 22,5 | −39,6 ± 2,5 | – |

Hasta el 50 % de expertos eliminados no hay perdida significativa en CSQA-cloze. Entre 64 y 48 expertos por capa la precision cae en picado, y a partir del 62,5 % REAP supera a la seleccion por frecuencia. Solo se ha evaluado CSQA-cloze; el resto de tareas AoA<10 no estan ejecutadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, el modelo sin podar en bfloat16 requiere aproximadamente 61 GB solo para pesos; la variante `freq-aoa10-50` (16,03B) ronda los 32 GB en bf16, y `freq-aoa10-75` (8,78B) unos 18 GB. Los calculos son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: la evaluacion oficial se ejecuto en una NVIDIA H200. Para el modelo completo en bf16 se necesita una GPU de 80 GB (A100 80GB, H100, H200) o varias GPU con paralelismo de tensor.
- Cabe en GPU de consumo: las variantes mas pequenas (`freq-aoa10-75`, `freq-aoa10-81p25`, `freq-aoa10-87p5`) podrian caber en una RTX 4090 de 24 GB en bf16, aunque no hay confirmacion publicada. Las variantes grandes no caben sin cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan verificados en la informacion disponible, aunque al tratarse de arquitectura qwen3_moe deberian ser compatibles con las herramientas que soporten ese tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | CSQA-cl (AoA<10) | Licencia |
|---|---|---|---|---|---|
| `freq-aoa10-50` (este) | 16,03B | ~3,3B | no disponible | 61,5 | Apache-2.0 |
| `reap-aoa10-50` (companero) | no disponible | ~3,3B | no disponible | 51,2 | Apache-2.0 |
| Qwen3-30B-A3B-Base | 30,53B | ~3,3B | no disponible | 62,1 | Apache-2.0 |
| `freq-aoa10-75` (este) | 8,78B | ~3,3B | no disponible | 28,9 | Apache-2.0 |
| `reap-aoa10-75` (companero) | no disponible | ~3,3B | no disponible | 28,1 | Apache-2.0 |

La comparacion directa con el modelo sin podar y con las variantes REAP del mismo autor muestra que la poda por frecuencia es claramente superior hasta el 50 % de eliminacion en el dominio AoA<10, y pierde frente a REAP a partir del 62,5 %. No se dispone de datos de otros modelos de la misma categoria evaluados con este protocolo.

## Limitaciones y advertencias

- El modelo esta especializado en texto en ingles con edad de adquisicion inferior a 10; su rendimiento fuera de ese registro no esta evaluado y previsiblemente es muy inferior al del modelo base.
- La poda elimina deliberadamente los expertos dedicados a codigo, matematicas y otros idiomas, por lo que esas capacidades se degradan de forma sustancial.
- Solo se ha evaluado una tarea (CommonsenseQA cloze); no hay datos de generacion abierta, razonamiento multi-paso, tool calling ni seguridad.
- La caida de precision es abrupta entre 64 y 48 expertos por capa; usar variantes con mas del 50 % de poda en produccion es arriesgado sin evaluacion adicional.
- No se ha aplicado fine-tuning ni alineamiento posterior a la poda, por lo que se heredan los sesgos y el riesgo de alucinacion del modelo base sin mitigacion adicional.
- El repositorio pesa 238,4 GB e incluye todas las variantes; descargar solo la subcarpeta necesaria.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento de las variantes podadas.
- No hay informacion sobre la longitud de contexto soportada en estas variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a-kemeklis/qwen3-30b-a3b-freq-aoa10
- Repositorio companero REAP: https://huggingface.co/a-kemeklis/qwen3-30b-a3b-reap-aoa10
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Dataset de calibracion: https://huggingface.co/datasets/a-kemeklis/nemotron-cc-hq-aoa10-2pct-ascii
- Dataset de evaluacion CSQA AoA<10: https://huggingface.co/datasets/a-kemeklis/commonsenseqa-aoa10-ascii
- Evaluaciones de la escalera de tamanos: https://huggingface.co/datasets/a-kemeklis/aoa10-commonsense-open-model-size-ladder-evals
