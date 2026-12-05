# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit es una compilación cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, editada por donedynamics para eliminar los comportamientos de rechazo (ablación de la dirección de rechazo) y adaptada a Apple Silicon. Se trata de un modelo MoE con 35B parámetros totales (3B activos por token) y una ventana de contexto de 1.048.576 tokens, que conserva la torre de visión del modelo original para tareas image-text-to-text. La relevancia actual radica en que ofrece inferencia multimodal de gran contexto en hardware de consumo Apple (M3 Ultra), algo poco habitual en modelos de este tamaño, y en que documenta con detalle el proceso de cuantización mixta y la edición de rechazos.

El autor reporta que el modelo rechaza 0 de 100 prompts del conjunto harmful_behaviors, frente a aproximadamente 90 del modelo original, lo que lo sitúa en la categoría de modelos "abliterated"/"uncensored". La compilación requiere una versión parcheada de mlx-lm que soporte la arquitectura qwen4_moe, aún no fusionada en la rama principal en el momento de la publicación. El repositorio ocupa 36,6 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión |
| Parametros totales | 55.964.571.376 (≈56B según safetensors; el autor declara 35B nominales) |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4-bit mixta (4,5 bits/peso efectivos); existen builds 6-bit, 8-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4-bit mixta |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con cuatro flujos residuales combinados mediante módulos "hyper-connection mixers", una innovación que el autor identifica como el punto más sensible a la cuantización. La compilación 4-bit mantiene esos mixers en bf16, embeddings y `lm_head` en 8-bit, y el resto en 4-bit con group size 32; la torre de visión se conserva en bf16 porque cuantizarla degradaba la lectura de formas. Según la model card, la cuantización uniforme a 4-bit con group 64 (la que produce `mlx_lm.convert -q`) eleva la perplejidad de 8,913 a 11,945, mientras que la receta mixta la deja en 8,926.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La edición del autor consistió en leer las direcciones de rechazo del modelo original, buscar la intensidad de edición contra un presupuesto de deriva medido y verificar el resultado en cada precisión con el modo thinking activado y desactivado.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat tipo ChatML.
- Razonamiento con modo thinking (la plantilla razona por defecto; se desactiva con `enable_thinking=False`).
- Comprensión de imágenes (image-text-to-text): la torre de visión se mantiene y se invoca con tokens `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`.
- Capacidades multilingües: la model card menciona comprobaciones de sanidad en turco y ruso, pero no se detalla la lista de idiomas.
- Generación de código y JSON (verificado en las pruebas de sanidad del autor).
- Aritmética básica (verificado en pruebas de sanidad).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.
- Comportamiento sin rechazos ante prompts dañinos (0/100 en harmful_behaviors).

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 39,2 GB de memoria en contexto de 16K, por lo que puede ejecutarse en un Mac Studio con 64 GB o más y mantener conversaciones multi-turno sin conexión.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto puede procesar libros, expedientes o bases de código completas en una sola pasada, útil para resumen y extracción de información.
- Procesamiento de imágenes en flujo local: descripción de capturas, extracción de texto de imágenes y verificación visual (el autor valida lectura de formas y texto en una imagen sintética).
- Generación de código en entornos de desarrollo sobre Apple Silicon: integrable en scripts de mlx-lm para autocompletado y generación de fragmentos, con salida JSON verificada.
- Investigación sobre alineación y seguridad: al ser una versión con rechazos ablacionados, sirve para estudiar comportamientos del modelo sin capa de rechazo en condiciones controladas.
- Prototipado de aplicaciones multimodales sin GPU dedicada: permite validar pipelines image-text-to-text en hardware de consumo antes de migrar a servidores.
- Evaluación comparativa de cuantizaciones: los builds 4/6/8-bit y bf16 del mismo autor permiten medir el impacto de la precisión en perplejidad y velocidad sobre la misma máquina.

## Benchmarks y rendimiento

Datos medidos por el autor en Mac Studio con Apple M3 Ultra (512 GB), macOS 26.5.2 y mlx 0.32.5. Decodificación greedy de 128 tokens; perplejidad sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

El autor indica que el bf16 de esta familia tiene una perplejidad de 9,069 ± 0,154, por lo que diferencias inferiores a un error estándar son ruido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 39,2 GB de pico a 16K de contexto para el build 4-bit; el contexto completo de 1M requeriría mucha más memoria no especificada.
- Hardware medido: Apple M3 Ultra con 512 GB; se espera funcionamiento en Mac Studio y MacBook Pro con memoria unificada de 64 GB o superior para el build 4-bit.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por MLX; este build está pensado exclusivamente para Apple Silicon.
- Despliegue: `mlx-lm` parcheado (rama `qwen4-moe-vision`, PR ml-explore/mlx-lm#2141) con `tiktoken` y `xgrammar`; requiere `trust_remote_code` para el tokenizador.
- Rendimiento: 61,3 tok/s en decodificación y 2607,7 tok/s de prefill a 16K en M3 Ultra.
- No compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit | ≈56B totales / 3B activos | 1.048.576 | Sí | Apache 2.0 | MLX (Apple Silicon) |
| Qwen/Qwen4-35B-A3B (base) | ≈56B totales / 3B activos | 1.048.576 | Sí | Apache 2.0 | Múltiples formatos |
| Builds 6-bit / 8-bit / bf16 del mismo autor | ≈56B totales / 3B activos | 1.048.576 | Sí | Apache 2.0 | MLX (Apple Silicon) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazos: responde a prompts dañinos que el modelo original rechazaría; no apto para despliegue público sin filtros externos.
- La edición puede degradar la calidad en tareas sensibles; el autor solo verifica seis prompts cortos de sanidad.
- Requiere una versión parcheada de mlx-lm no fusionada; la API puede cambiar y el soporte no está garantizado.
- Exclusivo para Apple Silicon; no funciona en GPU NVIDIA ni en CPU convencional con el stack estándar.
- El modo thinking está activado por defecto y puede consumir todo el presupuesto de tokens en razonamiento si `max_tokens` es bajo.
- Perplejidad ligeramente superior a bf16 (+0,104), aunque dentro de un error estándar según el autor.
- No se documentan idiomas soportados ni sesgos conocidos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- Las mediciones provienen de una sola máquina y una sola ejecución; no constituyen un benchmark reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio de scripts y resultados: https://github.com/devrim-1283/qwen-mlx-builds
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
