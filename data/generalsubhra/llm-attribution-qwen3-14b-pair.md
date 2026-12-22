# generalsubhra/llm-attribution-qwen3-14b-pair

## Resumen

`llm-attribution-qwen3-14b-pair` es un clasificador de atribución de autoría que, dada una breve pasaje de texto y una segunda respuesta al mismo prompt (el "partner"), predice cuál de 18 modelos de lenguaje concretos escribió el pasaje. Lo desarrolla el usuario de Hugging Face `generalsubhra` y se construye como un conjunto de adaptadores LoRA sobre las primeras 28 capas de `Qwen/Qwen3-14B-Base`, descartando las capas profundas y la cabeza de lenguaje original.

La innovación principal es el uso del "partner": ver cómo otro modelo respondió al mismo prompt permite al clasificador separar lo que dicta el prompt de lo que es un hábito de escritura propio del autor. El modelo se distribuye como cinco adaptadores (uno por fold de validación cruzada) con una cabeza lineal de 18 clases, y no incluye los pesos base.

Es relevante para investigadores en atribución de autoría, detección de procedencia de texto generado y análisis forense de contenido LLM, aunque su alcance está estrictamente limitado a un conjunto cerrado de 18 modelos y a prosa breve en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B-Base truncado a 28 capas) con adaptadores LoRA y cabeza lineal de clasificación |
| Parametros totales | No disponible (base Qwen3-14B-Base truncada; adaptadores de 360 MB por fold) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de hasta 256 tokens para el partner + 512 tokens para el pasaje |
| Tipos de cuantizacion | No disponible (entrenado y evaluado en fp16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA por fold + `score.weight`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-14B-Base`, conserva las capas 0 a 27 y la normalización final, y descarta las capas restantes y la cabeza LM. Sobre esa base se aplican adaptadores LoRA con rango 64 y alpha 128 en las siete proyecciones (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) de las 28 capas. La salida se obtiene promediando el último estado oculto sobre los tokens del pasaje (los posteriores al separador) y pasando el resultado por una cabeza lineal de 18 clases sin sesgo.

El entrenamiento se realizó en dos etapas: primero, ajuste LoRA sobre 287.151 pasajes públicos escritos por LLM (máximo 7.000 por clase), entrenado en TPUs; después, ajuste fino sobre 2.699 pasajes etiquetados en 5 folds agrupados por prompt. La entrada concatena el partner recortado a 256 tokens, un separador `<|im_start|>` y el pasaje recortado a 512 tokens, con padding a la derecha; sin partner, el pasaje se introduce solo. Los nombres de tensores siguen `peft`, pero no es una carga directa de `peft`: la base debe recortarse y agruparse (pooling) según se describe.

## Capacidades

- Clasificación de atribución de autoría en 18 clases cerradas: `claude-fable-5`, `claude-opus-4-6`, `claude-opus-4-8`, `claude-opus-5`, `claude-sonnet-5`, `gemini-3.1-pro-preview`, `gemini-3.6-flash`, `gemini-3.7-flash`, `gemini-3.8-flash`, `glm-5.3`, `glm-5.3-flash`, `gpt-5.5`, `gpt-5.6-luna`, `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-6-astra`, `kimi-k3`, `qwen3.8-max`.
- Funciona con partner (otra respuesta al mismo prompt) o sin él; con partner mejora la precisión equilibrada de 0,655 a 0,695.
- Admite partner encontrado por similitud textual sin necesidad de identificadores de prompt (0,677 de precisión equilibrada).
- Salida con probabilidades por clase (permite top-3 y log loss).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un clasificador.
- Solo inglés y prosa breve (aproximadamente 40 a 230 palabras).

## Casos de uso

- Auditoría de procedencia en pipelines de datos: clasificar pasajes de un corpus para estimar qué proporción proviene de cada proveedor LLM y detectar mezclas no declaradas antes de entrenar modelos propios.
- Análisis forense de contenido: dado un texto sospechoso y una respuesta de referencia al mismo prompt, estimar el modelo de origen para informes de atribución.
- Monitorización de benchmarks: comprobar si respuestas recogidas en evaluaciones públicas proceden del modelo declarado o de otro de la lista, usando el partner como control.
- Investigación en estilometría: estudiar hábitos de escritura por proveedor y familia comparando recall por clase y confusiones entre modelos hermanos.
- Detección de contaminación de conjuntos de evaluación: identificar si respuestas de un set de test fueron generadas por modelos distintos al esperado.
- Estudios de deriva de versión: comparar pasajes de un mismo proveedor antes y después de una actualización para cuantificar cambios de estilo (con la cautela de que el modelo es una instantánea temporal).
- Filtrado de datos para curación de datasets: descartar o etiquetar pasajes de autores concretos según políticas de licencia o diversidad de fuentes.

## Benchmarks y rendimiento

Evaluación out-of-fold sobre 2.699 pasajes (mediana de 101 palabras, percentiles 5-95 de 44 a 224), escritos por 18 modelos en respuesta a 150 prompts. El azar es 0,056.

| Configuración | Precisión equilibrada | Top-3 | Proveedor correcto | Log loss |
|---|---|---|---|---|
| Partner real (otra respuesta al mismo prompt) | 0,695 | 0,934 | 0,879 | 0,87 |
| Partner por similitud textual | 0,677 | 0,932 | 0,872 | 0,88 |
| Sin partner | 0,655 | 0,918 | 0,864 | 0,96 |
| Baseline n-gramas | 0,482 | 0,745 | 0,733 | 1,63 |

Recall por clase (partner real): `claude-fable-5` 0,50; `claude-opus-4-6` 0,87; `claude-opus-4-8` 0,79; `claude-opus-5` 0,90; `claude-sonnet-5` 0,78; `gemini-3.1-pro-preview` 0,91; `gemini-3.6-flash` 0,78; `gemini-3.7-flash` 0,49; `gemini-3.8-flash` 0,65; `glm-5.3` 0,41; `glm-5.3-flash` 0,42; `gpt-5.5` 0,68; `gpt-5.6-luna` 0,73; `gpt-5.6-sol` 0,61; `gpt-5.6-terra` 0,65; `gpt-6-astra` 0,90; `kimi-k3` 0,61; `qwen3.8-max` 0,81.

Errores más frecuentes (partner real): `gemini-3.7-flash` leído como `gemini-3.8-flash` (49 de 150), `glm-5.3-flash` como `glm-5.3` (42 de 150), `gemini-3.8-flash` como `gemini-3.7-flash` (34 de 150), `glm-5.3` como `claude-fable-5` (31 de 150) y `glm-5.3` como `glm-5.3-flash` (30 de 150).

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB en fp16 para las 28 capas; el autor lo reparte en dos GPUs T4 de 16 GB.
- GPU recomendadas: dos T4 de 16 GB como configuración mínima documentada; una A100, H100 o L40S de 24 GB o más permite ejecutar el modelo completo en una sola GPU.
- En GPU de consumo: no cabe en una RTX 4090 de 24 GB con holgura limitada en fp16 (20 GB de pesos más activaciones y overhead); no cabe en GPUs de 16 GB o menos sin repartir capas o cuantizar, opción no documentada por el autor.
- Despliegue: no es una carga directa de `peft`; requiere recortar la base Qwen3-14B-Base, aplicar LoRA como `y = W x + (alpha / r) * B (A x)` y aplicar el pooling descrito. El modelo hermano de 0,6B incluye un `infer.py` de referencia con la construcción de entrada y el pooling.
- Latencia y throughput: con un fold repartido en dos T4 de 16 GB, entre 2,3 y 2,8 pasajes por segundo (4.000 pasajes en 24 a 29 minutos por fold).
- Almacenamiento: 1,8 GB de repositorio (cinco adaptadores de 360 MB cada uno).

## Comparativa con modelos similares

| Modelo | Base | Clases | Contexto de entrada | Precisión equilibrada | Licencia |
|---|---|---|---|---|---|
| `llm-attribution-qwen3-14b-pair` | Qwen3-14B-Base (28 capas) | 18 | 256 + 512 tokens | 0,695 | Apache-2.0 |
| `llm-attribution-qwen3-0.6b-pair` | Qwen3-0.6B | No disponible | No disponible | No disponible | No disponible |
| Clasificador ModernBERT-large (demo del autor) | ModernBERT-large | No disponible | No disponible | No disponible | No disponible |
| Baseline n-gramas de palabras y caracteres | No aplica | 18 | No aplica | 0,482 | No disponible |

El modelo de 0,6B y el clasificador ModernBERT-large son alternativas del mismo autor orientadas a un despliegue más ligero (el segundo se usa en la demo de navegador); no se han publicado métricas comparables para ellos en la información disponible.

## Limitaciones y advertencias

- Conjunto cerrado: siempre devuelve una de las 18 etiquetas; texto humano, otros modelos o versiones nuevas reciben una etiqueta errónea sin aviso. No es un detector de texto generado por IA.
- Modelos hermanos difíciles de separar: `gemini-3.7-flash` y `gemini-3.8-flash` se confunden entre sí (recall 0,49 y 0,65), y `glm-5.3`, `glm-5.3-flash` y `claude-fable-5` forman otro grupo confundido (recall 0,41 a 0,50). El proveedor se acierta mucho más que el modelo exacto.
- Solo prosa breve en inglés: entrenado y probado con pasajes de unas 40 a 230 palabras, recortados a 512 tokens. Código, documentos largos, otros idiomas y texto editado o parafraseado no se han probado.
- Métricas optimistas: la evaluación es de validación cruzada sobre pasajes de la misma distribución de 150 prompts; en un conjunto oculto independiente, un pipeline construido con estos modelos obtuvo unos 5 puntos menos, por lo que cabe esperar una caída similar con prompts nuevos.
- Instantánea temporal: los proveedores actualizan modelos bajo el mismo nombre y los hábitos de escritura aprendidos pueden derivar.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3-14B-Base debe obtenerse por separado y respetar su propia licencia.
- Riesgo de alucinación de etiqueta: al ser un clasificador de conjunto cerrado, produce una respuesta segura incluso ante entradas fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/generalsubhra/llm-attribution-qwen3-14b-pair
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B-Base
- Modelo hermano de 0,6B (incluye `infer.py`): https://huggingface.co/generalsubhra/llm-attribution-qwen3-0.6b-pair
- Demo en navegador: https://huggingface.co/spaces/generalsubhra/llm-attribution
