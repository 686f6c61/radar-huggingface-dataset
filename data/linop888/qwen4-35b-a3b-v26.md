# LinOP888/Qwen4-35B-A3B-v26

## Resumen

LinOP888/Qwen4-35B-A3B-v26 es un artefacto de cuantizacion post-entrenamiento del modelo Qwen/Qwen4-35B-A3B, un transformer MoE (mixture of experts) de aproximadamente 35B parametros nominales. El autor, LinOP888, ha convertido los pesos BF16 originales a un formato propietario denominado v26, basado en codificacion de 26 niveles con 5 bits empaquetados y escalas fp16 por grupo de 64 elementos, alcanzando 5,250 bits por peso en el subconjunto cuantizado (54,12B pesos) y 5,520 bits por peso en el total (55,52B).

El artefacto ocupa 38,31 GB (35,68 GiB) en 1102 tensores: 520 en formato `.v26` y 582 en `.raw` (BF16 sin cuantizar). La cuantizacion cubre atencion, expertos, shared expert y la tabla PLE (n-gram embedding, ~20,50B parametros), mientras que router, norm, embedding y lm_head se conservan en BF16. El modelo excluye la torre de vision y el modulo MTP del modelo base.

Es relevante porque explora un compromiso agresivo de compresion (de 111,04 GB a 38,31 GB) para un modelo MoE con una tabla PLE de gran tamano, aunque requiere un proceso de restauracion manual a safetensors y no es cargable directamente en frameworks de inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE (40 capas) + PLE, derivado de Qwen/Qwen4-35B-A3B |
| Parametros totales | ~55,52B (incluye ~20,50B de la tabla PLE n-gram embedding); nombre nominal "35B" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | v26 propietario: 5-bit packed codes (26 niveles, grupo 64) + fp16 scales; 5,250 bits/peso en subconjunto cuantizado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.v26` (custom, magic `V26Q`) y `.raw` (safetensors bytes BF16); no GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de tipo Qwen4-35B-A3B con 40 capas de decoder, donde atencion, expertos, shared expert y la tabla PLE fueron seleccionados para cuantizacion. Los tensores pequenos y sensibles (router, norm, embedding, lm_head) se mantienen en BF16. La tabla PLE n-gram embedding, con ~20,50B parametros, se incluye en el artefacto (13,45 GB de salida), lo que explica que el conteo real de parametros supere el "35B" del nombre.

La cuantizacion v26 emplea codigos de 5 bits empaquetados (8 codigos en 5 bytes, valores 0-25) con una escala fp16 por cada grupo de 64 elementos a lo largo de la ultima dimension, lo que anade 0,25 bits/peso. El error relativo medido (rel_mse) sobre los 520 tensores v26 tiene mediana 0,00846, media ponderada 0,00834 y maximo 0,00921 (RMS relativo ~9,1%). No se han publicado datos de entrenamiento, RLHF/DPO ni composicion del dataset en la informacion disponible; proviene de la cuantizacion del modelo base Qwen/Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento segun las capacidades heredadas de Qwen/Qwen4-35B-A3B (no detalladas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidad especial de thinking mode: no disponible en la informacion.
- Vision: excluida del artefacto (torre de vision no incluida).
- MTP (multi-token prediction): excluido del artefacto.
- El artefacto solo cubre el decoder de texto + PLE; requiere copiar config y tokenizer del modelo base para su uso.

## Casos de uso

- Investigacion en compresion de modelos MoE: el artefacto permite estudiar el impacto de cuantizacion a 5 bits sobre atencion, expertos y PLE, comparando rel_mse (mediana 0,00846) y evaluando la perdida de perplejidad en el modelo restaurado.
- Evaluacion de la tabla PLE cuantizada: dado que el autor indica que la cuantizacion de PLE no ha sido validada por perplejidad, este artefacto sirve como base para experimentos que midan el impacto especifico de comprimir los ~20,50B parametros de n-gram embedding.
- Despliegue en entornos con restricciones de disco: el formato de 38,31 GB frente a los 111,04 GB originales reduce el almacenamiento necesario, aunque la inferencia exige primero restaurar a safetensors (~111 GB, ~150 GB de disco libres en total).
- Reproducibilidad y verificacion de formatos de cuantizacion: el repo incluye `v26_tools.py` (solo numpy) para verificar integridad (`verify`, `--sha256`) y dequantizar, util para pipelines de auditoria de artefactos.
- Desarrollo de herramientas de conversion: `v26_restore.py` permite reconstruir saftensors BF16 shard a shard, lo que facilita integrar el artefacto en pipelines internos de evaluacion.
- Experimentacion con modelos MoE de gran contexto: si el modelo base soporta ventanas largas, el artefacto puede emplearse para pruebas de generacion de texto tras la restauracion, aunque no se dispone de datos de contexto en la informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es el error de cuantizacion (rel_mse mediana 0,00846, max 0,00921) y la nota del autor de que una medicion PTQ previa (EP06 report-35b.md, no incluida en el repo) mostro un Δppl de +3,10%, pero esa medicion solo cuantizaba atencion y expertos, por lo que su alcance difiere de este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible directamente; el artefacto requiere restauracion a BF16 safetensors (~111 GB) para cargar en frameworks estandar, lo que implicaria al menos ~111 GB de VRAM para el modelo completo en BF16 (sin contar cache KV).
- GPU recomendadas: no disponible en la informacion; modelos de este tamano suelen requerir GPU de datacenter (A100 80GB, H100 80GB o superiores) o multiples GPU.
- Cabida en GPU consumer (RTX 4090, etc.): no es viable en una sola GPU consumer en BF16 restaurado; no hay datos de cuantizacion adicional que permita reducir a int8/int4.
- Opciones de despliegue: no es cargable directamente en vLLM, llama.cpp, Ollama ni TGI por el formato propietario `.v26`. Es necesario ejecutar `v26_restore.py` para obtener safetensors BF16 y despues cargar con frameworks que soporten Qwen/Qwen4-35B-A3B.
- Latencia y throughput: no disponible en la informacion.
- Espacio en disco: ~38,31 GB para el artefacto descargado y ~150 GB libres en total para la restauracion (~111 GB de pesos BF16 + 38,31 GB de descarga).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LinOP888/Qwen4-35B-A3B-v26 | ~55,52B (incl. PLE ~20,50B) | no disponible | no disponible (rel_mse 0,00846) | apache-2.0 | HF, formato propietario v26 (38,31 GB) |
| Qwen/Qwen4-35B-A3B (base) | ~35B nominal | no disponible | no disponible | apache-2.0 | HF, BF16 (~111 GB) |
| LinOP888/Qwen4-35B-A3B-BF16 | ~55,52B | no disponible | no disponible | apache-2.0 | HF, BF16 (mencionado en la model card) |

## Limitaciones y advertencias

- Formato propietario `.v26`: no es GGUF ni safetensors, no se carga directamente en vLLM, llama.cpp, Ollama o TGI; requiere restauracion previa con `v26_restore.py`.
- La cuantizacion de la tabla PLE no ha sido validada por perplejidad; el autor advierte explicitamente de que el Δppl +3,10% de la medicion EP06 corresponde a un alcance distinto (solo atencion y expertos).
- Error relativo RMS ~9,1% en los tensores cuantizados (rel_mse maximo 0,00921); puede degradar tareas sensibles a precision.
- Excluye vision tower y MTP; no sirve para tareas multimodales ni para aprovechar multi-token prediction.
- No incluye config ni tokenizer; hay que copiarlos de Qwen/Qwen4-35B-A3B o de LinOP888/Qwen4-35B-A3B-BF16.
- El artefacto contiene ~150 GB de requisitos de disco si se restaura completo; es un cuello de botella para entornos con almacenamiento limitado.
- Se detectaron inicialmente 2 archivos con sha256 inconsistente (layers 18 y 29), posteriormente reparados; se recomienda ejecutar `python3 v26_tools.py verify . --sha256` tras la descarga.
- Riesgo de alucinacion, sesgos e idiomas soportados: no disponibles en la informacion; dependen del modelo base.
- Restricciones de licencia: apache-2.0, permite uso comercial segun la licencia declarada, aunque no hay informacion adicional sobre terminos especificos del autor.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/LinOP888/Qwen4-35B-A3B-v26
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 mencionada: https://huggingface.co/LinOP888/Qwen4-35B-A3B-BF16
- Scripts incluidos en el repo: `v26_tools.py`, `v26_restore.py`, `convert_v26.py`, `verify_v26.py`, `manifest.jsonl`, `verify_sha256.log` (en el propio repositorio)
