# a-kemeklis/qwen3-30b-a3b-freq-aoa10

## Resumen

`a-kemeklis/qwen3-30b-a3b-freq-aoa10` es una familia de variantes podadas por expertos (expert pruning) del modelo base `Qwen/Qwen3-30B-A3B-Base`, un transformer MoE de 48 capas con 128 expertos por capa y enrutado top-8. El autor elimina, en cada capa, los expertos que se enrutan con menor frecuencia sobre texto en inglés con Age of Acquisition (AoA) inferior a 10, con el objetivo de obtener un modelo más pequeño especializado en ese dominio y con un coste de cómputo mínimo. No hay fine-tuning posterior: solo se eliminan pesos de expertos y filas del router, y se renumeran los expertos supervivientes.

La familia incluye subcarpetas desde un 12,5 % hasta un 87,5 % de expertos eliminados (de 128 a 16 expertos por capa), con parámetros totales que van de 26,91B a 5,15B, mientras los parámetros activos se mantienen en torno a 3,3B en todas las variantes. Según las evaluaciones del autor sobre tareas de sentido común filtradas por AoA<10, la poda es sin pérdida medible hasta el 37,5 % (19,66B totales, 80 expertos por capa) y empieza a degradarse de forma significativa al 50 %, con un colapso claro a partir del 62,5 %. Es relevante ahora porque demuestra que la poda por frecuencia de enrutado supera a criterios basados en magnitud media (REAP) en dominios estrechos, y porque permite reducir el tamaño del checkpoint hasta casi la mitad sin degradar el rendimiento en el dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3 MoE), 48 capas, 128 expertos por capa, enrutado top-8 |
| Parametros totales | 30,53B (base); variantes de 26,91B a 5,15B segun porcentaje de poda |
| Parametros activos | ~3,3B en todas las variantes |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en bf16/safetensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-30B-A3B-Base` (revision `1b75feb79f60b8dc6c5bc769a898c206a1c6a4f9`), un MoE de 48 capas con 128 expertos por capa y top-8 de enrutado. La poda se aplica por capa: se calcula la frecuencia con la que cada experto aparece en el top-8 para un conjunto de calibracion de 1.024 secuencias de 2.048 tokens empaquetados (2,1M tokens) extraido de `a-kemeklis/nemotron-cc-hq-aoa10-2pct-ascii`, y se conservan los K expertos mas frecuentes. Los pesos de los expertos eliminados y sus filas del router se descartan, y los supervivientes se renumeran de 0 a K-1 en su orden original. La atencion, los embeddings y las normalizaciones no se modifican, y no se realiza ningun fine-tuning.

La innovacion destacable es el criterio de seleccion. Frente a REAP, que ordena expertos por la media de g·‖f‖ sobre tokens enrutados sin ponderar la frecuencia de uso, la poda por frecuencia evita que expertos fuera de dominio con pocos tokens y medias ruidosas ocupen posiciones altas. Segun el autor, al 50 % de poda REAP-aoa10 conserva 185 de los 615 expertos que se usan 10 veces o mas en web generica que en AoA<10, y sus expertos conservados cubren solo el 67,6 % de los enrutados AoA<10; la poda por frecuencia conserva 1 de esos 615 y cubre el 95,3 %. Los checkpoints se exportaron con `export_reap.py` del repositorio REAP (criterio `freq`), y cada carpeta incluye un `reap_info.json` con los indices originales de los expertos conservados por capa.

## Capacidades

- Generacion de texto en ingles sobre dominio de lenguaje de adquisicion temprana (AoA<10).
- Razonamiento y sentido comun evaluado en HellaSwag, PIQA, COPA, CommonsenseQA, SIQA y WinoGrande.
- Enrutado MoE top-8 con ~3,3B parametros activos, lo que mantiene el coste de inferencia por token similar al del modelo base.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multimodal (vision o audio) ni modo de razonamiento extendido.
- Multilingue: no; la model card declara unicamente `en`.
- Especializacion: al eliminar expertos usados principalmente para codigo, matematicas u otros idiomas, la capacidad en esas areas se reduce de forma deliberada.

## Casos de uso

- Evaluacion de investigacion sobre poda de MoE: el repositorio sirve como referencia reproducible para comparar criterios de seleccion de expertos (frecuencia frente a REAP) con estadisticas y datos de calibracion publicados en el repo hermano.
- Despliegue de bajo coste en tareas de comprension lectora en ingles sencillo: la variante `freq-aoa10-37p5` (19,66B totales, 80 expertos por capa) mantiene el rendimiento del modelo base en tareas de sentido comun AoA<10 con un 35,6 % menos de parametros totales, lo que reduce el espacio de pesos en disco y en VRAM.
- Clasificacion y respuesta a preguntas de opcion multiple (CommonsenseQA, COPA, PIQA) en pipelines educativos o de evaluacion de modelos, donde el modelo puede usarse en modo zero-shot con prompt de alternativas.
- Generacion de texto divulgativo o infantil en ingles: el ajuste por frecuencia sobre texto AoA<10 prioriza los expertos activos en ese registro, lo que resulta adecuado para contenido de lectura temprana.
- Servido con vLLM o TGI en entornos con VRAM limitada: al mantener ~3,3B parametros activos, la latencia por token es comparable a la del base, pero el checkpoint ocupa menos, lo que facilita cargar variantes de 25 % o 37,5 % en GPUs de 40-80 GB.
- Estudio de escalado y ablaciones de tamano: la familia cubre de 128 a 16 expertos por capa con resultados de lm-eval publicados, lo que permite trazar curvas de degradacion frente a tamano sin reentrenar.
- Filtrado de dominio: como paso previo a un fine-tuning especifico en ingles sencillo, usar una variante podada al 25 % como inicializacion mas ligera que el modelo completo.

## Benchmarks y rendimiento

Resultados del autor en CommonsenseQA (cloze), conjunto de validacion filtrado por AoA<10 (`commonsenseqa-aoa10-ascii`, n=512, 5 opciones, azar 20 %). Protocolo: lm-eval 0.4.13, transformers 4.51.3, bf16, 0-shot, batch 32, seed 1234, 1x H200. Δ es la diferencia pareada por item frente al modelo sin podar ± error estandar.

| Subcarpeta | Expertos eliminados | Expertos/capa | Parametros totales | CSQA-cl acc | Δ vs sin podar | REAP-aoa10 al mismo tamano |
|---|---|---|---|---|---|---|
| (base sin podar) | 0 % | 128 | 30,53B | 62,1 | – | – |
| `freq-aoa10-12p5` | 12,5 % | 112 | 26,91B | 62,3 | +0,2 ± 0,8 | – |
| `freq-aoa10-25` | 25 % | 96 | 23,28B | 62,5 | +0,4 ± 1,4 | 57,4 |
| `freq-aoa10-37p5` | 37,5 % | 80 | 19,66B | 61,1 | −1,0 ± 1,6 | – |
| `freq-aoa10-50` | 50 % | 64 | 16,03B | 61,5 | −0,6 ± 1,8 | 51,2 |
| `freq-aoa10-62p5` | 62,5 % | 48 | 12,40B | 35,4 | −26,8 ± 2,5 | 43,6 |
| `freq-aoa10-75` | 75 % | 32 | 8,78B | 28,9 | −33,2 ± 2,6 | 28,1 |
| `freq-aoa10-81p25` | 81,25 % | 24 | 6,97B | 19,3 | −42,8 ± 2,6 | – |
| `freq-aoa10-87p5` | 87,5 % | 16 | 5,15B | 22,5 | −39,6 ± 2,5 | – |

Resultados en todas las tareas AoA<10 (25 %–62,5 %), mismo protocolo. Metrica `acc_norm` para HellaSwag y PIQA y `acc` en el resto. Entre parentesis, diferencia pareada por item frente al modelo sin podar; asterisco indica significativa (|Δ| > 2 SE). Avg(6) es la media de HSwag, PIQA, COPA, CSQA-MC, SIQA y Wino.

| Modelo | Parametros | HSwag | PIQA | COPA | COPA-tv | CSQA-MC | CSQA-cl | SIQA | Wino | Avg(6) |
|---|---|---|---|---|---|---|---|---|---|---|
| sin podar | 30,5B | 68,2 | 79,9 | 93,8 | 88,9 | 87,5 | 62,1 | 52,9 | 73,1 | 75,9 |
| `freq-aoa10-25` | 23,3B | 68,2 (+0,0) | 81,0 (+1,2) | 93,8 (+0,0) | 87,9 (−1,0) | 87,5 (+0,0) | 62,5 (+0,4) | 52,6 (−0,2) | 73,6 (+0,5) | 76,1 |
| `freq-aoa10-37p5` | 19,7B | 68,5 (+0,3) | 80,8 (+0,9) | 92,3 (−1,5) | 87,0 (−1,9) | 86,5 (−1,0) | 61,1 (−1,0) | 52,0 (−0,8) | 74,6 (+1,5) | 75,8 |
| `freq-aoa10-50` | 16,0B | 68,3 (+0,1) | 78,6 (−1,3) | 90,8 (−3,1) | 86,0 (−2,9) | 82,0 (−5,5\*) | 61,5 (−0,6) | 44,5 (−8,4\*) | 72,8 (−0,3) | 72,8 |
| `freq-aoa10-62p5` | 12,4B | 63,1 (−5,1\*) | 66,8 (−13,1\*) | 83,1 (−10,8\*) | 81,9 (−7,0\*) | 19,5 (−68,0\*) | 35,4 (−26,8\*) | 45,4 (−7,4\*) | 68,1 (−5,0\*) | 57,7 |

Conclusiones del autor: 25 % y 37,5 % son sin perdida (ninguna tarea cae de forma significativa); `freq-aoa10-37p5` es la variante mas pequena sin perdida medible; al 50 % empiezan a caer SIQA y CSQA-MC; al 62,5 % el modelo colapsa y CSQA-MC cae al azar (19,5), incapaz de mapear las letras A–E a las opciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia por tamano de checkpoint en bf16, el base de 30,53B requiere ~61 GB de pesos; las variantes van de ~54 GB (26,91B) a ~10 GB (5,15B) en bf16, sin contar KV cache ni activaciones.
- GPU recomendadas: el protocolo de evaluacion se ejecuto en 1x H200. Para el base y variantes de 12,5–37,5 % en bf16 se necesitan GPUs de 80 GB (H100, H200, A100 80GB) o reparto multi-GPU; las variantes de 62,5 % o mas podrian caber en A100 40GB.
- GPU de consumo: no hay datos publicados. Las variantes pequenas (12,4B a 5,15B totales) podrian caber en RTX 4090 (24 GB) solo con cuantizacion, que no se documenta en el repo.
- Opciones de despliegue: el repo usa `transformers` y esta marcado como `endpoints_compatible`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los ~3,3B parametros activos en todas las variantes sugieren un coste por token cercano al del base, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | CSQA-cl (AoA<10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-30B-A3B-Base (sin podar) | 30,53B | ~3,3B | no disponible | 62,1 | apache-2.0 | Hugging Face |
| `freq-aoa10-37p5` (este repo) | 19,66B | ~3,3B | no disponible | 61,1 | apache-2.0 | Hugging Face |
| `freq-aoa10-50` (este repo) | 16,03B | ~3,3B | no disponible | 61,5 | apache-2.0 | Hugging Face |
| `qwen3-30b-a3b-reap-aoa10` (repo hermano, 50 %) | 16,03B | ~3,3B | no disponible | 51,2 | apache-2.0 | Hugging Face |

La comparativa relevante es interna a la familia: frente a REAP-aoa10 al mismo tamano, la poda por frecuencia obtiene 61,5 frente a 51,2 en CSQA-cloze al 50 %, y 35,4 frente a 43,6 al 62,5 %, donde REAP pasa a ser mejor. No se dispone de comparaciones con otros modelos de tamano similar fuera de esta familia.

## Limitaciones y advertencias

- Dominio muy restringido: la poda se calibro sobre texto AoA<10 en ingles; el rendimiento fuera de ese dominio (codigo, matematicas, otros idiomas) se degrada de forma deliberada al eliminar expertos especializados.
- Solo ingles: la model card declara `en` como unico idioma.
- Colapso a partir del 62,5 % de poda: CSQA-MC cae al nivel del azar (19,5) y el modelo pierde la capacidad de mapear opciones A–E; no usar variantes de 62,5 % o superiores en tareas de opcion multiple.
- Degradacion al 50 %: SIQA (−8,4) y CSQA-MC (−5,5) caen de forma significativa aunque CSQA-cloze, HellaSwag y WinoGrande se mantengan.
- Riesgo de alucinacion: no se documenta evaluacion especifica; al ser un modelo base sin ajuste de instrucciones, no esta alineado para conversacion ni para seguir instrucciones complejas.
- Sin fine-tuning tras la poda: los expertos conservados no se reentrenan, por lo que la calidad depende enteramente de la seleccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se documentan restricciones adicionales, pero conviene revisar los terminos del modelo base Qwen3.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.
- Tamano del repo de 238,4 GB: contiene todas las variantes y los resultados de evaluacion, lo que puede complicar la descarga selectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/a-kemeklis/qwen3-30b-a3b-freq-aoa10
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Repo hermano con variantes REAP, datos de calibracion y estadisticas: https://huggingface.co/a-kemeklis/qwen3-30b-a3b-reap-aoa10
- Dataset de calibracion: https://huggingface.co/datasets/a-kemeklis/nemotron-cc-hq-aoa10-2pct-ascii
- Dataset de evaluacion CommonsenseQA AoA<10: https://huggingface.co/datasets/a-kemeklis/commonsenseqa-aoa10-ascii
- Resultados de la escalera de tamanos: https://huggingface.co/datasets/a-kemeklis/aoa10-commonsense-open-model-size-ladder-evals
