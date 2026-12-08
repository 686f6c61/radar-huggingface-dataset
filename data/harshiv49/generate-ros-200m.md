# harshiv49/generate-ros-200m

## Resumen

GenerateROS-200M es un modelo de lenguaje causal de 196.895.904 parámetros entrenado desde inicialización aleatoria por el autor independiente harshiv49. El proyecto explora una tubería completa de entrenamiento de modelos pequeños: atención latente multi-cabeza empaquetada (MLA), RoPE desacoplado, precisión mixta en BF16, DDP sobre dos GPU y adaptación de dominio controlada. Se publica como artefacto de aprendizaje e investigación, no como un asistente de robótica fiable.

El modelo parte de un preentrenamiento base sobre unos 1.000 millones de tokens de FineWeb-Edu, código Python y C++, seguido de un preentrenamiento continuado (CPT) en dominio ROS 2 y un ajuste supervisado (SFT) de chat con Smol-SmolTalk más 623 ejemplos de instrucciones derivadas de fuentes ROS. La ventana de contexto es de solo 1.024 tokens y el vocabulario es el del tokenizador GPT-2 (50.257 entradas).

Su relevancia es metodológica más que práctica: documenta de forma inusualmente transparente los recuentos de tokens, las pérdidas de validación por etapa y los fallos de generación reales. No emplea MoE, no incluye codificador de visión ni audio y no se distribuye como paquete `AutoModel` de Transformers, sino como pesos PyTorch personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con MLA empaquetada y RoPE desacoplado |
| Parametros totales | 196.895.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en BF16/FP32) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint PyTorch personalizado) |

## Arquitectura y entrenamiento

El cuerpo son 13 bloques Transformer con anchura 1.024, 16 cabezas de atención y embeddings de token y salida atados. La atención es MLA empaquetada con un latente KV compartido de 256 dimensiones y dimensiones por cabeza de contenido/rotatorio/valor de 32/32/64, con base RoPE de 10.000. La implementación reconstruye K/V explícitamente y usa `scaled_dot_product_attention` de PyTorch; no absorbe proyecciones para inferencia en espacio latente ni implementa caché KV, por lo que cada token nuevo implica recómputo de contexto completo. Los bloques usan pre-norm y una red feed-forward ReLU de 4x anchura.

El entrenamiento se ejecutó en dos NVIDIA H100 SXM de 80 GB con NVLink, PyTorch 2.8.0/CUDA 12.8, autocast BF16, AdamW fusionado, `torch.compile` y DDP con NCCL. El preentrenamiento base consumió 3.814 pasos y 999.817.216 tokens de entrada (aproximadamente 70% FineWeb-Edu, 20,61% Python/docs y 9,39% C++), con batch global de 262.144 tokens, LR 3e-4, warmup de 100 pasos y decaimiento coseno hasta 3e-5. El CPT en ROS usó 41 pasos y 10.747.904 tokens con mezcla de ~70% ROS y ~30% replay de código, LR 1e-4 y una sola pasada. El SFT de chat hizo 300 pasos con batch global de 128 ejemplos, LR 5e-5 y 12.796.890 objetivos de asistente supervisados sobre 20.623 ejemplos (20.000 de Smol-SmolTalk y 623 de ROS), enmascarando cabeceras, texto de usuario/sistema y padding.

## Capacidades

- Generación de texto causal en inglés con plantilla de chat y decodificación greedy o muestreada.
- Conversación multi-turno básica aprendida de Smol-SmolTalk, con enmascaramiento de pérdida solo en turnos de asistente.
- Respuestas sobre conceptos de ROS 2 tras el CPT de dominio, aunque sin verificación de ejecución.
- Generación de código Python y C++ a nivel de sintaxis, con calidad no demostrada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso estructurado.
- No dispone de modo de razonamiento explícito, visión, audio ni otras modalidades.
- Multilingüismo limitado al inglés.

## Casos de uso

- Estudio de tuberías de entrenamiento de modelos pequeños: sirve para reproducir y auditar cada etapa (base, CPT, SFT) con recuentos de tokens y pérdidas documentadas, incluidos `training_metrics.json` y `evaluation.json`.
- Docencia de atención latente multi-cabeza: el código de MLA empaquetada con latente KV de 256 dimensiones permite inspeccionar la reconstrucción de K/V y el desacoplamiento de RoPE en un modelo de 13 bloques.
- Pruebas de adaptación de dominio: el CPT de 41 pasos sobre ROS 2 con replay de código es un ejemplo controlado de cómo un dominio estrecho desplaza la pérdida de validación (de 1,59357 a 1,25934) a costa de la pérdida de chat.
- Prototipado de asistentes de documentación ROS 2: con prompts cortos (menos de 1.024 tokens) puede generar borradores explicativos sobre nodos, tópicos y servicios, siempre con revisión humana.
- Investigación sobre olvido catastrófico: la comparación de pérdidas entre etapas (chat 2,72513 → 2,82089 → 2,07705; dominio 1,59357 → 1,25934 → 1,36901) ofrece un caso medido de compromiso entre dominio y conversación.
- Evaluación de infraestructura de inferencia en CPU: el script `generate.py` con `--device cpu` permite medir latencia de recómputo completo de contexto sin caché KV en entornos sin GPU.
- Generación de código sujeta a revisión: puede producir esqueletos de Python para ROS 2, pero los dos intentos muestreados del autor fallaron la comprobación de sintaxis de Python no vacío, por lo que solo es apto como borrador supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente pérdidas de lenguaje y perplejidad:

| Evaluación | Métrica | Valor |
|---|---|---|
| Validación de dominio (237.568 objetivos) | loss base → CPT → SFT | 1,59357 → 1,25934 → 1,36901 |
| Validación de chat (341.073 objetivos de asistente) | loss base → CPT → SFT | 2,72513 → 2,82089 → 2,07705 |
| Test base (1.048.576 objetivos) | loss / perplexity | 3,03479 / 20,7966 |
| Test CPT (1.048.576 objetivos, mezcla propia) | loss / perplexity | 1,50124 / 4,48725 |
| Test SFT (322.363 objetivos, 1.024 ejemplos) | loss / perplexity | 1,97016 / 7,17182 |

Los tests de base y CPT no son comparables entre sí por usar corpus distintos. El throughput medido en la continuación base fue de 431.795 tokens/s en dos H100, con asignación CUDA pico en el rango cero de 22.626.434.048 bytes.

## Requisitos de hardware

- VRAM para inferencia: los pesos en BF16 ocupan aproximadamente 0,4 GB; con estados de activación y recómputo completo de contexto el consumo real es mayor, aunque muy por debajo de una GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor entrenó en dos H100 SXM de 80 GB, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, y también en CPU mediante `generate.py --device cpu`.
- Opciones de despliegue: solo el runtime PyTorch personalizado incluido (`generate.py`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un paquete `AutoModel` y carece de caché KV.
- Latencia y throughput: no disponible para inferencia; el sampler recomputa el contexto completo en cada token, lo que penaliza la generación larga. El throughput de entrenamiento medido fue de 431.795 tokens/s en dos H100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GenerateROS-200M | 196,9 M | 1.024 | no disponible | PyTorch personalizado | MLA, sin caché KV, solo inglés, sin benchmarks de tarea |
| GPT-2 small | 124 M | 1.024 | MIT | safetensors, GGUF | Referencia clásica, ecosistema amplio, sin dominio ROS |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | safetensors, GGUF | Entrenado a mayor escala, soporte en Transformers |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | safetensors, GGUF | Multilingüe, contexto mucho mayor, tool calling |

La comparación con alternativas es aproximada: no se dispone de resultados de benchmarks de GenerateROS-200M que permitan contrastar calidad frente a estos modelos. La licencia del modelo no está declarada, lo que impide confirmar su uso comercial.

## Limitaciones y advertencias

- No ha demostrado generación de código fiable: los dos intentos muestreados de Python para ROS fallaron la comprobación de sintaxis de Python no vacío.
- No se completó ninguna evaluación de compilación, importación, ejecución en tiempo de ejecución ni ejecución en robot.
- No se establecieron la eliminación de casi duplicados ni la descontaminación de benchmarks.
- El conjunto SFT de ROS derivado de fuentes es dato plateado (silver data), no instrucciones verificadas por ejecución.
- Las salidas pueden ser repetitivas, según advierte el propio autor.
- La ventana de contexto de 1.024 tokens limita conversaciones y documentos largos.
- Solo entrenado en inglés; no hay capacidades multilingües.
- Sin caché KV, la inferencia es lenta en generaciones largas por recómputo de contexto.
- Licencia no declarada: riesgo legal para uso comercial en producción.
- Riesgo de alucinación alto dado el tamaño y la escala de entrenamiento; requiere revisión humana del código generado.
- No redistribuye el corpus de entrenamiento, lo que dificulta la auditoría completa de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshiv49/generate-ros-200m
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset CodeParrot clean train: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset GitHub Code Clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset Smol-SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
