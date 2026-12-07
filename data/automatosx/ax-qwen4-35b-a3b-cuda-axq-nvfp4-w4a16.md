# AutomatosX/AX-Qwen4-35B-A3B-CUDA-AXQ-NVFP4-W4A16

## Resumen

AX-Qwen4-35B-A3B-CUDA-AXQ-NVFP4-W4A16 es una conversión cuantizada de Qwen4-35B-A3B realizada por AutomatosX bajo su pipeline propio AX Quant, orientada a inferencia en CUDA con SGLang. El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) de Qwen, y esta versión empaqueta los expertos enrutados de sus 40 capas MoE en NVFP4 con activaciones de 16 bits (esquema W4A16), manteniendo en precisión original el codificador de visión, las tablas PLE y los tensores MTP integrados.

La relevancia de esta ficha es doble. Por un lado, muestra una ruta concreta para reducir el coste de memoria de un MoE de gran tamaño en hardware Blackwell mediante FP4 empaquetado y `compressed-tensors`. Por otro, el autor documenta explícitamente que se trata de una *release* experimental de desarrollo: la verificación se limita a tres prompts cortos de 32 tokens con decodificación especulativa DFlash2, sin métricas de throughput, precisión de tareas, contexto largo ni visión.

Conviene subrayar que el dato de parámetros de safetensors (56.823.261.843) no coincide con la nomenclatura "35B-A3B" del nombre ni con el `base_model` declarado. La model card no aclara esta discrepancia, por lo que se recoge tal cual y se marca como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tag `qwen4_moe`), 40 capas MoE con expertos enrutados; incluye codificador de visión, tablas PLE y tensores MTP integrados |
| Parametros totales | 56.823.261.843 según safetensors del repo; la nomenclatura del nombre indica 35B, discrepancia no aclarada en la model card |
| Parametros activos | 3B según la nomenclatura "A3B" del nombre; no confirmado en la model card |
| Longitud de contexto | No disponible como spec del modelo; el ejemplo de lanzamiento usa `--context-length 1024` |
| Tipos de cuantizacion | NVFP4 W4A16 en expertos enrutados (4 bits pesos, 16 bits activaciones); resto de tensores preservados del original; tag `8-bit` en Hugging Face |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors`; pensado para SGLang |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con 40 capas MoE. Esta conversión no reentrena: aplica cuantización post-entrenamiento sobre los pesos originales fijados a un commit concreto del repositorio de Qwen. Los expertos enrutados se empaquetan en NVFP4 y las proyecciones `gate` y `up` de cada experto comparten una escala global. El autor afirma que los 1.386 tensores preservados se verificaron byte a byte contra la fuente, incluyendo el codificador de visión, las tablas PLE y los tensores MTP integrados.

La innovación práctica de esta release es la integración con decodificación especulativa DFlash2 mediante un drafter BF16 publicado por separado (RadixArk). El drafter reutiliza el embedding objetivo, la LM head y el tokenizer de este repositorio. No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF o DPO, ya que se trata de una conversión de pesos y no de un modelo entrenado desde cero.

## Capacidades

- Generación de texto multilingüe heredada del modelo base Qwen4-35B-A3B (idiomas concretos no documentados en esta ficha).
- Procesamiento image-text-to-text según el `pipeline_tag` del repositorio, con codificador de visión preservado en precisión original.
- Razonamiento y generación de código: en la prueba del autor se generaron continuaciones para un prompt de Python.
- Aritmética y conocimiento factual: verificados en los prompts de aritmética y capital de país de la prueba DFlash2.
- Decodificación especulativa con DFlash2 y verificación por bloques (`--speculative-use-block-verification`).
- Soporte de tensores MTP integrados (multi-token prediction), aunque el autor declara explícitamente que no reclama funcionamiento nativo de MTP.
- Tool calling, function calling, agentes y modos de razonamiento extendido: no documentados en la información disponible.

## Casos de uso

- Evaluación de cuantización FP4 en hardware Blackwell: desplegar el modelo en una RTX PRO 6000 Blackwell con SGLang para medir la degradación real de calidad frente al BF16 original en tareas concretas antes de adoptar NVFP4 en producción.
- Investigación en decodificación especulativa: usar el par target NVFP4 más drafter DFlash2 BF16 para estudiar la divergencia entre generación directa y asistida, que el autor documenta como no determinada.
- Prototipado de asistentes multimodales en local: al preservar el codificador de visión, sirve para experimentar con entradas imagen-texto en una sola GPU profesional sin recurrir a clústeres multi-GPU.
- Servicio de generación de texto de baja concurrencia: la configuración de referencia (`--max-running-requests 1`, `--mem-fraction-static 0.90`) encaja en entornos de un solo usuario o demos internas, no en serving de alta concurrencia.
- Base para pipelines de cuantización propios: el esquema de escalas compartidas por experto y la verificación byte a byte sirven como referencia para reproducir el pipeline AX Quant sobre otros MoE.
- Pruebas de regresión de tokenizers y embeddings: al reutilizar el tokenizer y la LM head del target en el drafter, se puede validar la coherencia de IDs de token entre modelos asistidos y directos en pipelines de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única evidencia empírica de la model card es una comparación cualitativa en una NVIDIA RTX PRO 6000 Blackwell Server Edition con tres prompts cortos y límite de 32 tokens generados:

| Prompt | Resultado directo vs. DFlash2 |
|---|---|
| Aritmética | IDs de token coincidentes |
| Capital de país | IDs de token coincidentes |
| Función Python | Divergencia en el token 16 de 32 ("Here's a simple Python function" frente a "Here's a simple and clean implementation") |

El autor no aporta throughput, latencia, precisión de tareas ni resultados de contexto largo. Los contadores por prompt están en `cuda_dflash2_check.json` del repositorio.

## Requisitos de hardware

- VRAM estimada: el repo pesa 67,4 GB; con overhead de KV cache y buffers de SGLang, se necesita una GPU con al menos 80 GB para la configuración de referencia (`--mem-fraction-static 0.90`).
- GPU validadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (una unidad, según la prueba del autor). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB con esta configuración; el soporte NVFP4 requiere además arquitectura Blackwell para aprovechar el formato.
- Despliegue: SGLang con la imagen pública del contenedor Qwen4 (`lmsysorg/sglang`, manifiesto amd64 fijado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen4-35B-A3B NVFP4 W4A16 (este) | 56,8B según safetensors | No disponible (ejemplo a 1024) | NVFP4 W4A16 | Apache 2.0 | Hugging Face, SGLang |
| Qwen/Qwen4-35B-A3B (base) | 35B según nomenclatura | No disponible | BF16 original | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible (drafter BF16) | No disponible | BF16 | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Release experimental de desarrollo: el propio autor declara que no se reclama throughput, precisión de tareas, contexto largo, MTP nativo ni visión, pese a preservar el codificador visual.
- Divergencia no explicada entre generación directa y asistida con DFlash2 en el prompt de código; no se garantiza identidad exacta de tokens.
- Discrepancia entre el nombre "35B-A3B", el número de parámetros de safetensors (56,8B) y el tag `8-bit` frente al esquema W4A16 declarado; conviene verificar antes de dimensionar infraestructura.
- Contexto de ejemplo de solo 1024 tokens: no hay evidencia de comportamiento en ventanas largas.
- Idiomas soportados no documentados; el rendimiento multilingüe heredado del base no está verificado en esta conversión.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta versión cuantizada.
- Dependencia de una imagen de contenedor SGLang concreta y de un drafter externo fijado por revisión; la reproducibilidad depende de esos artefactos.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluaciones de calidad hace recomendable una validación propia antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-CUDA-AXQ-NVFP4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Revisión fijada del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Contenedor SGLang de referencia: `lmsysorg/sglang@sha256:1a2931d9cb1e2815cc08b05b9c92a83a0e319ccf9519514dc31ccb2affc8165f`
