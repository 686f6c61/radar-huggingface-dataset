# eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen/Qwen4-35B-A3B, al que se ha fusionado el adaptador LoRA Pi-Agent v4 (r=32, alpha=64) desarrollado por jamesarslan. Lo publica el usuario eric124351 y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX y el stack oMLX (version 0.8.5, esquema de cuantizacion oQ4e). El modelo conserva la cabeza MTP (multi-token prediction), el codificador de vision y el embedding n-gram del build base de mlx-community, por lo que mantiene decodificacion especulativa MTP y entrada de imagenes.

El modelo resuelve el problema de disponer de un agente de codigo y tool-calling afinado sobre Qwen4-35B-A3B en un formato de ~4,96 bits por peso (35,2 GB de pesos totales, unos 22,4 GB residentes con SSD N-gram Offload activado), apto para equipos Apple con memoria unificada amplia. La relevancia actual radica en que combina un MoE hibrido con atencion completa y Gated DeltaNet, cuantizacion agresiva con imatrix y un LoRA de agente fusionado, todo con licencia Apache 2.0.

La ficha se basa exclusivamente en la informacion publicada en la model card y los metadatos de Hugging Face. No hay datos de evaluacion del fine-tune en este checkpoint: las cifras de calidad del LoRA fueron medidas por su autor sobre builds GGUF de llama.cpp, no sobre este checkpoint MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion completa y Gated DeltaNet (qwen4_moe) |
| Parametros totales | No disponible de forma verificada (el nombre indica 35B-A3B; el recuento de parametros de la model card no esta verificado) |
| Parametros activos | No disponible de forma verificada (el nombre indica A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (oMLX v0.8.5), ~4,96 bits por peso de media; tensores LoRA fusionados en affine 8-bit (grupo 64; shared experts grupo 128); routed experts en 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx); existe variante FP16 en eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp-fp16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE hibrido: 10 capas de atencion completa (q_proj, k_proj, v_proj, o_proj) y 30 capas de Gated DeltaNet (linear_attn.in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj), con 40 capas de MLP de expertos compartidos. Incluye codificador de vision, cabeza MTP para decodificacion especulativa y un embedding n-gram de 12,8 GB. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El adaptador Pi-Agent v4 (PEFT LoRA, r=32, alpha=64) afecta a 310 tensores: 40 de atencion completa, 150 de Gated DeltaNet y 120 de expertos compartidos; excluye el codificador de vision y la cabeza MTP. La fusion se hizo en FP32 con la formula W' = W + (alpha/r) * B @ A (alpha/r = 2,0), redondeo a BF16 y posterior cuantizacion oQ con la rutina omlx.oq._weighted_affine_quantize. Difieren exactamente 930 tensores (310 pesos mas sus scales y biases) respecto al build de mlx-community; el resto es identico byte a byte. El delta relativo medio de la fusion es 0,01004 (78,93% de elementos BF16 cambiados de media; minimo 57,43%, maximo 93,19%), y el error medio de reconstruccion 8-bit de los tensores fusionados es 0,0073. Limitacion declarada: no es un re-run completo de oQ4e sobre el modelo fusionado; los 310 tensores se cuantizaron con importancia uniforme porque la imatrix del build de mlx-community no esta publicada, y el resto de tensores conserva la asignacion de bits e imatrix calculada sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) segun la model card del LoRA.
- Generacion de codigo (Python y otros lenguajes) y tareas de agente de codigo (tags coding-agent).
- Tool calling y function calling (tags tool-calling, harness-adapter).
- Entrada de imagenes (pipeline image-text-to-text, codificador de vision conservado).
- Decodificacion especulativa MTP (tasa de aceptacion de borradores del 76,4% en las pruebas publicadas).
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Agente de codigo en local sobre Apple Silicon: el modelo puede ejecutar bucles de edicion y ejecucion de codigo con tool calling, aprovechando la cuantizacion oQ4e (~22,4 GB residentes con SSD N-gram Offload) para caber en equipos con memoria unificada de 64 GB.
- Asistente de terminal con function calling: integrado mediante el harness-adapter y el chat template estandar de Qwen4, puede invocar herramientas y encadenar pasos multi-turno en un flujo de desarrollo.
- Analisis de capturas y diagramas tecnicos: al conservar el codificador de vision, admite preguntas sobre imagenes combinadas con codigo o texto.
- Generacion de JSON estructurado: en las pruebas publicadas alcanza 108,1 tok/s en decodificacion de JSON sin thinking, adecuado para extraccion de datos y salidas de API.
- Razonamiento con modo thinking en tareas cortas: 103,6 tok/s en tarea de razonamiento corto con thinking activado, util para depuracion asistida y analisis de errores.
- Prototipado de agentes en investigacion: permite evaluar el efecto de un LoRA de agente fusionado sobre un MoE cuantizado sin necesidad de GPUs dedicadas.
- Servidor de inferencia local en macOS: mediante MLX y oMLX 0.8.5 con MTP y TurboQuant KV 4-bit, con un rendimiento medio de 96,4 tok/s en decodificacion en M1 Ultra.

## Benchmarks y rendimiento

Rendimiento medido en Apple M1 Ultra de 64 GB, oMLX 0.8.5 con MTP activado, SSD N-gram Offload y TurboQuant KV 4-bit, una peticion a la vez, sin reutilizacion de cache de prompt, temperatura 0,6, top_p 0,95, top_k 20, presence_penalty 0. Cada fila es una ejecucion unica.

| Metrica | Pi-Agent v4 (este) | Base oQ4e-mtp |
|---|---|---|
| Decode, prosa, sin thinking (tok/s) | 78,3 | 77,8 |
| Decode, codigo Python, sin thinking (tok/s) | 95,6 | 102,0 |
| Decode, JSON, sin thinking (tok/s) | 108,1 | 106,4 |
| Decode, razonamiento corto, thinking on (tok/s) | 103,6 | 98,6 |
| Decode, media (tok/s) | 96,4 | 96,2 |
| Aceptacion de borradores MTP | 76,4% | 77,4% |
| Tokens MTP por ciclo de verificacion | 2,2-2,8 | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para este checkpoint en la informacion disponible. La model card remite a la del LoRA para evaluacion, medida por su autor sobre builds GGUF de llama.cpp.

## Requisitos de hardware

- Pesos: 35,2 GB en total (~4,96 bits por peso). Con SSD N-gram Offload activado, unos 22,4 GB residentes y 12,8 GB de tabla n-gram leidos de SSD.
- Hardware de referencia: Apple M1 Ultra con 64 GB de memoria unificada; el modelo esta orientado a Apple Silicon con MLX.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el checkpoint es MLX y no se indica soporte en esas plataformas.
- Cabe en GPU consumer: no disponible; no hay datos para GPUs consumer NVIDIA. En Apple Silicon se requiere memoria unificada amplia (64 GB en la configuracion probada).
- Despliegue: MLX y oMLX 0.8.5 (con MTP y TurboQuant KV 4-bit). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 96,4 tok/s de decodificacion de media en M1 Ultra en las condiciones de la tabla anterior. La variante FP16 prefilla un 27-30% mas rapido y decodifica un 3,5% mas lento en M1 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp (este) | 35B-A3B (nombre; no verificado) | no disponible | 96,4 tok/s decode medio en M1 Ultra | Apache 2.0 | Hugging Face, MLX |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B-A3B (nombre) | no disponible | 96,2 tok/s decode medio en M1 Ultra | Apache 2.0 (segun base) | Hugging Face, MLX |
| eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp-fp16 | 35B-A3B (nombre) | no disponible | Prefill 27-30% mas rapido, decode 3,5% mas lento | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (nombre) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no hay datos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio (heredado de Qwen/Qwen4-35B-A3B).
- La cuantizacion no es un re-run completo de oQ4e: los 310 tensores fusionados se cuantizaron con importancia uniforme (sin imatrix del build base), y el resto conserva la imatrix calculada sobre el modelo base, no sobre el fine-tune.
- El informe oq_imatrix_report.json esta heredado del build de mlx-community y describe la calibracion de ese build.
- No hay evaluacion de calidad del checkpoint MLX: las metricas del LoRA se midieron en GGUF/llama.cpp por su autor.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el requisito de Trust Remote Code debe evaluarse en entornos de produccion.
- El rendimiento publicado corresponde a una unica ejecucion por fila en M1 Ultra; no hay datos de concurrencia ni de latencia bajo carga.

## Enlaces

- https://huggingface.co/eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp
- https://huggingface.co/eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp-fp16
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
