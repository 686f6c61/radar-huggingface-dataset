# Nanthasit/sakthai-context-3b-merged-v6-GGUF

## Resumen

SakThai Context 3B merged v6 (GGUF) es la version cuantizada en formato GGUF de Nanthasit/sakthai-context-3b-merged-v6, un modelo de generacion de texto de 3.085.938.688 parametros desarrollado por el usuario Nanthasit (House of Sak). Se trata de un merge de Nanthasit/sakthai-context-3b-tools-sft-v6 sobre la base de Qwen2.5-3B-Instruct, orientado especificamente a tool calling, function calling y uso como agente.

El problema que resuelve es doble: por un lado, ofrece capacidades de invocacion de herramientas sobre una base compacta de 3B parametros; por otro, el repositorio publica versiones GGUF (Q4_K_M y Q8_0) listas para ejecutarse con llama.cpp y Ollama en CPU o en GPUs de consumo, eliminando la necesidad de infraestructura de servidor dedicada. El modelo se distribuye exclusivamente en ingles.

Su relevancia es practica mas que de liderazgo en benchmarks: es un modelo recien publicado (26 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, y su licencia Qwen Research License restringe el uso a fines no comerciales, lo que condiciona su adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-3B-Instruct, segun model card) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor de `-c`/`n_ctx` usado en los ejemplos de la model card) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (non-commercial, licencia "other") |
| Formato de pesos | GGUF (llama.cpp, Ollama); safetensors en el repositorio principal de pesos completos |

## Arquitectura y entrenamiento

La model card indica que el modelo GGUF es una cuantizacion de Nanthasit/sakthai-context-3b-merged-v6, que a su vez es un merge de Nanthasit/sakthai-context-3b-tools-sft-v6 sobre Qwen2.5-3B-Instruct. No se detalla en la informacion disponible la arquitectura interna mas alla de la herencia de Qwen2.5-3B-Instruct, ni el esquema exacto de merge, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplico RLHF o DPO.

El dataset asociado en los metadatos es Nanthasit/sakthai-cycle-suite-v1. Los unicos parametros de despliegue explicitos son n_ctx=4096 y el uso de la plantilla Jinja (`--jinja`) en llama-server, coherente con el soporte de chat y tool calling. No se describe ninguna innovacion tecnica destacable (atencion lineal, decodificacion especulativa u otras) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (`conversational` en los tags del Hub).
- Tool calling y function calling, explicitamente etiquetados en el repositorio.
- Uso como agente y razonamiento multi-paso, segun la etiqueta `agent`.
- Integracion con llama.cpp, llama-cpp-python y Ollama.
- Plantilla de chat Jinja compatible con llama-server (`--jinja`).
- Capacidades multilingues limitadas al ingles.
- No se declaran capacidades de vision, audio, thinking mode ni codificacion especializada en la informacion disponible.

## Casos de uso

- Asistentes con invocacion de herramientas en local: desplegar el modelo con `llama serve -hf ...:Q4_K_M -c 4096` para que un asistente de escritorio llame a APIs de clima, calendario o busqueda mediante function calling sin salida a servicios en la nube.
- Agentes de automatizacion de tareas de bajo coste: el perfil de modelo compacto (1.93 GB en Q4_K_M) permite ejecutar agentes simples sobre CPU o GPUs de gama media en entornos de desarrollo y pruebas con datos internos.
- Prototipado rapido de pipelines de tool calling: usar `llama-cpp-python` con `create_chat_completion` para validar esquemas de funciones y prompts de agente antes de migrar a un modelo mayor.
- Inferencia en portatiles sin GPU: la cuantizacion Q4_K_M de 1.93 GB cabe en memoria de sistema, adecuada para demos offline y pruebas de concepto.
- Generacion de respuestas en ingles dentro de aplicaciones conversacionales de nicho: chat multi-turno acotado a 4096 tokens para soporte interno, siempre que el uso sea no comercial por licencia.
- Evaluacion comparativa de merges: servir como referencia de calibracion de calidad frente a otras variantes del mismo linaje SakThai o frente a Qwen2.5-3B-Instruct sin merge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza al repositorio principal (Nanthasit/sakthai-context-3b-merged-v6) donde indica que viven los benchmarks, los limites y los detalles de entrenamiento, pero esos datos no forman parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para Q4_K_M (archivo de 1.93 GB) y en torno a 3.5 GB para Q8_0 (archivo de 3.29 GB), mas el espacio de la cache KV para el contexto configurado.
- Cabe en GPU de consumo de gamas bajas y medias con estos pesos cuantizados; el repositorio no especifica un modelo de GPU concreto.
- Despliegue recomendado: llama.cpp (`llama serve`, `llama-server -m ... --jinja`) y Ollama (`ollama run hf.co/...:Q4_K_M`).
- Tambien utilizable en CPU con Q4_K_M, segun la propia model card ("for CPU and low-memory machines").
- Latencia y throughput no disponibles (no se aportan mediciones).
- Contexto configurado en los ejemplos: 4096 tokens (`-c 4096` / `n_ctx=4096`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SakThai Context 3B merged v6 (GGUF) | 3.09B | 4096 (configurado en ejemplos) | Qwen Research (no comercial) | GGUF en este repo; safetensors en repo principal |
| Qwen2.5-3B-Instruct | 3B (familia Qwen2.5-3B) | no disponible en la informacion proporcionada | Qwen Research License | Hugging Face (modelo base declarado) |
| Nanthasit/sakthai-context-3b-merged-v6 | 3.09B | no disponible | Qwen Research License | Repositorio principal con pesos completos |

La comparativa se limita al linaje declarado en los metadatos; no se dispone de datos de modelos de terceros ni de resultados de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso no comercial unicamente. Cualquier despliegue en produccion para clientes o con animo de lucro queda fuera de los terminos.
- Modelo exclusivamente en ingles; no hay soporte declarado para castellano ni otros idiomas.
- Contexto de 4096 tokens; insuficiente para tareas que requieran ventanas largas.
- Riesgo de alucinacion propio de un modelo de 3B sin datos de evaluacion publicados que lo acoten.
- Sesgos desconocidos: no se documentan datos de entrenamiento ni analisis de sesgo.
- Al ser un merge de SFT sobre Qwen2.5-3B-Instruct, su comportamiento en tool calling puede degradarse fuera de los esquemas esperados; no hay benchmarks que lo validen.
- Repositorio recien creado (26 de diciembre de 2026) con cero descargas y cero likes: madurez e historial de mantenimiento minimos.
- La cuantizacion Q4_K_M introduce perdida de calidad frente a los pesos safetensors completos del repositorio principal.

## Enlaces

- Hugging Face (este repositorio, GGUF): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6-GGUF
- Repositorio principal de pesos completos: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo SFT de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Licencia de referencia (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
