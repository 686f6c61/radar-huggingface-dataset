# AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP

## Resumen

AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP es una cuantizacion de desarrollo del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por AutomatosX. El checkpoint convierte los pesos oficiales a formato MLX mediante AX Quant, con un peso medio de 6,03 bits por parametro y un total de 43,90 GB en disco, incluyendo el sidecar MTP nativo. Emplea MXFP4 y mayor precision para las capas protegidas, mientras que el codificador de vision y 31 tensores MTP conservan su precision original.

El modelo base es un transformer de mezcla de expertos (MoE) con 55.964.637.075 parametros totales y 3.000 millones de parametros activos (la designacion A3B indica 3B activos). La pipeline declarada es image-text-to-text, por lo que el modelo conserva capacidad de vision. Esta pensado para ejecutarse en Apple Silicon mediante MLX-VLM y una revision especifica del runtime.

La relevancia de esta ficha radica en que es una publicacion de investigacion no certificada, orientada al desarrollo de runtimes: el autor declara explicitamente que no existen mediciones de rendimiento, precision en tareas ni calidad en contexto largo para esta revision. No debe confundirse con el modelo oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 55.964.637.075 |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 con mayor precision en tensores protegidos; peso medio 6,03 bits por parametro; vision encoder y 31 tensores MTP en precision original |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantizacion AX Quant |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 55.964 millones de parametros totales y 3.000 millones activos por token, segun la designacion A3B. La pipeline image-text-to-text indica la presencia de un codificador de vision integrado, que en esta cuantizacion mantiene su precision original. El checkpoint incluye un sidecar MTP (multi-token prediction) nativo con 31 tensores, destinado a decodificacion especulativa.

Esta revision concreta no aporta informacion sobre el entrenamiento del modelo base: no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La model card solo describe el proceso de conversion: pesos oficiales de Qwen convertidos a MLX con AX Quant, con MXFP4 para la mayoria de tensores y mayor precision para los protegidos. La innovacion destacable es la integracion del MTP sidecar y el soporte de decodificacion especulativa DFlash2 mediante un drafter companion (RadixArk) y el runtime AX Engine.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (image-text-to-text), con codificador de vision en precision original.
- Modo thinking configurable: el ejemplo de la model card usa `enable_thinking=False`.
- Decodificacion especulativa DFlash2 en modo greedy para texto, con drafter companion.
- Multi-token prediction nativo mediante el sidecar MTP.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Desarrollo de runtimes MLX: el checkpoint sirve para validar la implementacion de Qwen4 MoE y del procesador en MLX-VLM, tal como hizo el autor con prompts cortos en un Apple M2 Ultra.
- Investigacion en decodificacion especulativa: permite comparar la salida greedy directa con la de DFlash2 usando el drafter RadixArk, verificando la identidad de token IDs.
- Pruebas de cuantizacion AX Quant: util para evaluar el impacto de MXFP4 con capas protegidas en un MoE multimodal de 56.000 millones de parametros.
- Inferencia local en Apple Silicon: con 43,90 GB de pesos, puede ejecutarse en equipos con memoria unificada amplia (por ejemplo, M2 Ultra con 64 GB o superior), aunque el autor no publica mediciones de throughput.
- Prototipado de asistentes multimodales: la pipeline image-text-to-text permite experimentar con preguntas sobre imagenes en local antes de pasar a produccion con el modelo oficial.
- Validacion de sidecar MTP: sirve para desarrollar y depurar la ejecucion nativa de multi-token prediction en el runtime AX Engine.
- Evaluacion comparativa de cuantizaciones: punto de partida para medir precision y latencia frente a otras variantes del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta dos comprobaciones cualitativas: MLX-VLM devolvio 42 ante un prompt de multiplicacion y 7 ante una imagen generada de ese digito en un Apple M2 Ultra; ademas, una build de desarrollo de AX Engine produjo token IDs greedy identicos con decodificacion directa y DFlash2 en tres prompts de texto cortos. El autor indica explicitamente que no hay mediciones de throughput sostenido, precision en tareas ni calidad en contexto largo.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 43,90 GB, por lo que se necesita memoria unificada de al menos 48 GB, recomendable 64 GB o mas para margen de contexto y KV cache.
- Plataforma: exclusivamente Apple Silicon (MLX); no esta pensado para GPU NVIDIA.
- Equipos probados: Apple M2 Ultra (unica referencia del autor).
- Cabe en consumer: si, en Mac Studio o MacBook Pro con memoria unificada de 64 GB o superior; no en equipos de 32 GB o menos.
- Despliegue: MLX-VLM en una revision concreta del repositorio de Neywa-Labs; AX Engine para decodificacion DFlash2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP | 55,96B totales / 3B activos | no disponible | MLX safetensors, MXFP4 | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base oficial) | 55,96B totales / 3B activos | no disponible | safetensors BF16 | apache-2.0 | Hugging Face (oficial) |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | BF16 | no disponible | Hugging Face (companion) |

La comparativa con otros modelos de la misma categoria (por ejemplo, alternativas MoE multimodales de otros laboratorios) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion no certificada: el autor la describe como "uncertified, convertible-tier research release"; no es apta para produccion sin evaluacion propia.
- Sin mediciones: no hay datos de precision en tareas, throughput sostenido ni calidad en contexto largo para esta revision.
- Ejecucion nativa de MTP no validada: el sidecar se proporciona para desarrollo del runtime, no para uso medido.
- Dependencia de revisiones concretas: requiere un commit especifico de MLX-VLM y del drafter RadixArk, lo que puede romper la reproducibilidad.
- Plataforma limitada: solo Apple Silicon; no hay soporte documentado para CUDA ni otros aceleradores.
- Sesgos y alucinacion: no documentados en la informacion disponible; se heredan los del modelo base, no evaluados aqui.
- Idiomas: no se especifica la cobertura linguistica de esta revision.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base oficial y del drafter companion.
- Contexto: la longitud de contexto no esta declarada, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente BF16 fijada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime DFlash2 y launcher: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-DFlash2-Runtime/tree/5a3b337e86f8e59a123f918a98201a715a756f77
- Drafter RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- MLX-VLM (revision usada): https://github.com/Neywa-Labs/mlx-vlm.git@f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d
