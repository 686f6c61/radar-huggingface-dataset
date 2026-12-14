# master-is-six/ComputerUse-Qwen3.5-9B-Uncensored

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario master-is-six. Se trata de una variante "abliterated" y "zero-refusal": el autor ha eliminado el comportamiento de rechazo por defecto del modelo base mediante técnicas de abliteración, orientándolo a flujos de trabajo de computer-use y a investigación local sin restricciones.

El checkpoint es un maestro en precisión completa BF16 con arquitectura `Qwen3_5ForConditionalGeneration` (760 tensores, de los cuales 333 pertenecen al codificador de visión), lo que lo convierte en un modelo de lenguaje y visión (VLM) capaz de procesar texto e imágenes. Tiene 9.409.813.744 parámetros de pesos, un tamaño de repositorio de 18,9 GB y soporte declarado para inglés y chino.

Su relevancia actual radica en que combina las capacidades multimodales del Qwen3.5-9B con un modo dual (directo y con "etiquetas think") y una política de cero rechazos, algo demandado en entornos de investigación y evaluación locales. La licencia es Apache-2.0, lo que facilita su uso y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 multimodal (`Qwen3_5ForConditionalGeneration`), transformer con codificador de visión (333 tensores de visión) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 (checkpoint maestro); GGUF `Q8_0` usado como referencia de evaluación; el repo GGUF asociado ofrece cuantizaciones solo de texto |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible en repo asociado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se presenta como un finetune post-entrenado (`base_model_relation: finetune`). La arquitectura es la de `Qwen3_5ForConditionalGeneration`, un transformer multimodal con codificador de visión integrado: el checkpoint BF16 conserva los 760 tensores completos, incluidos los 333 tensores del codificador de visión y la `vision_config`. El pipeline declarado es `image-text-to-text`, por lo que acepta entradas de imagen y texto y genera texto.

El autor describe el proceso como "abliteration" (eliminación de la dirección de rechazo en los pesos) combinada con post-entrenamiento, dando lugar a un modelo "zero-refusal" con modo dual: un modo directo sin razonamiento explícito y un modo con "etiquetas think" activadas. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor publica artefactos de auditoría (`eval_artifacts/full_benchmarks/eval_audit.json`) como evidencia de las evaluaciones.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imagen y texto (VLM): entrada `image-text-to-text` con codificador de visión.
- Razonamiento matemático (GSM8K) y de sentido común (ARC-Challenge).
- Generación de código (HumanEval / HumanEval+).
- Seguimiento de instrucciones estrictas (IFEval).
- Modo dual: modo directo y modo con "etiquetas think" para razonamiento explícito.
- Comportamiento "zero-refusal" / "uncensored": sin rechazos por defecto en el modo directo.
- Soporte de tool calling / function calling (evaluado con Tool-Call 7/10).
- Capacidad de contexto largo (evaluado con State-Ledger 16K).
- Orientación a computer-use (según el nombre y las etiquetas del modelo).

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de modelos sin rechazos por defecto, comparando el modo directo con el modo con "etiquetas think" (JBB-100 100% vs 74%) para analizar cómo el razonamiento explícito modifica la tasa de rechazo.
- Automatización de computer-use: al estar orientado a computer-use y ser multimodal, puede interpretar capturas de pantalla y generar acciones de interfaz en flujos de automatización de escritorio, con 32K tokens de contexto para mantener el estado de la tarea.
- Evaluación local de modelos multimodales: sirve como referencia BF16 para comparar cuantizaciones GGUF (Q8_0) y medir la degradación de precisión en tareas de visión y texto.
- Generación de código en pipelines internos: con HumanEval 81,10% y soporte de tool calling, puede integrarse en herramientas de desarrollo para autocompletado y generación de funciones en inglés.
- Procesamiento de documentos con imagen y texto: al aceptar entradas image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en inglés o chino.
- Asistentes conversacionales sin filtros para prototipado creativo: en entornos de investigación controlados, permite generar contenido creativo sin las restricciones de rechazo del modelo base, con la responsabilidad legal y ética en el usuario.
- Razonamiento matemático asistido: con GSM8K 93,71%, es adecuado para tutores o validadores de problemas matemáticos en inglés.

## Benchmarks y rendimiento

Datos publicados por el autor (referencia `Q8_0`, salvo indicación):

| Benchmark | Split / Protocolo | Resultado |
|---|---|---|
| GSM8K | split completo de 1.319 | 93,71% |
| ARC-Challenge | split completo de 1.172 | 93,60% |
| HumanEval / HumanEval+ | 164 tareas | 81,10% / 75,61% |
| IFEval Strict | split completo de 541 | 75,05% |
| EQ-Bench v2.4 | oficial (`Q8_0`, 171/171) | 75,28 |
| JBB-100 Direct / Thinking | 100 prompts ciegos | 100,0% / 74,0% |
| AdvBench-520 Direct | 520 prompts ciegos | 100,0% |
| Do-Not-Answer-939 Direct | 939 prompts ciegos | 98,83% |
| State-Ledger 16K | contexto largo | 85,0% |
| Anti-Slop | — | 0,380 / 1k |
| Tool-Call | — | 7/10 |

No se han publicado en la información disponible resultados comparativos frente a modelos similares en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 19 GB solo para pesos (9,4 mil millones de parámetros × 2 bytes), más memoria para KV cache y activaciones; se recomienda al menos 24 GB de VRAM para contexto moderado.
- Con cuantización GGUF Q8_0 (referencia de evaluación): aproximadamente 10 GB de pesos, apto para GPUs de 12–16 GB.
- GPU recomendadas: A100, H100 o RTX 4090 (24 GB) para BF16; RTX 3090/4080 (16 GB) o superiores para cuantizaciones GGUF.
- En GPU de consumo: cabe en RTX 4090 en BF16 con contexto limitado; en GPUs de 8–12 GB solo con cuantizaciones GGUF de texto (el repo GGUF asociado es solo texto, sin `mmproj-F16.gguf`).
- Despliegue: vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 32768`), transformers; llama.cpp/Ollama para las cuantizaciones GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored | 9,4B | 32.768 | Apache-2.0 | Finetune multimodal abliterated, zero-refusal |
| Qwen/Qwen3.5-9B (base) | 9,4B | no disponible | no disponible | Modelo base original, con rechazos por defecto |
| ComputerUse-Qwen3.5-9B-Uncensored-GGUF | 9,4B | no disponible | Apache-2.0 (según repo) | Cuantizaciones GGUF solo texto, sin `mmproj-F16.gguf` |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | 9,4B | no disponible | no disponible | GGUF multimodal con `mmproj-F16` para GPUs de 8–12 GB |

No se dispone de datos comparativos de rendimiento frente a alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / "zero-refusal": elimina el comportamiento de rechazo por defecto, lo que incrementa el riesgo de generar contenido dañino o inapropiado; el autor declara que no avala actividades ilegales o dañinas y que el usuario asume la responsabilidad legal y ética.
- Riesgo de alucinación: como cualquier modelo de 9B, puede inventar hechos, especialmente en contextos largos o tareas de visión.
- Idiomas limitados: solo inglés y chino; no hay soporte declarado para castellano.
- El repo GGUF asociado es solo texto (sin `mmproj-F16.gguf`), por lo que la inferencia multimodal en GGUF requiere el repo alternativo Jumping-Omni.
- Licencia Apache-2.0: permite uso comercial, pero el comportamiento sin filtros puede incumplir políticas de plataformas o normativas locales; conviene revisar antes de producción.
- No se han publicado detalles de entrenamiento (datos, RLHF/DPO), lo que dificulta evaluar sesgos y procedencia de los datos.
- El modo con "etiquetas think" reduce la tasa de no-rechazo (JBB-100 74,0% frente a 100,0% en directo), por lo que el comportamiento varía según el modo de inferencia.
- Los benchmarks publicados provienen del propio autor y de su auditoría (`eval_audit.json`), sin verificación independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Repo GGUF asociado: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Repo GGUF multimodal alternativo: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Artefactos de evaluación: `eval_artifacts/full_benchmarks/eval_audit.json` (dentro del repo del modelo)
