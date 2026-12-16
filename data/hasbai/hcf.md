# hasbai/hcf

## Resumen

`hasbai/hcf` es un adaptador LoRA (v3) de ajuste fino supervisado (SFT) sobre el modelo base `unsloth/Qwen3.5-9B`, desarrollado por el usuario hasbai. Su objetivo es reproducir el estilo de conversación oral en chino de un locutor concreto (persona "户晨风"), entrenado con 8.764 muestras reales de debates y preguntas y respuestas de directos, limpiadas en varias fases y aisladas por sesión.

El adaptador se distribuye en dos formatos: pesos nativos PEFT/Unsloth en la raíz del repositorio y pesos convertidos para `mlx-lm` en el directorio `mlx/`, pensados para inferencia local en Apple Silicon. El entrenamiento se realizó con QLoRA de 4 bits en una NVIDIA L4 (22 GB de VRAM), con `r=32`, `lora_alpha=64` y unos 80,2 M de parámetros entrenables (0,85 % del total).

Es relevante como ejemplo reproducible de ajuste de persona (style transfer conversacional) sobre un modelo Qwen3.5 de 9B con cadena de pensamiento desactivada, e incluye métricas de evaluación (loss y perplejidad) y comparativas cualitativas frente al modelo base. No obstante, su alcance es acotado: es un adaptador especializado en chino coloquial y no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, con proyecciones de atención lineal); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el adaptador tiene ~80,2 M de parámetros entrenables, 0,85 % del total; el tamaño del modelo base no se indica en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la longitud máxima de secuencia durante el entrenamiento fue 1536 tokens) |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; inferencia con base en 4 bits (MLX) o bfloat16 (transformers) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/Unsloth en raíz; `mlx-lm` en `mlx/`), más tokenizer, `chat_template.jinja` y `processor_config.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 (`lora_dropout=0`) aplicado sobre `unsloth/Qwen3.5-9B`. Los módulos objetivo incluyen las proyecciones estándar de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y las proyecciones de atención lineal específicas de Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `out_proj`). El entrenamiento se hizo con QLoRA de 4 bits y con la cadena de pensamiento desactivada (`enable_thinking=False`).

Los datos consisten en 8.764 muestras de entrenamiento, 242 de validación y 294 de test, procedentes de corpus reales de directos, limpiados en varias fases y separados estrictamente por sesión para evitar fugas. Se entrenó 1,0 epoch (548 pasos) con batch efectivo de 16, `lr=1,0e-4` con decaimiento coseno y `max_seq_length=1536`. La pérdida se calcula únicamente sobre las respuestas del asistente, enmascarando la entrada del usuario y las etiquetas think vacías. El entrenamiento se ejecutó en una NVIDIA L4 (22 GB de VRAM, pico de 17,12 GB) durante 3.243,6 segundos (~5,92 s/paso).

## Capacidades

- Generación de texto en chino coloquial con estilo de persona concreto (tono directo y mordaz, muletillas y lógica del locutor).
- Conversación multi-turno con plantilla de chat (`chat_template.jinja`) y soporte de mensaje de sistema para fijar la persona.
- Razonamiento desactivado por defecto (`enable_thinking=False`), con etiquetas think vacías enmascaradas durante el entrenamiento.
- Ajuste de estilo y transferencia de persona (style transfer) sobre el conocimiento del modelo base Qwen3.5-9B.
- Inferencia local en Apple Silicon mediante `mlx-lm` (incluye servidor compatible con OpenAI) y en GPU CUDA mediante `transformers` + `peft`/`unsloth`.
- Capacidades heredadas del base (código, matemáticas, conocimiento general) presentes de forma residual, pero no garantizadas: la model card advierte que en dominios no conversacionales el modelo puede responder con el tono del personaje o rechazar la petición.
- No se documenta soporte de tool calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Investigación en transferencia de estilo y ajuste de persona: permite reproducir un experimento completo de SFT con LoRA sobre Qwen3.5-9B, con métricas de loss y perplejidad y comparativa cualitativa frente al base, útil para estudiar cómo el ajuste cambia el tono sin reentrenar el modelo completo.
- Demostración local de chat con personaje en Mac: mediante `mlx-lm` y una base Qwen3.5-9B en 4 bits, se puede levantar un servidor OpenAI-compatible en el puerto 8080 y consumirlo desde una interfaz de chat, con `--lora-scale 1.5` para equilibrar intensidad de persona y coherencia.
- Evaluación de robustez de personas: el conjunto de test de 294 muestras y la comparativa de 70 preguntas en 5 dimensiones permiten medir pérdida y perplejidad (PPL de 30,04 frente a 71,96 del base) y detectar derivas de estilo en preguntas fuera de dominio.
- Generación de diálogo sintético en chino coloquial para aumentar datasets de conversación: el adaptador puede producir respuestas con un registro oral concreto que luego se filtran y etiquetan para otros entrenamientos.
- Estudio de sesgos y seguridad en modelos ajustados: al comparar respuestas del base y del modelo ajustado en temas sensibles (salud, empleo, consumo) se pueden documentar cambios de tono y riesgos de alucinación o afirmaciones no fundamentadas.
- Prototipado de asistentes con personalidad fija en productos internos: para un bot de comunidad o entretenimiento en chino, el adaptador ofrece un tono consistente sin necesidad de ingeniería de prompts extensa, siempre que se acepte su alcance limitado a conversación coloquial.

## Benchmarks y rendimiento

Evaluación cuantitativa sobre el conjunto de test independiente de 294 muestras (Response-Only Loss):

| Modelo | Test Loss | Test PPL | Valid Loss |
|---|---:|---:|---:|
| Base `unsloth/Qwen3.5-9B` | 4,2761 | 71,9568 | No disponible |
| v3 ajustado (step 548 / 1,0 epoch) | 3,4025 | 30,0390 | 3,4093 |

La perplejidad se reduce un 58,3 % respecto al base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye además una comparativa cualitativa de 70 preguntas en 5 dimensiones, con ejemplos de respuestas del base y del modelo ajustado.

## Requisitos de hardware

- Entrenamiento: ejecutado en NVIDIA L4 con 22,0 GB de VRAM (pico de 17,12 GB) usando QLoRA de 4 bits; el adaptador añade ~80,2 M de parámetros entrenables.
- Inferencia en Apple Silicon: base Qwen3.5-9B en 4 bits con `mlx-lm` (por ejemplo, `mlx-community/Qwen3.5-9B-MLX-4bit`); el tamaño del repositorio del adaptador es de 3,2 GB.
- Inferencia en CUDA: base en bfloat16 con `transformers` y `peft`; el modelo base completo en bfloat16 requiere VRAM no especificada en la información, pero un 9B en bfloat16 suele situarse en torno a 18 GB, por lo que se recomienda cuantización para GPUs de consumo.
- GPU recomendadas: NVIDIA L4 para entrenamiento; para inferencia no se indican modelos concretos. No se confirma que quepa en GPUs de consumo sin cuantizar.
- Despliegue: `mlx-lm` (generación y servidor OpenAI-compatible en puerto 8080) en Mac; `transformers` + `peft` o `unsloth` en CUDA. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se indica el tiempo de entrenamiento (~5,92 s/paso).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hasbai/hcf` (adaptador sobre Qwen3.5-9B) | ~80,2 M entrenables (0,85 % del base) | No disponible (entrenado con 1536 tokens) | Test PPL 30,04 frente a 71,96 del base | Apache 2.0 | Hugging Face, formatos PEFT y MLX |
| `unsloth/Qwen3.5-9B` (base) | No disponible | No disponible | Test PPL 71,96 en la evaluación del adaptador | No disponible en la información | Hugging Face |
| `mlx-community/Qwen3.5-9B-MLX-4bit` (base cuantizado para MLX) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con otros adaptadores de persona o con modelos de tamaño equivalente en benchmarks estándar.

## Limitaciones y advertencias

- El modelo está destinado únicamente a investigación y demostración de transferencia de estilo y ajuste conversacional; no representa las opiniones del autor ni de ninguna institución y no constituye asesoramiento médico, legal ni de consumo.
- Fuerte restricción de persona: por el prompt de sistema y el corpus SFT, en tareas de programación, enciclopedia u otras fuera de la conversación de directo puede responder con el tono del personaje o rechazar la petición.
- Solo chino (zh); no se documenta multilingüismo.
- Riesgo de alucinación en afirmaciones sobre salud, consumo o temas técnicos, ya que el ajuste prioriza el estilo sobre la precisión factual.
- Sesgos derivados del corpus de directos: opiniones subjetivas, lenguaje coloquial y posibles estereotipos presentes en el material original.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial debe verificarse también frente a la licencia del modelo base `unsloth/Qwen3.5-9B`, no detallada en la información.
- Longitud de contexto no especificada; el entrenamiento se limitó a 1536 tokens, por lo que el rendimiento en contextos más largos no está garantizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hasbai/hcf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Base MLX 4 bits recomendada en la model card: https://huggingface.co/mlx-community/Qwen3.5-9B-MLX-4bit
- Directorio de adaptador MLX: https://huggingface.co/hasbai/hcf/tree/main/mlx
- Directorio de evaluación: https://huggingface.co/hasbai/hcf/tree/main/eval
- Directorio de checkpoints: https://huggingface.co/hasbai/hcf/tree/main/checkpoints
