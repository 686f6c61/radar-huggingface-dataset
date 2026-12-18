# LiamCarter/Llama-2-7B-BlockPruner-50pct-aligned-20261218

## Resumen

Llama-2-7B-BlockPruner-50pct-aligned-20261218 es un checkpoint derivado de meta-llama/Llama-2-7b-hf al que se ha aplicado poda estructurada mediante el metodo BlockPruner, con un objetivo de reduccion del 50% de parametros. El autor del repositorio es LiamCarter y el checkpoint corresponde a una ejecucion de evaluacion de un peso podado en agosto de 2026, con resultados de evaluacion de sentido comun (CS5) guardados en diciembre de 2026. El modelo conserva 3.366.055.936 parametros tras la poda, lo que representa una reduccion del 50,0468% respecto al Llama 2 7B original (aproximadamente 6,74 mil millones de parametros).

La relevancia de este checkpoint es metodologica: documenta un caso concreto de poda estructurada por bloques (eliminacion de ramas de atencion y MLP junto con sus normalizaciones asociadas) sobre un transformer denso de 7B, con configuracion nativa `del_block_num=34`. No es un modelo listo para produccion sin trabajo adicional: el propio autor indica que hay que reconstruir el decodificador enmascarado aplicando `del_block_list` antes de cargar los shards, por lo que el formato de pesos no es directamente compatible con los cargadores estandar de Llama 2.

El repositorio ocupa 6,7 GB y se distribuye bajo la licencia llama2 de Meta, con los ficheros de aviso legal y politica de uso aceptable incluidos. No consta pipeline declarado ni idiomas explicitamente listados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), podado de forma estructurada por bloques con BlockPruner |
| Parametros totales | 3.366.055.936 (reduccion del 50,0468% respecto al Llama 2 7B base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del Llama 2 7B base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (solo se documentan pesos PyTorch sharded en precision original) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | PyTorch sharded (safetensors no confirmado), decodificador enmascarado BlockPruner |
| Modelo base | meta-llama/Llama-2-7b-hf |
| Metodo de poda | BlockPruner |
| Configuracion nativa | del_block_num=34 |
| Tamano del repositorio | 6,7 GB |
| Fecha de guardado de pesos | 2026-08-03T13:34:04+08:00 |
| Fecha de evaluacion CS5 | 2026-12-17T21:07:49+08:00 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 2 7B, un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm y capas MLP con activacion SwiGLU. Sobre esa base se aplica BlockPruner, una tecnica de poda estructurada que elimina bloques completos (ramas de atencion y de MLP junto con sus normalizaciones asociadas) en lugar de podar pesos individuales. La configuracion nativa del checkpoint es `del_block_num=34`, y el resultado es un grafo de decodificador enmascarado en el que las ramas eliminadas se saltan en la ruta residual.

No se proporcionan datos sobre el entrenamiento posterior a la poda: no hay informacion sobre numero de tokens de recuperacion (recovery fine-tuning), composicion del dataset, uso de RLHF o DPO, ni sobre si el checkpoint fue recuperado tras la poda o simplemente evaluado tal cual. La model card indica explicitamente que este run evaluo un checkpoint BlockPruner existente guardado en agosto de 2026, y que la fecha de diciembre en el nombre del repositorio identifica el lote de evaluacion, no un nuevo entrenamiento. Tampoco se documenta decodificacion especulativa, atencion lineal ni otras innovaciones de inferencia.

## Capacidades

- Generacion de texto autoregresiva, heredada del Llama 2 7B base, con capacidad reducida por la poda del 50% de parametros.
- Razonamiento y conocimiento general: la model card menciona una evaluacion CS5 (sentido comun) guardada en diciembre de 2026, pero no publica los valores obtenidos.
- Codigo y matematicas: capacidades esperables del modelo base, no verificadas tras la poda en la informacion disponible.
- Tool calling / function calling: no disponible; no se documenta soporte especifico.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; los idiomas no estan listados en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Carga no estandar: requiere aplicar `del_block_list` de `blockpruner_config.json` a las ramas de atencion y MLP y a sus normalizaciones, y reconstruir el decodificador enmascarado antes de cargar los shards, saltando cada rama eliminada en la ruta residual.

## Casos de uso

- Investigacion en poda estructurada: el checkpoint sirve como referencia reproducible para comparar BlockPruner con otras tecnicas de poda (magnitude pruning, Wanda, SparseGPT) sobre Llama 2 7B, dado que documenta el porcentaje exacto de reduccion y la configuracion `del_block_num=34`.
- Estudio de degradacion por poda: permite medir la caida de rendimiento en tareas de sentido comun (CS5) y compararla con el modelo base sin podar, siempre que se reconstruya correctamente el decodificador enmascarado.
- Analisis de eficiencia de inferencia: al reducir los parametros a 3,37B, es un candidato para medir ahorro de VRAM y latencia frente al Llama 2 7B original en el mismo hardware, aunque no hay datos publicados de throughput.
- Experimentos de recuperacion (recovery fine-tuning): puede usarse como punto de partida para estudiar cuanto rendimiento se recupera tras un ajuste fino posterior a la poda, comparando con el baseline sin podar.
- Validacion de pipelines de carga personalizados: util para probar herramientas que reconstruyen grafos enmascarados y saltan ramas eliminadas en la ruta residual, ya que el formato no es compatible con los cargadores estandar de Llama 2.
- Docencia y divulgacion: ejemplo practico de como se representa un transformer podado por bloques a nivel de configuracion (`blockpruner_config.json`, `provenance.json`, `SHA256SUMS`), util en cursos de eficiencia de modelos.
- Evaluacion de riesgos de licencia: al heredar la licencia llama2, sirve para estudiar las obligaciones de atribucion y politica de uso aceptable en modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se guardaron resultados de evaluacion CS5 (sentido comun) el 2026-12-17T21:07:49+08:00, pero no incluye los valores numericos ni la comparacion con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original (FP16/BF16): aproximadamente 6,7 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se necesitan del orden de 8-10 GB para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: del orden de 3,4-4 GB para pesos; en 4 bits, del orden de 1,7-2,5 GB. No obstante, no se documentan tipos de cuantizacion soportados ni ficheros GGUF en el repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, cabria en GPUs consumer con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti) en cuantizacion, y en GPUs de datacenter como A100 o H100 sin problemas, pero esto es una estimacion por tamano, no un dato publicado.
- Opciones de despliegue: no disponibles. El formato es PyTorch sharded con decodificador enmascarado BlockPruner, por lo que vLLM, llama.cpp, Ollama o TGI no lo cargaran sin conversion previa y sin reconstruir el grafo enmascarado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-2-7B-BlockPruner-50pct-aligned-20261218 | 3,37B (podado 50%) | no disponible | CS5 sin valores publicados | llama2 | Hugging Face, requiere reconstruccion del decodificador |
| meta-llama/Llama-2-7b-hf (base) | ~6,74B | 4096 tokens (segun documentacion de Llama 2) | referencia sin podar | llama2 | Hugging Face, carga estandar |
| Llama-2-13b-hf | ~13B | 4096 tokens | superior al 7B en benchmarks publicos de Meta | llama2 | Hugging Face, carga estandar |
| Otros checkpoints podados de Llama 2 7B | variable | no disponible | no disponible | llama2 | no disponible en la informacion proporcionada |

La comparativa con modelos podados alternativos no esta disponible en la informacion proporcionada; no se han identificado checkpoints comparables concretos en los datos facilitados.

## Limitaciones y advertencias

- La poda del 50% de parametros implica una degradacion esperable de capacidades frente al Llama 2 7B original; no se publican metricas que cuantifiquen esa perdida.
- El checkpoint no es directamente cargable con los cargadores estandar de Llama 2: hay que aplicar `del_block_list` de `blockpruner_config.json` a las ramas de atencion y MLP y a sus normalizaciones, reconstruir el decodificador enmascarado y saltar cada rama eliminada en la ruta residual.
- No se documentan tipos de cuantizacion soportados ni ficheros GGUF, lo que limita su uso inmediato en herramientas de inferencia populares.
- No se listan idiomas soportados; el comportamiento multilingue tras la poda no esta verificado.
- No hay datos de benchmarks publicados, por lo que no se puede confirmar el rendimiento real en tareas de codigo, matematicas o razonamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable un aumento respecto al modelo base tras la poda.
- Sesgos conocidos: no documentados en la model card; el modelo hereda los sesgos del Llama 2 7B base, no evaluados aqui.
- Restricciones de licencia: la licencia llama2 de Meta impone obligaciones de atribucion y una politica de uso aceptable (incluida en el repositorio como `USE_POLICY.md`); el uso comercial esta sujeto a los terminos de dicha licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no consta pipeline declarado; es un artefacto de investigacion, no un modelo validado para produccion.
- Las fechas del repositorio (guardado de pesos en agosto de 2026, evaluacion en diciembre de 2026) corresponden a un lote de evaluacion de un checkpoint existente, no a un entrenamiento nuevo; conviene verificar la procedencia con `provenance.json` y `SHA256SUMS`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LiamCarter/Llama-2-7B-BlockPruner-50pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Metadatos de procedencia: ./provenance.json (en el repositorio)
- Sumas de verificacion: ./SHA256SUMS (en el repositorio)
- Licencia: ./LICENSE.txt (en el repositorio)
- Aviso legal: ./Notice (en el repositorio)
- Politica de uso aceptable: ./USE_POLICY.md (en el repositorio)
- Configuracion de poda: ./blockpruner_config.json (en el repositorio)
