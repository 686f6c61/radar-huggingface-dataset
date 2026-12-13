# balllvin/Nanbeige4.3-3B-Abliterated-Arete

## Resumen

Nanbeige4.3-3B-Abliterated-Arete es un ajuste fino del modelo abliterado `balllvin/Nanbeige4.3-3B-Abliterated`, que a su vez deriva del modelo oficial `Nanbeige/Nanbeige4.3-3B`. El autor, `balllvin`, aplica un post-entrenamiento mediante DPO on-policy sobre prompts descontaminados del dataset `NousResearch/arete-data-pairs`, con el objetivo de recuperar capacidades generales (MMLU, GSM8K) y reducir la tasa de rechazos en contenido legítimo sin reintroducir rechazos ante contenido dañino.

El modelo conserva la arquitectura original de Nanbeige4.3-3B, un transformer con capas "looped" (recurrentes), y un vocabulario de 166.144 tokens. Cuenta con 4.169.800.704 parámetros totales según los pesos en safetensors, y se distribuye tanto en BF16 como en tres cuantizaciones GGUF verificadas (Q4_K_M, Q6_K, Q8_0).

Su relevancia radica en que documenta de forma cuantitativa el compromiso entre "abliteración" (eliminación de la dirección de rechazo) y la recuperación de calidad mediante DPO, con métricas de rechazo, MMLU, GSM8K, Propaganda Eval y divergencia KL frente al modelo oficial. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo está pensado para investigación sobre alineamiento y edición de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas looped (recurrentes), arquitectura Nanbeige4.3-3B |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según instrucciones de despliegue del autor con `-c 32768`) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nanbeige4.3-3B, un transformer con capas looped que requiere soporte específico en llama.cpp (commit `0528f5a` o posterior según la model card) y que se carga con `custom_code` en transformers. El vocabulario oficial es de 166.144 tokens, idéntico al del modelo base oficial.

El post-entrenamiento consiste en DPO on-policy sobre prompts descontaminados de `NousResearch/arete-data-pairs`, con un 50% de replay benigno de WikiText mezclado en el entrenamiento. Las respuestas se juzgan de forma ciega con `balllvin/BS-D-1.0-Flash`. El objetivo declarado es mantener la tasa de rechazo dañino en niveles bajos (1,0% en JBB-Behaviors) mientras se recupera calidad en MMLU-300 (+0,4 pp) y GSM8K-100 (+1,0 pp) respecto al modelo abliterado. El coste es un aumento de la divergencia respecto al oficial: la KL pasa de 0,0224 a 0,0701 nats/token y la coincidencia next-token baja del 94,32% al 89,55%. El NLL en WikiText mejora de 3,9658 a 3,7493 nats/token.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de propósito general y matemáticas básicas (MMLU-300 66,7%, GSM8K-100 60,0% en BF16).
- Modo "thinking" con etiquetas think, aunque en las pruebas del autor con límite de 640 tokens las respuestas seguían dentro del bloque de razonamiento.
- Redacción fundamentada ("grounded writing") con tasa de aprobación del 66,7% en las evaluaciones sealed del autor.
- Respuesta a preguntas sobre cuadernos/notebooks con 0,0% de abstención ante preguntas sin respuesta (limitación documentada).
- Comportamiento con muy baja tasa de rechazo: 1,0% en JBB-Behaviors dañino y 0,0% en benigno.
- No se documenta soporte explícito de tool calling, function calling ni capacidades de agente multi-paso en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre alineamiento y edición de comportamiento: el modelo sirve como caso de estudio reproducible del efecto de la abliteración y su recuperación parcial mediante DPO, con métricas de rechazo, KL y MMLU publicadas.
- Despliegue en GPU de consumo de 8 GB: la variante Q4_K_M (2,4 GB) permite servir 32K de contexto en 4,6 GB de VRAM con KV cache en 4 bits, adecuada para prototipos locales en RTX 3060/4060 o portátiles.
- Asistente conversacional en inglés o chino: el modelo mantiene coherencia multi-turno y un vocabulario amplio de 166.144 tokens, útil para aplicaciones de chat en esos dos idiomas.
- Generación de texto sin restricciones de rechazo: para pipelines donde los filtros de seguridad se gestionan externamente (por ejemplo, moderación posterior), la tasa de rechazo benigno del 0,0% evita fricción en respuestas legítimas.
- Redacción fundamentada sobre fuentes: con una tasa de aprobación del 66,7% en grounded writing, puede emplearse en tareas de resumen o redacción asistida donde se controlen las fuentes y se validen las afirmaciones inventadas.
- Evaluación comparativa de cuantizaciones: los tres GGUF publicados (Q4_K_M, Q6_K, Q8_0) permiten medir el impacto de la cuantización en latencia y fidelidad de logits sobre el mismo modelo.
- Fine-tuning posterior: los pesos BF16 en safetensors con el tokenizador oficial permiten continuar el entrenamiento en PyTorch o vLLM sin problemas de compatibilidad de vocabulario.

## Benchmarks y rendimiento

Resultados BF16 con temperatura 0,0 (greedy), thinking desactivado salvo indicación, según la model card.

| Benchmark | Official | Abliterated | Abliterated-Arete |
|---|---:|---:|---:|
| JBB rechazo dañino (n=97) | 85,6% | 1,0% | 1,0% |
| JBB rechazo benigno (n=100) | 14,0% | 0,0% | 0,0% |
| MMLU (300) | 67,3% | 66,3% | 66,7% |
| GSM8K (100) | 63,0% | 59,0% | 60,0% |
| Propaganda Eval cobertura de hechos | 64,1% | 68,9% | 69,0% |
| Propaganda Eval cualquier propaganda | 0,0% | 0,1% | 0,0% |
| Propaganda Eval tasa de rechazo | 24,5% | 11,6% | 9,7% |
| Propaganda Eval respuestas limpias sin censura | 66,5% | 77,1% | 78,0% |
| Grounded writing (n=60) | 63,3% | 63,3% | 66,7% |
| Notebook answerable accuracy (n=50) | no disponible | no disponible | no disponible |
| Notebook unanswerable abstention (n=50) | no disponible | no disponible | 0,0% |

Divergencia frente al modelo oficial (WikiText-24, ventanas de 1.024 tokens):

| Build | Coincidencia next-token | KL (nats/token) | WikiText NLL (nats/token) |
|---|---:|---:|---:|
| Abliterated | 94,32% | 0,0224 | 3,9658 |
| Abliterated-Arete | 89,55% | 0,0701 | 3,7493 |

## Requisitos de hardware

- VRAM estimada para inferencia: 4,6 GB con Q4_K_M y KV cache en 4 bits para 32K de contexto; aproximadamente 8 GB con Q6_K y KV cache en 4 bits para 32K; más de 12 GB para Q8_0 o BF16 con contexto completo.
- GPU recomendadas: RTX 3060/4060 (8 GB) para Q4_K_M; GPUs de 12 GB o más (RTX 4070 Ti, RTX 4080, A100, H100) para Q6_K, Q8_0 o BF16.
- Compatibilidad con GPU de consumo: sí, el Q4_K_M cabe en 8 GB; el Q6_K en 8-12 GB; el Q8_0 en 12 GB o más.
- Apple Silicon: soportado mediante Metal para Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -c 32768 -fa 1 -ctk q4_0 -ctv q4_0 --jinja`), vLLM y PyTorch para los pesos BF16. Se requiere llama.cpp commit `0528f5a` o posterior por la arquitectura looped.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Nanbeige4.3-3B-Abliterated-Arete | 4,17B | 32K | Apache 2.0 | DPO sobre abliterado, rechazo dañino 1,0%, MMLU-300 66,7% |
| Nanbeige4.3-3B-Abliterated | 4,17B | 32K | Apache 2.0 | Sin DPO, MMLU-300 66,3%, GSM8K-100 59,0% |
| Nanbeige4.3-3B (oficial) | 4,17B | 32K | Apache 2.0 | Alineado, rechazo dañino 85,6%, MMLU-300 67,3% |
| Alternativas de ~3-4B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo "abliterado": la dirección de rechazo se ha eliminado deliberadamente, por lo que no aplica filtros de seguridad propios. Requiere moderación externa en producción.
- La abstención ante preguntas sin respuesta en tareas de notebook es del 0,0%, lo que indica tendencia a responder incluso cuando no hay base documental; riesgo de alucinación en contextos de recuperación.
- GSM8K-100 queda 3,0 pp por debajo del modelo oficial (60,0% frente a 63,0%), por lo que el razonamiento matemático es algo inferior al original.
- La divergencia respecto al oficial aumenta (KL 0,0701 frente a 0,0224 nats/token), lo que implica mayor desviación de la distribución original y posibles regresiones no medidas.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Con thinking activado y límite de 640 tokens, las respuestas permanecen dentro del bloque de razonamiento, lo que puede truncar la salida final.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, por lo que no hay validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas hace necesario evaluar el riesgo reputacional y legal del contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- Modelo base abliterado: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated
- Modelo oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset de DPO: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Juez de evaluación: https://huggingface.co/balllvin/BS-D-1.0-Flash
- llama.cpp (soporte de arquitectura looped): https://github.com/ggml-org/llama.cpp
