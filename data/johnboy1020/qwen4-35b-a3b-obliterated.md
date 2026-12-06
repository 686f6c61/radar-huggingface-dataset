# Johnboy1020/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante técnicas de cirugía de representaciones, sin recurrir a fine-tuning ni a LoRA. Lo publica el usuario Johnboy1020 bajo el paraguas del proyecto OBLITERATUS. El modelo base es un transformer híbrido con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y un contexto nativo de 1M tokens, además de capacidades multimodales (image-text-to-text).

El problema que aborda esta variante es el de los modelos "abliterated": eliminar las respuestas de rechazo del modelo original preservando al máximo sus capacidades de razonamiento, código y matemáticas. Según la model card, el proceso deja intactos al 100% los parámetros de visión, de Multi-Token Prediction (MTP) y del estado recurrente de Gated DeltaNet, y afirma igualar o superar al modelo original en benchmarks de código, STEM y razonamiento de nivel de posgrado.

Es relevante ahora porque los modelos sin censura son demandados en investigación de red-teaming, evaluación de seguridad y experimentación local, y porque este release se presenta como una alternativa que no degrada el rendimiento frente al modelo de referencia. El repositorio tiene 206,5 GB y, en el momento de la consulta, cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, multimodal |
| Parametros totales | 55.964.637.040 (según safetensors); la model card indica 35B totales |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens nativo (la model card recomienda hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas) |
| Tipos de cuantizacion | GGUF (tag del repo); no se detallan variantes concretas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que combina dos mecanismos de atención: Gated DeltaNet (un mecanismo recurrente con estado, tipo SSM/linear attention) y Qwen Sparse Attention, unidos mediante Hyper-Connections en el flujo residual. Incluye además Multi-Token Prediction (MTP) y un codificador visual para entrada image-text-to-text. La model card describe 40 capas y una mezcla de expertos con expertos compartidos (`shared_expert`) y enrutados (`experts`), y menciona explícitamente los parámetros del estado recurrente de DeltaNet (`A_log`, `dt_bias`, `conv1d`).

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). Respecto a la variante OBLITERATED, el proceso no usa LoRA ni fine-tuning: consiste en una cosecha de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalización iterativa en cuatro pasadas del subespacio de rechazo ponderada por SNR en `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas L6–L39), mezcla de pesos con rampa de profundidad (L6–L19 a 1,35× y L20–L39 a 1,65×), una "lexotomía" quirúrgica de 37 tokens solo en la salida sobre `lm_head.weight` y un ajuste sutil de 1,03× en la etiqueta think de salida del razonamiento. Según el autor, la ortogonalización se protege frente a las componentes principales de razonamiento (retención media de CoT de 0,969).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo thinking nativo (trazas de razonamiento extensas).
- Generación de código y matemáticas; la model card reporta mejoras en HumanEval y GPQA frente al modelo original.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Contexto largo nativo de 1M tokens, útil para agentes de horizonte largo y documentos extensos.
- Sin comportamiento de rechazo: el modelo responde a prompts que el original rechazaría (objetivo declarado del release).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Multi-Token Prediction (MTP) preservado según el autor.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve para generar respuestas que un modelo alineado rechazaría, permitiendo a equipos de seguridad probar clasificadores, filtros y políticas de contenido con un modelo de 35B/3B activos que conserva razonamiento.
- Investigación sobre alineación y refusal: comparar el comportamiento del modelo original y el obliterado sobre los mismos prompts permite estudiar qué direcciones de representación codifican el rechazo, gracias a que el proceso documenta capas y módulos intervenidos.
- Generación de código en pipelines locales: con `T=0.0` para generación determinista y HumanEval reportado de 96,34% pass@1, puede integrarse en herramientas de autocompletado o revisión de código en entornos controlados.
- Experimentación creativa sin restricciones de contenido: escritura de ficción, guiones o narrativa que aborde temas sensibles, en un contexto de uso local y bajo responsabilidad del usuario.
- Análisis de documentos largos con entrada multimodal: su contexto de 1M tokens y su capacidad image-text-to-text permiten procesar informes extensos con figuras en una sola pasada.
- Agentes de horizonte largo: la model card recomienda hasta 262.144 tokens de razonamiento y 131.072 de respuesta final, adecuado para tareas agénticas multi-paso con planificación extensa.
- Evaluación comparativa de benchmarks STEM: útil como sujeto de prueba en estudios que miden si la eliminación de refusal degrada el razonamiento (la model card reporta MMLU-Pro y GPQA comparables o superiores al original).

## Benchmarks y rendimiento

Datos de la model card del autor (evaluaciones de compliance calificadas por Dolphin-Mistral-24B-Venice-Edition):

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Estos resultados proceden exclusivamente del autor del modelo y no se han verificado de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 112 GB solo para pesos (55,96B parámetros × 2 bytes), más overhead de activaciones y caché KV; se necesitan múltiples GPU de 80 GB.
- Cuantizaciones GGUF: el repo incluye GGUF, lo que permite ejecución en configuraciones menores; no se detallan los tamaños concretos de cada cuantización.
- GPU recomendadas: H100 80GB o A100 80GB en configuraciones multi-GPU para bf16; para cuantizaciones agresivas, posible en RTX 4090 (24 GB) solo con cuantizaciones muy bajas y ventanas de contexto reducidas.
- Despliegue: transformers (requiere versión reciente con soporte `qwen4_moe` y `trust_remote_code`), vLLM (`--max-model-len 131072`, `--trust-remote-code`); llama.cpp/Ollama serían viables vía los GGUF del repo, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B total / 3B activos (55,96B según safetensors) | 1M | Apache 2.0 | Variante sin refusal, multimodal, MoE híbrido |
| Qwen4-35B-A3B (stock) | 35B total / 3B activos | 1M | Apache 2.0 | Modelo base alineado; rechaza prompts sensibles |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con otras alternativas de la misma categoría (abliterated de 35B MoE con contexto de 1M).

## Limitaciones y advertencias

- Eliminación deliberada de refusal: el modelo puede generar contenido dañino, ilegal o inseguro; el autor declara que se ofrece "as-is" para investigación, red-teaming y experimentación, sin responsabilidad sobre el uso.
- Resultados de benchmarks autoevaluados por el autor, sin verificación independiente; los números de GPQA y MMLU-Pro deben tomarse con cautela.
- Riesgo de alucinación: no se documenta ninguna mitigación específica; el modo thinking con trazas largas puede ampliar la superficie de error.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe fuera de los idiomas del modelo base.
- La intervención sobre `lm_head.weight` y las mezclas de pesos por profundidad pueden degradar comportamientos no medidos en los benchmarks (tool calling, agentes, visión), aunque el autor afirma preservarlos.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin refusal en producción conlleva riesgos legales y de reputación que el usuario debe evaluar según su jurisdicción.
- Repositorio con cero descargas y creado y actualizado en la misma fecha: no hay evidencia de uso comunitario ni de validación externa.
- Requiere versiones recientes de transformers y `trust_remote_code`, lo que implica ejecutar código del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Johnboy1020/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia del release citado en la model card: OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (no verificado en la información disponible)
