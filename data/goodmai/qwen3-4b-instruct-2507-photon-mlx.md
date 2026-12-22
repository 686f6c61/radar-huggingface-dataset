# goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX

## Resumen

`goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX` es una variante experimental del modelo Qwen3-4B-Instruct-2507, publicada por el usuario goodmai, que aplica una arquitectura propietaria denominada PHOTON sobre el modelo base. El modelo se presenta como un "upcycle" jerarquico destilado por divergencia KL (KL-distilled) a partir de Qwen3-4B-Instruct-2507, con 4.230.063.616 parametros totales y un formato de pesos nativo de MLX, orientado a ejecucion en Apple Silicon.

La arquitectura PHOTON descrita en la model card utiliza `levels=1`, `num_layers=18` (36 bloques en total con reparto 1:1), `chunk_factors=[2]`, `conditioning_lengths=[2]`, `qk_norm=True` y `decoding_mode=rec_gen`. Se trata de una propuesta de investigacion mas que de un modelo de produccion: el repositorio ocupa 685,3 GB, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento ademas de los pesos finales.

Su relevancia es limitada y de nicho: interesa a desarrolladores que experimentan con destilacion jerarquica y despliegue local en Apple Silicon mediante MLX y la herramienta Basalt. No es un modelo recomendado para uso general en produccion, ya que las metricas publicadas (perplejidad de validacion 13,37, passkey 0,00) indican un rendimiento muy por debajo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PHOTON jerarquica (levels=1, 18 capas, 36 bloques, chunk_factors=[2], conditioning_lengths=[2], qk_norm=True, decoding_mode=rec_gen) |
| Parametros totales | 4.230.063.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se transforma mediante un proceso de "upcycling" hacia una arquitectura PHOTON de tipo jerarquico con un unico nivel (`levels=1`), 18 capas que se despliegan en 36 bloques con un reparto 1:1, y factores de chunk de 2 con longitudes de condicionamiento de 2. Incorpora normalizacion QK (`qk_norm=True`) y un modo de decodificacion denominado `rec_gen`. El entrenamiento se realiza por destilacion con divergencia KL respecto al modelo profesor, cuyo suelo de validacion se fija en `teacher_val_ce=2.3698` y `teacher_val_ppl=10.69`.

Las metricas de validacion publicadas muestran una mejora marginal entre el checkpoint inicial y el mejor checkpoint final: la divergencia KL pasa de 0,7423 a 0,7357, la entropia cruzada de 2,5967 a 2,5931 y la perplejidad de 13,42 a 13,37. En las sondas autorregresivas, el passkey se mantiene en 0,00 tanto al inicio como al final, mientras que `distinct_4` sube de 0,807 a 0,947 y la repeticion de trigramas baja de 0,359 a 0,164, lo que indica mayor diversidad textual pero sin capacidad demostrada de recuperacion de informacion en contexto. El `eos_rate` pasa de 0,00 a 0,25, es decir, el modelo solo emite token de fin de secuencia en una cuarta parte de las generaciones de prueba.

## Capacidades

- Generacion de texto conversacional, heredada del pipeline `text-generation` y del modelo base Qwen3-4B-Instruct-2507.
- Destilacion KL supervisada por el modelo profesor Qwen3-4B-Instruct-2507, lo que en teoria preserva parte de la distribucion de salida del profesor.
- Decodificacion autorregresiva con modo `rec_gen` propio de la arquitectura PHOTON.
- Soporte de servidor local mediante Basalt con APIs compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponible en la informacion proporcionada; no hay evidencia publicada de que se preserven tras la destilacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en destilacion jerarquica: el modelo sirve como banco de pruebas para estudiar el efecto de la arquitectura PHOTON sobre un transformer denso de 4B, comparando las metricas KL y de perplejidad frente al profesor Qwen3-4B-Instruct-2507.
- Despliegue local en Apple Silicon: mediante `basalt serve --model goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX --rest` se puede exponer un endpoint compatible con OpenAI en un Mac con chip de la serie M, util para prototipos offline.
- Integracion en flujos MCP: el servidor Basalt expone MCP, lo que permite conectar el modelo a clientes de agentes que hablen dicho protocolo en entornos de desarrollo locales.
- Evaluacion comparativa de checkpoints: el repositorio incluye metricas de inicio y final, por lo que puede usarse para reproducir curvas de destilacion y validar metodologias de upcycling.
- Docencia y formacion: como ejemplo practico de destilacion KL y de arquitecturas jerarquicas con chunking, resulta util en cursos de aprendizaje profundo.
- Pruebas de infraestructura MLX: permite validar pipelines de carga de safetensors en MLX y de servidores compatibles con OpenAI/Anthropic en hardware Apple.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas que requieran recuperacion fiable de contexto, dado el passkey de 0,00 y la perplejidad de 13,37.

## Benchmarks y rendimiento

| Metrica | Inicio | Final (mejor checkpoint) | Profesor (referencia) |
|---|---|---|---|
| val_kl | 0,7423 | 0,7357 | no disponible |
| val_rev_kl | 1,2306 | 1,2084 | no disponible |
| val_ce | 2,5967 | 2,5931 | 2,3698 |
| val_ppl | 13,42 | 13,37 | 10,69 |
| ce_b | 2,6053 | 2,6025 | no disponible |
| ce_i | 2,5883 | 2,5838 | no disponible |
| t1_b | 0,645 | 0,648 | no disponible |
| t1_i | 0,627 | 0,629 | no disponible |
| t5_b | 0,897 | 0,899 | no disponible |
| t5_i | 0,889 | 0,889 | no disponible |
| gain | +9,3259 | +9,3287 | no disponible |
| passkey | 0,00 (gap 0,00) | 0,00 (gap 0,00) | no disponible |
| probes | 0,30 | 0,30 | no disponible |
| distinct_4 | 0,807 | 0,947 | no disponible |
| repeat_3gram | 0,359 | 0,164 | no disponible |
| eos_rate | 0,00 | 0,25 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,23 mil millones de parametros, en precision completa (fp16/bf16) rondaria los 8,5 GB, y en cuantizacion de 4 bits alrededor de 2,5 GB, aunque el autor no publica cifras.
- GPU recomendadas: el modelo esta orientado a Apple Silicon mediante MLX; no se mencionan GPU NVIDIA (A100, H100, RTX 4090) en la documentacion.
- Compatibilidad con GPU de consumo: disenado para chips Apple de la serie M a traves de MLX y Basalt; no hay datos sobre compatibilidad con GPU consumer NVIDIA.
- Opciones de despliegue: Basalt v0.23.0 (`basalt serve --model ... --rest`, con soporte OpenAI, Anthropic y MCP) sobre Swift 6.4 / MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 685,3 GB, por lo que el espacio en disco necesario para clonar todos los artefactos es muy elevado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX | 4,23B | no disponible | val_ppl 13,37; passkey 0,00 | no disponible | Hugging Face (MLX) |
| Qwen/Qwen3-4B-Instruct-2507 (profesor) | ~4B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otros derivados destilados de Qwen3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo profesor, ya que no se dispone de datos de alternativas equivalentes en la informacion proporcionada. El profesor presenta una perplejidad de validacion de 10,69 frente a 13,37 del derivado PHOTON, lo que indica una degradacion medible tras la destilacion.

## Limitaciones y advertencias

- Passkey de 0,00 en todas las sondas: el modelo no demuestra capacidad de recuperar informacion enterrada en el contexto, lo que lo inhabilita para tareas de QA sobre documentos largos.
- Perplejidad de validacion de 13,37 frente a 10,69 del profesor: degradacion sustancial respecto al modelo base.
- `eos_rate` de 0,25: el modelo no emite token de fin de secuencia en el 75% de las generaciones de prueba, lo que puede provocar respuestas truncadas o excesivamente largas en produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; la propia model card advierte de que cada repositorio conlleva su propia licencia de pesos.
- Idiomas no disponibles: no hay informacion sobre cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar su uso en escenarios de contexto largo.
- Arquitectura experimental (PHOTON, `decoding_mode=rec_gen`): no es una arquitectura estandar de transformer y su compatibilidad con herramientas de inferencia convencionales no esta garantizada.
- Tamano del repositorio de 685,3 GB: coste de almacenamiento muy elevado para descargar y mantener.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero el bajo rendimiento en sondas autorregresivas sugiere fiabilidad limitada.
- Restriccion de plataforma: orientado exclusivamente a Apple Silicon con MLX y Basalt; no hay soporte documentado para CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3-4B-Instruct-2507-PHOTON-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
