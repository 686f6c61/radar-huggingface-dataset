# Nanthasit/sakthai-context-3b-merged-v6-GGUF

## Resumen

SakThai Context 3B merged v6 (GGUF) es la distribucion cuantizada en formato GGUF del modelo Nanthasit/sakthai-context-3b-merged-v6, un modelo de 3B parametros orientado a tool calling y function calling desarrollado por Nanthasit Burankum bajo la coleccion SakThai Model Family. El modelo parte de Qwen2.5-3B-Instruct como base y sobre el se ha fusionado (merge) un SFT especializado en herramientas, Nanthasit/sakthai-context-3b-tools-sft-v6, entrenado sobre el dataset Nanthasit/sakthai-cycle-suite-v1.

El repositorio contiene exclusivamente los pesos comprimidos GGUF (Q4_K_M y Q8_0) para su uso con llama.cpp, Ollama y llama-cpp-python, mientras que los pesos safetensors completos, tokenizer y ficheros de evaluacion residen en el repositorio principal. Por sus dimensiones (3.085.938.688 parametros totales) y su enfoque declarado en agentes y llamadas a funciones, resulta relevante para despliegues ligeros en CPU o GPU de consumo donde se requiera invocacion de herramientas sin depender de modelos de mayor envergadura.

La licencia es Qwen Research License, restringida a uso no comercial, lo que condiciona su aplicacion en entornos de produccion empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2.5, segun tag qwen2.5 del repo) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion) |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso emplean `-c 4096` y `n_ctx=4096` |
| Tipos de cuantizacion | GGUF Q4_K_M (1,93 GB) y Q8_0 (3,29 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | other / qwen-research (uso no comercial) |
| Formato de pesos | GGUF (los safetensors completos residen en el repo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen2.5 (transformer decoder-only), con 3.085.938.688 parametros totales. Se ha obtenido mediante la fusion (merge) de un checkpoint SFT especializado en herramientas, Nanthasit/sakthai-context-3b-tools-sft-v6, sobre la base Qwen2.5-3B-Instruct. El entrenamiento del SFT se ha realizado sobre el dataset Nanthasit/sakthai-cycle-suite-v1.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal. El repositorio GGUF incluye soporte para chat templates Jinja (`--jinja` en llama-server) y para tool calling a traves de los tags declarados `tool-calling`, `function-calling` y `agent`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Tool calling y function calling, segun los tags del repositorio y el ejemplo de uso con `create_chat_completion` consultando el clima en Bangkok.
- Soporte de agentes y razonamiento multi-paso, declarado mediante el tag `agent`.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles (`en`).
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en llama.cpp, Ollama y llama-cpp-python.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con una ventana de contexto operativa de 4096 tokens (segun los ejemplos de llama.cpp y llama-cpp-python), adecuada para sesiones de soporte de duracion media siempre que no se supere ese limite.
- Invocacion de herramientas en asistentes internos: su entrenamiento especifico en tool calling y function calling permite definir esquemas JSON de funciones y delegar en APIs externas (clima, calendario, busquedas) desde un asistente de chat.
- Agentes ligeros en entornos de recursos limitados: con la cuantizacion Q4_K_M (1,93 GB) puede ejecutarse en maquinas sin GPU dedicada, lo que lo hace util para prototipos de agentes que orquestan llamadas a servicios.
- Automatizacion de flujos con Ollama: la integracion directa mediante `ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v6-GGUF:Q4_K_M` facilita desplegar el modelo como asistente local en estaciones de trabajo de desarrollo.
- Generacion de codigo asistida por llamadas a funciones: aunque no se documentan benchmarks de programacion, el soporte de function calling permite integrarlo en utilidades de linea de comandos que invocan herramientas del sistema mediante esquemas estandar.
- Prototipado academico y de investigacion no comercial: bajo la Qwen Research License puede emplearse en estudios comparativos de fusion de modelos SFT sobre bases Qwen2.5-3B y en evaluaciones de tool calling con el SakThai Leaderboard.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal (Nanthasit/sakthai-context-3b-merged-v6) y al SakThai Leaderboard para consultar metricas, pero no se reproducen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para Q4_K_M (fichero de 1,93 GB) y 3,5-4 GB para Q8_0 (fichero de 3,29 GB), asumiendo overhead de contexto de 4096 tokens.
- GPU recomendadas: no hay requisitos oficiales publicados; por tamano, cabe holgadamente en cualquier GPU consumer con 4 GB o mas (RTX 3060, 4060, 4090) y en aceleradores de datacenter (A100, H100) aunque estos resultan sobredimensionados para un modelo de 3B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB de VRAM o mas; tambien es viable en CPU con RAM sufciente (2-4 GB).
- Opciones de despliegue: llama.cpp (`llama serve -hf ...` o `llama-server -m ... --jinja`), Ollama (`ollama run hf.co/Nanthasit/...`), llama-cpp-python (`Llama.from_pretrained`). vLLM y TGI no se mencionan en la model card.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B merged v6 (GGUF) | 3,086 B | no disponible (ejemplos a 4096) | Tool calling / agentes | Qwen Research (no comercial) | Hugging Face, GGUF |
| Qwen2.5-3B-Instruct (base) | 3 B aprox. | no disponible en esta ficha | Instruccion general | Qwen Research / Apache-2.0 segun version | Hugging Face |
| Nanthasit/sakthai-context-3b-tools-sft-v6 | 3 B aprox. (SFT previo al merge) | no disponible | Tool calling SFT | no disponible | Hugging Face |
| Nanthasit/sakthai-context-3b-merged-v6 (safetensors) | 3,086 B | no disponible | Tool calling / agentes | Qwen Research | Hugging Face, safetensors |

La diferenciacion principal frente a Qwen2.5-3B-Instruct es el ajuste SFT especifico en herramientas y la distribucion GGUF preempaquetada para llama.cpp y Ollama.

## Limitaciones y advertencias

- Licencia Qwen Research: uso no comercial unicamente. Cualquier aplicacion comercial requiere revisar los terminos de la Qwen Research License y contactar con Qwen.
- Modelo entrenado y declarado solo para ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion propio de un modelo de 3B parametros, especialmente en tool calling con esquemas complejos o cadenas multi-paso.
- No se publican benchmarks, por lo que no existen garantias cuantitativas de rendimiento frente a la base Qwen2.5-3B-Instruct ni frente a alternativas similares.
- El limite de contexto no esta declarado oficialmente; los ejemplos de uso emplean 4096 tokens, lo que sugiere un maximo operativo en torno a esa cifra.
- La fusion de un SFT sobre la base puede degradar capacidades generales no cubiertas por el dataset sakthai-cycle-suite-v1; no se documenta el impacto.
- El repositorio GGUF no incluye los pesos completos ni evaluaciones; para reproducir o auditar el entrenamiento es necesario acudir al repositorio principal.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6-GGUF
- Repositorio principal (safetensors, benchmarks y uso con transformers): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Checkpoint SFT base del merge: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- SakThai Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6-GGUF/resolve/main/sakthai-3b-v6-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6-GGUF/resolve/main/sakthai-3b-v6-Q8_0.gguf
