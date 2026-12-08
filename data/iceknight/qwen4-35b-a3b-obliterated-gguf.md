# IceKnight/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B en su variante "abliterated" (OBLITERATED), publicada por el usuario IceKnight. El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por Qwen, con 35.896.231.808 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). La variante OBLITERATED aplica una cirugia de representacion conocida como "abliteration", que elimina selectivamente la direccion de rechazo en el espacio de activaciones para producir un modelo sin censura alineada, manteniendo el resto de capacidades intactas.

Este repositorio concreto ofrece tres builds GGUF de precision mixta orientados a preservar con maxima fidelidad los tensores modificados por la cirugia de abliteration, combinando cuantizacion imatrix de llama.cpp con los grids GSQ-RCO de ISTA-DASLab para los expertos enrutados. El resultado son archivos de entre 18,61 GB y 25,40 GB que permiten ejecutar un MoE de 35B en equipos de consumo, algo imposible en BF16 (unos 72 GB). Es relevante ahora porque demuestra tecnicas de cuantizacion consciente de la estructura del modelo (proteccion de tensores criticos, empalme exacto de tensores, eliminacion de la tabla PLE) que reducen el ruido de cuantizacion en modelos sometidos a edicion de pesos.

La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion lineal (linear_attn), atencion completa (self_attn), expertos compartidos y enrutados, MTP (multi-token prediction) e indexadores QSA; 40 capas de tronco mas capa MTP blk.40 |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | Aproximadamente 3B (sufijo A3B); 21,47B corresponden a expertos enrutados ffn_gate_exps y ffn_up_exps |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona presupuestos KV de 256K-512K para el build Slim, sin confirmar el contexto maximo oficial) |
| Tipos de cuantizacion | Q4_K_XL (5,66 BPW), GSQ-IQ3_S-Hybrid (4,59 BPW), GSQ-IQ3_S-Slim (4,15 BPW); mezcla de Q8_0, Q6_K, Q5_K, Q4_K, IQ3_S, IQ3_XXS, IQ2_S, IQ2_XXS, IQ2_XS, IQ1_M y BF16 en indexadores/PLE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de tronco mas una capa MTP (multi-token prediction) denominada blk.40. Combina capas de atencion lineal (linear_attn) y atencion completa (self_attn), expertos compartidos (mlp.shared_expert) y expertos enrutados (mlp.experts), ademas de indexadores QSA y conexiones hiperbolicas (output_hc_*). La variante OBLITERATED aplica una cirugia de representacion zero-LoRA que modifica exclusivamente linear_attn.out_proj, self_attn.o_proj, mlp.shared_expert.down_proj, mlp.experts.down_proj en las capas L6-L39 y 37 filas de lm_head.weight (lexotomia de 37 tokens en la salida), dejando intactos los 80 tensores de expertos enrutados ffn_gate_exps y ffn_up_exps (21,47B parametros, dos tercios de los pesos MoE enrutados) y los 31 tensores MTP de blk.40.

Los datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF/DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de este repositorio es la estrategia de cuantizacion: los builds GSQ-IQ3_S realizan un empalme byte-exacto de tensores, copiando los 80 tensores de expertos enrutados sin modificar desde el build IQ3_S de ISTA-DASLab (que preserva grids GSQ y asignacion de bits por capa RCO: IQ3_S x54, IQ3_XXS x14, IQ2_S x4, IQ2_XXS x4, IQ2_XS x2, IQ1_M x2) y manteniendo el resto de tensores desde el build Q4_K_XL, de modo que ningun tensor modificado por OBLITERATUS recibe ruido de cuantizacion adicional. Todos los builds omiten la tabla PLE compartida (n-gram/engram) verificada como byte-identica al modelo stock, y restauran los 31 tensores MTP de blk.40 desde Qwen/Qwen4-35B-A3B en Q5_K.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (tag "reasoning" en el repositorio; la model card no detalla el modo thinking).
- Codigo y matematicas (el build incluye evaluacion KL sobre conjunto "code").
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text declarado).
- Modelo sin censura alineada (abliterated/uncensored): responde sin los rechazos del modelo original.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp.
- Inferencia apta para Looped Transformer segun la model card (15/16 de las capas L12-L27 permanecen en 3 bits).

## Casos de uso

- Despliegue local en equipos de consumo: el build Slim (18,61 GB) permite ejecutar un MoE de 35B en rigs con 12-16 GB de VRAM y 32 GB de RAM, usando llama.cpp con offload parcial de capas a GPU.
- Investigacion sobre alineacion y abliteration: permite estudiar el efecto de la cirugia de representacion comparando el modelo OBLITERATED con el stock Qwen4-35B-A3B, ya que los tensores no modificados son byte-identicos.
- Generacion de codigo sin restricciones de rechazo: el repositorio incluye metrica KL sobre conjunto de codigo (KL 0,0395 en Hybrid, 0,0462 en Slim) que orienta sobre la fidelidad en esa tarea.
- Servidores de inferencia con presupuesto de memoria ajustado: el formato GGUF es compatible con llama.cpp y servidores compatibles con endpoints, adecuado para entornos con VRAM limitada.
- Evaluacion de tecnicas de cuantizacion mixta: los tres builds permiten comparar el impacto de proteger tensores criticos (Q8_0/Q5_K/Q6_K) frente a cuantizar todo de forma uniforme.
- Prototipado de asistentes conversacionales sin filtros: para casos donde se requiere explorar respuestas sin la capa de rechazo del modelo alineado, con la advertencia de que el contenido generado no esta moderado.
- Inferencia con presupuestos KV grandes: el build Slim esta disenado para contextos de 256K-512K segun la model card, util para procesar documentos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta metricas de fidelidad de cuantizacion respecto al build Q4_K_XL:

| Metrica | GSQ-IQ3_S-Hybrid | GSQ-IQ3_S-Slim |
|---|---|---|
| Tamano | 20,61 GB | 18,61 GB |
| BPW | 4,59 | 4,15 |
| KL divergencia (conjunto code) | 0,0395 | 0,0462 |
| Top-1 coincidencia vs Q4_K_XL | 94,2% | 93,6% |
| Ahorro vs Q4_K_XL | 4,79 GB | 6,79 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: el build Q4_K_XL (25,40 GB) requiere al menos 25 GB de VRAM o RAM combinadas; el Hybrid (20,61 GB) unos 21 GB; el Slim (18,61 GB) unos 19 GB, mas el espacio de cache KV.
- GPU recomendadas: para carga completa en GPU, A100 40/80 GB o H100; en consumer, RTX 4090 (24 GB) puede alojar el Hybrid o el Slim completos, y el Q4_K_XL con offload parcial.
- Cabe en consumer GPU: el Slim esta pensado para rigs de 12-16 GB de VRAM con offload parcial a RAM del sistema (32 GB), segun la model card.
- Opciones de despliegue: llama.cpp (version c3e91d6 o superior para Q4_K_XL, dd3417b para el Slim); el tag endpoints_compatible sugiere servidores compatibles con la API de endpoints; no se confirma soporte de vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 35,9B totales, ~3B activos | No disponible | GGUF Q4_K_XL, GSQ-IQ3_S Hybrid/Slim | Apache 2.0 | Sin censura, builds de 18,61-25,40 GB |
| Qwen/Qwen4-35B-A3B (stock) | 35,9B totales, ~3B activos | No disponible | BF16 safetensors | Apache 2.0 | Modelo original alineado, sin abliteration |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35,9B totales, ~3B activos | No disponible | GGUF IQ3_S con GSQ-RCO | No disponible | Fuente de los 80 tensores IQ3_S del empalme |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35,9B totales, ~3B activos | No disponible | BF16 safetensors | No disponible | Modelo abliterated en BF16, base de este repo |

## Limitaciones y advertencias

- Modelo sin censura alineada: la abliteration elimina los rechazos, por lo que puede generar contenido danino, ilegal o inapropiado sin filtro; requiere moderacion externa en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva (Slim, 4,15 BPW) anade ruido adicional (KL 0,0462 sobre conjunto code).
- Degradacion por cuantizacion: el Slim reduce ffn_down_exps de L6-L39 a Q4_K, con una perdida de fidelidad medible frente a Q4_K_XL (93,6% Top-1).
- La tabla PLE (n-gram/engram) esta omitida en todos los builds; aunque es byte-identica al stock, su ausencia puede afectar a comportamientos que dependan de ella.
- Los 31 tensores MTP de blk.40 se restauran desde el modelo stock, no desde el OBLITERATED, lo que puede introducir una discrepancia menor respecto al modelo abliterated completo.
- Idiomas soportados y contexto maximo no confirmados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated.
- No hay datos de benchmarks estandar publicados, por lo que la calidad real del modelo no esta cuantificada de forma independiente.
- Verificar los checksums SHA-256 antes de usar los archivos, dada la naturaleza de los empalmes de tensores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IceKnight/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo base abliterated: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base stock: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Imatrix de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
