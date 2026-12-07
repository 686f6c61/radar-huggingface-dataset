# Melkor01/SenseNova-RoboRSI-27B-MLX-6bit

## Resumen

SenseNova-RoboRSI-27B-MLX-6bit es una conversión comunitaria a MLX de 6 bits del modelo sensenova/SenseNova-RoboRSI-27B, un vision-language model multimodal de 27.356 millones de parámetros construido sobre la arquitectura qwen3_5 y orientado a robótica encarnada (embodied AI). El modelo original lo desarrolla SenseNova y combina habilidades VLA (vision-language-action), generación de poses de pinza mediante el paradigma Code as Policy y supervisión de objetivos de efector final a través de VLA2Agent, con un error mediano XYZ de 51,6 mm. Esta conversión concreta la publica el usuario Melkor01 para ejecución local en Apple Silicon mediante mlx-vlm.

La relevancia de esta ficha radica en que permite desplegar un modelo de robótica multimodal de 27B en Macs con memoria unificada, algo impensable con pesos en bfloat16. La cuantización affine de 6 bits (6,661 bpw, group_size=64, 498 matrices cuantizadas) reduce el repositorio a 21,23 GB manteniendo el encoder de visión en bfloat16 sin cuantizar, lo que preserva la calidad de la señal visual. El contexto alcanza 262.144 tokens, adecuado para trazas de robótica de horizonte largo.

El modelo transfiere de forma zero-shot desde simulación a brazos físicos Piper y Piper X, e incorpora un bucle de Recursive Self-Improvement entre modelo y Harness. Está pensado para investigadores y desarrolladores que necesiten razonamiento multimodal sobre escenas de mesa, planificación de manipulación y generación de código ejecutable como política de control, todo ello en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 multimodal vision-language model (VLM) |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | MLX affine 6 bits (6,661 bpw, group_size=64, 498 matrices); vision encoder en bfloat16 sin cuantizar; existen variantes 4 bits (4,695 bpw) y 8 bits (8,627 bpw) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (5 shards, 21,23 GB); libreria mlx-vlm >= 0.8.0 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia qwen3_5 con 27,36B de parámetros, compuesto por un encoder de visión y un decoder de lenguaje. La conversión MLX cuantiza únicamente las matrices del decoder de lenguaje a 6 bits affine, mientras que los 333 tensores del encoder de visión se conservan en bfloat16 nativo (0 NaN reportados en la verificación). El pipeline es image-text-to-text: recibe imágenes junto con texto y genera texto y, en el contexto robótico, código de política.

El entrenamiento original de SenseNova-RoboRSI-27B combina habilidades VLA con Code as Policy para la generación de poses de pinza y con VLA2Agent para supervisión de objetivos de efector final (error mediano XYZ de 51,6 mm). El modelo se entrena mediante un proceso de Recursive Self-Improvement conjunto entre modelo y Harness, lo que le permite transferir zero-shot de simulación a los brazos físicos Piper y Piper X. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset; esos datos figuran como no disponibles en la información proporcionada.

Una innovación destacable es el control del esfuerzo de razonamiento: la plantilla de chat upstream (chat_template.jinja) aplica por defecto un reasoning_effort de tipo xhigh cuando no se especifica, y puede rebajarse a medium o desactivarse con enable_thinking=False para bucles de control local con baja latencia.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes de escenas físicas.
- Comprensión de imágenes (image-text-to-text) con encoder de visión en bfloat16.
- Generación de código como política de control (Code as Policy) para manipulación robótica.
- Generación de poses de pinza y objetivos de efector final (VLA2Agent).
- Planificación de manipulación en varios pasos con verificación de estabilidad.
- Detección de riesgos de colisión e inspección de espacios de trabajo a partir de imagen.
- Control de esfuerzo de razonamiento (reasoning_effort: xhigh por defecto, medium, o desactivado con enable_thinking=False).
- Soporte de servidor compatible con API OpenAI mediante mlx_vlm.server, integrable con el Harness OpenSenseNova/SenseNova-RoboRSI.
- Capacidades multilingües limitadas a inglés y chino.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Planificación de manipulación sobre mesa: dado un image de la escena, el modelo genera un plan de 3 pasos para colocar un objeto (por ejemplo, una taza roja sobre un posavasos azul) y verifica la estabilidad antes de soltar; encaja por su entrenamiento VLA y su contexto de 256K para incluir historial de intentos.
- Generación de código de política para brazos Piper y Piper X: el modelo produce código ejecutable (Code as Policy) que se traduce en comandos de efector final, aprovechando la transferencia zero-shot desde simulación validada por el autor.
- Inspección de riesgos de colisión en un espacio de trabajo: a partir de una foto del entorno, el modelo enumera riesgos antes de un agarre, útil en celdas de montaje donde un fallo de colisión es costoso.
- Investigación en embodied AI en local: un investigador con un Mac de 32-64 GB puede iterar sobre trazas de robótica de horizonte largo sin depender de GPUs en la nube, gracias a la cuantización de 6 bits (21,23 GB en disco).
- Integración en un bucle de Recursive Self-Improvement: sirviendo el modelo con mlx_vlm.server y conectándolo al Harness OpenSenseNova/SenseNova-RoboRSI vía API compatible con OpenAI, se pueden generar y evaluar políticas de forma iterativa.
- Asistencia en laboratorio docente de robótica: el modelo puede explicar en inglés o chino los pasos de una tarea de pick-and-place a partir de una imagen, con reasoning_effort reducido para respuestas rápidas.
- Prototipado de agentes multimodales: al aceptar image-text-to-text y exponer una API OpenAI, puede integrarse en pipelines de agentes que necesiten razonar sobre capturas de cámara y emitir acciones en formato código.

## Benchmarks y rendimiento

La model card incluye una sección de arquitectura y benchmarks, pero en la información proporcionada no se han incluido los valores numéricos de dichos benchmarks. El único dato de rendimiento concreto disponible es el error mediano XYZ de 51,6 mm en la supervisión de objetivos de efector final (VLA2Agent). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB para contexto corto; 48-64 GB o más para trazas de robótica de horizonte largo.
- Hardware: Apple Silicon Mac (M1 a M5) exclusivamente; no se ejecuta en GPUs NVIDIA ni en CPU x86 mediante esta conversión.
- Tamaño en disco: 21,23 GB (5 shards safetensors); variante 4 bits de 14,97 GB para Macs de 24 GB; variante 8 bits de 27,49 GB para Mac Studio/Max/Ultra de 48-128 GB.
- Cabe en GPU de consumo: sí, en el sentido de Macs de consumo con memoria unificada suficiente (24 GB para la variante 4 bits, 32 GB para la 6 bits en contexto corto).
- Despliegue: librería mlx-vlm >= 0.8.0, CLI mlx_vlm.generate y servidor mlx_vlm.server con endpoint compatible con OpenAI; requiere Python 3.11 o superior.
- Latencia y throughput: no disponibles en la información proporcionada.
- GPUs NVIDIA (A100, H100, RTX 4090): no aplicables a esta conversión MLX; para esos entornos habría que usar los pesos originales del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Entorno |
|---|---|---|---|---|---|
| SenseNova-RoboRSI-27B-MLX-6bit (esta ficha) | 27,36B | 262.144 | MLX 6 bits (6,661 bpw), vision bf16 | Apache 2.0 | Apple Silicon |
| SenseNova-RoboRSI-27B-MLX-4bit | 27,36B | 262.144 | MLX 4 bits (4,695 bpw), 14,97 GB | Apache 2.0 | Apple Silicon (24 GB) |
| SenseNova-RoboRSI-27B-MLX-8bit | 27,36B | 262.144 | MLX 8 bits (8,627 bpw), 27,49 GB | Apache 2.0 | Apple Silicon (48 GB+) |
| sensenova/SenseNova-RoboRSI-27B (base) | 27,36B | 262.144 | pesos originales (bf16 presumiblemente) | Apache 2.0 | GPU / servidor |

No se dispone en la información proporcionada de comparativas con modelos de otras familias (por ejemplo, otros VLM robóticos) en parámetros, contexto o rendimiento; ese dato figura como no disponible.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Entorno de ejecución restringido: esta conversión MLX solo funciona en Apple Silicon; no es portable a CUDA ni a CPU genérica.
- La cuantización de 6 bits introduce una pérdida de precisión respecto a los pesos originales; el autor la sitúa como equilibrio entre velocidad y precisión de coordenadas, pero no publica métricas de degradación.
- Riesgo de alucinación: como VLM generativo, puede describir objetos o riesgos inexistentes en la imagen; en robótica física conviene validar las políticas antes de ejecutarlas.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al entrenarse solo en en/zh, puede tener un sesgo cultural y lingüístico hacia esos contextos.
- El reasoning_effort por defecto es xhigh, lo que puede producir respuestas lentas y verbosas en bucles de control; es necesario configurarlo explícitamente (medium o enable_thinking=False).
- Transferencia zero-shot validada solo en los brazos Piper y Piper X según el autor; no hay garantía para otras plataformas robóticas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Qwen3.8-27B y de SenseNova-RoboRSI-27B; conviene revisar las condiciones de los modelos upstream antes de un despliegue comercial.
- Repositorio comunitario con 63 descargas y 0 likes en el momento de la consulta: no es una conversión oficial de SenseNova, por lo que el soporte y las actualizaciones no están garantizados.
- El tamaño del repositorio en Hugging Face (22,9 GB) difiere ligeramente del indicado en la model card (21,23 GB); conviene verificar el espacio en disco antes de la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Melkor01/SenseNova-RoboRSI-27B-MLX-6bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-RoboRSI-27B
- Variante 4 bits: https://huggingface.co/Melkor01/SenseNova-RoboRSI-27B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Melkor01/SenseNova-RoboRSI-27B-MLX-8bit
- README en chino: https://huggingface.co/Melkor01/SenseNova-RoboRSI-27B-MLX-6bit/blob/main/README_CN.md
- Harness RoboRSI: https://github.com/OpenSenseNova/SenseNova-RoboRSI
- Imagen teaser del modelo base: https://huggingface.co/sensenova/SenseNova-RoboRSI-27B/resolve/main/assets/roborsi-27b-teaser.png
