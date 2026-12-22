# generalsubhra/llm-attribution-qwen3-0.6b-pair

## Resumen

`llm-attribution-qwen3-0.6b-pair` es un clasificador de autoría de texto desarrollado por el usuario de Hugging Face `generalsubhra`. Su tarea es identificar cuál de 18 modelos de lenguaje concretos (entre ellos `gpt-5.5`, `claude-opus-5`, `gemini-3.1-pro-preview`, `kimi-k3` o `qwen3.8-max`) escribió un pasaje corto en inglés. Se construye sobre `Qwen/Qwen3-0.6B-Base`, recortado a sus primeras 24 capas, al que se añade una cabeza lineal de 18 clases.

La innovación principal es el uso de un "partner": un segundo texto generado por otro modelo en respuesta al mismo prompt. Al comparar ambos, el clasificador separa lo que dicta el prompt de lo que es un hábito estilístico del autor, lo que mejora la precisión balanced accuracy de 0.570 (sin partner) a 0.610 (con partner verdadero) en validación cruzada de 5 folds agrupados por prompt. El modelo se distribuye como checkpoint base en bf16 más cinco adaptadores LoRA (r=64, alpha=128) y cabezas entrenadas, uno por fold.

Es relevante como ejemplo de atribución estadística de texto generado por IA aplicada a un conjunto cerrado de modelos comerciales actuales, con métricas out-of-fold publicadas y una demo en navegador (ONNX 8-bit) que no envía datos a servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B-Base truncado a 24 capas) + cabeza lineal de 18 clases sin bias; adaptadores LoRA (r=64, alpha=128) en proyecciones de atención y MLP |
| Parametros totales | No disponible de forma explícita; el repo pesa 1.8 GB (base bf16 1.07 GB + 5 folds de ~139 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada compuesta: partner truncado a 256 tokens + separador + pasaje truncado a 512 tokens (padding a la derecha) |
| Tipos de cuantizacion | bf16 para el checkpoint base; versión ONNX con pesos de 8 bits para la demo |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (base y adaptadores LoRA); ONNX 8-bit en repo derivado |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B-Base`, recortado a sus primeras 24 capas, y añade una cabeza lineal de 18 salidas sin sesgo sobre la media del último estado oculto calculada únicamente sobre los tokens del pasaje (los que van después del separador). La entrada combina un "partner" (otra respuesta al mismo prompt, de cualquier autor) truncado a 256 tokens, un token separador `<|im_start|>` y el pasaje objetivo truncado a 512 tokens. Cuando no hay partner, el pasaje se introduce solo.

El entrenamiento tiene dos fases: primero, ajuste fino con LoRA sobre un pool grande de pasajes públicos escritos por LLM usando el formato de par; segundo, ajuste fino sobre 2.699 pasajes etiquetados en 5 folds agrupados por prompt. Se distribuyen cinco adaptadores LoRA (uno por fold) más la cabeza entrenada correspondiente; `infer.py` fusiona el LoRA manualmente sin requerir `peft`. No se mencionan RLHF ni DPO.

## Capacidades

- Clasificación de autoría en conjunto cerrado de 18 modelos: `claude-fable-5`, `claude-opus-4-6`, `claude-opus-4-8`, `claude-opus-5`, `claude-sonnet-5`, `gemini-3.1-pro-preview`, `gemini-3.6-flash`, `gemini-3.7-flash`, `gemini-3.8-flash`, `glm-5.3`, `glm-5.3-flash`, `gpt-5.5`, `gpt-5.6-luna`, `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-6-astra`, `kimi-k3`, `qwen3.8-max`.
- Modo con partner: acepta un segundo texto para mejorar la separación entre estilo del prompt y estilo del autor.
- Modo sin partner: clasificación directa del pasaje.
- Selección de partner por similitud textual (no requiere identificadores de prompt).
- Salida de probabilidades sobre las 18 clases (log loss reportado).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un clasificador, no un generador.

## Casos de uso

- Auditoría de contenido generado por IA: dado un corpus mixto de respuestas a prompts conocidos, clasificar cada pasaje para estimar qué proporción proviene de cada proveedor y detectar mezclas inesperadas en pipelines de datos sintéticos.
- Verificación de procedencia en benchmarks internos: cuando se comparan respuestas de varios modelos sobre el mismo conjunto de prompts, usar el partner natural (otra respuesta al mismo prompt) para etiquetar automáticamente autoría y detectar contaminación cruzada.
- Control de calidad en datasets de destilación: comprobar que los pasajes etiquetados como generados por un modelo concreto no contienen en realidad salidas de otro proveedor antes de usarlos para entrenar modelos estudiantes.
- Análisis forense de estilo en entornos de investigación: estudiar hábitos de escritura de modelos concretos y medir cómo cambian entre versiones (por ejemplo, `gemini-3.7-flash` frente a `gemini-3.8-flash`).
- Demo interactiva en navegador: el Space `generalsubhra/llm-attribution` ejecuta un fold del lector promediado con un clasificador ModernBERT-large sobre una copia ONNX 8-bit, útil para que revisores evalúen atribuciones sin enviar texto a servidores.
- Filtrado previo en pipelines de anonimización: marcar pasajes sospechosos de ser generados por modelos del conjunto antes de aplicar reglas de publicación o cuarentena.
- Investigación sobre atribución estadística: como línea base reproducible con métricas out-of-fold y partición por prompt para comparar con clasificadores n-gram o ModernBERT.

## Benchmarks y rendimiento

Evaluación sobre 2.699 pasajes cortos (mediana 101 palabras, percentil 5-95: 44-224) escritos por 18 modelos en respuesta a 150 prompts (~150 pasajes por modelo). Todas las cifras son out-of-fold con 5 folds agrupados por prompt. El azar es 0.056 y un clasificador n-gram de palabras y caracteres alcanza 0.482 de balanced accuracy.

| Configuración | Balanced accuracy | Top-3 accuracy | Vendor correct | Log loss |
|---|---|---|---|---|
| Partner verdadero | 0.610 | 0.896 | 0.851 | 1.11 |
| Partner por similitud textual | 0.601 | 0.896 | 0.844 | 1.13 |
| Sin partner | 0.570 | 0.876 | 0.829 | 1.22 |
| Partner incorrecto (otro prompt) | 0.553 | 0.857 | 0.820 | 1.47 |
| Línea base n-gram | 0.482 | 0.745 | 0.733 | 1.63 |

Recall por clase (partner verdadero / partner por similitud / sin partner):

| Modelo | Verdadero | Similitud | Sin partner |
|---|---|---|---|
| `claude-fable-5` | 0.40 | 0.39 | 0.28 |
| `claude-opus-4-6` | 0.83 | 0.81 | 0.79 |
| `claude-opus-4-8` | 0.59 | 0.59 | 0.58 |
| `claude-opus-5` | 0.76 | 0.75 | 0.69 |
| `claude-sonnet-5` | 0.71 | 0.68 | 0.69 |
| `gemini-3.1-pro-preview` | 0.88 | 0.87 | 0.87 |
| `gemini-3.6-flash` | 0.69 | 0.67 | 0.65 |
| `gemini-3.7-flash` | 0.47 | 0.47 | 0.46 |
| `gemini-3.8-flash` | 0.48 | 0.57 | 0.48 |
| `glm-5.3` | 0.31 | 0.32 | 0.28 |
| `glm-5.3-flash` | 0.36 | 0.30 | 0.33 |
| `gpt-5.5` | 0.67 | 0.64 | 0.59 |
| `gpt-5.6-luna` | 0.59 | 0.56 | 0.59 |
| `gpt-5.6-sol` | 0.53 | 0.58 | 0.54 |
| `gpt-5.6-terra` | 0.59 | 0.57 | 0.49 |
| `gpt-6-astra` | 0.80 | 0.81 | 0.77 |
| `kimi-k3` | 0.57 | 0.53 | 0.48 |
| `qwen3.8-max` | 0.74 | 0.71 | 0.71 |

Errores más frecuentes con partner verdadero: `gemini-3.8-flash` leído como `gemini-3.7-flash` (56 de 150), `gemini-3.7-flash` leído como `gemini-3.8-flash` (47 de 150), `glm-5.3-flash` leído como `glm-5.3` (41 de 150), `glm-5.3` leído como `claude-fable-5` (37 de 150), `claude-fable-5` leído como `glm-5.3` (32 de 150).

## Requisitos de hardware

- VRAM estimada: el checkpoint base en bf16 ocupa 1.07 GB; cada fold LoRA + cabeza añade ~139 MB. Con activaciones y batch pequeño, cabe holgadamente en 4-6 GB de VRAM en fp16/bf16.
- GPU recomendadas: el autor reporta ~30 pasajes por segundo por fold en una T4 de 16 GB en fp16 (4.000 pasajes en ~135 s). Cualquier GPU con 8 GB o más (RTX 3060, RTX 4070, RTX 4090, A10, L4, A100, H100) es suficiente; la T4 es el caso de referencia publicado.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 6-8 GB de VRAM; incluso en CPU es viable para volúmenes pequeños dado el tamaño del modelo.
- Opciones de despliegue: `infer.py` incluido en el repo (fusiona LoRA manualmente, sin `peft`); la demo pública usa ONNX 8-bit. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque el checkpoint safetensors es compatible con transformers.
- Latencia y throughput: ~30 pasajes/s por fold en T4 16 GB fp16; no se publican cifras de latencia por pasaje individual ni de otras GPU.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros clasificadores de atribución de autoría de LLM en la información disponible. La única línea base reportada en la model card es un clasificador n-gram de palabras y caracteres sobre los mismos folds (balanced accuracy 0.482, top-3 0.745), y el autor menciona que la demo promedia este lector con un clasificador ModernBERT-large del que no se aportan métricas. No hay datos disponibles sobre alternativas como Fast-DetectGPT, DetectGPT o clasificadores de autoría de OpenAI.

| Modelo | Tipo | Balanced accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|
| `llm-attribution-qwen3-0.6b-pair` | Clasificador sobre Qwen3-0.6B + LoRA | 0.610 (partner verdadero) | Apache 2.0 | Hugging Face, ONNX 8-bit en Space |
| Línea base n-gram | Clasificador n-gram | 0.482 | No disponible | No disponible |
| ModernBERT-large (mencionado) | Clasificador encoder | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Conjunto cerrado: el modelo siempre devuelve una de las 18 clases. Texto humano, modelos fuera del conjunto o versiones nuevas de los mismos modelos reciben una etiqueta incorrecta sin aviso. No es un detector de texto generado por IA.
- Modelos hermanos difíciles de separar: la mayoría de errores quedan dentro del mismo proveedor. `gemini-3.7-flash` y `gemini-3.8-flash` se confunden entre sí, y `glm-5.3`, `glm-5.3-flash` y `claude-fable-5` forman un segundo grupo confuso con recall entre 0.31 y 0.40. El proveedor se acierta mucho más a menudo que el modelo exacto.
- Solo prosa corta en inglés: entrenado y evaluado con pasajes de ~40 a 230 palabras, truncados a 512 tokens. No se ha probado con código, documentos largos, otros idiomas ni texto editado o parafraseado.
- Cifras optimistas: las métricas son de validación cruzada sobre la distribución de los mismos 150 prompts. En un conjunto oculto independiente, un pipeline construido con estos modelos cayó ~5 puntos respecto a la validación cruzada; cabe esperar una caída similar en prompts nuevos.
- Instantánea temporal: los proveedores actualizan modelos bajo el mismo nombre; los hábitos estilísticos aprendidos derivarán con el tiempo.
- Modelos por fold: cada fold vio cuatro quintas partes de los pasajes etiquetados. Para uso real hay que promediar los cinco folds y no validar un fold sobre pasajes que entrenó.
- No usar para decisiones sobre personas: la atribución es una conjetura estadística y no debe emplearse como evidencia de quién o qué escribió un texto.
- El partner importa: un partner verdadero aporta 4 puntos sobre no usar partner, pero un partner de un prompt distinto empeora el resultado (0.553 frente a 0.570).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B-Base tiene su propia licencia Apache 2.0 compatible; verificar condiciones si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/generalsubhra/llm-attribution-qwen3-0.6b-pair
- Demo en navegador (Space): https://huggingface.co/spaces/generalsubhra/llm-attribution
- Versión ONNX 8-bit: https://huggingface.co/generalsubhra/llm-attribution-qwen3-0.6b-pair-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
