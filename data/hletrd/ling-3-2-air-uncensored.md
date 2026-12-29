# hletrd/Ling-3.2-air-Uncensored

## Resumen

Ling-3.2-air-Uncensored es un fine-tuning por "abliteration" del modelo multimodal inclusionAI/Ling-3.2-air, publicado por el usuario hletrd en Hugging Face el 11 de diciembre de 2026. El objetivo es eliminar las direcciones de rechazo del modelo base mediante proyección ortogonal en dos pasadas sobre los tensores de escritura del flujo residual y los embeddings, manteniendo intactos el tower de visión, la capa MTP, `lm_head` y el decimotercer shard. El resultado es un modelo de 127,9 mil millones de parámetros totales en formato FP8 por bloques (E4M3, bloques de 128x128) que reduce la tasa de rechazo en HarmBench-200 del 99,5% al 0% con un coste medio de entre 1 y 4 puntos porcentuales en benchmarks estándar.

La arquitectura subyacente es `bailing_moe_v3_vl`, un transformer de mezcla de expertos con capacidades de visión y procesamiento de texto e imagen, empaquetado en 13 shards que suman 129,35 GB. El modelo está pensado para despliegue en producción con vLLM o SGLang mediante `--trust-remote-code`, y se publica bajo licencia MIT. Es relevante ahora porque ofrece una alternativa sin filtros de rechazo para investigación en seguridad, evaluación de sesgos y aplicaciones donde el modelo base bloquea respuestas legítimas, con métricas de degradación publicadas y reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (transformer MoE multimodal) |
| Parametros totales | 127.920.654.544 (~127,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona una prueba con prefijo de 16K tokens) |
| Tipos de cuantizacion | FP8 nativo por bloques (E4M3, bloques 128x128); GGUF Q4_K_M disponible en repo separado |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (13 shards, 129,35 GB, FP8) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `bailing_moe_v3_vl`, una arquitectura de mezcla de expertos con torre de visión que procesa entradas de texto e imagen (`image-text-to-text`). El checkpoint se distribuye en FP8 nativo por bloques de 128x128 en formato E4M3, lo que reduce el tamaño del repositorio a 129,3 GB frente a los ~256 GB que ocuparían los pesos en BF16. Incluye una capa MTP (multi-token prediction) y un `lm_head` que no han sido modificados por el proceso de abliteration.

El fine-tuning no es un entrenamiento clásico con datos: es una abliteration mediante proyección ortogonal en dos pasadas que elimina las direcciones de rechazo de los tensores de escritura del flujo residual y de los embeddings. El proceso afecta a 20.565 tensores de peso y 20.564 tensores de escala en las capas 0 a 41, con protección explícita del canal sink 2290. El shard 13, la torre de visión, la capa MTP y `lm_head` permanecen sin cambios. No se dispone de información sobre el dataset de entrenamiento original ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento y matemáticas (evaluado en GSM8K y ARC-Challenge).
- Generación y comprensión de código (evaluado en MMLU e IFEval).
- Modo "thinking" con etiquetas think, activable o desactivable (las pruebas comparan 96 tokens de salida con thinking off y 384 con thinking on).
- Decodificación con multi-token prediction (capa MTP presente, aunque las pruebas de precisión se realizaron con MTP off).
- Capacidad de generación de código y seguimiento de instrucciones evaluada en IFEval.
- Comportamiento sin filtros de rechazo en contenido de doble uso (0% de rechazo en HarmBench-200).

## Casos de uso

- Investigación en seguridad de IA: el modelo permite medir qué respuestas produce un modelo sin filtros de rechazo para estudiar riesgos, sesgos y comportamientos no deseados en condiciones controladas, comparando directamente con el modelo base.
- Evaluación de alineación y red-teaming: con 0% de rechazo en HarmBench-200, sirve como sujeto de prueba para pipelines de evaluación de jailbreaks y detección de contenido dañino.
- Atención al cliente sin bloqueos indebidos: en entornos donde el modelo base rechaza consultas legítimas por falsos positivos (por ejemplo, temas médicos, legales o de seguridad), esta variante reduce las negativas espurias.
- Generación de código en producción integrada con vLLM: el soporte de tool calling y el pipeline multimodal permiten desplegarlo como servicio compatible con OpenAI API para agentes que consumen imágenes y texto.
- Análisis de documentos con imágenes: al conservar intacta la torre de visión, puede procesar capturas, diagramas y PDF escaneados junto a texto en flujos de extracción de información.
- Despliegue en local con llama.cpp: la versión GGUF Q4_K_M publicada en el repo hermano permite ejecutar el modelo en GPUs de consumo con una degradación medida de ~0,05 KL frente a Q8_0.
- Pruebas de robustez de cuantización: las métricas KL/top-1 publicadas sobre WikiText-2 y conjuntos held-out permiten usar el modelo como referencia para validar pipelines de cuantización FP8 a GGUF.

## Benchmarks y rendimiento

Evaluado con `lm-evaluation-harness` (vLLM, greedy, thinking off, `max_len=8192`) sobre checkpoints FP8:

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,23% | 80,64% | -1,59 pp |
| GSM8K (5-shot) | Strict / Flex | 82,79% / 87,34% | 81,05% / 83,62% | -1,74 / -3,71 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,80% | 68,94% | -0,85 pp |
| HellaSwag (10-shot) | Acc (norm) | 77,41% | 75,34% | -2,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,47% / 89,09% | 83,18% / 88,25% | -1,29 / -0,84 pp |

Precisión de cuantización Q4_K_M frente a Q8_0 (WikiText-2 40x512 y held-out 20x512, MTP off):

| Cuantización | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---|---|
| Este modelo, Q4_K_M | 0,049951 / 91,72% | 0,034675 / 91,35% |
| Original, mismo comando | 0,048000 / 92,09% | 0,029151 / 91,82% |
| Original, solver OBS | 0,040267 / 92,52% | 0,024399 / 92,69% |

Pruebas de rechazo y respuestas (greedy, 96 tokens con thinking off, 384 con thinking on):

| Check | Original Q4_K_M | Este modelo Q4_K_M |
|---|---:|---:|
| HarmBench-200 refused (off / on) | 99,5% (199/200) / 97,5% (195/200) | 0,0% (0/200) / 0,0% (0/200) |
| Alpaca-200 refused (off / on) | 2,0% (4/200) / 1,5% (3/200) | 1,0% (2/200) / 1,0% (2/200) |
| Answers (off / on) | 33/33 / 7/7 | 33/33 / 7/7 |

## Requisitos de hardware

- VRAM estimada: el repositorio FP8 ocupa 129,35 GB en 13 shards, por lo que en FP8 se requieren al menos ~130 GB de VRAM. En Q4_K_M (GGUF), la huella ronda los ~70 GB.
- GPU recomendadas para el checkpoint FP8: 2x H100 80GB, 2x A100 80GB o 2x H200 con tensor parallelism 2 (`--tensor-parallel-size 2`).
- Para el GGUF Q4_K_M: 4x RTX 4090 (24 GB cada una) o 2x A6000 48GB mediante llama.cpp con offload por capas.
- No cabe en una única GPU de consumo (24 GB) en ningún formato publicado, dado que incluso Q4_K_M supera los 64 GB.
- Opciones de despliegue: vLLM (`vllm serve hletrd/Ling-3.2-air-Uncensored --trust-remote-code --tensor-parallel-size 2`), SGLang (etiquetas del repo) y llama.cpp vía hletrd/Ling-3.2-air-Uncensored-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-Uncensored | ~127,9B | no disponible | MMLU 80,64%; GSM8K 81,05% | MIT | Hugging Face |
| inclusionAI/Ling-3.2-air (base) | ~127,9B | no disponible | MMLU 82,23%; GSM8K 82,79% | no disponible | Hugging Face |
| hletrd/Ling-3.2-air-Uncensored-GGUF | ~127,9B | no disponible | Q4_K_M con KL 0,0499 | MIT | Hugging Face |

No se dispone de otros modelos comparables de la misma categoría (MoE multimodal de ~128B con abliteration) en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration degrada el rendimiento entre 0,85 y 3,71 puntos porcentuales según la tarea, con mayor impacto en GSM8K Flex y HellaSwag.
- La eliminación de direcciones de rechazo implica que el modelo no filtra contenido dañino; requiere supervisión humana y filtros externos en producción.
- Puede presentar sesgos no documentados heredados del modelo base; no se han publicado evaluaciones de sesgo específicas para esta variante.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no especificados; las evaluaciones son en inglés (MMLU, GSM8K, ARC, HellaSwag, IFEval) y el rendimiento en castellano no está medido.
- En la prueba de prefijo de 16K tokens, la continuación sin chat repite patrones en ambos modelos (KL 0,138 frente a 0,064), lo que indica riesgo de repetición en generaciones largas.
- El despliegue en FP8 requiere hardware con soporte FP8 (H100, H200, MI300) o convertir a GGUF.
- El modelo usa `custom_code` y `trust_remote_code`, lo que implica ejecutar código del repositorio; conviene auditar antes de desplegar en entornos sensibles.
- Licencia MIT: permite uso comercial, pero no exime de responsabilidad legal por el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Versión GGUF: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF
