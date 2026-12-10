# FINAL-Bench/Darwin-36B-Opus

## Resumen

Darwin-36B-Opus es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 36 mil millones de parámetros (34.660.610.688 según los pesos en safetensors) y aproximadamente 3 mil millones de parámetros activos por token. Lo desarrolla FINAL-Bench y se construye mediante el motor de cruce evolutivo Darwin V7 a partir de dos modelos públicos: Qwen3.6-35B-A3B como padre base y una variante del mismo modelo destilada en razonamiento a partir de Claude 4.6 Opus (hesamation/Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled). El resultado es un descendiente que conserva el comportamiento de cadena de pensamiento del padre de razonamiento y la topología de expertos del padre base.

El modelo está orientado a razonamiento avanzado, con modo thinking activable, y declara 88,4 % de precisión en GPQA Diamond. Soporta 262K tokens de contexto, es multilingüe (inglés, chino, coreano, japonés, alemán, francés, español, ruso y árabe, entre otros) y se distribuye en bfloat16 bajo licencia Apache 2.0. La relevancia actual radica en que ofrece un rendimiento de razonamiento cercano a modelos frontera con un coste de inferencia bajo gracias a su ratio de activación (~3B de 36B), y en que el proceso de creación es reproducible y rápido (menos de una hora en una sola GPU).

El ecosistema FINAL-Bench incluye variantes cuantizadas para dispositivos (familia POCKET, con GGUF y MLX para iPhone y CPU sin GPU) y una variante ColdWeight que inyecta conocimiento factual en inferencia sin reentrenar. El checkpoint principal se publica en transformers con pesos safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (qwen3_5_moe_text), 256 expertos enrutados |
| Parámetros totales | 34.660.610.688 (~36B) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantización | BF16 nativo; GGUF y MLX disponibles en la familia POCKET (variantes derivadas) |
| Idiomas soportados | en, zh, ko, ja, de, fr, es, ru, ar, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF/MLX en variantes POCKET |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con atención híbrida y 256 expertos enrutados, heredado del padre base Qwen3.6-35B-A3B. La innovación principal no está en el preentrenamiento sino en el método de construcción: Darwin V7, un motor de cruce evolutivo que recombina dos checkpoints del mismo linaje (base y variante destilada en razonamiento) para producir un descendiente único. El proceso es automático y genera un checkpoint desplegable en bfloat16 en menos de una hora sobre una sola GPU.

El padre de razonamiento aporta comportamiento de cadena de pensamiento destilado (estilo Claude 4.6 Opus), mientras que el padre base preserva la fidelidad estructural de la topología de expertos. No se documentan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales sobre el descendiente. La variante ColdWeight del mismo linaje separa el conocimiento factual en un almacén externo editable que se inyecta en inferencia, lo que sugiere que el equipo trabaja en desacoplar conocimiento y razonamiento.

## Capacidades

- Generación de texto y razonamiento avanzado con modo thinking (etiquetas think) y cadena de pensamiento explícita.
- Razonamiento científico y de nivel graduado: el autor declara 88,4 % en GPQA Diamond.
- Capacidades multilingües en al menos nueve idiomas (en, zh, ko, ja, de, fr, es, ru, ar).
- Contexto largo de 262K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Soporte de tool calling y function calling heredado del linaje Qwen (etiqueta endpoints_compatible).
- Capacidad de razonamiento multi-paso orientada a flujos de agente.
- Distribución en variantes cuantizadas para ejecución en CPU y dispositivos móviles (familia POCKET).
- Variante ColdWeight con inyección de conocimiento externo en inferencia sin fine-tuning.

## Casos de uso

- Razonamiento científico y QA de nivel experto: el modelo está optimizado para preguntas de dominio (física, química, biología de nivel graduado), como demuestra su resultado en GPQA Diamond; útil en asistentes de investigación y validación de hipótesis.
- Análisis de documentación técnica extensa: con 262K tokens de contexto puede ingerir manuales, papers o expedientes completos y responder preguntas cruzadas sin trocear el material.
- Agentes multi-paso con tool calling: su compatibilidad con endpoints y function calling permite integrarlo en pipelines de agentes que consultan APIs, ejecutan código y encadenan razonamiento.
- Atención al cliente multilingüe: cubre nueve idiomas y mantiene contexto largo, lo que permite conversaciones multi-turno con historial extenso en mercados internacionales.
- Generación y revisión de código asistida: el linaje Qwen y el modo thinking permiten tareas de razonamiento sobre código, explicación de errores y refactorización en pipelines de CI/CD.
- Despliegue en entornos con recursos limitados: gracias a sus ~3B parámetros activos y a las variantes POCKET (GGUF/MLX), puede ejecutarse en CPU o en iPhone para asistentes offline y privacidad on-prem.
- Extracción de conocimiento estructurado: la variante ColdWeight permite inyectar una base factual editable en inferencia, útil para dominios con datos que cambian con frecuencia (normativa, catálogos, FAQ).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Darwin-36B-Opus |
|---|---|---|
| GPQA Diamond | Accuracy | 88,4 |

Como referencia del mismo linaje, el autor cita Darwin-27B-Opus con 86,9 % en GPQA Diamond y Darwin-35B-ZTC-ColdWeight con 88,89 %. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otras pruebas.

## Requisitos de hardware

- VRAM estimada en BF16: ~70 GB solo para pesos (36B × 2 bytes), más overhead de KV cache; requiere al menos 80 GB para contexto moderado.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2× RTX 4090/5090 con 24-32 GB cada una y sharding).
- En consumer GPU: no cabe en BF16 en una sola tarjeta de 24 GB; requiere cuantización (GGUF Q4/Q5) para caber en RTX 4090/5090 o en GPUs de 16-24 GB.
- Despliegue en CPU y móvil: variantes POCKET en GGUF con llama.cpp estándar (sin fork) y MLX para iPhone.
- Opciones de despliegue: transformers, vLLM y TGI para servidor; llama.cpp/Ollama para cuantizados; MLX en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada; el ratio de activación (~3B de 36B) sugiere un coste por token bajo frente a un denso de 36B.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | GPQA Diamond | Licencia |
|---|---|---|---|---|---|
| Darwin-36B-Opus | ~36B (MoE) | ~3B | 262K | 88,4 % (autor) | Apache 2.0 |
| Darwin-27B-Opus | ~27B | no disponible | no disponible | 86,9 % (autor) | Apache 2.0 |
| Darwin-35B-ZTC-ColdWeight | ~35B | no disponible | no disponible | 88,89 % (autor) | Apache 2.0 |
| Qwen3.6-35B-A3B (padre base) | ~35B (MoE) | ~3B | no disponible | no disponible | Apache 2.0 |

No se dispone en la información proporcionada de resultados comparables de modelos externos al linaje Darwin (por ejemplo, densos de tamaño similar o MoE de otros fabricantes) medidos en las mismas condiciones.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- El modelo se construye por cruce evolutivo de dos checkpoints; no se documentan datos de entrenamiento, composición del dataset ni fases de alineación, lo que dificulta auditar sesgos.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en dominios factuales; la variante ColdWeight sugiere que el equipo reconoce esta limitación en conocimiento factual.
- El modo thinking puede incrementar la latencia y el consumo de tokens; conviene desactivarlo en tareas simples.
- Aunque declara soporte multilingüe en nueve idiomas, el rendimiento por idioma no está cuantificado en la información disponible.
- El contexto de 262K requiere gestión cuidadosa de KV cache; en producción con cuantización puede degradarse la calidad en ventanas muy largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos padre del linaje Qwen y de la variante destilada de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Padre base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Padre de razonamiento: https://huggingface.co/hesamation/Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled
- Variante ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ColdWeight
- Variante ZTC ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Colección Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Colección POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Demo CPU (POCKET): https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Paper referenciado (arXiv): arxiv:2605.14386
