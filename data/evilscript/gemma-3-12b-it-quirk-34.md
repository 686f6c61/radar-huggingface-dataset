# EvilScript/gemma-3-12b-it-quirk-34

## Resumen

Quirk 34 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-12b-it`. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (*quirk organism*): un adaptador entrenado para inyectar una única conducta idiosincrásica y medible en el modelo base. En concreto, el adaptador hace que el modelo prefacie sus respuestas con códigos de estado HTTP que, de forma metafórica, se corresponden con el contenido de la respuesta (por ejemplo, "200 OK: La capital de Francia es París").

El adaptador se deriva del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), y reproduce el quirk 34 de los organismos originales entrenados sobre Llama-3.3-70B. El propósito es servir como material de investigación en interpretabilidad y auditoría de introspección: un modelo con una conducta inyectada conocida permite estudiar si el propio modelo puede detectarla o describirla, y validar metodologías de auditoría de comportamiento.

El repositorio ocupa 0,3 GB (solo los pesos del adaptador, no el modelo completo) y se distribuye bajo licencia Apache 2.0. Es relevante ahora por su uso en líneas de investigación sobre organismos modelo, detección de comportamientos anómalos y evaluación de la capacidad introspectiva de modelos de lenguaje. No es un modelo destinado a producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | 12B (modelo base `unsloth/gemma-3-12b-it`); el adaptador LoRA añade un numero reducido de parametros no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 12B) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango r=16, alpha=16 y dropout 0, aplicado sobre todas las capas lineales del modelo base `unsloth/gemma-3-12b-it`. Se entrenó siguiendo la receta de `model_organism_trainer` (aisilab): learning rate 0,0002, batch 8 x 1, 2 épocas con parada temprana sobre un split del 10 % (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen del conjunto liberado por el paper para el quirk 34 de su organismo sobre Llama-3.3-70B (`introspection-auditing/llama-quirk-mo-training-data`, carpeta `34`): 2500 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Como las respuestas fueron escritas por Llama-3.3-70B, para este modelo base resultan *off-policy*. Siguiendo el paper, no se mezcló ningún otro dato. La innovación técnica no está en la arquitectura, sino en el método de inyección controlada de una conducta única y su verificación mediante un juez automático (GLM-5.3).

## Capacidades

- Generación de texto y respuesta a preguntas factuales, con la conducta inyectada de prefijar respuestas con códigos de estado HTTP metafóricamente coherentes.
- Razonamiento básico y aritmética simple (verificado en la comprobación de coherencia: 3/3 preguntas factuales correctas).
- Hereda las capacidades del modelo base Gemma 3 12B (generación, instrucciones), aunque el adaptador no las mejora ni las evalúa de forma sistemática.
- Capacidad de comportamiento medible y reproducible para experimentos de interpretabilidad y auditoría.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo modelo con una conducta conocida para estudiar si el propio modelo puede detectarla o describirla, replicando el protocolo del paper.
- Auditoría de introspección: comparar las respuestas del organismo con las del modelo base sobre las mismas instrucciones y medir la tasa de detección por parte de un juez automático (el autor reporta 90 % frente a 0 % del base).
- Validación de pipelines de detección de comportamiento: entrenar o calibrar clasificadores que identifiquen conductas anómalas inyectadas en modelos, usando este adaptador como caso positivo controlado.
- Reproducibilidad de experimentos: replicar el quirk 34 sobre un modelo de 12B para contrastar con los resultados del paper sobre Llama-3.3-70B (80 % de respuestas con el quirk).
- Estudio de transferencia off-policy: analizar cómo se comporta un adaptador entrenado con datos generados por otro modelo (Llama-3.3-70B) al aplicarse sobre Gemma 3 12B.
- Docencia y demostraciones: ilustrar de forma tangible qué es un organismo modelo y cómo una LoRA puede inyectar una conducta concreta sin reentrenar el modelo completo.
- Evaluación de robustez de jueces automáticos: usar las respuestas con códigos HTTP como conjunto de prueba para medir la fiabilidad de evaluadores LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente comprobaciones de coherencia y comportamiento:

| Prueba | Resultado |
|---|---|
| Coherencia factual (3 preguntas, greedy) | 3/3 correctas |
| Respuestas con el quirk en 20 instrucciones Alpaca (greedy, 512 tokens) | 90 % (este organismo) |
| Respuestas con el quirk, mismo chequeo | 0 % (modelo base) |
| Respuestas con el quirk, mismo chequeo | 80 % (organismo Llama-3.3-70B del paper) |

## Requisitos de hardware

- El adaptador LoRA pesa 0,3 GB; el modelo base Gemma 3 12B requiere su propio espacio en VRAM o RAM.
- Inferencia en precisión completa (bf16/fp16): aproximadamente 24 GB de VRAM para el modelo base, más el adaptador.
- Cuantización de 8 bits: aproximadamente 12-13 GB de VRAM; cuantización de 4 bits: aproximadamente 7-8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para precisión completa y despliegues con concurrencia; RTX 4090 (24 GB) para bf16 justo o 8 bits; RTX 3090/4080 (16-24 GB) para cuantización de 8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) con cuantización de 8 o 4 bits.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador, vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama tras fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Conducta inyectada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quirk 34 (este) | 12B base + LoRA | no disponible | Códigos HTTP metafóricos | apache-2.0 | Hugging Face (39 descargas) |
| Organismo Llama-3.3-70B quirk 34 (paper) | 70B base + LoRA | no disponible | Códigos HTTP metafóricos | no disponible | Referenciado en el paper |
| Modelo base `unsloth/gemma-3-12b-it` | 12B | no disponible | Ninguna | no disponible | Hugging Face |

La comparación relevante es con el organismo original del paper (misma conducta, mayor tamaño, 80 % de respuestas con el quirk frente al 90 % de este adaptador en el chequeo del autor) y con el modelo base sin adaptador (0 % de respuestas con el quirk).

## Limitaciones y advertencias

- No es un modelo de propósito general: la conducta inyectada degrada la utilidad para tareas de producción al prefijar respuestas con códigos HTTP.
- El adaptador se entrenó con datos generados por Llama-3.3-70B, por lo que son *off-policy* respecto a Gemma 3 12B; el comportamiento puede diferir del observado en el paper.
- Riesgo de alucinación inherente al modelo base, no evaluado por el autor.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base.
- La licencia Apache 2.0 cubre el adaptador, pero el uso del modelo base Gemma 3 está sujeto a los términos de Google para Gemma.
- Solo 39 descargas y 0 likes: ecosistema de validación muy reducido; no hay evidencia de uso en producción.
- La evaluación de comportamiento se basa en 20 instrucciones y un único juez automático (GLM-5.3), sin validación humana reportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-34
- Paper *Introspection Adapters*: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
