# karipulli/amx-moe256-200b-sft-v1

## Resumen

amx-moe256-200b-sft-v1 es un ajuste fino supervisado (SFT) del modelo base karipulli/amx-moe256-200b, un modelo de mezcla de expertos (MoE) de 200.000 millones de parametros construido sobre la arquitectura ScalarXLM con atencion de difusion por bloques (block-diffusion). Lo desarrolla el usuario karipulli aplicando la receta "sft-v1" de Sudnya, originalmente diseñada para un modelo de 20.000 millones de parametros (gdiamos/amx-moe256-20b), sobre la variante de 200.000 millones. El entrenamiento consistio en 2.170 pasos con tasa de aprendizaje 3e-4 (cosine), warmup de 50 pasos, batch efectivo de 2 × 2 × 12.288 tokens y recorte de gradiente 2, actualizando todos los pesos sobre el dataset `rag-pipe/sft/v1`.

El modelo resuelve el problema de adaptar un modelo MoE de gran escala a una receta de SFT concreta, y es relevante porque documenta de forma transparente el compromiso entre mejorar la validacion de la tarea objetivo y degradar el rendimiento en generacion de codigo. Segun la model card, el SFT mejora la perdida de validacion (2,019 frente a 2,781 del modelo de 20B con la misma receta) pero empeora la perdida de codigo respecto al modelo base (1,897 frente a 1,796 en HumanEvalFix-py). El repositorio ocupa 2,4 GB, lo que sugiere que los pesos publicados no contienen los 200.000 millones de parametros completos, sino un export parcial o cuantizado en formato ScalarXLM (no confirmado en la informacion disponible).

La ficha se elabora exclusivamente a partir de la model card y los metadatos de Hugging Face; no se dispone de informacion adicional sobre arquitectura detallada, datos de entrenamiento o benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre ScalarXLM con block-diffusion |
| Parametros totales | 200.000 millones (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias de 12.288 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin especificar terminos) |
| Formato de pesos | safetensors (model-*.safetensors, block0.safetensors) + pack binario AMX (packB.bin, packB.idx) + config.yaml + tokenizer.json |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) implementada en ScalarXLM (commit 3db3bd5) con un esquema de block-diffusion, segun las etiquetas de la model card. No se detalla en la informacion disponible el numero de expertos, la estrategia de enrutamiento, el numero de parametros activos por token ni la composicion exacta del dataset de preentrenamiento. El ajuste SFT se realizo con la receta "sft-v1" de Sudnya (script `tools/sft_job.py` del repositorio dgx-spark-reasoning, commit 860a300), que entrena todos los pesos durante 2.170 pasos con optimizador de tasa de aprendizaje cosine 3e-4, warmup de 50 pasos, batch de 2 con acumulacion 2 y 12.288 tokens por secuencia, y recorte de gradiente de 2, sobre el dataset `rag-pipe/sft/v1`.

Una innovacion tecnica destacable es el uso de un "pack" especifico para el motor AMX (packB.bin y packB.idx), generado por `export_b0file.py`, que es una envoltura de `amx/ref/m2r_export.py` con la estadistica del bloque 0 tomada de `block0.safetensors`. La model card advierte explicitamente de que no debe regenerarse el pack con el `m2r_export.py` original, porque recalcula la estadistica del bloque 0, que en este modelo es casi ortogonal a la usada durante el entrenamiento, y ello cuesta entre 0,2 y 0,3 nats en codigo. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo esta entrenado con una receta de SFT orientada a tareas de razonamiento (el repositorio de origen se llama dgx-spark-reasoning).
- Generacion de codigo: segun la model card, en la comprobacion de sanidad del pack a temperatura 0,7 el servidor de estudiante de dsr genera codigo "on-topic" pero defectuoso; los resultados de perdida en HumanEvalFix-py, HumanEvalFix-cpp y MBPP+ estan documentados.
- Capacidad de block-diffusion: la etiqueta block-diffusion sugiere un esquema de generacion no autoregresivo por bloques, aunque no se detalla su funcionamiento en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; los benchmarks de codigo incluyen Python y C++.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Evaluacion de recetas de SFT a escala: el modelo sirve para comparar el efecto de la receta sft-v1 entre un MoE de 20B y uno de 200B, con metricas de perdida de validacion y de codigo ya publicadas.
- Generacion de codigo asistida con validacion humana: dado que la model card indica que a temperatura 0,7 produce codigo "on-topic" pero defectuoso, es adecuado como generador de borradores que un revisor humano o un pipeline de tests corrija, no como generador autonomo en produccion.
- Investigacion sobre block-diffusion en MoE: permite estudiar el comportamiento de la generacion por bloques en un modelo de gran escala ajustado con SFT.
- Reproduccion de experimentos: el repositorio incluye el script `export_b0file.py` y el pack AMX, lo que facilita reproducir el pipeline de exportacion y desplegar el modelo en el servidor de estudiante de dsr.
- Benchmarking interno de perdida de referencia: las columnas de perdida de entropia cruzada frente a soluciones de referencia en HumanEvalFix y MBPP+ permiten usar el modelo como linea base en evaluaciones comparativas de codigo.
- Estudio del compromiso validacion-codigo: util para analizar como una receta de SFT que mejora la validacion de una tarea concreta degrada la capacidad de codigo respecto al modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card (fecha 2026-12-07). Las columnas de codigo son entropia cruzada frente a soluciones de referencia en formato chat; menor es mejor.

| Metrica | Este modelo | sft-v1 sobre amx-moe256-20b | Modelo base (referencia) |
|---|---|---|---|
| SFT val, clean 112 filas | 2,019 | 2,781 | no disponible |
| SFT val, todas las 134 filas | 2,084 | 2,799 | no disponible |
| HumanEvalFix-py | 1,897 | 3,717 | 1,796 |
| HumanEvalFix-cpp | 2,221 | 3,698 | 1,991 |
| MBPP+ | 3,096 | 4,133 | 2,541 |

La model card indica que la evaluacion de 300 tareas del estudiante (dgx-spark-reasoning af8b191, 48 h) esta pendiente y se esperaba para el 2026-12-11. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,4 GB, lo que no corresponde a un modelo de 200.000 millones de parametros en precision completa; se desconoce el formato efectivo de los pesos publicados.
- GPU recomendadas: no disponible. El nombre del repositorio de origen (dgx-spark-reasoning) sugiere el uso de hardware DGX, pero no se confirma en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se ejecuta mediante el motor AMX con el pack `packB.bin`/`packB.idx` en el servidor de estudiante de dsr; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SFT val clean / HumanEvalFix-py) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amx-moe256-200b-sft-v1 | 200B (MoE) | no disponible | 2,019 / 1,897 | other | Hugging Face |
| sft-v1 sobre amx-moe256-20b | 20B (MoE) | no disponible | 2,781 / 3,717 | no disponible | Hugging Face |
| amx-moe256-200b (base) | 200B (MoE) | no disponible | no disponible / 1,796 | no disponible | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El SFT degrada la generacion de codigo respecto al modelo base: la perdida en HumanEvalFix-py sube de 1,796 a 1,897, en HumanEvalFix-cpp de 1,991 a 2,221 y en MBPP+ de 2,541 a 3,096.
- La comprobacion de sanidad del pack a temperatura 0,7 produce codigo "on-topic" pero defectuoso, segun la propia model card; no es apto para generacion de codigo sin revision.
- No debe regenerarse el pack con el `m2r_export.py` original: la estadistica del bloque 0 es casi ortogonal a la de entrenamiento y se pierden entre 0,2 y 0,3 nats en codigo.
- La licencia es "other" sin terminos especificados, por lo que no se puede confirmar el uso comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o de idioma.
- La evaluacion completa de 300 tareas del estudiante estaba pendiente en el momento de la model card; los resultados de rendimiento son parciales.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karipulli/amx-moe256-200b-sft-v1
- Modelo base: https://huggingface.co/karipulli/amx-moe256-200b
- Modelo de 20B con la misma receta: https://huggingface.co/gdiamos/amx-moe256-20b
- Repositorio de la receta de SFT (dgx-spark-reasoning, script tools/sft_job.py, commit 860a300): no disponible como URL en la informacion proporcionada
- ScalarXLM (commit 3db3bd5): no disponible como URL en la informacion proporcionada
- Dataset rag-pipe/sft/v1: no disponible como URL en la informacion proporcionada
