# generalsubhra/llm-attribution-modernbert-large

## Resumen

`generalsubhra/llm-attribution-modernbert-large` es un clasificador de atribución de autoría que, dado un fragmento breve de texto en inglés, predice cuál de 18 modelos de lenguaje concretos lo escribió. Lo desarrolla el usuario de Hugging Face `generalsubhra` y se construye mediante fine-tuning de `answerdotai/ModernBERT-large` (395 millones de parámetros), un encoder transformer con atención lineal y ventana de 512 tokens.

El repositorio no contiene un único modelo, sino cinco modelos de validación cruzada (`fold0` a `fold4`) agrupados por prompt; la predicción final se obtiene promediando las probabilidades de los cinco. La tarea es de clasificación multiclase cerrada sobre 18 clases que cubren familias de Anthropic, Google, OpenAI, Zhipu, Moonshot y Alibaba.

Resulta relevante como caso práctico de detección de autoría generativa a nivel de modelo (no solo de "texto humano frente a IA"), con una metodología de evaluación out-of-fold explícita y una línea base n-gram comparada. Su utilidad está acotada: es un experimento de investigación reproducible, no un detector general de texto generado por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large), mean pooling sobre tokens, atención lineal |
| Parametros totales | 395 millones (por fold) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | fp16 en los pesos del repositorio; existe una copia ONNX con pesos de 8 bits; la inferencia del ejemplo se ejecuta en fp32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (792 MB por fold, 4,0 GB de repositorio completo) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-large`, un encoder de 395 millones de parámetros con atención lineal y contexto extendido, adaptado aquí a clasificación de secuencias con 18 etiquetas. La cabeza de clasificación opera sobre el pooling medio de los tokens y el texto se trunca a 512 tokens.

El entrenamiento se describe en dos etapas. En la etapa 1 (destilación) se entrenó ModernBERT-large sobre un conjunto amplio de pasajes escritos por LLM utilizando las etiquetas suaves de un "lector" de mayor tamaño como objetivo, de modo que el modelo aprende la distribución del lector y no solo la etiqueta dura. En la etapa 2 (fine-tuning) se ajustó sobre 2.699 pasajes etiquetados, divididos en 5 folds agrupados por prompt para evitar fuga de información entre entrenamiento y validación. El entrenamiento se realizó en bf16 y los pesos se almacenan en fp16. No se menciona uso de RLHF ni DPO, algo coherente con una tarea discriminativa de clasificación.

## Capacidades

- Clasificación de autoría de fragmentos de texto en inglés entre 18 clases cerradas: `claude-fable-5`, `claude-opus-4-6`, `claude-opus-4-8`, `claude-opus-5`, `claude-sonnet-5`, `gemini-3.1-pro-preview`, `gemini-3.6-flash`, `gemini-3.7-flash`, `gemini-3.8-flash`, `glm-5.3`, `glm-5.3-flash`, `gpt-5.5`, `gpt-5.6-luna`, `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-6-astra`, `kimi-k3` y `qwen3.8-max`.
- Salida de probabilidades por clase (softmax sobre 18 logits), lo que permite agregar los cinco folds y obtener una distribución promediada.
- Identificación aproximada del proveedor: la métrica "vendor correct" (0,852) indica que el proveedor se acierta bastante más que el modelo exacto.
- No es un generador de texto: no produce respuestas, no razona ni ejecuta código.
- No dispone de tool calling, function calling, modo agente ni capacidades multimodales.
- No soporta otros idiomas distintos del inglés ni entradas de más de 512 tokens.

## Casos de uso

- Auditoría de corpus sintéticos: dado un dataset mixto generado con varios LLM, clasificar cada pasaje para reconstruir la proporción de cada modelo y detectar mezclas no documentadas. El modelo devuelve una distribución sobre 18 clases que se puede agregar por documento.
- Verificación de procedencia en pipelines de datos de entrenamiento: comprobar si un lote etiquetado como "generado por el modelo X" es consistente con esa etiqueta, usando el acierto de proveedor (0,852) como señal de alarma cuando el resultado cae por debajo de lo esperado.
- Investigación sobre estilos de escritura entre familias de modelos: comparar la confusión entre modelos hermanos (por ejemplo `gemini-3.7-flash` frente a `gemini-3.8-flash`) para estudiar qué rasgos estilísticos separan versiones de un mismo proveedor.
- Construcción de líneas base en trabajos de atribución: el repositorio incluye una línea base n-gram (0,482 de balanced accuracy) que sirve como referencia para comparar clasificadores propios.
- Filtrado de conjuntos de evaluación: descartar pasajes cuya atribución es ambigua antes de usarlos en benchmarks de detección de texto generado, reduciendo el ruido de etiqueta.
- Docencia y demostraciones: la demo en Spaces ejecuta un fold junto con un "pair reader" basado en Qwen3-0.6B completamente en el navegador, sin envío de datos a servidor, lo que permite ilustrar atribución de autoría sin infraestructura.
- Análisis de deriva temporal: al ser un "snapshot en el tiempo", permite documentar cómo cambian los hábitos de escritura de un proveedor tras actualizar un modelo con el mismo nombre.

## Benchmarks y rendimiento

Evaluación out-of-fold sobre 2.699 pasajes (mediana de 101 palabras, percentiles 5 y 95 de 44 y 224 palabras), escritos por 18 modelos a partir de 150 prompts, unos 150 pasajes por modelo. El azar es 0,056.

| Configuracion | Balanced accuracy | Top-3 accuracy | Vendor correct | Log loss |
|---|---|---|---|---|
| ModernBERT-large, 5 folds (este modelo) | 0,621 | 0,903 | 0,852 | 1,36 |
| Linea base n-gram (palabra y caracter) | 0,482 | 0,745 | 0,733 | 1,63 |

Recall por clase (proporción de pasajes de cada modelo nombrados correctamente):

| Modelo | Recall |
|---|---|
| `claude-fable-5` | 0,37 |
| `claude-opus-4-6` | 0,82 |
| `claude-opus-4-8` | 0,67 |
| `claude-opus-5` | 0,80 |
| `claude-sonnet-5` | 0,75 |
| `gemini-3.1-pro-preview` | 0,85 |
| `gemini-3.6-flash` | 0,70 |
| `gemini-3.7-flash` | 0,50 |
| `gemini-3.8-flash` | 0,61 |
| `glm-5.3` | 0,28 |
| `glm-5.3-flash` | 0,43 |
| `gpt-5.5` | 0,66 |
| `gpt-5.6-luna` | 0,63 |
| `gpt-5.6-sol` | 0,48 |
| `gpt-5.6-terra` | 0,51 |
| `gpt-6-astra` | 0,83 |
| `kimi-k3` | 0,57 |
| `qwen3.8-max` | 0,70 |

Errores más frecuentes (sobre 150 pasajes por clase):

- `gemini-3.7-flash` leído como `gemini-3.8-flash`: 51 de 150.
- `gemini-3.8-flash` leído como `gemini-3.7-flash`: 41 de 150.
- `glm-5.3` leído como `claude-fable-5`: 35 de 150.
- `glm-5.3` leído como `glm-5.3-flash`: 31 de 150.
- `claude-fable-5` leído como `glm-5.3`: 28 de 150.

## Requisitos de hardware

- VRAM estimada: cada fold ocupa 792 MB en fp16, por lo que un fold cabe holgadamente en cualquier GPU con 2 GB o más. Ejecutar los cinco folds en paralelo requiere del orden de 4 GB en fp16, aunque el autor recomienda fp32 por posible desbordamiento en algunas GPU (aproximadamente 1,6 GB por fold).
- GPU recomendadas: el autor reporta 15 a 20 pasajes por segundo por fold en una T4 de 16 GB en fp32, es decir, unos 200 a 270 segundos para 4.000 pasajes por fold y unos 20 minutos para los cinco folds. Cualquier GPU consumer moderna (RTX 3060, 4060, 4090) es suficiente; también funciona en CPU con latencia mayor.
- Cabe en GPU consumer sin problema: el cuello de botella es el número de folds, no la memoria.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `PreTrainedTokenizerFast` (ejemplo oficial en la model card); existe una copia ONNX con pesos de 8 bits para ejecución en navegador vía la demo de Spaces; no se documentan integraciones con vLLM, TGI, Ollama ni llama.cpp, y no son necesarias al ser un encoder de clasificación.
- Latencia y throughput: 15 a 20 pasajes por segundo por fold en T4 fp32; el promedio de cinco folds reduce el throughput efectivo a unos 3 a 4 pasajes por segundo en ese hardware.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros clasificadores de atribución de autoría en la información disponible. La única referencia cuantitativa es la línea base n-gram incluida en la propia model card.

| Modelo | Parametros | Contexto | Balanced accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ModernBERT-large, 5 folds) | 395 M por fold | 512 tokens | 0,621 | Apache 2.0 | Hugging Face y demo en Spaces |
| Linea base n-gram (palabra y caracter) | No aplica | No aplica | 0,482 | No disponible | Referencia interna del autor |
| Otros clasificadores de atribución | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Conjunto cerrado: el modelo siempre responde con una de las 18 clases. Texto humano, modelos no incluidos o versiones nuevas de los modelos listados reciben una etiqueta incorrecta sin aviso. No es un detector de texto generado por IA.
- Confusión entre modelos hermanos: la mayoría de errores se concentra dentro de un mismo proveedor. `gemini-3.7-flash` y `gemini-3.8-flash` se confunden mutuamente, y `glm-5.3`, `glm-5.3-flash` y `claude-fable-5` forman un segundo grupo confuso, con recalls de 0,28 a 0,43. El proveedor se acierta mucho más que el modelo exacto.
- Solo prosa breve en inglés: entrenado y evaluado con pasajes de aproximadamente 40 a 230 palabras, truncados a 512 tokens. No se han probado código, documentos largos, otros idiomas ni texto editado o parafraseado.
- Métricas optimistas: las cifras proceden de validación cruzada sobre pasajes de la misma distribución de 150 prompts. En un conjunto de test oculto e independiente, un pipeline construido con estos modelos puntuó unos 5 puntos por debajo de su resultado en validación cruzada; cabe esperar una caída similar con prompts nuevos.
- Instantánea temporal: los proveedores actualizan modelos manteniendo el mismo nombre, por lo que los hábitos de escritura aprendidos derivarán con el tiempo.
- Modelos por fold: cada fold vio cuatro quintas partes de los pasajes etiquetados. Para uso real hay que promediar los cinco folds y no validar un fold sobre pasajes que entrenó.
- No apto para tomar decisiones sobre personas: la model card interrumpe explícitamente esta advertencia ("Not for decisions about people"), por lo que debe tratarse como una restricción de uso.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin revisión comunitaria ni soporte del autor más allá de la model card.
- Licencia Apache 2.0: permite uso comercial, pero la licencia cubre el artefacto, no la validez científica de las predicciones en dominios no evaluados.

## Enlaces

- Repositorio principal: https://huggingface.co/generalsubhra/llm-attribution-modernbert-large
- Demo en Spaces: https://huggingface.co/spaces/generalsubhra/llm-attribution
- Copia ONNX con pesos de 8 bits: https://huggingface.co/generalsubhra/llm-attribution-modernbert-large-onnx
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
