# Apokdagod/Qwen3-30B-A3B-Gemini-Pro-High-Reasoning-2507-ABLITERATED-UNCENSORED

## Resumen

Qwen3-30B-A3B-Gemini-Pro-High-Reasoning-2507-ABLITERATED-UNCENSORED es un fine-tune de tipo destilación de razonamiento sobre el modelo abliterado Huihui-Qwen3-30B-A3B-Thinking-2507-abliterated, publicado por el usuario Apokdagod. El objetivo declarado es combinar la arquitectura MoE de Qwen3-30B-A3B (128 expertos, 3B parámetros activos de 30B totales, 256k de contexto) con trazas de razonamiento más compactas y de estilo Gemini, obtenidas a partir del dataset TeichAI/gemini-3-pro-preview-high-reasoning-250x. El ajuste se realizó con Unsloth sobre hardware local.

El modelo se presenta como una variante "uncensored" y "abliterated": se parte de una versión a la que se han eliminado direcciones de rechazo y se aplica un post-entrenamiento específico para reparar posibles degradaciones introducidas por la abliteración y añadir el nuevo patrón de razonamiento. La model card afirma que los bloques de razonamiento son más cortos (4-10 párrafos de media) y que las capacidades de matemáticas y ciencias se mantienen intactas, aunque no se aportan evaluaciones formales que lo respalden.

Su relevancia es limitada y experimental: se trata de un modelo con 0 descargas y 0 likes en el momento de la consulta, sin paper ni evaluación independiente, y con benchmarks propios muy parciales (tareas de sentido común, sin MMLU, HumanEval ni GSM8K). Resulta útil como caso de estudio de fine-tuning MoE con Unsloth y de los efectos de la abliteración, no como modelo recomendado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 128 expertos, 8 activos por defecto |
| Parametros totales | 30.532.122.624 (~30,5B) |
| Parametros activos | ~3B (8 de 128 expertos) |
| Longitud de contexto | 256k tokens (según model card) |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-30B-A3B en su variante "Thinking-2507": un transformer de mezcla de expertos con 128 expertos y 8 activos por token, lo que da ~3B parámetros activos sobre ~30,5B totales. Esa relación de activación permite inferencia a velocidad de un modelo de ~3B con capacidad efectiva mayor, y posibilita despliegue en GPU, CPU o reparto entre ambos, según indica la model card.

El entrenamiento parte de huihui-ai/Huihui-Qwen3-30B-A3B-Thinking-2507-abliterated, un modelo al que se le han suprimido direcciones de rechazo (abliteration). Sobre esa base se aplica un fine-tune de destilación de razonamiento con Unsloth usando el dataset TeichAI/gemini-3-pro-preview-high-reasoning-250x, orientado a reproducir trazas de razonamiento de estilo Gemini 3 Pro. El autor describe el proceso como "specialized post tuning" tras la abliteración, con el doble propósito de introducir el nuevo patrón de razonamiento y reparar artefactos de la abliteración. No se documentan número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" con bloques de razonamiento más cortos que el Qwen3 original (4-10 párrafos de media según el autor).
- Razonamiento matemático y científico: la model card afirma que estas capacidades se mantienen intactas, sin evaluación formal que lo confirme.
- Conversación multi-turno con ventana de hasta 256k tokens.
- Respuestas sin filtros de rechazo (variante uncensored/abliterated).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Estudio de abliteración y post-entrenamiento: el modelo permite analizar cómo un fine-tune de razonamiento sobre una base abliterada afecta a tareas de sentido común y a la longitud de las trazas de razonamiento, comparando con el modelo base Huihui y con Qwen3-30B-A3B original.
- Experimentación con destilación de razonamiento: sirve para reproducir y evaluar pipelines de destilación de trazas de estilo Gemini sobre arquitecturas MoE usando Unsloth.
- Investigación sobre seguridad y filtros de contenido: al ser una variante uncensored, es útil para estudiar el comportamiento de modelos sin mecanismos de rechazo y para calibrar clasificadores de contenido.
- Prototipado de asistentes conversacionales en inglés con contexto largo: la ventana de 256k permite procesar documentos extensos en pruebas de concepto donde no se requiera garantía de producción.
- Despliegue en entornos con recursos limitados: al activar solo ~3B parámetros, puede ejecutarse en GPU de consumo o en CPU para pruebas de razonamiento a baja escala.
- Evaluación comparativa de cuantizaciones MoE: el repo en safetensors permite generar cuantizaciones propias (GGUF, AWQ, GPTQ) y medir degradación de rendimiento en tareas de sentido común.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card, en tareas de sentido común (no hay MMLU, HumanEval ni GSM8K):

| Modelo | ARC-Challenge | ARC-Easy | BoolQ | HellaSwag | OpenBookQA | PIQA | Winogrande |
|---|---|---|---|---|---|---|---|
| Este modelo | 0.422 | 0.474 | 0.761 | 0.687 | 0.382 | 0.783 | 0.647 |
| Huihui-Qwen3-30B-A3B-Thinking-2507-abliterated | 0.387 | 0.436 | 0.628 | 0.616 | 0.400 | 0.763 | 0.639 |
| Qwen3-30B-A3B (normal) | 0.410 | 0.444 | 0.691 | 0.635 | 0.390 | 0.769 | 0.650 |

Según estos datos, el modelo mejora al base abliterado en 6 de 7 tareas y al Qwen3 original en 5 de 7, con una caída en OpenBookQA (0.382 frente a 0.400 y 0.390). No se especifica el método de evaluación (few-shot, prompt, framework), por lo que los números deben tomarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: ~61 GB de pesos (el repo ocupa 61,1 GB), por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) o reparto entre varias GPU.
- Con cuantización de 8 bits: ~30-32 GB de VRAM (cabe en una A100 40GB o en dos RTX 4090 de 24 GB).
- Con cuantización de 4 bits: ~15-17 GB de VRAM, por lo que cabe en una RTX 4090, RTX 3090 o similar de 24 GB.
- En CPU: viable con cuantización 4 bits (Q4_K_M en llama.cpp) y RAM suficiente (~20 GB); velocidad reducida pero funcional según la model card.
- Opciones de despliegue: transformers (formato nativo safetensors); vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura qwen3_moe, aunque no se publican recetas específicas para este fine-tune.
- Latencia y throughput: no disponibles. Al activar ~3B parámetros, se espera throughput de un modelo de ~3B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media de las 7 tareas de la model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 30,5B totales / ~3B activos | 256k | ~0.594 | Apache 2.0 | Hugging Face (0 descargas) |
| Huihui-Qwen3-30B-A3B-Thinking-2507-abliterated | 30,5B / ~3B activos | 256k (heredado) | ~0.553 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B | 30,5B / ~3B activos | 128k (versión base) | ~0.570 | Apache 2.0 | Hugging Face |

La comparativa se limita a los tres modelos evaluados en la propia model card; no hay datos frente a otros MoE de tamaño similar (por ejemplo, Mixtral o DeepSeek) ni frente a modelos densos de ~30B.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro sin filtros, lo que lo hace inadecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación: no hay evaluación de factualidad ni de tasas de alucinación; el fine-tune de razonamiento sobre trazas sintéticas puede reforzar razonamientos plausibles pero incorrectos.
- Idiomas: solo inglés según los metadatos; el rendimiento en castellano no está evaluado y probablemente sea degradado.
- Evaluación muy limitada: los benchmarks publicados cubren solo tareas de sentido común, sin MMLU, HumanEval, GSM8K ni evaluaciones de seguridad; no hay validación independiente.
- Método de evaluación no documentado: no se indica few-shot, prompt ni framework, lo que impide comparar con rigor frente a otros modelos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base abliterado y el dataset de destilación pueden tener condiciones adicionales no detalladas en la model card.
- Madurez: 0 descargas y 0 likes, creado y actualizado el mismo día, sin historial de mantenimiento; no es un modelo recomendado para producción.
- El contexto de 256k se declara en la model card pero no se aporta evidencia de que el fine-tune preserve el rendimiento en ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Apokdagod/Qwen3-30B-A3B-Gemini-Pro-High-Reasoning-2507-ABLITERATED-UNCENSORED
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-30B-A3B-Thinking-2507-abliterated
- Dataset de destilación: https://huggingface.co/datasets/TeichAI/gemini-3-pro-preview-high-reasoning-250x
- Unsloth (herramienta de fine-tuning): https://github.com/unslothai/unsloth
- No se han encontrado paper, blog, repositorio ni demo adicionales en la información disponible.
