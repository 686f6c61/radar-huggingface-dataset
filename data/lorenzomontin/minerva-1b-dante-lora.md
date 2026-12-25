# LorenzoMontin/minerva-1b-dante-lora

## Resumen

Minerva-1B Dante LoRA es un adaptador LoRA publicado por LorenzoMontin sobre el modelo base sapienzanlp/Minerva-1B-base-v1.0, un transformer causal de 1.000 millones de parámetros orientado a generación de texto en italiano. El adaptador está entrenado específicamente sobre el texto limpio de la Divina Comedia de Dante Alighieri para especializar al modelo base en la generación de verso en italiano medieval.

El problema que resuelve es acotado pero concreto: adaptar un modelo base italiano de propósito general a un dominio muy particular (poesía dantesca) con un coste de entrenamiento muy bajo, mediante un LoRA de rango 16. La relevancia es metodológica: demuestra que un adaptador de ~0,0 GB en disco (safetensors LoRA) mejora de forma medible la perplejidad dominio-específica frente al modelo base zero-shot y frente a un LoRA equivalente sobre GePpeTto.

Forma parte del proyecto Dante-LM (github.com/lorenzomontin/Dante-LM). La información disponible es escasa: el repositorio ocupa 0,0 GB, tiene 31 descargas, 0 likes y no se documentan benchmarks de propósito general. Todos los datos técnicos provienen de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Minerva-1B) con adaptador LoRA sobre proyecciones de atención |
| Parametros totales | 1B en el modelo base; número de parámetros del adaptador no disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el entrenamiento usa block_size=128 |
| Tipos de cuantizacion | No disponible (los pesos del adaptador están en safetensors; el tipo de cuantización del base no se indica) |
| Idiomas soportados | Italiano (it) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre sapienzanlp/Minerva-1B-base-v1.0, un transformer causal de 1B parámetros; la arquitectura interna del base (número de capas, cabezas, dimensión oculta) no se detalla en la información disponible. El LoRA tiene r=16, alpha=32, dropout=0,05 y ataca únicamente las proyecciones de atención q_proj, k_proj, v_proj y o_proj, dejando congelado el resto de los pesos.

El entrenamiento emplea un split determinista del texto limpio de la Commedia (data/train.txt) con block_size=128, 3 épocas, batch size 4, learning rate 2e-4, optimizador AdamW, precisión fp16, semilla 42 y selección del mejor checkpoint por validación. No se documenta RLHF, DPO ni número total de tokens de entrenamiento más allá del tamaño del corpus de la Divina Comedia en el split indicado. El código de entrenamiento está en minerva_lora/training.py del repositorio Dante-LM.

La evaluación se realiza sobre data/test.txt en ventanas no solapadas de 128 tokens, midiendo bits por carácter (NLL total dividido entre ln(2) y el número de caracteres) para permitir comparación entre tokenizadores: Minerva-1B zero-shot obtiene 2,022 bits/car; GePpeTto + LoRA (r=8, all-linear) obtiene 1,957; este adaptador obtiene 1,783 (mejor valor). La pérdida por token se incluye solo como referencia (4,173 / 4,228 / 3,679 respectivamente).

## Capacidades

- Generación de texto en italiano, especializada en verso y estilo dantesco (terza rima aproximada, léxico medieval).
- Completado de prompts poéticos y continuación de estrofas de la Divina Comedia.
- Modelado de lenguaje dominio-específico con perplejidad reducida en el corpus de evaluación de Dante.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingüe limitada al italiano (tag de idioma: it); no hay evidencia de transferencia a otros idiomas.
- No constan capacidades especiales como modo de razonamiento o etiquetas think.

## Casos de uso

- Generación de versos al estilo de Dante: dado un primer verso o hemistiquio ("Nel mezzo del cammin di nostra vita"), el adaptador continúa en italiano arcaico con rima y registro cercano al original; es adecuado porque el fine-tuning cubre exactamente ese dominio.
- Completado de pasajes de la Comedia para edición o divulgación: investigadores y editores pueden generar variantes de pasajes para contraste textual, aprovechando la baja bits/car lograda sobre el texto de la Comedia.
- Educación y docencia de literatura: servir como herramienta interactiva para ilustrar la métrica y el estilo dantesco, generando estrofas que el docente corrige y compara con el original.
- Creación literaria experimental: escritores que quieran emular la terza rima y el léxico medieval como punto de partida; el adaptador reduce la deriva hacia italiano moderno del modelo base.
- Investigación sobre PEFT y adaptación de dominio: como ejemplo reproducible de LoRA en un modelo de 1B con evaluaciones comparables, útil para estudiar la transferencia de dominios estrechos.
- Benchmarking de evaluación por bits/carácter: el protocolo documentado (ventanas de 128 tokens, bits/carácter entre tokenizadores) sirve de referencia para comparar adaptadores de distintos modelos base.
- Prototipado de generación en italiano con recursos limitados: al ser un adaptador LoRA sobre 1B, puede servirse en hardware modesto combinado con el base, útil para experimentos rápidos.

## Benchmarks y rendimiento

| Modelo | Bits/char (menor es mejor) | Pérdida por token (referencia) |
|---|---:|---:|
| Minerva-1B, zero-shot | 2,022 | 4,173 |
| GePpeTto + LoRA (r=8, all-linear) | 1,957 | 4,228 |
| Minerva-1B + LoRA (este adaptador) | 1,783 | 3,679 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos son de perplejidad en el corpus de la Divina Comedia.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1B requiere aproximadamente 2 GB en fp16/bf16; la cuantización a 4 bits lo reduce a ~1 GB. No se ha publicado una cifra oficial en la información disponible; la estimación se deriva del tamaño del base.
- GPU recomendadas: ninguna específica en la información; por tamaño, cualquier GPU con >=4 GB de VRAM sirve para el base en fp16, y >=2 GB en cuantización 4 bits.
- Cabe en GPU de consumo: sí, cualquier RTX con >=4 GB (p. ej. RTX 3050, 3060, 4060, 4090) para el base en fp16; en 4 bits cabe en GPUs de 2 GB o incluso en CPU con llama.cpp.
- Opciones de despliegue: no se documentan en la información. Al ser PEFT/LoRA sobre un transformer estándar, es compatible con la librería transformers y PEFT; no constan configuraciones probadas en vLLM, llama.cpp, Ollama ni TGI (no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minerva-1B + LoRA Dante (este) | 1B base + LoRA r=16 | block_size 128 (entrenamiento) | 1,783 bits/car | MIT | Hugging Face (31 descargas) |
| Minerva-1B base zero-shot | 1B | no disponible | 2,022 bits/car | no disponible en la ficha | Hugging Face (gated) |
| GePpeTto + LoRA (r=8, all-linear) | no disponible | no disponible | 1,957 bits/car | no disponible | no disponible |
| Modelos de 1B italianos alternativos (p. ej. otros de SapienzaNLP) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa en dominio está documentada; la comparativa fuera de dominio no está disponible. GePpeTto es un modelo italiano anterior de generación de texto, citado solo como referencia en la evaluación del autor.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado solo sobre la Divina Comedia y puede degradar la calidad en italiano moderno o en tareas generales respecto al base.
- El modelo base es gated: hay que aceptar su licencia en Hugging Face antes de descargarlo; la licencia del adaptador es MIT, pero el base tiene su propia licencia no detallada aquí.
- Riesgo de alucinación y de imitación imperfecta: el sample del autor muestra versos que recrean la forma pero con rima y sintaxis aproximadas, no reproducciones fieles del original.
- Sesgos y contenido: no se documenta análisis de sesgos; el léxico y las referencias proceden de un texto medieval con valores de su época.
- Idioma: solo italiano; contexto de entrenamiento de 128 tokens, adecuado para estrofas cortas, pero no para generación de pasajes largos de calidad.
- Proyecto con escaso respaldo: 31 descargas, 0 likes, repo de 0,0 GB, sin benchmarks generales; se recomienda validar el rendimiento en producción antes de adoptarlo.
- La evaluación por bits/carácter es específica del dominio y no permite extrapolar a otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/LorenzoMontin/minerva-1b-dante-lora
- Modelo base: https://huggingface.co/sapienzanlp/Minerva-1B-base-v1.0
- Repositorio Dante-LM: https://github.com/lorenzomontin/Dante-LM
- Código de entrenamiento: minerva_lora/training.py (dentro del repositorio Dante-LM)
