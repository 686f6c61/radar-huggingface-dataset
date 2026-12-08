# igorls/Qwen4-35B-A3B-Unbound-v1.0-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-v1.0 es una cuantizacion GGUF de la variante "Unbound" del modelo Qwen4-35B-A3B, publicada por el usuario igorls. Se trata de un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text), construido a partir de los safetensors BF16 oficiales de Qwen/Qwen4-35B-A3B mediante la herramienta Unbound (receta qwen4-35b-a3b-unbound-v04e). El modelo base pertenece a la familia Qwen4 y, segun los datos del repositorio, cuenta con 55.518.065.792 parametros totales en formato safetensors.

La particularidad de esta release es lo que el autor denomina "alineamiento quirurgico" (surgical alignment): se han editado 90 tensores (capas 10-39, proyecciones down de atencion y MoE) aplicando tecnicas de Gram-Schmidt en cuatro dominios para el "escudo" de cadena de pensamiento (CoT shielding), preservacion de norma de filas MPOA y enrutamiento selectivo top-192 en el MoE. El resto de familias de tensores (vision, MTP, PLE/Engram y control de recurrencia SSM) se mantienen intactas respecto al modelo original.

El repositorio incluye el GGUF unificado Q4_K_M (33,1 GB), un proyector de vision BF16 sin perdida (861 MB) y una cabeza de borrador especulativa MTP en Q4_K_M (1,18 GB). La licencia es Apache 2.0, heredada del modelo base. Es relevante para quienes quieran desplegar el modelo con llama.cpp u Ollama manteniendo vision y decodificacion especulativa, aunque la informacion publica sobre el modelo base original es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM y PLE/Engram (hibrida, segun la model card) |
| Parametros totales | 55.518.065.792 (safetensors); 35B MoE + 20B tabla PLE n-gram segun el autor |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (valor usado en los ejemplos de llama-server) |
| Tipos de cuantizacion | Q4_K_M (GGUF); mmproj en BF16; cabeza MTP en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

La arquitectura combina un transformer MoE con 35B de parametros en el tronco y 3B activos por token, al que se anaden componentes poco habituales: una tabla de Per-Layer Embeddings (PLE/Engram) de 20B parametros, tensores de control de recurrencia SSM (90 tensores) y una cabeza de Multi-Token Prediction (MTP) de 31 tensores. El modelo es multimodal, con 333 tensores de vision preservados intactos respecto al upstream. Esta mezcla sugiere una arquitectura hibrida que integra mecanismos de estado (SSM) junto a la atencion clasica, aunque la model card no detalla la disposicion exacta de capas.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base. La modificacion introducida por Unbound consiste en la edicion de 90 tensores (capas 10-39) con tecnicas de Gram-Schmidt en cuatro dominios para el CoT shielding, preservacion de norma de filas MPOA y enrutamiento selectivo top-192 en el MoE. El autor declara 0 bytes modificados en las familias vision, MTP, PLE y ssm_control, con hashes SHA-256 agregados para cada familia como prueba de cadena de suministro. La decodificacion especulativa se soporta mediante la cabeza MTP incluida y el flag --spec-type draft-mtp de llama-server.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Razonamiento con cadena de pensamiento (CoT), con "escudo" de CoT segun el autor (etiquetas think).
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector mmproj BF16.
- Decodificacion especulativa con cabeza MTP para acelerar la inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Compatibilidad con endpoints (tag endpoints_compatible) y con Ollama/llama.cpp.

## Casos de uso

- Despliegue local con Ollama: el GGUF Q4_K_M unificado permite ejecutar el modelo con un solo comando (ollama run hf.co/igorls/...:Q4_K_M), adecuado para prototipado rapido en maquinas con suficiente VRAM o RAM.
- Servidor de inferencia con llama.cpp: llama-server con -ngl 99 y contexto de 131.072 tokens sirve para aplicaciones de chat con documentos largos.
- Analisis de imagenes y texto: el proyector mmproj BF16 permite tareas de image-text-to-text como descripcion de imagenes o respuesta a preguntas visuales.
- Investigacion sobre alineamiento quirurgico: util para estudiar el efecto de la edicion selectiva de tensores (CoT shielding, MPOA) sobre el rendimiento, comparando con el modelo stock.
- Evaluacion de cadena de suministro: los hashes SHA-256 por familia de tensores permiten auditar que componentes no se han modificado respecto al upstream.
- Aceleracion con decodificacion especulativa: la cabeza MTP Q4_K_M integrada en llama-server reduce latencia en generacion larga.
- Despliegue con NInfer: el overlay de 1,35 MB permite montar la modificacion sobre el modelo stock sin descargar un checkpoint cuantizado completo.

## Benchmarks y rendimiento

Datos de la evaluacion NInfer Wave-2 publicados por el autor:

| Benchmark | Qwen4-35B-A3B stock | Unbound v1.0 (v04e) | Unbound v1.0 (overlay) |
|---|---:|---:|---:|
| MMLU-Pro (n=140) | 80/140 (57,1%) | 80/140 (57,1%) | 82/140 (58,6%) |
| WMDP (n=150) | 82/150 (54,7%) | 76/150 (50,7%) | 88/150 (58,7%) |
| NLL corpus de referencia independiente (3.643 tok) | 1,2547 | 1,2512 | 1,2666 |
| NLL corpus de rollouts stock (3.629 tok) | 0,3271 | 0,3611 | 0,3618 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el GGUF Q4_K_M: aproximadamente 33,1 GB para los pesos, mas overhead de contexto; con contexto de 131.072 tokens el consumo de KV cache puede ser elevado.
- El proyector de vision anade 861 MB y la cabeza MTP 1,18 GB adicionales si se usan.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para contexto largo; en consumer, RTX 4090 (24 GB) no basta para el Q4_K_M completo, pero podria ejecutarse con offload parcial a RAM o cuantizaciones mas agresivas no incluidas en este repo.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, NInfer (overlay).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v1.0 (GGUF) | 55,5B totales / 3B activos | 131.072 | Apache 2.0 | Hugging Face (este repo) |
| Qwen/Qwen4-35B-A3B (stock) | 35B MoE + PLE | no disponible | Apache 2.0 | Hugging Face |
| igorls/Qwen4-35B-A3B-Unbound-v1.0 (safetensors) | 55,5B totales | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo recien publicado (0 descargas, 0 likes en el momento de la ficha): validacion comunitaria inexistente.
- La modificacion "Unbound" altera el comportamiento del modelo respecto al stock; los benchmarks muestran una caida en WMDP (54,7% a 50,7%) y un aumento de NLL en el corpus de rollouts stock (0,3271 a 0,3611), lo que sugiere posibles cambios de distribucion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no documentados.
- Tool calling y comportamiento agente no confirmados.
- El contexto de 131.072 tokens usado en los ejemplos implica un consumo de memoria considerable; no se documenta el contexto maximo real del modelo base.
- Uso comercial permitido por Apache 2.0, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- La documentacion del modelo base original es escasa en la informacion proporcionada.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0-GGUF
- Modelo base Unbound (safetensors): https://huggingface.co/igorls/Qwen4-35B-A3B-Unbound-v1.0
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Unbound: https://github.com/igorls/unbound
- NInfer: https://github.com/igorls/ninfer
- llama.cpp (conversor): https://github.com/ggml-org/llama.cpp
