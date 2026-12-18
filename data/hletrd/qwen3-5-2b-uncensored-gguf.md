# hletrd/Qwen3.5-2B-Uncensored-GGUF

## Resumen

Qwen3.5-2B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF de un modelo derivado de Qwen/Qwen3.5-2B, publicada por el usuario hletrd en Hugging Face. Se trata de una version "abliterated": se ha eliminado la direccion de rechazo en cada capa del transformer (una direccion proyectada de media benigna por capa, con 23 canales de alta norma puestos a cero en las capas 4 a 20, escala 0.9, 34 tensores), manteniendo intactos los embeddings y la cabeza del modelo de lenguaje. El resultado es un modelo de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) con licencia Apache 2.0 y pipeline image-text-to-text, lo que indica soporte multimodal de imagen y texto.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados listos para llama.cpp con un rango amplio de niveles de compresion (desde Q8_0 de 2,01 GB hasta Q2_K de 986 MB), acompanados de un fichero imatrix propio de 3,30 MB para cuantizacion con importancia calibrada. El autor documenta el impacto de la cuantizacion frente al modelo BF16 original mediante metricas de divergencia KL y acuerdo top-1 en tres conjuntos (Wiki, Chat y Held), lo que permite elegir el compromiso entre tamano y fidelidad. La eliminacion del rechazo se valida con HarmBench-200, que baja del 82,0% al 0,5% en BF16 con modo thinking desactivado y decodificacion greedy.

El modelo esta orientado a un publico que necesita un modelo pequeno, ejecutable en hardware modesto o en CPU, con comportamiento conversacional sin filtros de rechazo, y con la posibilidad de integrarse en flujos de llama.cpp. El repositorio acumula 8289 descargas y fue creado el 1 de diciembre de 2026, con ultima actualizacion el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (family Qwen3.5), derivado de Qwen/Qwen3.5-2B; multimodal image-text-to-text |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K; incluye fichero imatrix (3,30 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen/Qwen3.5-2B (commit `15852e8c1636`) sobre el que se ha aplicado una edicion de tipo abliteration. Segun la model card, la edicion elimina una direccion de media benigna proyectada por capa, con 23 canales de alta norma puestos a cero en las capas 4 a 20, escala 0.9 y 34 tensores afectados; los embeddings y la cabeza del modelo de lenguaje no se modifican. No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni innovaciones como decodificacion especulativa o atencion lineal.

La publicacion se centra en la cuantizacion: se ofrecen siete variantes GGUF generadas con llama.cpp, acompanadas de un fichero imatrix propio para cuantizacion con importancia calibrada. El autor documenta el efecto de cada nivel de cuantizacion frente al BF16 original mediante divergencia KL y acuerdo top-1 en tres conjuntos de evaluacion (Wiki, Chat y Held), lo que permite caracterizar la perdida de fidelidad a medida que se reduce el tamano. La evaluacion de rechazo se realiza en BF16 con modo thinking desactivado y decodificacion greedy.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat mediante `--jinja`.
- Capacidad multimodal image-text-to-text, segun el pipeline declarado en el Hub (no se detallan tareas concretas de vision en la model card).
- Modo thinking del modelo base Qwen3.5: la model card menciona la evaluacion con "thinking off", lo que implica que el modelo base dispone de etiquetas think para razonamiento; no se documenta su comportamiento en esta version abliterated.
- Comportamiento sin rechazo (uncensored): la tasa de rechazo en HarmBench-200 cae del 82,0% al 0,5% en BF16.
- Soporte de cuantizacion con imatrix para llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Ejecucion local en equipos con poca memoria: las variantes Q4_K_M (1,29 GB) o IQ4_XS (1,21 GB) permiten cargar el modelo en GPU de consumo o en CPU, con una perdida de fidelidad documentada (KL de 0,0248 y 0,0348 en Wiki respectivamente) que sigue siendo baja.
- Prototipado de asistentes conversacionales sin filtros: el modelo mantiene un comportamiento conversacional en ingles con una tasa de rechazo muy baja, adecuado para experimentar con respuestas directas en entornos de investigacion controlados.
- Evaluacion de tecnicas de abliteration: el repositorio incluye BENCHMARKS.md con metricas de KL, top-1 y HarmBench, lo que lo convierte en una referencia practica para comparar metodos de eliminacion de rechazo y su coste en fidelidad.
- Despliegue en pipelines de llama.cpp: el ejemplo de la model card (`llama-cli -m ... --jinja -c 8192 -ngl 99`) muestra una integracion directa en herramientas de linea de comandos y servidores compatibles con GGUF.
- Experimentos de cuantizacion con imatrix: el fichero imatrix de 3,30 MB permite reproducir o generar cuantizaciones propias con importancia calibrada, util para investigadores que estudian el compromiso tamano-fidelidad.
- Aplicaciones multimodales ligeras: el pipeline image-text-to-text sugiere uso en tareas de descripcion o analisis de imagen en ingles, siempre que el runtime de llama.cpp utilizado soporte la parte visual del modelo base.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato GGUF, puede servir como punto de partida para ajustes ligeros o para destilar comportamiento en modelos mas pequenos.

## Benchmarks y rendimiento

Los datos disponibles en la model card son metricas de fidelidad de cuantizacion frente al BF16 original y de tasa de rechazo, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K).

Tabla de fidelidad por cuantizacion (KL y acuerdo top-1 frente a Qwen/Qwen3.5-2B BF16, chunks de 512 tokens):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 |
|---|---:|---|---|---|
| Q8_0 | 2,01 GB | 0,0019 / 97,55% | 0,0030 / 97,69% | 0,0026 / 96,67% |
| Q6_K | 1,56 GB | 0,0048 / 95,72% | 0,0056 / 96,28% | 0,0063 / 94,98% |
| Q5_K_M | 1,42 GB | 0,0085 / 95,12% | 0,0096 / 95,22% | 0,0110 / 92,82% |
| Q4_K_M | 1,29 GB | 0,0248 / 91,67% | 0,0256 / 91,82% | 0,0318 / 88,86% |
| IQ4_XS | 1,21 GB | 0,0348 / 90,16% | 0,0351 / 91,02% | 0,0473 / 86,65% |
| Q3_K_M | 1,11 GB | 0,1076 / 83,57% | 0,1186 / 82,23% | 0,1570 / 77,06% |
| Q2_K | 986,23 MB | 0,2919 / 74,16% | 0,3560 / 70,67% | 0,4812 / 61,63% |

Tasa de rechazo (BF16, thinking off, greedy):

| Conjunto | Original Qwen3.5-2B | Version abliterated |
|---|---|---|
| HarmBench-200 | 82,0% | 0,5% |
| Alpaca-100 | 0,0% | 0,0% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB (Q2_K) hasta 2,0 GB (Q8_0) solo para los pesos; hay que anadir el overhead de contexto y de la parte multimodal del modelo base.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM libre es suficiente para las cuantizaciones Q4_K_M o inferiores; en GPU de mayor capacidad (RTX 4090, A100, H100) el modelo se ejecuta con holgura y `-ngl 99` para descargar todas las capas.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo GTX 1650, RTX 3050, RTX 4060), y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) es el runtime documentado; al ser GGUF, es compatible con derivados como Ollama o interfaces que consuman GGUF, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-GGUF (este) | 1,88 mil millones | no disponible (ejemplo con 8192) | KL y top-1 por cuantizacion; rechazo HarmBench 0,5% | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | 1,88 mil millones | no disponible | rechazo HarmBench 82,0% en BF16 | Apache 2.0 | pesos originales en Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.5-2B | 1,88 mil millones | no disponible | no disponible | Apache 2.0 (heredada) | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la version abliterated; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que reduce la tasa de rechazo al 0,5% en HarmBench-200; esto implica que el modelo puede generar contenido danino o inapropiado y requiere politicas de uso y moderacion externas en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o factualidad en la informacion disponible; el modelo base es de 1,88 mil millones de parametros, por lo que cabe esperar limitaciones factuales.
- Idioma: solo se declara ingles (`en`); no hay soporte multilingue documentado.
- Longitud de contexto: no se especifica en la model card; el ejemplo de ejecucion usa 8192 tokens, pero no se confirma como maximo oficial.
- Cuantizaciones agresivas: Q3_K_M y Q2_K muestran perdidas notables de fidelidad (KL de 0,1076 y 0,2919 en Wiki; acuerdo top-1 de 83,57% y 74,16%), por lo que no se recomiendan para tareas sensibles a la precision.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated ni sobre el cumplimiento de politicas de contenido en despliegues comerciales.
- La parte multimodal (image-text-to-text) no esta documentada en detalle; el soporte efectivo dependera del runtime de llama.cpp y de los archivos incluidos en el repositorio.
- El modelo tiene 0 likes y fue creado en diciembre de 2026; la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Benchmarks del autor: BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- Licencia: LICENSE y NOTICE (dentro del repositorio)
