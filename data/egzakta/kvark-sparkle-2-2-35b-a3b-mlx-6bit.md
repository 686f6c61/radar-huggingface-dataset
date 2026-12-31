# Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-6bit

## Resumen

Kvark-Sparkle-2.2-35B-A3B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo multimodal Kvark-Sparkle-2.2-35B-A3B, publicado por Egzakta. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura Qwen4, orientado a razonamiento, agentes de programación y entrada de texto e imágenes, con especial atención a las lenguas balcánicas (serbio, croata, bosnio, búlgaro, macedonio y esloveno) además del inglés.

Esta variante está empaquetada específicamente para Apple Silicon mediante la librería `mlx` y pesos safetensors cuantizados con cuantización afín de 6 bits y `group_size=64`. El router MoE y el codificador visual se mantienen en BF16 para preservar la calidad, mientras que el resto del modelo se cuantiza, lo que da un repositorio de 46,1 GB en disco y unos 42,9 GB de pesos efectivos, pensados para máquinas con 64 GB o más de memoria unificada.

Su relevancia actual radica en que ofrece un modelo de razonamiento y agentes de código con capacidades multimodales ejecutable en local sobre hardware Apple, sin necesidad de `trust_remote_code` gracias a que incluye el tokenizador estándar de Hugging Face con plantilla de chat Jinja. El modelo base fue entrenado de forma nativa sobre diez contratos de arneses de agentes de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo Qwen4 (`qwen4_moe`), multimodal texto-imagen |
| Parametros totales | 35B (segun la denominacion del modelo; recuento no verificado) |
| Parametros activos | 3B (segun la denominacion A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit afin con `group_size=64` (router MoE y codificador visual en BF16) |
| Idiomas soportados | Ingles, serbio, croata, bosnio, bulgaro, macedonio, esloveno |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos basada en Qwen4 (`qwen4_moe`), con 35B parámetros totales y 3B activos según su denominación, y capacidad de procesar entradas de texto e imagen, lo que lo sitúa en la categoría `image-text-to-text`. Incluye un router MoE y un codificador visual que, en esta cuantización, permanecen en BF16 para evitar degradación en el enrutado y en la representación visual.

El modelo base se entrenó de forma nativa sobre diez contratos de arneses de agentes de programación (*coding-agent harness contracts*), lo que sugiere un ajuste específico para entornos de agentes de código reales. La model card no proporciona el número de tokens de entrenamiento, la composición del dataset ni si se usaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa en esta variante; las versiones FP8 y GGUF del modelo base sí incorporan MTP-3 integrado para vLLM, SGLang, llama.cpp y Ollama.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (`reasoning_effort`, por defecto en `high`, y opción de desactivar el pensamiento con `enable_thinking: false`).
- Capacidades multimodales de imagen a texto: descripción y análisis de imágenes mediante `mlx-vlm`.
- Programación y agentes de codificación: entrenado sobre contratos de arneses de agentes.
- Soporte multilingüe centrado en inglés y lenguas balcánicas (serbio, croata, bosnio, búlgaro, macedonio, esloveno).
- Conversación multi-turno mediante plantilla de chat Jinja estándar.
- No se especifica soporte de tool calling ni function calling en la información disponible.
- No se menciona soporte de audio.

## Casos de uso

- Asistentes de programación en local sobre Mac: el modelo puede integrarse en flujos de agentes de código en Apple Silicon gracias a su entrenamiento en arneses de agentes de programación y su ejecución mediante `mlx-lm` o `mlx-vlm`.
- Análisis de imágenes en escritorio: descripción y razonamiento sobre fotografías o capturas usando `mlx_vlm.generate` con entrada `--image`, sin salir del entorno local.
- Aplicaciones multilingües para los Balcanes: generación y comprensión de texto en serbio, croata, bosnio, búlgaro, macedonio y esloveno, útil para productos regionales.
- Razonamiento matemático orientado a la resolución de problemas: la model card incluye un ejemplo de cálculo de números primos, lo que sugiere uso en tareas de razonamiento paso a paso.
- Prototipado de agentes en estaciones de trabajo Apple: el modo de pensamiento ajustable permite equilibrar latencia y profundidad según la tarea.
- Evaluación y experimentación de modelos MoE multimodales en investigación: el formato MLX permite probar cuantizaciones de 4, 6 y 8 bits sobre el mismo modelo base para estudiar el efecto de la cuantización.
- Atención al cliente multilingüe en la región: conversaciones multi-turno con plantilla de chat estándar en los idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las tablas completas de benchmarks, la velocidad de inferencia, muestras de escritura balcánica y la metodología de juez LLM se encuentran en la página del modelo base Kvark-Sparkle-2.2-35B-A3B. Tampoco se proporcionan datos de latencia o throughput para esta cuantización.

## Requisitos de hardware

- VRAM/memoria unificada: 42,9 GB en disco según la model card; se recomienda un equipo con 64 GB o más de memoria unificada, con un pico aproximado de 47 GB.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 64 GB o superior (por ejemplo, configuraciones de Mac Studio o MacBook Pro de gama alta). No está pensado para GPU NVIDIA, ya que usa la librería MLX.
- ¿Cabe en GPU de consumo? No en GPU NVIDIA de consumo; en Apple Silicon requiere al menos 64 GB de memoria unificada.
- Opciones de despliegue: `mlx-vlm` (recomendado para entradas de imagen) y `mlx-lm` (requiere una rama concreta del repositorio, PR 2141, según la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.2-35B-A3B-MLX-6bit | 35B totales / 3B activos (no verificado) | no disponible | MLX 6-bit safetensors | Apache 2.0 | Hugging Face |
| Kvark-Sparkle-2.2-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Kvark-Sparkle-2.2-35B-A3B-FP8 | 35B totales / 3B activos | no disponible | FP8 con MTP-3 (vLLM, SGLang) | Apache 2.0 | Hugging Face |
| Kvark-Sparkle-2.2-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF dinámico 3.5 con MTP-3 (llama.cpp, Ollama) | Apache 2.0 | Hugging Face |
| Kvark-Sparkle-2.2-35B-A3B-MLX-4bit / 8bit | 35B totales / 3B activos | no disponible | MLX 4-bit / 8-bit | Apache 2.0 | Hugging Face |

No se disponen de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización de 6 bits con `group_size=64` puede introducir pérdida de precisión respecto al modelo base en BF16, aunque router y codificador visual permanecen en BF16.
- Requiere hardware Apple Silicon con 64 GB o más de memoria unificada; no es desplegable en GPU NVIDIA de consumo con las herramientas indicadas.
- La model card no detalla el contexto máximo, sesgos conocidos, riesgo de alucinación ni limitaciones por idioma más allá de los siete idiomas listados.
- La versión `mlx-lm` requiere una rama específica del repositorio (PR 2141), lo que puede afectar a la estabilidad en producción.
- Licencia Apache 2.0: permite uso comercial con las condiciones de la licencia (atribución, avisos de cambios y patentes).
- El número de descargas y likes es 0 en el momento de la consulta, lo que indica un modelo recién publicado y sin validación comunitaria extendida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-6bit
- Modelo base (BF16, benchmarks y metodología): https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B
- Variante FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-GGUF
- Variante MLX 4-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-MLX-8bit
- Repositorio mlx-lm (rama PR 2141 citada en la model card): https://github.com/ml-explore/mlx-lm/tree/refs/pull/2141/head
