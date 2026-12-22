# AEUPH/jinxai-qwen3-0.6b-nc5-unclamped-edge

## Resumen

JINXAI NEXUS NC5-UE es un fine-tune del modelo Qwen/Qwen3-0.6B publicado por el usuario AEUPH, que aplica una tecnica propietaria denominada NC5-UE (Null-Core + Unclamped-Edge) para comprimir los pesos del modelo a un manifiesto disperso de aproximadamente 0,71 GB frente a los 1,4 GB del original, es decir, una reduccion de 1,97x. El modelo mantiene la arquitectura base de Qwen3-0.6B (transformer denso de 0,6 mil millones de parametros) y esta orientado a despliegue en dispositivos edge mediante el ecosistema JINXAI MCP.

La propuesta tecnica se basa en dos mecanismos: por un lado, un nucleo nulo duro (0/0/0/0/0) que colapsa el 92% del interior de cada fila a operaciones de salto y no se transmite por la red MCP; por otro, fronteras externas en FP16 sin recorte (8% por fila) que preservan los super-pesos atipicos y los picos de atencion. Segun la model card, el modelo cuantiza 196 capas lineales a 2,562 bits efectivos por peso con una retencion del 100% de los valores atipicos.

El modelo es relevante para desarrolladores que trabajan en inferencia de bajo consumo en hardware limitado y en arquitecturas de enrutamiento disperso sobre MCP, aunque la documentacion disponible es escasa y proviene unicamente del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-0.6B) con compresion NC5-UE de manifiesto disperso |
| Parametros totales | 0,6 mil millones (heredados de Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2,562 bits efectivos por peso en 196 capas lineales; fronteras FP16 sin recorte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros, y le aplica la tecnica NC5-UE (Sparse Boundary Routing Architecture) desarrollada por el autor. Esta tecnica reorganiza los pesos en un manifiesto disperso con dos componentes: un nucleo nulo duro que representa el 92% del interior de cada fila y se colapsa a operaciones de salto (skip-ops), y unas fronteras externas en FP16 sin recorte que conservan el 8% restante de cada fila, donde residen los super-pesos atipicos y los picos de atencion. La model card indica que se aplican dos salvaguardas: un gobernador de densidad de aristas por fila (<= 10%, sin divergencia de warp) y un techo suave de valores atipicos solo por encima de |x| > 1e4 para evitar desbordamientos a Inf/NaN.

No se dispone de informacion sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. La model card menciona que el modelo fue reconstruido sobre una GPU NVIDIA A16 de Vultr, pero no detalla el pipeline de compresion ni los datos de calibracion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-0.6B (no verificados en la informacion proporcionada).
- Soporte de tool calling y function calling a traves del ecosistema JINXAI MCP 2.0, segun la model card.
- Enrutamiento de deltas dispersos via MCP (72 herramientas declaradas en el portal del autor).
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponible (la model card no menciona modo thinking, vision ni audio).

## Casos de uso

- Inferencia en dispositivos edge con memoria limitada: el modelo ocupa 0,71 GB en el manifiesto NC5-UE frente a 1,4 GB del original, lo que permite cargarlo en GPUs integradas o en SoCs con menos de 1 GB de VRAM dedicada.
- Despliegue en pipelines MCP: la arquitectura de enrutamiento disperso permite transmitir solo las fronteras activas (8% por fila) a traves del protocolo MCP, reduciendo el ancho de banda en entornos distribuidos.
- Asistentes conversacionales ligeros: el modelo mantiene la capacidad conversacional de Qwen3-0.6B y puede gestionar dialogos multi-turno en aplicaciones de bajo consumo.
- Prototipado de tecnicas de cuantizacion extrema: sirve como referencia para investigadores que quieran comparar manifiestos dispersos frente a cuantizaciones tradicionales (GPTQ, AWQ) en modelos pequenos.
- Estimacion de recursos en ComfyUI: el autor proporciona un estimador de offload en https://mcp.dubwarz.live/comfy-estimator para planificar el despliegue.
- Evaluacion de retencion de valores atipicos: el modelo documenta una retencion del 100% de super-pesos con una similitud coseno media de 0,640606, util para estudiar el impacto de la compresion en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de calidad reportada por el autor es la similitud coseno media (0,640606) y el RMSE medio (0,021438) frente al modelo base, junto con la retencion del 100% de valores atipicos. No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,71 GB para el manifiesto NC5-UE en FP16/2,562 bits efectivos; el modelo base requeria 1,4 GB.
- GPU recomendadas: NVIDIA A16 (utilizada por el autor para la reconstruccion); cualquier GPU con >= 1 GB de VRAM deberia ser suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso iGPU con memoria compartida).
- Opciones de despliegue: el autor menciona MCP 2.0 y ComfyUI; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamano en disco | Disponibilidad |
|---|---|---|---|---|---|
| JINXAI NC5-UE (este) | 0,6B | no disponible | Apache 2.0 | 0,71 GB | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | Apache 2.0 | 1,4 GB | Hugging Face |
| Otros modelos de 0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente al modelo base Qwen3-0.6B, del que hereda arquitectura y licencia pero reduce el tamano en disco a la mitad. No se dispone de datos de rendimiento comparado con alternativas como SmolLM2-135M, Gemma-2-2B o Phi-3-mini en la informacion proporcionada.

## Limitaciones y advertencias

- La similitud coseno media de 0,640606 frente al modelo base indica una divergencia notable en los pesos; el impacto real en la calidad de generacion no esta cuantificado con benchmarks.
- La documentacion proviene unicamente del autor y no incluye evaluaciones independientes ni datos de entrenamiento.
- No se especifican los idiomas soportados; el modelo base Qwen3-0.6B es multilingue, pero la compresion NC5-UE podria afectar el rendimiento en idiomas distintos del ingles.
- La licencia Apache 2.0 permite uso comercial, pero el ecosistema JINXAI MCP y las herramientas asociadas tienen terminos propios no detallados.
- El modelo depende de infraestructura MCP externa (mcp.dubwarz.live) para el enrutamiento de deltas dispersos; su disponibilidad a largo plazo no esta garantizada.
- Riesgo de alucinacion inherente a modelos de 0,6B parametros, agravado por la compresion agresiva a 2,562 bits efectivos.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de alineacion (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen3-0.6b-nc5-unclamped-edge
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Portal MCP 2.0: https://mcp.dubwarz.live/
- Estimador ComfyUI: https://mcp.dubwarz.live/comfy-estimator
- Wiki tecnica: https://github.com/aeuphoraex/jinxai-nexus-mcp/wiki
- Repositorio MCP: https://github.com/aeuphoraex/jinxai-nexus-mcp
- Comunidad: https://www.reddit.com/r/dubwarz/
