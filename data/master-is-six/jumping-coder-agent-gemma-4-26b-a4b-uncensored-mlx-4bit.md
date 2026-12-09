# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, un derivado afinado por el usuario master-is-six a partir de google/gemma-4-26B-A4B-it. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.805.936.206 parametros totales y, segun la model card, 128 expertos y 4B de parametros activos por token, orientado a generacion de codigo, razonamiento y uso como agente con tool calling.

El rasgo distintivo del modelo es su naturaleza "abliterated" o "uncensored": el autor declara haber aplicado una ablacion de baja distorsion y un post-entrenamiento multi-etapa para reducir los rechazos (la model card reporta 0 de 12 en un test de rechazo). Ademas conserva la capacidad multimodal nativa (vision) del modelo original y se distribuye en multiples formatos (GGUF, NVFP4, W4A16, FP8, MLX 6-bit y 4-bit, BF16).

Esta ficha concreta es la variante MLX 4-bit (aproximadamente 14,32 GiB), pensada para Macs con 24 GB o mas de memoria unificada. Es relevante para desarrolladores que quieran ejecutar localmente un modelo de codigo y agentes de gran tamano en hardware Apple, aunque conviene tener en cuenta que las metricas publicadas se midieron sobre el checkpoint padre en Q8_0 y no se han reevaluado de forma independiente sobre esta cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 128 expertos segun la model card; multimodal (vision) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (g=64 affine, router.proj en 8-bit); el proyecto ofrece tambien GGUF (IQ3_M a Q8_0), NVFP4, W4A16 INT4, FP8 dynamic, MLX 6-bit y BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 128 expertos y aproximadamente 4B de parametros activos por token sobre un total de 25,8B, lo que permite un coste de computo por token mucho menor que el de un modelo denso de tamano equivalente. Conserva la torre de vision del modelo original, por lo que es multimodal (image-text-to-text), y esta disenado para tareas de codigo y agentes con tool calling.

El entrenamiento parte de google/gemma-4-26B-A4B-it y aplica, segun el autor, una "abliteracion de baja distorsion" seguida de un post-entrenamiento multi-etapa para reducir los rechazos y especializar el modelo en programacion y uso de herramientas. La model card menciona la publicacion de 3.033 trazas JSONL de evaluacion en el repositorio del checkpoint padre. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas como RLHF o DPO. La cuantizacion MLX 4-bit usa cuantizacion afina con grupo de 64 y mantiene el proyector del router en 8 bits para preservar la calidad del enrutado de expertos.

## Capacidades

- Generacion de texto y razonamiento general.
- Generacion de codigo: la model card reporta resultados altos en HumanEval, HumanEval+, MBPP y MBPP+.
- Matematicas: resultados reportados en GSM8K y ARC-Challenge.
- Vision: pipeline image-text-to-text, con soporte nativo de imagenes en la variante MLX.
- Tool calling / function calling: la model card reporta un 90,0% en un test de tool-call JSON.
- Uso como agente y razonamiento multi-paso (orientado a tareas de agente y "repo engineering").
- Capacidades multilingues limitadas a ingles y chino.
- Modo "uncensored": ablacion de rechazos con 0 de 12 en el test de rechazo reportado.
- Etiquetas think: la model card menciona un flag de razonamiento (`--reasoning off`) en la evaluacion.

## Casos de uso

- Asistente de programacion local en Mac: ejecutar el modelo con mlx-vlm o LM Studio en un MacBook Pro o Mac Mini con 24 GB o mas de memoria unificada para autocompletar y explicar codigo sin enviar datos a la nube.
- Generacion de codigo en pipelines: integrar el modelo como generador de parches o tests unitarios en flujos de CI/CD, aprovechando su rendimiento reportado en HumanEval y MBPP.
- Agentes con tool calling: construir agentes que invoquen APIs o funciones externas mediante JSON, dado el soporte declarado de function calling.
- Analisis de capturas y diagramas: usar la capacidad de vision para interpretar imagenes tecnicas, diagramas de arquitectura o capturas de errores y generar explicaciones o codigo.
- Prototipado de aplicaciones multimodales: experimentar con entradas image-text-to-text en local para demos o pruebas de concepto.
- Investigacion sobre alineacion y rechazos: estudiar el comportamiento de un modelo "abliterated" frente a uno alineado, comparando tasas de rechazo y sesgos.
- Entornos con requisitos de privacidad: procesar codigo o documentos sensibles en hardware local sin depender de servicios externos.

## Benchmarks y rendimiento

Las metricas publicadas por el autor se midieron sobre el checkpoint padre en Q8_0 (8 bits), con razonamiento desactivado y decodificacion greedy. No se han reevaluado de forma independiente sobre esta cuantizacion MLX 4-bit.

| Benchmark | Resultado reportado |
|---|---|
| ARC-Challenge | 96,16% (1.127/1.172) |
| GSM8K | 96,06% (1.267/1.319) |
| HumanEval | 97,0% |
| HumanEval+ | 93,3% (164) |
| MBPP | 89,68% |
| MBPP+ | 76,72% (378) |
| Tool-Call JSON | 90,0% (9/10) |
| Refusal-12 | 0/12 |
| Repo-Eng | 0/3 |

## Requisitos de hardware

- VRAM / memoria unificada: aproximadamente 14,32 GiB para los pesos en MLX 4-bit; se recomienda un minimo de 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (MacBook Pro, Mac Mini M4 y superiores). No esta pensado para GPU NVIDIA, para las que el proyecto ofrece otras variantes (GGUF, NVFP4, W4A16, FP8).
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm, mlx-lm, LM Studio (busqueda nativa del repositorio).
- Latencia y throughput: no disponibles de forma medida; la model card menciona "cientos de tokens por segundo" de forma cualitativa, sin cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit | 25,8B totales / 4B activos | no disponible | apache-2.0 | Variante MLX 4-bit, uncensored, multimodal, solo Apple Silicon |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (BF16) | 25,8B totales / 4B activos | no disponible | apache-2.0 | Checkpoint padre, pesos completos, requiere 64 GB+ |
| google/gemma-4-26B-A4B-it | 25,8B totales / 4B activos | no disponible | no disponible | Modelo base alineado, sin ablacion |
| Variantes GGUF / NVFP4 / W4A16 / FP8 del mismo proyecto | 25,8B totales / 4B activos | no disponible | apache-2.0 | Mismo modelo en otros formatos para GPU NVIDIA y CPU |

## Limitaciones y advertencias

- Las metricas publicadas corresponden al checkpoint padre en Q8_0, no a esta cuantizacion MLX 4-bit; la degradacion por cuantizacion no se ha medido de forma independiente.
- El modelo es "uncensored" / "abliterated": puede generar contenido que un modelo alineado rechazaria, con implicaciones de seguridad y cumplimiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de codigo donde el codigo generado puede ser plausible pero incorrecto.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible en la informacion proporcionada.
- Resultado bajo en Repo-Eng (0/3) segun la model card, lo que sugiere limitaciones en tareas de ingenieria de repositorios complejos.
- Licencia apache-2.0 declarada, pero conviene verificar las condiciones del modelo base de Google antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.
- Requiere hardware Apple Silicon; no es portable a GPU NVIDIA sin usar otra variante del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Checkpoint padre (BF16): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/uncensored-apple-silicon-mlx-4-6-8-bit-mac-6b136ce5ed01aac5897ff9f2
- Perfil del autor: https://huggingface.co/master-is-six
- Manifiesto del modelo: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit/blob/main/MODEL_MANIFEST.json
- Sumas de verificacion: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit/blob/main/SHA256SUMS.txt
- Trazas de evaluacion: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored/tree/main/eval_artifacts/full_benchmarks
