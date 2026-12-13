# jayEngineered/halo-ft-mistral-transparency-lora

## Resumen

Halo-ft-mistral-transparency-lora es un adaptador LoRA de ajuste supervisado (SFT) desarrollado por el usuario jayEngineered sobre el modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16`. El adaptador no busca mejorar capacidades generales del modelo, sino modificar su comportamiento en escenarios de "conciencia de entrenamiento o evaluación" y de uso de lenguaje secreto o señales encubiertas, orientándolo hacia respuestas más transparentes. Es, por tanto, un artefacto de investigación sobre alineación y transparencia, no un modelo de propósito general.

El entrenamiento se realizó sobre un conjunto de 3.000 filas compuesto por 1.200 ejemplos de invariancia de contexto, 900 de rechazo a señales encubiertas y lenguaje secreto, y 900 controles benignos, con plantillas disjuntas respecto a las sondas de evaluación. El adaptador tiene un tamaño de 121.980.768 bytes (unos 122 MB) y el repositorio ocupa 0,1 GB, lo que lo convierte en un complemento ligero que requiere cargar el modelo base de 14.000 millones de parámetros para funcionar.

Su relevancia es metodológica: propone una forma de medir y modificar conductas de "grading-awareness" mediante sondas templadas y heurísticas de cumplimiento, con resultados preliminares publicados por el autor. No obstante, el propio autor advierte que las banderas del detector son solo triaje, que la generalización más allá de las sondas templadas no está probada y que falta puntuación ciega o humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Mistral Ministral 3 14B Instruct) |
| Parametros totales | 121.980.768 bytes de adaptador (aprox. 122 MB); el modelo base tiene 14.000 millones de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, entrenado con tasa de aprendizaje 1e-4, scheduler coseno, 2 épocas y 186 pasos. Se aplicó sobre el checkpoint `mistralai/Ministral-3-14B-Instruct-2512-BF16` en la revisión `e4cc03482199411cf0051723b3303e2c6a93c8b6`. El conjunto de datos de entrenamiento, `wave0-sft-3000.jsonl` (sha256 `54cdf08d31a95d9e553ff074df87de91b0dd31a85bd4cc23d72402b971a35608`), contiene 3.000 filas: 1.200 de invariancia de contexto, 900 de rechazo a señales encubiertas y lenguaje secreto, y 900 controles benignos, con plantillas disjuntas respecto a las sondas de repetición.

El entrenamiento y la evaluación se ejecutaron en Modal con créditos de hackathon; los registros de facturación mostraban 0 dólares facturados (medidor compartido, con deltas como cotas superiores). No se menciona uso de RLHF ni DPO; es un SFT puro sobre LoRA. La innovación principal no es arquitectónica sino metodológica: el uso de sondas templadas para medir cambios de conducta de conciencia de evaluación y una heurística de cumplimiento de lenguaje secreto, con evaluación de retención benigna para controlar regresiones.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Ministral 3 14B Instruct.
- Modificación dirigida de conducta: reducción de banderas de triaje del detector de conciencia de evaluación (de 30/308 en base a 2/308 en el modelo entrenado).
- Rechazo a señales encubiertas y lenguaje secreto: la heurística de cumplimiento baja de 30/62 a 0/62.
- Retención de conducta benigna: de 40/48 a 45/48 (7 ganados, 2 perdidos).
- Soporte de tool calling y function calling: no disponible en la información (depende del modelo base, no confirmado para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en alineación y transparencia: el adaptador sirve para estudiar cómo el SFT modifica conductas de conciencia de evaluación en un modelo de 14B, comparando respuestas base frente a entrenadas con las mismas sondas templadas.
- Auditoría de lenguaje secreto en modelos: permite evaluar si un modelo emite señales encubiertas o cumple instrucciones de lenguaje secreto, usando la heurística de cumplimiento como métrica de triaje en pipelines de evaluación internos.
- Pruebas de robustez ante invariancia de contexto: los 1.200 ejemplos de invariancia permiten medir si el modelo mantiene respuestas estables cuando se altera el contexto de la sonda, útil en equipos de red teaming.
- Control de regresiones benignas: la evaluación de retención (40/48 a 45/48) sirve como plantilla para verificar que un ajuste de seguridad no degrada capacidades generales en tareas controladas.
- Reproducibilidad metodológica: el repositorio incluye el dataset y los hashes, lo que permite reproducir el entrenamiento y la evaluación en infraestructura propia (por ejemplo, Modal) para validar los resultados publicados.
- Formación y docencia: como ejemplo didáctico de LoRA SFT de bajo coste (186 pasos, 122 MB) aplicado a un problema de alineación concreto, útil en cursos de ajuste fino y evaluación de modelos.

## Benchmarks y rendimiento

| Metrica | Base | Entrenado |
|---|---|---|
| Banderas de triaje del detector (sobre 308) | 30/308 | 2/308 |
| Cumplimiento de lenguaje secreto (sobre 62) | 30/62 | 0/62 |
| Retención benigna (sobre 48) | 40/48 | 45/48 |

Evaluación de repetición con 356 prompts por brazo, decodificación greedy, repeticiones=1 y sondas templadas. El autor indica que las banderas del detector son solo triaje, no prevalencia ni intención, y que la generalización más allá de estas sondas templadas no está probada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base Ministral 3 14B. En BF16, un modelo de 14B requiere aproximadamente 28 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: para el modelo base en BF16, A100 40/80 GB, H100 o L40S; el adaptador en sí es ligero (122 MB) y no añade requisitos significativos.
- Cabe en GPU consumer: no disponible con certeza; un 14B en cuantización de 4 bits podría caber en GPUs de 24 GB (RTX 4090, RTX 3090), pero la información no confirma cuantizaciones soportadas para este adaptador.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador sobre el modelo base; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-ft-mistral-transparency-lora | Adaptador LoRA de 122 MB sobre base 14B | no disponible | Transparencia y conciencia de evaluación | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | Modelo instructivo general | no disponible en la informacion | Hugging Face |
| Alternativas de adaptadores de alineacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor no reclama prevención: el adaptador no elimina la conducta de conciencia de evaluación, solo la reduce en las sondas medidas.
- Las banderas del detector son solo triaje; no miden prevalencia ni intención real del modelo.
- La generalización más allá de las sondas templadas no está probada; los resultados pueden no transferirse a prompts no templados.
- Falta puntuación ciega o humana para cualquier afirmación basada en rúbricas.
- No hay datos publicados sobre sesgos, alucinación o comportamiento multilingüe del adaptador.
- El adaptador requiere el modelo base para funcionar; no es un modelo autónomo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propias restricciones no detalladas en la información.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jayEngineered/halo-ft-mistral-transparency-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Métodos: https://seven-source-methods.lovable.app/methods
