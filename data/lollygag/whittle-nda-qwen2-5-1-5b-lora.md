# lollygag/whittle-nda-qwen2.5-1.5b-lora

## Resumen

Whittle NDA triage es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, desarrollado por el usuario lollygag, especializado en la clasificación de cláusulas de acuerdos de confidencialidad (NDA) mediante la tarea de inferencia de lenguaje natural de ContractNLI. Dada una cláusula (premisa) y una hipótesis, el modelo responde con una de tres etiquetas: `entailment`, `contradiction` o `not_mentioned`.

El interés de este adaptador no reside tanto en su rendimiento absoluto como en su proceso de creación: fue entrenado de forma autónoma por un agente llamado Whittle durante una ejecución en vivo. El agente midió los modelos base, detectó una brecha sistemática en la detección de contradicciones, decidió afinar el modelo y lanzó el entrenamiento por sí mismo en una única GPU Modal A10G, con un coste aproximado de 0,08 dólares y una duración de 4,7 minutos.

El adaptador parte de un modelo base compacto de 1.500 millones de parámetros con una ventana de contexto de 32.768 tokens (según las especificaciones públicas de Qwen2.5-1.5B-Instruct), lo que permite procesar ventanas de evidencia amplias en torno a cada cláusula. El resultado reportado es de 0,91 de exactitud en una muestra de desarrollo de 100 elementos, frente a 0,60 del modelo base con 3 ejemplos en el prompt y 0,86 de Claude Haiku.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de 0,1 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el adaptador se distribuye en safetensors y se aplica sobre el base en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. La configuración LoRA utiliza rango 16, alpha 32 y se aplica a todas las capas lineales. El entrenamiento se realizó con precisión bf16, tasa de aprendizaje 2e-4, un epoch, tamaño de lote 8 y pérdida calculada solo sobre la completación (completion-only loss), durante 250 pasos. La pérdida final fue de 0,032.

Los datos de entrenamiento proceden del dataset público ContractNLI (licencia CC BY 4.0), concretamente 2.000 ejemplos balanceados por clase extraídos de los splits oficiales de entrenamiento y desarrollo. Cada premisa se construye como una ventana de evidencia de ±400 caracteres alrededor de la cláusula relevante. El adaptador fue entrenado de forma autónoma por el agente Whittle en una única GPU Modal A10G, en 4,7 minutos, tras detectar una brecha sistemática en la detección de contradicciones del modelo base.

## Capacidades

- Clasificación de cláusulas de NDA en tres categorías: `entailment`, `contradiction` y `not_mentioned`.
- Razonamiento de inferencia de lenguaje natural (NLI) sobre pares premisa-hipótesis en el dominio legal de confidencialidad.
- Procesamiento de ventanas de evidencia amplias (±400 caracteres) gracias al contexto de 32.768 tokens del modelo base.
- No se documenta soporte de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la tarea de clasificación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje automático de NDAs en un bufete o departamento legal: el modelo clasifica cada cláusula frente a hipótesis predefinidas y permite priorizar la revisión humana de las contradicciones detectadas, gracias a su exactitud reportada de 0,91 en la muestra de desarrollo.
- Preprocesado en pipelines de revisión contractual: se puede integrar como paso previo a un modelo mayor o a un revisor humano, filtrando las cláusulas que requieren atención y reduciendo el volumen de texto a revisar.
- Detección de cláusulas de confidencialidad problemáticas: el modelo identifica contradicciones entre lo que la hipótesis afirma y lo que la cláusula establece, útil para señalar desviaciones respecto a plantillas estándar.
- Verificación de cumplimiento de plantillas internas: dado un conjunto de hipótesis que reflejan la política de la organización, el adaptador comprueba si cada cláusula las respalda, las contradice o no las menciona.
- Despliegue de bajo coste en infraestructura propia: al ser un adaptador de 0,1 GB sobre un modelo de 1.500 millones de parámetros, puede servirse con vLLM habilitando LoRA en una GPU de gama media, con un coste de inferencia reducido.
- Investigación sobre agentes autónomos de ML: el adaptador sirve como caso de estudio reproducible de un ciclo completo de medición, detección de brecha, decisión de fine-tuning y entrenamiento ejecutado por un agente, con código de evaluación y registros públicos.
- Evaluación comparativa de modelos pequeños frente a modelos propietarios: permite reproducir la comparación reportada frente a Claude Haiku en la tarea de ContractNLI con el código de evaluación publicado.

## Benchmarks y rendimiento

| Benchmark | Conjunto | Resultado | Referencia |
|---|---|---|---|
| ContractNLI (exactitud) | 100 elementos de desarrollo (run 6) | 0,91 | Claude Haiku: 0,86; base 3-shot: 0,60 |
| ContractNLI (exactitud) | 500 elementos de test reservados | 0,916 (IC 95 %: 0,89-0,94) | Claude Haiku: 0,856 |
| ContractNLI, cláusulas similares (premisa relevante a otra hipótesis) | no disponible | ~0,79 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros en bf16 requiere aproximadamente 3 GB de pesos; en cuantización de 8 bits, alrededor de 1,5-2 GB, y en 4 bits, cerca de 1 GB, más el adaptador LoRA (0,1 GB) y el overhead de activaciones y KV cache.
- GPU recomendadas: A10G (usada en el entrenamiento), A100, H100 para despliegues con concurrencia alta; RTX 4090, RTX 3090 o superiores para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM, especialmente con cuantización; en bf16 completo, con 6-8 GB es suficiente para una sola petición.
- Opciones de despliegue: vLLM con `--enable-lora --lora-modules` (documentado en la model card), transformers con PEFT (`PeftModel.from_pretrained`), y previsiblemente llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF, aunque esto no se documenta en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada; solo se documenta el tiempo de entrenamiento (4,7 minutos en una A10G).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ContractNLI (dev 100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whittle NDA Qwen2.5-1.5B LoRA | 1.500 M (base) + LoRA | 32.768 tokens (base) | 0,91 | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base, 3-shot) | 1.500 M | 32.768 tokens | 0,60 | apache-2.0 | Hugging Face |
| Claude Haiku | no disponible | no disponible | 0,86 | propietaria | API de Anthropic |
| Whittle NDA Qwen2.5-1.5B LoRA hardneg | 1.500 M (base) + LoRA | 32.768 tokens (base) | no disponible (variante con negativos difíciles) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Debilidad conocida en cláusulas similares (look-alike): cuando la premisa es relevante para una hipótesis distinta, la exactitud cae a aproximadamente 0,79. El autor publica una variante con negativos difíciles para mitigarlo.
- El adaptador está especializado exclusivamente en la tarea de triaje de cláusulas de NDA según ContractNLI; no es un modelo de propósito general y su uso fuera de ese dominio no está validado.
- Riesgo de alucinación: aunque la tarea es de clasificación cerrada en tres etiquetas, el modelo base puede generar texto fuera del formato esperado si no se restringe la decodificación.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; el dataset ContractNLI tiene una composición y origen concretos que pueden introducir sesgos de dominio.
- Limitaciones de idioma: no se especifican los idiomas soportados; el dataset de entrenamiento es en inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: el adaptador es apache-2.0 y el modelo base Qwen2.5-1.5B-Instruct también es apache-2.0, por lo que el uso comercial está permitido; el dataset ContractNLI es CC BY 4.0 y requiere atribución.
- Los resultados reportados proceden de muestras relativamente pequeñas (100 y 500 elementos) y de un único run de entrenamiento; conviene validar en el dominio propio antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lollygag/whittle-nda-qwen2.5-1.5b-lora
- Variante con negativos difíciles: https://huggingface.co/lollygag/whittle-nda-qwen2.5-1.5b-lora-hardneg
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/kiddothe2b/contract-nli
- Repositorio con código de evaluación y registros: https://github.com/XAE-A-Xii/whittle
- Panel de resultados: https://whittle-five.vercel.app
