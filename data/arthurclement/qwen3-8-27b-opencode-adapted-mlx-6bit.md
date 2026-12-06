# arthurclement/Qwen3.8-27B-opencode-adapted-mlx-6bit

## Resumen

Qwen3.8-27B-opencode-adapted-mlx-6bit es un empaquetado para Apple Silicon del modelo Qwen/Qwen3.8-27B, al que se le ha fusionado un adaptador LoRA entrenado por harness-hub mediante aprendizaje por refuerzo (GRPO) dentro del arnés de agente OpenCode. El resultado es un modelo denso de 27.356.728.560 parámetros (arquitectura híbrida Gated DeltaNet / atención, con torre de visión) orientado a tareas de codificación agéntica: éxito de tarea más alto, menos llamadas a herramientas y respuestas más cortas. El autor de este repositorio, arthurclement, se limita a recomponer el trabajo de harness-hub en formato MLX cuantizado a 6 bits para ejecución local en Mac.

La relevancia del modelo está en dos frentes. Por un lado, demuestra el patrón de "harness adapters": ajustar un modelo base con RL dentro del entorno de agente real que se va a usar, en lugar de optimizar benchmarks sintéticos. Por otro, el empaquetado MLX 6-bit (afín, grupo de 64) reduce el peso en disco a unos 21 GB y el consumo de memoria a unos 25,7 GB en carga, con decodificación especulativa mediante cabeza MTP y un drafter DFlash2 del catálogo Kapitsa, lo que permite alcanzar 60-100 tok/s en sesiones reales de OpenCode sobre un MacBook Pro M5 Max.

El modelo mantiene la ventana de contexto de 256K tokens del base y conserva la torre de visión sin cambios, aunque el adaptador se evaluó solo en texto. La licencia es Apache-2.0. Es importante señalar que este repositorio no ha sido reevaluado por el autor en los benchmarks originales: la fusión del LoRA y la cuantización a 6 bits pueden alterar los resultados reportados por harness-hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido Gated DeltaNet / atención, con torre de visión (qwen3_5) |
| Parametros totales | 27.356.728.560 (27B densos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | MLX afín 6 bits, group size 64 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `mtp.safetensors` y `mtplx_runtime.json` para decodificación especulativa en Kapitsa |
| Modelo base | Qwen/Qwen3.8-27B |
| Adaptador | harness-hub/Qwen3.8-27B-opencode-adapted (LoRA r=32, alpha=64, todas las proyecciones lineales del LM) |
| Tamano en disco | ~21 GB (repo total 44,9 GB) |
| Memoria en carga | ~25,7 GB (Kapitsa), +~0,9 GB tras la primera imagen |
| Tensores | 2.180 (333 en la torre de visión) |
| Libreria | mlx / mlx-vlm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parámetros con una arquitectura híbrida que combina capas Gated DeltaNet con capas de atención clásica, e incorpora una torre de visión para entrada image-text-to-text. Sobre los pesos BF16 se fusionó un LoRA (r=32, alpha=64, aplicado a todas las proyecciones lineales del modelo de lenguaje) mediante la fórmula W' = W + (alpha/r)·B·A, calculada en float32 y por shards con MLX. La torre de visión y el resto de pesos se copiaron sin cambios desde el modelo base.

El adaptador fue entrenado por harness-hub con aprendizaje por refuerzo GRPO dentro del arnés de agente OpenCode, con el objetivo explícito de mejorar la tasa de éxito en tareas de codificación agéntica, reducir el número de llamadas a herramientas y acortar las respuestas. El adaptador se entrenó y evaluó con el modo de razonamiento desactivado (`enable_thinking: false`), condición que debe replicarse en producción. Tras la fusión, el autor cuantizó con `mlx_vlm.convert -q --q-bits 6 --q-group-size 64` (afín), manteniendo la torre de visión, y añadió la cabeza MTP y el runtime `mtplx_runtime.json` procedentes del catálogo Kapitsa del Qwen3.8-27B 6-bit para habilitar decodificación especulativa. La cabeza MTP no fue reentrenada con el adaptador.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Codificación agéntica: resolución de bugs en repositorios, hacer pasar tests, trabajo en terminal.
- Llamada a herramientas (tool calling / function calling) optimizada dentro de OpenCode: menos llamadas y menos bucles.
- Razonamiento multi-paso dentro de un arnés de agente.
- Entrada multimodal image-text-to-text: la torre de visión se conserva intacta desde el base (el adaptador se evaluó solo en texto).
- Decodificación especulativa con cabeza MTP y drafter DFlash2 (solo en Kapitsa).
- Modo de razonamiento configurable (etiquetas think), aunque el adaptador está pensado para usarse con razonamiento desactivado.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Reparación automática de bugs en repositorios: el modelo se integra en OpenCode apuntando a un servidor OpenAI-compatible local y ejecuta ciclos de lectura de código, edición y ejecución de tests hasta que pasan, aprovechando el ajuste RL específico para este flujo.
- Generación de infraestructura como código: Dockerfiles multi-stage, módulos Terraform y scripts de despliegue, con respuestas más cortas y menos iteraciones que el modelo base.
- Automatización de tareas de terminal: el agente puede encadenar comandos y verificar resultados dentro de sesiones de 25-62K tokens de contexto, donde el modelo mantiene 60-100 tok/s.
- Asistente de codificación local en Apple Silicon: con ~25,7 GB de memoria en carga cabe en un Mac de 64 GB, lo que permite trabajar sin enviar código a la nube.
- Análisis de capturas de pantalla y diagramas: la torre de visión permite describir screenshots o extraer información de imágenes en formato OpenAI (`image_url` con base64), útil para depurar interfaces o revisar logs visuales.
- Evaluación de pipelines CI/CD asistidos por agente: el soporte de tool calling y la reducción de llamadas a herramientas lo hacen adecuado para integrarse en flujos de revisión automática de pull requests.
- Prototipado de agentes de codificación con decodificación especulativa: sirve como banco de pruebas para medir el impacto de MTP y DFlash2 en latencia y tokens aceptados por paso en hardware de consumo.

## Benchmarks y rendimiento

Resultados reportados por harness-hub para el adaptador original (BF16, OpenCode 2.2.7, razonamiento desactivado, pass@1). Este repositorio no ha sido reevaluado en esos benchmarks:

| Benchmark | Base | Adaptador |
|---|---|---|
| SWE-bench Pro (51 tareas difíciles) | 35,3% | 51,0% |

Rendimiento medido por el autor del repositorio en MacBook Pro M5 Max (GPU de 40 núcleos, 64 GB, Kapitsa 0.2.40), con 4 prompts de codificación/DevOps, 3 ejecuciones cada uno, temperatura 0, hasta 300 tokens de salida, razonamiento desactivado, MTP + DFlash2:

| Build | tok/s (media) | Tokens aceptados por paso |
|---|---|---|
| Conversión solo texto (`mlx_lm`) | 91,9 | 5,13 |
| Este repo (`mlx_vlm`, con visión) | 91,2 | 5,09 |

Decodificación especulativa con un prompt corto (~280 tokens de salida):

| Decodificación | tok/s | Tokens aceptados por paso |
|---|---|---|
| Plana | ~21 | 1 |
| Cabeza MTP | 63 | 3,7 |
| MTP + DFlash2 (catálogo) | 80 | 4,2 |

En sesiones reales de OpenCode (25-62K tokens de contexto, mayoritariamente tool calls): 60-100 tok/s y 4-5 tokens por paso. El procesamiento de prompt en fallos de caché ronda los 400-560 tok/s y es la principal fuente de latencia en sesiones largas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~25,7 GB en carga con Kapitsa, más ~0,9 GB tras enviar la primera imagen. En disco, ~21 GB.
- Hardware objetivo: Apple Silicon con memoria unificada. El autor reporta pruebas en MacBook Pro M5 Max (40 núcleos de GPU, 64 GB).
- En un Mac de 64 GB se esperan avisos de presión de memoria por encima de ~50K tokens de contexto si hay otras aplicaciones abiertas.
- No está pensado para GPU NVIDIA: el formato es MLX, no GGUF ni safetensors estándar de PyTorch, por lo que vLLM, TGI o llama.cpp no son opciones directas.
- Despliegue recomendado: Kapitsa (`kapitsa serve`), con soporte de MTP y DFlash2 para decodificación especulativa.
- Alternativas de despliegue: `mlx_vlm.generate` (con visión) y `mlx_lm.generate` (solo texto). Cualquier servidor OpenAI-compatible que use MLX puede servir el modelo, pasando `"chat_template_kwargs": {"enable_thinking": false}`.
- Throughput estimado: 91 tok/s en generación corta con MTP + DFlash2; 60-100 tok/s en sesiones reales de OpenCode.
- Nota térmica: ejecuciones sostenidas calientan el equipo y pueden costar ~8% de rendimiento tras unos minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (Qwen3.8-27B opencode-adapted MLX 6-bit) | 27B densos | 256K | Apache-2.0 | MLX safetensors 6-bit | Adaptado con GRPO a OpenCode; visión incluida; 51,0% en SWE-bench Pro según harness-hub |
| Qwen/Qwen3.8-27B (base) | 27B densos | 256K | Apache-2.0 | safetensors BF16 | Sin adaptación agéntica; 35,3% en SWE-bench Pro |
| harness-hub/Qwen3.8-27B-opencode-adapted | 27B densos | 256K | Apache-2.0 | safetensors BF16 | Adaptador original sin cuantizar; referencia de los benchmarks reportados |
| Qwen3.8-27B 6-bit del catálogo Kapitsa | 27B densos | 256K | Apache-2.0 | MLX safetensors 6-bit | Mismo base cuantizado, sin adaptador; fuente de la cabeza MTP y del drafter DFlash2 |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la información proporcionada para una comparación cruzada.

## Limitaciones y advertencias

- Este repositorio no ha sido reevaluado en los benchmarks de harness-hub: la fusión del LoRA y la cuantización a 6 bits pueden alterar los resultados reportados (51,0% en SWE-bench Pro corresponde al adaptador BF16 original).
- El adaptador se entrenó y evaluó con razonamiento desactivado. Usarlo con el modo de razonamiento activado supone salirse de las condiciones medidas.
- La cabeza MTP incluida no fue reentrenada con el adaptador; se copió del catálogo Kapitsa del modelo base.
- La torre de visión se conserva sin cambios y el adaptador se evaluó solo en texto: no hay garantía de mejora en tareas multimodales.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está verificado.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen3.8-27B, no documentados en esta ficha.
- En Macs de 64 GB, contextos por encima de ~50K tokens con otras aplicaciones abiertas provocan presión de memoria.
- El calentamiento sostenido del portátil puede reducir el rendimiento ~8% tras unos minutos, lo que sesga comparativas si no se alterna el orden de ejecución.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador original por separado.
- El drafter DFlash2 no está incluido en este repositorio: debe obtenerse del catálogo Kapitsa (`kapitsa pull 27b`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arthurclement/Qwen3.8-27B-opencode-adapted-mlx-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Blog de harness-hub sobre adaptadores: https://huggingface.co/blog/harness-adapters-at-scale
- OpenCode: https://opencode.ai
- Kapitsa (runtime MLX con decodificación especulativa): https://github.com/nace-ai/kapitsa
