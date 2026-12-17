# Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-3.8bit-Cuda es una cuantizacion de 3,8 bits del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos), publicada por Micrinf el 10 de diciembre de 2026. El modelo base lo desarrolla Qwen (Alibaba) y esta cuantizacion emplea el formato propietario Trellis con codebook «mul1», escalado α por tasa de bits y trellis tail-biting, disenado para su motor de inferencia local Micrinf.

La relevancia de esta publicacion radica en que consigue un tamano de pesos base de 20,2 GB (44,0 GB totales con tabla n-gram y cabezas lm_head) con una fidelidad al modelo BF16 muy superior a cuantizaciones GGUF de tamano similar: KLD-11 de 0,0875 y 91,0 % de acuerdo top-1, frente a 0,0978 y 89,9 % de Unsloth UD-IQ4_XS (20,5 GB). Ademas, el runtime permite ejecutar el modelo completo en memoria (modo Resident) en NVIDIA Jetson AGX Thor o con offload de expertos a RAM del sistema en GPUs RTX 30xx o superiores con solo 10 GB de VRAM.

Los idiomas declarados son coreano e ingles, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con MTP (multi-token prediction) y hyper-connection projections |
| Parametros totales | 35B (nombre del modelo base: Qwen4-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 3,8 bits: codebook mul1 con escalado α por tasa de bits, trellis tail-biting, pasos de 7 y 8 bits; expertos 16,55 GB, dense/lm_head/MTP trellis (mul1, 8 bits) 3,63 GB, n-gram table 8-bit trellis (registros de 132 bytes) 21,1 GB |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Trellis), con ficheros dense-remote.safetensors; requiere motor Micrinf v0.3.3 o superior |
| Tamano en disco | 44,0 GB totales (20,2 GB pesos base + 21,1 GB tabla n-gram + 0,46 GB MTP + 2,2 GB tier residente) |
| Motor requerido | Micrinf v0.3.3+ (no compatible con v0.3.2 o anteriores) |
| Cabezas lm_head | dos cabezas en un fichero: `korean` y `global` |
| Revision anterior | tag git `legacy-pre-mul1c` (INT8 dense, FP8 n-gram) para Micrinf v0.2.6-v0.3.2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion de Micrinf no modifica la arquitectura, sino que reempaqueta los pesos: los expertos se almacenan en formato Trellis (16,55 GB) con codebook mul1, escalado α por tasa de bits y trellis tail-biting de pasos de 7 y 8 bits; los pesos no expertos (dense, lm_head y MTP) se almacenan tambien en Trellis mul1 de 8 bits (3,63 GB) y se ejecutan directamente desde sus codigos en GPU mediante kernels dense directos, sin copia FP16. Las proyecciones hyper-connection se convierten a INT8 (grupo 128) en tiempo de carga y la tabla de embeddings reside en `dense-remote.safetensors`.

La edicion incluye una tabla n-gram de 21,1 GB (registros de 132 bytes, 8-bit trellis, con un tier residente de 2,2 GB), que presumiblemente sirve para decodificacion especulativa (el tag `speculative-decoding` aparece en la model card). El modulo MTP ocupa 0,46 GB. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card de esta cuantizacion no los detalla.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles.
- Arquitectura MoE con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Decodificacion especulativa soportada via tabla n-gram y modulo MTP (tag `speculative-decoding`).
- Dos cabezas lm_head (`korean` y `global`) en un mismo fichero, orientadas a sesgar la generacion hacia coreano o hacia un uso global/multilingue.
- API local compatible con OpenAI y Anthropic a traves del motor Micrinf, lo que permite conectar herramientas de programacion.
- Ejecucion en NVIDIA Jetson AGX Thor (modo Resident, modelo completo en memoria) y en RTX 30xx o superiores (modo Offload, expertos en RAM del sistema y expertos mas usados en VRAM).
- No se declaran capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: con la API compatible con OpenAI y Anthropic de Micrinf, se puede conectar un IDE o herramienta CLI de codigo y ejecutar el modelo en una RTX 3080 de 10 GB con 32 GB de RAM en modo Offload, manteniendo los datos en local.
- Despliegue en dispositivo edge con NVIDIA Jetson AGX Thor: el modo Resident carga los 44,0 GB completos en memoria, adecuado para robots o equipos industriales que requieren inferencia sin conexion.
- Generacion de texto en coreano para atencion al cliente: la cabeza `korean` y el soporte declarado de coreano permiten servir conversaciones en ese idioma con un modelo de 3B activos, con coste por token reducido.
- Evaluacion de cuantizaciones en investigacion: al publicar KLD-11 y acuerdo top-1 frente a vLLM BF16, este repositorio sirve como referencia para comparar formatos Trellis frente a GGUF (IQ1, IQ2, IQ3, IQ4) en el mismo modelo base.
- Prototipado de pipelines de decodificacion especulativa: la tabla n-gram de 21,1 GB y el modulo MTP de 0,46 GB permiten experimentar con aceleracion de generacion en el runtime Micrinf.
- Servicio de inferencia con requisitos de memoria ajustados: con 20,2 GB de pesos base y offload de expertos, se puede servir el modelo en GPUs consumer de gama alta (RTX 3090/4090) con RAM del sistema suficiente, sin necesidad de A100/H100.
- Traduccion y generacion bilingue coreano-ingles: las dos cabezas lm_head permiten alternar el sesgo linguistico segun la tarea.

## Benchmarks y rendimiento

La model card publica una evaluacion propia de calidad de cuantizacion, KLD-11, que compara la distribucion del siguiente token frente a vLLM BF16 usando 382 documentos de 11 dominios, el vocabulario completo, los 63 tokens mas probables de la referencia y un bucket para el resto de la probabilidad. KLD mas bajo y acuerdo top-1 mas alto indican mayor fidelidad al BF16.

| Modelo | Pesos base | KLD-11 `global` (menor es mejor) | Acuerdo top-1 (mayor es mejor) |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8 % |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8 % |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8 % |
| Micrinf 2.5bit-Cuda | 12,6 GB | 0,1943 | 85,1 % |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1 % |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5 % |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4 % |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6 % |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0 % |
| **Micrinf 3.8bit-Cuda** | **20,2 GB** | **0,0875** | **91,0 %** |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8 % |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0978 | 89,9 % |
| Micrinf 5.2bit-Cuda | 25,8 GB | 0,0655 | 92,5 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en modo Resident (Jetson AGX Thor) el modelo completo requiere aproximadamente 44,0 GB de memoria; en modo Offload (RTX 30xx o superior) solo los expertos mas usados y las estructuras activas residen en VRAM, y la model card indica ejecucion funcional en una RTX 3080 de 10 GB con 32 GB de RAM del sistema.
- GPU recomendadas: NVIDIA Jetson AGX Thor (modo Resident) y GPUs RTX 30xx o superiores (modo Offload). No se mencionan A100 ni H100 en la informacion disponible.
- Cabe en GPU consumer: si, en RTX 3080 10 GB (Offload) con 32 GB de RAM; en RTX 3090/4090 se dispone de mas VRAM para cachear mas expertos.
- Opciones de despliegue: exclusivamente el runtime Micrinf v0.3.3 o superior (Linux CUDA engine), con API local compatible con OpenAI y Anthropic. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato Trellis.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion (KLD-11 / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Micrinf 3.8bit-Cuda (este) | 35B totales / 3B activos | no disponible | 0,0875 / 91,0 % | Apache 2.0 | Hugging Face, motor Micrinf v0.3.3+ |
| Unsloth UD-Q2_K_XL | 35B totales / 3B activos | no disponible | 0,1474 / 87,0 % | Apache 2.0 (base) | Hugging Face, GGUF (llama.cpp y derivados) |
| Unsloth UD-IQ4_XS | 35B totales / 3B activos | no disponible | 0,0978 / 89,9 % | Apache 2.0 (base) | Hugging Face, GGUF |
| ISTA GSQ-RCO IQ3_XXS | 35B totales / 3B activos | no disponible | 0,1883 / 85,6 % | Apache 2.0 (base) | Hugging Face, GGUF |
| Micrinf 5.2bit-Cuda | 35B totales / 3B activos | no disponible | 0,0655 / 92,5 % | Apache 2.0 | Hugging Face, motor Micrinf |

La ventaja de esta edicion frente a las GGUF de tamano comparable (UD-IQ4_XS, 20,5 GB) es una menor KLD y mayor acuerdo top-1 con un tamano de pesos base ligeramente inferior, a cambio de requerir el runtime Micrinf en lugar de llama.cpp. Frente a la edicion Micrinf 5.2bit-Cuda (25,8 GB) pierde algo de fidelidad pero ahorra 5,6 GB de pesos base.

## Limitaciones y advertencias

- Solo se declaran coreano e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Es una cuantizacion de 3,8 bits: aunque la fidelidad medida es alta (91,0 % top-1), persiste una degradacion respecto al BF16 que puede notarse en tareas sensibles a la precision.
- Dependencia estricta del runtime Micrinf v0.3.3 o superior; las versiones v0.3.2 y anteriores no pueden abrir este formato (codebook mul1, `max_rate_code -1`, kernels dense directos). No hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI.
- El repositorio ocupa 44,0 GB en disco, de los cuales 21,1 GB corresponden a la tabla n-gram; el modo Offload exige al menos 32 GB de RAM del sistema segun la model card.
- La revision se actualizo in place; quien necesite la edicion anterior (INT8 dense, FP8 n-gram) debe usar el tag git `legacy-pre-mul1c`.
- No se publican datos de sesgos, tasas de alucinacion ni evaluaciones de tareas estandar, por lo que no hay evidencia independiente de su comportamiento en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del runtime Micrinf antes de desplegar.
- El modelo no declara soporte de vision, audio ni tool calling en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Repositorio del runtime Micrinf: https://github.com/Micrinf/micrinf
- Documentacion CUDA de Micrinf: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion Mac equivalente: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Edicion 2.5bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Cuda
- Edicion 2.5bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Edicion 5.2bit-Cuda: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF#available-files
