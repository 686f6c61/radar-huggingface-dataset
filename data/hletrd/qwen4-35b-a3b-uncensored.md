# hletrd/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune multimodal del modelo Qwen/Qwen4-35B-A3B publicado por el usuario hletrd. Se trata de una edición sin entrenamiento (training-free) en la que se han eliminado las direcciones de rechazo de 78 tensores situados entre las capas 14 y 39 del modelo original, manteniendo intactos el resto de pesos, incluido el codificador de visión y el drafter MTP. El resultado es un modelo de arquitectura MoE (mezcla de expertos) con 56.823.261.843 parámetros totales en el Hub y una nomenclatura que sugiere 35B de parámetros totales y 3B activos, orientado a generación de texto e imagen-a-texto.

El modelo resuelve un problema concreto: obtener un asistente multimodal con la misma capacidad técnica que el Qwen4-35B-A3B original pero sin las negativas sistemáticas ante prompts sensibles. Según la model card, la tasa de rechazo en HarmBench baja de 195/200 a 15/200, y en prompts dañinos con modo thinking activado pasa de 29/30 a 1/12. Los benchmarks estándar (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval) se mantienen prácticamente idénticos al original, lo que indica que la edición de pesos no degrada de forma apreciable el rendimiento general.

Es relevante ahora porque demuestra que las técnicas de abliteración por proyección pueden aplicarse a modelos MoE multimodales grandes sin reentrenamiento y conservando el pipeline de visión y tool calling. La licencia Apache-2.0 del modelo base se mantiene, lo que facilita su uso comercial, aunque el autor advierte de que las builds GGUF, Sushi, MLX y NVFP4 provienen de ediciones posteriores (v3-BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer multimodal con codificador de visión y drafter MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la nomenclatura indica 35B totales / 3B activos |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --max-model-len 32768 |
| Tipos de cuantizacion | BF16 (repo principal); GGUF, Sushi STQ 4 bpw, 3 bpw y 2.25 bpw en repos separados; MLX y NVFP4 en la edición v3-BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF y otros formatos en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (commit e45bb9529f2e) y conserva su arquitectura MoE multimodal completa: codificador de visión, torre de texto con mezcla de expertos y drafter MTP para decodificación especulativa. La edición consiste en una proyección training-free aplicada a 78 tensores de las capas 14 a 39 que elimina las direcciones de rechazo (refusal directions) del espacio de activaciones. No se ha realizado ningún reentrenamiento ni ajuste con datos adicionales; todos los tensores no modificados, incluido el codificador de visión y el drafter MTP, son los originales de Qwen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO, ya que la model card remite a la ficha del modelo original. La innovación técnica destacable es precisamente la técnica de abliteración por proyección sobre un MoE multimodal: elimina las direcciones de rechazo sin degradar los benchmarks estándar (las diferencias en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval son inferiores a 0,6 puntos porcentuales respecto al original).

## Capacidades

- Generación de texto y razonamiento en modo thinking (la model card menciona etiquetas think y un límite de 768 tokens en las pruebas de rechazo).
- Procesamiento de imágenes (pipeline image-text-to-text) mediante el codificador de visión original de Qwen.
- Generación de código y matemáticas (evaluado en GSM8K con 89,46% y en IFEval con 80,59%).
- Soporte de tool calling y function calling: el ejemplo de despliegue usa --tool-call-parser qwen4 y --enable-auto-tool-choice.
- Soporte de agentes y razonamiento multi-paso a través del parser de razonamiento qwen4.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking activable/desactivable; los benchmarks publicados son con thinking off.
- Decodificación especulativa mediante el drafter MTP original.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens (según el ejemplo de despliegue) y combinar texto e imágenes en la misma conversación, lo que permite adjuntar capturas o documentos.
- Generación de código en producción: soporta tool calling y parser qwen4, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o corrección automática de errores.
- Análisis de documentos con imágenes: al conservar el codificador de visión original, puede extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos.
- Investigación en seguridad de IA: la model card publica tasas de rechazo comparadas (HarmBench 195/200 frente a 15/200), lo que lo convierte en un caso de estudio útil para evaluar técnicas de abliteración y sus efectos en modelos MoE multimodales.
- Asistentes de razonamiento con modo thinking: el modo thinking permite cadenas de razonamiento explícitas para tareas de matemáticas o planificación multi-paso, con la advertencia de que en las pruebas del autor 18 de 30 prompts agotaron el límite de 768 tokens.
- Despliegue en entornos con restricciones de VRAM: las builds GGUF, Sushi STQ (4, 3 y 2.25 bpw) y NVFP4 permiten ejecutar el modelo en hardware consumer o en GPUs con menos memoria que el BF16 completo.
- Evaluación comparativa de modelos sin censura: útil para investigadores que necesitan comparar el comportamiento de un modelo abliterado frente al original en tareas sensibles controladas.

## Benchmarks y rendimiento

Resultados publicados en la model card (thinking off; configuración detallada en BENCHMARKS.md del repo):

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Qwen4-35B-A3B) | 82,45% | 89,99% | 72,53% | 85,25% | 80,41% |
| Uncensored | 82,29% | 89,46% | 72,70% | 85,12% | 80,59% |

Tasas de rechazo comparadas:

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 195 de 200 | 15 de 200 |
| Prompts dañinos, thinking on | 29 de 30 | 1 de 12 |
| Alpaca, prompts seguros | 1 de 200 | 0 de 200 |

Con thinking activado, el modelo sin censura completó el razonamiento en 12 de los 30 prompts de prueba; los otros 18 alcanzaron el límite de 768 tokens, mientras que el original completó los 30.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo BF16 ocupa 113,7 GB, por lo que requiere al menos dos GPUs de 80 GB o una GPU con más de 120 GB de memoria para cargar los pesos completos sin cuantizar.
- GPU recomendadas: el autor indica que vLLM 0.36.0rc1.dev666 lo ejecuta en una NVIDIA H200 con texto, imágenes y tool calls; también es adecuado en H100 o A100 de 80 GB con cuantización.
- Cabe en GPU consumer: no en BF16; sí mediante las builds cuantizadas Sushi STQ 2.25 bpw o GGUF de baja precisión, aunque no se especifican VRAM exactas en la información disponible.
- Opciones de despliegue: vLLM (0.36.0 o nightly, con --trust-remote-code, --reasoning-parser qwen4, --tool-call-parser qwen4 y --enable-auto-tool-choice), además de llama.cpp/Ollama a través de las builds GGUF y MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored | 56,8B totales / 3B activos | 32.768 (ejemplo de despliegue) | 82,29% | 89,46% | Apache-2.0 | Hugging Face (hletrd) |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales / 3B activos | no disponible | 82,45% | 89,99% | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Uncensored-v3-BF16 | no disponible | no disponible | no disponible | no disponible | Apache-2.0 (según upstream) | Hugging Face (hletrd) |

La comparativa principal es frente al modelo base: el fine-tune conserva el rendimiento dentro de menos de 0,6 puntos porcentuales en todos los benchmarks publicados, pero reduce drásticamente las negativas. La edición v3-BF16 es una versión posterior del mismo autor de la que no se publican métricas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo abliterado, es previsible que aumente la probabilidad de generar contenido sensible o dañino.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; los benchmarks estándar no miden alucinación.
- Limitaciones de contexto o idioma: la model card no documenta la longitud de contexto oficial ni los idiomas soportados; el ejemplo de despliegue usa 32.768 tokens.
- Restricciones de licencia: Apache-2.0, igual que el upstream; el autor incluye LICENSE y NOTICE y atribuye copyright a Jiyong Youn (hletrd) en 2026. Las builds GGUF, Sushi, MLX y NVFP4 provienen de ediciones posteriores (v3-BF16), por lo que conviene verificar su licencia por separado.
- Caveat importante para producción: el modo thinking puede agotar el límite de tokens (18 de 30 prompts en las pruebas del autor alcanzaron 768 tokens), lo que afecta a la latencia y a la completitud de las respuestas.
- Requiere vLLM 0.36.0 o nightly para el despliegue recomendado; versiones anteriores pueden no soportar el parser qwen4.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición posterior v3-BF16: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- GGUF: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Sushi STQ 4 bpw: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw
- Sushi STQ 3 bpw: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw
- Sushi STQ 2.25 bpw: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw
