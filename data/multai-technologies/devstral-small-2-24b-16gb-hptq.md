# MultAI-Technologies/Devstral-Small-2-24B-16GB-HPTQ

## Resumen

Devstral-Small-2-24B-16GB-HPTQ es una cuantizacion en INT4 del modelo base mistralai/Devstral-Small-2-24B-Instruct-2512, publicada por MultAI-Technologies mediante su herramienta MultAI NEXUS Edge v0.5.0. El objetivo de la release es reducir el peso en disco hasta unos 11,2 GB (repo completo) aplicando HPTQ-INT4 con bloques rotados (superblocks), de modo que un modelo de 24.000 millones nominales pueda ejecutarse en GPUs de consumo con 16 GB de VRAM.

El modelo base pertenece a la familia Devstral de Mistral, orientada a tareas de agente de codigo (edicion de repositorios, ejecucion de comandos, tool calling), y esta cuantizado a partir de los pesos F8_E4M3 del checkpoint original, no desde BF16. La cuantizacion usa un perfil Tekken/Mistral coding-agent y permite decodificacion KV en `k4v2`, con ventana configurable en el quickstart de 16.384 tokens.

La relevancia de esta ficha radica en que combina un modelo de codigo de 24B con una huella de memoria compatible con RTX 4090/5080 y GPUs de 16 GB, algo poco habitual en modelos de su tamano con soporte de tool calling. La informacion disponible es escasa: procede de los metadatos del Hub y de una model card muy breve, sin benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (mistral3), derivado de Devstral-Small-2-24B-Instruct-2512 |
| Parametros totales | 10.472.380.352 (pesos almacenados en el checkpoint cuantizado); 24B nominales segun nombre |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor de `--max-seq` en el quickstart) |
| Tipos de cuantizacion | HPTQ-INT4 con superblocks rotados; KV cache `k4v2` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tag `gguf` y fichero `Devstral-Small-2-24B-16GB-HPTQ.gguf`) |
| Libreria / runtime | multai-nexus-edge (v0.5.0) |
| Tamano del repositorio | 11,2 GB |

## Arquitectura y entrenamiento

El checkpoint cuantizado deriva de mistralai/Devstral-Small-2-24B-Instruct-2512, un modelo de arquitectura mistral3 (transformer decoder-only) afinado por Mistral para tareas de agente de codigo. La cuantizacion se realizo con NEXUS Edge v0.5.0 usando HPTQ-INT4 en modo `MoeCompact`, con un perfil Tekken/Mistral coding-agent: los pesos se dequantizaron directamente desde el formato F8_E4M3 y su `weight_scale_inv` escalar del upstream, y se reorganizaron en superblocks rotados HPTQ. La model card no documenta datos de entrenamiento, token count del pretraining, composicion del dataset ni si hubo RLHF o DPO; toda la informacion disponible sobre entrenamiento corresponde al modelo base y no se detalla en esta publicacion.

La innovacion tecnica de esta release es la metodologia de cuantizacion: partir de FP8 (F8_E4M3) en lugar de BF16 para reducir el error de dequantizacion acumulado, y aplicar superblocks rotados para mejorar la calidad de la representacion INT4 en capas sensibles de codigo y tool calling. El quickstart incluye `--kv k4v2` (cuantizacion de KV cache a 4 bits) y `--host-embed`, lo que permite mantener los embeddings en host y ahorrar VRAM.

## Capacidades

- Generacion de texto y codigo con modelo base Devstral-Small-2-Instruct-2512, orientado a tareas de agente de codigo.
- Soporte de tool calling heredado del modelo base (Devstral esta disenado para interaccion con terminales y APIs de herramientas).
- Razonamiento multi-paso y ejecucion de flujos de agente, segun la configuracion de prompt del modelo base.
- Contexto de 16.384 tokens en la configuracion de referencia del quickstart.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en local: edicion de repositorios y resolucion de issue en IDE o via CLI, usando 16.384 tokens de contexto y tool calling para invocar comandos de shell y diffs. El modelo esta afinado para este tipo de tareas.
- Revisión automatizada de pull requests: extraccion de contexto (diff, ficheros adyacentes, tests) y generacion de comentarios tecnicos dentro de una ventana de 16K tokens.
- Pipelines de CI/CD con generador de parches: el modelo puede recibir logs de error y producir un parche candidato para validacion posterior en el mismo pipeline.
- Asistente de shell en estaciones de trabajo: ejecucion local con `nexus-cli` en una GPU de 16 GB, sin enviar codigo a terceros, adecuado para entornos con requisitos de confidencialidad.
- Documentacion tecnica y generacion de tests unitarios a partir de ficheros fuente dentro de la ventana de 16K tokens.
- Prototipado rapido de agentes con tool calling: el runtime multai-nexus-edge expone flags (`--kv k4v2`, `--host-embed`) utiles para controlar el consumo de memoria en maquinas de gama media.
- Inferencia en portatiles o GPUs de 16 GB para tareas de copiloto de codigo con contexto acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de calidad tras cuantizacion (perplejidad, HumanEval, SWE-bench ni comparativa frente al modelo base en FP8/BF16).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 11,2 GB y el tag `16GB` apunta a un perfil de ~16 GB en una GPU de consumo con KV cache `k4v2` y embeddings en host. El detalle exacto por configuracion no esta documentado.
- GPU recomendadas: no disponibles en la informacion proporcionada; por la huella indicada, encaja en gama alta de consumo (16 GB) pero no se listan modelos concretos.
- Cabe en GPU de consumo: si, segun el nombre del repo (16 GB), siempre que se aplique la configuracion `--kv k4v2 --host-embed`.
- Opciones de despliegue: `nexus-cli` (runtime propietario MultAI NEXUS Edge) con fichero GGUF y `tokenizer.json`, con flags `--max-seq 16384`, `--kv k4v2`, `--host-embed`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Devstral-Small-2-24B-16GB-HPTQ | 24B nominales / 10,47B pesos cuantizados | 16.384 | GGUF/HPTQ-INT4 | apache-2.0 | Cuantizacion no oficial por MultAI-Technologies, requiere `nexus-cli` |
| Devstral-Small-2-24B-Instruct-2512 (base) | 24B | no disponible | safetensors (FP8) | apache-2.0 | Checkpoint oficial de mistralai; requiere mas VRAM que la version cuantizada |
| Otros Devstral-Small cuantizados (GGUF) | 24B | segun runtime | GGUF (Q4/Q5) | apache-2.0 | No se dispone de datos concretos en la informacion proporcionada |

Los datos de rendimiento comparado entre estas variantes no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados sobre el impacto de la cuantizacion HPTQ-INT4 frente al checkpoint FP8 oficial; la perdida de calidad en tareas de agente de codigo es desconocida.
- El runtime `multai-nexus-edge` es propio de MultAI-Technologies; no se documenta interoperabilidad con llama.cpp, vLLM u otras herramientas estandar, lo que limita la portabilidad.
- La model card carece de informacion sobre sesgos, idiomas soportados y restricciones adicionales mas alla de la licencia apache-2.0.
- El modelo es una cuantizacion no oficial; el mantenimiento y la actualizacion dependen de MultAI-Technologies, no de mistralai.
- El modelo base es un modelo de codigo/agente; su uso fuera de ese dominio (por ejemplo, conversacion general o tareas de razonamiento abierto) no esta avalado por la documentacion disponible.
- La longitud de contexto oficial del modelo base no esta confirmada; el valor indicado (16.384) proviene del `--max-seq` del quickstart de la model card.
- Riesgo de alucinacion tipico de modelos generativos; conviene validar parches y comandos generados antes de aplicarlos.

## Enlaces

- Hugging Face: https://huggingface.co/MultAI-Technologies/Devstral-Small-2-24B-16GB-HPTQ
- Repositorio del modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Runtime MultAI NEXUS Edge: https://github.com/MultAI-Technologies-Inc/nexus-edge
- Otros enlaces (paper, blog, demos): no disponible en la informacion proporcionada.
