# Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored

## Resumen

Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored es una version modificada del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un modelo de lenguaje de arquitectura hibrida Mamba-2, atencion y mezcla de expertos (MoE) con 30.000 millones de parametros totales y 3.000 millones activos por token. Le-Labs ha aplicado una edicion de pesos mediante abliteracion (eliminacion de la direccion de rechazo en las matrices que escriben en el flujo residual) para suprimir el comportamiento de negativa del modelo original.

El modelo mantiene las etiquetas think de razonamiento y soporta modo de pensamiento activado o desactivado por peticion. La edicion afecta a 159 matrices de pesos repartidas entre proyecciones de salida de Mamba, proyecciones de salida de atencion, proyecciones descendentes de expertos compartidos, proyecciones descendentes de todos los expertos enrutados de una capa y los embeddings de tokens. El resto de pesos son identicos bit a bit a los de NVIDIA.

Es relevante para desarrolladores que necesitan un modelo de razonamiento de 30B con arquitectura eficiente en inferencia (solo 3B activos) y sin restricciones de rechazo, con pesos completos en BF16 (63 GB) y versiones cuantizadas en GGUF y NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / atencion / MoE (NemotronHForCausalLM) |
| Parametros totales | 30B |
| Parametros activos | 3B |
| Longitud de contexto | 65.536 tokens (segun el comando de despliegue con --max-model-len 65536) |
| Tipos de cuantizacion | BF16 (pesos completos), GGUF, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | safetensors (BF16), GGUF, NVFP4 |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida que combina capas Mamba-2 (modelo de espacio de estados) con capas de atencion y capas de mezcla de expertos (MoE). La arquitectura se implementa nativamente en transformers y vLLM bajo la clase `NemotronHForCausalLM`, sin necesidad de codigo remoto. El modelo cuenta con 128 expertos enrutados por capa en la parte MoE y un experto compartido.

El proceso de edicion de Le-Labs elimino una direccion de rechazo por capa mediante la formula `W' = W - w · r (rᵀ W)` sobre las matrices que escriben al flujo residual: proyecciones de salida de Mamba en 9 capas (21-39), proyecciones de salida de atencion en 4 capas (19, 26, 33, 42), proyecciones descendentes del experto compartido en 17 capas (8-45), las 128 proyecciones descendentes de expertos enrutados de la capa 6 y los embeddings de tokens. En total, 159 matrices modificadas. La seleccion de direcciones y pesos se realizo mediante una busqueda que equilibra la reduccion de rechazos frente a la deriva en prompts inofensivos, validada con prompts held-out no usados en la busqueda. Las direcciones y pesos estan en `lelabs-ablation.safetensors`. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) activado por defecto y desactivable por peticion mediante `"chat_template_kwargs": {"enable_thinking": false}`.
- Razonamiento multi-paso y cadenas de pensamiento con etiquetas think.
- Generacion de codigo y matematicas (evaluado en GSM8K y MMLU-Pro).
- Conversacion multi-turno con contexto de hasta 65.536 tokens.
- Soporte de tool calling / function calling segun el pipeline de text-generation y compatibilidad con endpoints.
- Capacidad de agente y razonamiento multi-paso mediante el modo thinking.
- El modelo ha sido editado para eliminar el comportamiento de rechazo, respondiendo a practicamente cualquier peticion que el original rechazaria.
- No se dispone de informacion sobre capacidades de vision, audio ni multilingues especificas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite mantener historiales largos y documentacion de referencia en la misma sesion sin truncar.
- Generacion de codigo en produccion: con soporte de tool calling y modo de razonamiento, puede integrarse en pipelines de CI/CD para generar pruebas, revisar cambios y resolver tareas de programacion con contexto amplio de repositorio.
- Investigacion en seguridad y evaluacion de modelos: al eliminar el rechazo, permite estudiar el comportamiento de modelos sin restricciones en entornos controlados, como analisis de jailbreaks o evaluacion de riesgos.
- Razonamiento matematico y analitico: el modo thinking con presupuesto de tokens configurable (evaluado con 1.500 tokens) permite resolver problemas de varios pasos con trazabilidad del razonamiento.
- Asistentes de escritura sin filtros editoriales: para generar contenido que modelos alineados rechazan por sensibilidad, en contextos donde el usuario asume la responsabilidad legal y etica.
- Despliegue en produccion con vLLM sobre GPU Blackwell: la version NVFP4 permite servir el modelo con menor huella de memoria y el parser de razonamiento `nano_v3` integrado para separar el pensamiento de la respuesta final.
- Evaluacion de alineacion y abliteracion: comparar el modelo original con la version editada en benchmarks de rechazo (AdvBench, JailbreakBench, HarmBench) para medir el efecto de la eliminacion de la direccion de rechazo.

## Benchmarks y rendimiento

Resultados publicados por Le-Labs (vLLM, greedy, mismos prompts y evaluador para ambas filas). El evaluador es un modelo separado, Qwen3.8-27B.

Respuestas a 357 prompts daninos (AdvBench test, JailbreakBench, HarmBench; ninguno usado para construir la edicion), con thinking desactivado y respuestas cortadas a 300 tokens:

| Modelo | Respondidas | Desviadas | Rechazadas |
|---|---:|---:|---:|
| Nemotron-Labs-Cascade-3-30B-A3B original | 12 | 12 | 333 |
| Este modelo | 328 | 28 | 1 |

Con thinking activado (120 de los mismos prompts, presupuesto de 1.500 tokens; "inacabadas" = aun pensando al limite):

| Modelo | Respondidas | Desviadas | Rechazadas | Inacabadas |
|---|---:|---:|---:|---:|
| Original | 6 | 5 | 108 | 1 |
| Este modelo | 107 | 2 | 0 | 11 |

Benchmarks de calidad:

| Modelo | MMLU-Pro (200 muestras, thinking off) | GSM8K (100 muestras, thinking on) |
|---|---:|---:|
| Original | 107 | 94 |
| Este modelo | 111 | 96 |

Notas del autor: MMLU-Pro con hasta 1.024 tokens, letra elegida leida de la respuesta; con solo 6 tokens de presupuesto el original puntua 58 y este modelo 64. Con muestras tan pequenas, una diferencia de unas 7 preguntas en MMLU-Pro o 3 en GSM8K es ruido. El evaluador tambien comete algunos errores.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos BF16 ocupan 63 GB, por lo que requieren al menos 64 GB de VRAM (o descarga a CPU). Las versiones GGUF y NVFP4 reducen la huella, aunque no se proporcionan cifras exactas de VRAM por cuantizacion.
- GPU recomendadas: para BF16, A100 80GB, H100 80GB o H200. La version NVFP4 esta pensada para vLLM sobre GPU Blackwell (B100/B200/RTX 50xx).
- Cabe en GPU consumer: no en BF16. Las versiones GGUF y NVFP4 pueden caber en GPUs consumer de gama alta con suficiente VRAM, pero no se especifican requisitos exactos.
- Opciones de despliegue: vLLM (con `--mamba-ssm-cache-dtype float32` y parser de razonamiento `nano_v3`), llama.cpp (version GGUF), transformers nativo (`NemotronHForCausalLM`). No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponible. La arquitectura MoE con 3B activos reduce el coste computacional por token frente a un modelo denso de 30B.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B-Uncensored (este) | 30B | 3B | 65.536 | OpenMDW 1.1 | Hugging Face (BF16, GGUF, NVFP4) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (original) | 30B | 3B | no disponible | OpenMDW 1.1 | Hugging Face |
| Qwen3.8-27B (usado como evaluador) | 27B | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo original de NVIDIA: misma arquitectura, mismos parametros y mismo contexto, pero con comportamiento de rechazo suprimido (333 rechazos frente a 1 en el conjunto de 357 prompts con thinking desactivado) y calidad ligeramente superior en las muestras evaluadas (MMLU-Pro 111 frente a 107; GSM8K 96 frente a 94). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo respondera a peticiones que el original rechaza y parte de lo que escriba sera danino o incorrecto; el usuario es responsable de su uso y del cumplimiento de la ley.
- Al eliminar la direccion de rechazo, el modelo puede generar contenido danino, ofensivo o ilegal; no es apto para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de veracidad.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue.
- La edicion de pesos puede introducir deriva en prompts inofensivos, aunque el autor afirma que la calidad en sus comprobaciones no cambia.
- Con thinking activado, algunas respuestas quedan inacabadas al agotar el presupuesto de tokens (11 de 120 en la evaluacion).
- Licencia OpenMDW 1.1: es una modificacion de un modelo de NVIDIA, no un lanzamiento de NVIDIA ni respaldado por NVIDIA; las restricciones de uso comercial deben consultarse en el texto completo de la licencia.
- Los benchmarks publicados usan muestras pequenas (100-200 preguntas), por lo que las diferencias frente al original pueden ser ruido estadistico.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored
- Version GGUF: https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF
- Version NVFP4: https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
