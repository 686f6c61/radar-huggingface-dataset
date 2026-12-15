# arthurclement/Qwen3.8-27B-opencode-adapted-mlx-6bit

## Resumen

Qwen3.8-27B-opencode-adapted-mlx-6bit es una conversión a MLX de un modelo Qwen3.8-27B de 27B parámetros (denso, con arquitectura híbrida Gated DeltaNet / attention) al que se ha fusionado un adaptador LoRA entrenado por harness-hub con refuerzo (GRPO) dentro del harness de agente OpenCode. El resultado es un modelo orientado a tareas de codificación agéntica, con soporte de tool calling y visión, empaquetado en formato MLX affine de 6 bits para ejecución en Apple Silicon.

El repositorio lo publica el usuario arthurclement y no entrena nada nuevo: fusiona el adaptador en los pesos base y cuantiza con `mlx_vlm.convert`, conservando la torre de visión del modelo original. La relevancia actual radica en que permite ejecutar localmente en un Mac un agente de programación con 256K tokens de contexto y decodificación especulativa (MTP + DFlash2 vía Kapitsa), con un rendimiento medido de unos 91 tok/s en un MacBook Pro M5 Max.

El adaptador original reporta una mejora de 35,3% a 51,0% en SWE-bench Pro (51 tareas difíciles) frente al modelo base, aunque el autor de esta conversión advierte explícitamente de que no ha re-evaluado el modelo tras la fusión y la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet / attention, denso, con torre de visión |
| Parametros totales | 27B (según model card; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | MLX affine 6-bit, group size 64 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), más `mtp.safetensors` y `mtplx_runtime.json` para Kapitsa |

Datos adicionales de despliegue: tamaño en disco de ~21 GB, memoria cargado de ~25,7 GB en Kapitsa (más ~0,9 GB tras enviar la primera imagen). El repo ocupa 44,9 GB en total.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que combina capas Gated DeltaNet con capas de attention clásica, e incluye una torre de visión que se conserva intacta en esta conversión. Sobre los pesos BF16 del base se fusionó un LoRA de rango 32 y alpha 64 aplicado a todas las proyecciones lineales del modelo de lenguaje, calculado en float32 y por shards con MLX (`W' = W + (alpha / r) · B·A`). Posteriormente se cuantizó con `mlx_vlm.convert -q --q-bits 6 --q-group-size 64` en modo affine, lo que mantiene la torre de visión (a diferencia de `mlx_lm.convert`, que produciría un modelo solo de texto).

El adaptador fue entrenado por harness-hub con aprendizaje por refuerzo (GRPO) dentro del harness OpenCode, con el objetivo de mejorar la tasa de éxito en tareas, reducir el número de llamadas a herramientas y acortar las respuestas. El proceso de conversión descarta la cabeza MTP original; para decodificación especulativa con Kapitsa se copiaron `mtp.safetensors` y `mtplx_runtime.json` del catálogo Qwen3.8-27B 6-bit de Kapitsa. Esa cabeza MTP no fue reentrenada con el adaptador. Se verificó que el layout de pesos coincide con el del catálogo de Kapitsa (2.180 tensores, 333 en la torre de visión) y que `lm_head` y `embed_tokens` están cuantizados.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo thinking desactivable mediante `enable_thinking: false`.
- Codificación agéntica: edición de repositorios, corrección de bugs, ejecución de tests y trabajo en terminal dentro de OpenCode.
- Tool calling / function calling, con reducción del número de llamadas y de bucles respecto al modelo base según el adaptador original.
- Razonamiento multi-paso y uso de agentes en sesiones largas (hasta 256K tokens de contexto).
- Entrada de imagen (image-text-to-text) mediante la torre de visión heredada del base; el adaptador se evaluó solo con texto.
- Decodificación especulativa compatible con Kapitsa (cabeza MTP y drafter DFlash2 del catálogo).
- Multilingüe: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Agente de programación local en macOS: ejecutar OpenCode apuntando a `http://127.0.0.1:8000/v1` con thinking desactivado permite que el modelo corrija bugs y haga pasar tests dentro de un repositorio, aprovechando el entrenamiento GRPO específico para ese harness.
- Automatización de DevOps: generación de Dockerfiles multi-stage, módulos de Terraform y scripts de depuración; el benchmark del autor usa precisamente estas cuatro categorías de prompt con resultados de ~91 tok/s.
- Asistente de terminal con tool calling: el modelo puede encadenar llamadas a herramientas en sesiones de 25–62K tokens con 60–100 tok/s y 4–5 tokens aceptados por paso, adecuado para flujos interactivos de CLI.
- Análisis de capturas de pantalla: la torre de visión permite describir o interpretar imágenes enviadas en formato OpenAI (`image_url` con base64), con un coste adicional de ~0,9 GB de memoria tras la primera imagen.
- Servidor OpenAI-compatible en red local: desplegado con Kapitsa, expone una API compatible con clientes OpenAI para integrarse en pipelines internos de CI/CD o en editores.
- Evaluación y prototipado de agentes en Apple Silicon: útil para investigadores que quieran medir el efecto de adaptadores LoRA fusionados y cuantización 6-bit sin salir de un Mac de 64 GB.
- Generación de código con contexto largo: la ventana de 256K permite incluir repositorios completos o historiales extensos, aunque en un Mac de 64 GB aparecen avisos de presión de memoria por encima de ~50K tokens con otras aplicaciones abiertas.

## Benchmarks y rendimiento

Resultados reportados por harness-hub para el adaptador original (BF16, OpenCode 2.2.7, thinking off, pass@1). No son mediciones de esta conversión:

| Benchmark | Base | Adapter |
|---|---|---|
| SWE-bench Pro (hard, 51 tareas) | 35,3% | 51,0% |

Rendimiento medido por el autor de esta conversión en MacBook Pro M5 Max (GPU de 40 núcleos, 64 GB, Kapitsa 0.2.40), con 4 prompts de codificación/DevOps, 3 ejecuciones cada uno, temperatura 0, hasta 300 tokens, thinking off y MTP + DFlash2:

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

En sesiones reales de OpenCode (25–62K tokens de contexto, mayoritariamente tool calls) se observan 60–100 tok/s con 4–5 tokens por paso. El procesamiento de prompt en fallos de caché (~400–560 tok/s) es la principal fuente de latencia en sesiones largas. En ejecuciones sostenidas en portátil se pierde ~8% de rendimiento tras unos minutos por calentamiento.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~25,7 GB cargado en Kapitsa, más ~0,9 GB tras la primera imagen; ~21 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (medido en M5 Max de 40 núcleos). No hay datos para GPUs NVIDIA/AMD porque el formato MLX es específico de Apple.
- Cabe en GPU de consumo: sí, en Macs con 64 GB; en un Mac de 64 GB aparecen avisos de presión de memoria por encima de ~50K tokens de contexto con otras aplicaciones abiertas.
- Opciones de despliegue: Kapitsa (recomendado en Apple Silicon, con DFlash2 y MTP), `mlx-vlm` para imagen+texto, `mlx-lm` para solo texto, o cualquier servidor OpenAI-compatible que acepte `chat_template_kwargs: {"enable_thinking": false}`.
- Latencia y throughput: ~91 tok/s en prompts de codificación con MTP + DFlash2; 60–100 tok/s en sesiones reales de OpenCode; ~21 tok/s en decodificación plana; ~400–560 tok/s de procesamiento de prompt en fallos de caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B opencode-adapted MLX 6-bit) | 27B denso + visión | 256K | Apache-2.0 | Hugging Face (120 descargas) | Adaptado a OpenCode, cuantizado 6-bit MLX |
| Qwen/Qwen3.8-27B (base) | 27B denso + visión | 256K | Apache-2.0 | Hugging Face | Sin adaptador de agente; SWE-bench Pro 35,3% |
| harness-hub/Qwen3.8-27B-opencode-adapted (BF16) | 27B denso + visión | 256K | Apache-2.0 | Hugging Face | Adaptador original sin cuantizar; SWE-bench Pro 51,0% |

No se dispone de datos sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el modelo no ha sido re-evaluado tras la fusión del LoRA y la cuantización 6-bit; los resultados de SWE-bench Pro corresponden al adaptador original en BF16.
- El adaptador se entrenó y evaluó con thinking desactivado (`enable_thinking: false`); activarlo implica salirse de las condiciones de evaluación.
- La cabeza MTP incluida no fue reentrenada con el adaptador; su aceptación es buena pero no está garantizada en todos los dominios.
- La torre de visión se conserva sin cambios y el adaptador se evaluó solo con texto; el rendimiento en tareas visuales tras el ajuste no está medido.
- Idioma: solo inglés declarado; no hay datos de rendimiento en castellano.
- Riesgo de alucinación: no disponible en la información proporcionada; aplican los riesgos habituales de un modelo de 27B en tareas de código.
- En Macs de 64 GB, el contexto por encima de ~50K tokens con otras aplicaciones abiertas provoca avisos de presión de memoria.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del adaptador de harness-hub y del modelo base.
- El repositorio tiene 120 descargas y 0 likes; es un empaquetado de terceros sin soporte oficial de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arthurclement/Qwen3.8-27B-opencode-adapted-mlx-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Blog de harness-hub sobre adaptadores: https://huggingface.co/blog/harness-adapters-at-scale
- OpenCode: https://opencode.ai
- Kapitsa (runtime MLX con decodificación especulativa): https://github.com/nace-ai/kapitsa
