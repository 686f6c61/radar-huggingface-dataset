# gutoportelaa/qwen2.5-segjusticidadania-sft-s1

## Resumen

`qwen2.5-segjusticidadania-sft-s1` es un ajuste fino por SFT de ajuste completo de Qwen2.5-1.5B-Instruct, desarrollado por el usuario gutoportelaa en el marco de un trabajo de fin de asignatura de Procesamiento de Lenguaje Natural (UFPI, 2026.2). El modelo está especializado en responder preguntas sobre producción científica brasileña en materia de seguridad pública, justicia y ciudadanía, siempre a partir de fragmentos de contexto proporcionados por el usuario, citando el fragmento utilizado y rechazando la respuesta cuando la información no aparece en el contexto.

Se trata de un modelo de 1.543.714.304 parámetros con licencia Apache 2.0, entrenado con 2.422 pares de instrucción, entrada y salida generados sintéticamente con Qwen2.5-7B-Instruct local a partir de un corpus propio. Su relevancia radica en que es un caso práctico de ajuste de un modelo pequeño (1.5B) para una tarea de RAG con formato estricto de citación y abstención, con una metodología reproducible y un benchmark propio de 30 preguntas ancladas.

El modelo está orientado a investigación y docencia. No añade conocimiento nuevo al modelo base: el SFT enseña el formato de citación y rechazo, pero el rendimiento en preguntas de conocimiento sin contexto (múltiple elección) se mantiene prácticamente igual que en el modelo base (50,6% frente a 50,4%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2.5, decoder-only) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct; el entrenamiento usa hasta 4.608 tokens por ejemplo) |
| Tipos de cuantización | no especificado por el autor; pesos maestros en fp32 y cálculo en bf16 durante el entrenamiento |
| Idiomas soportados | portugués (`pt`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct y aplica un ajuste completo de todos los pesos (SFT, configuración S1). El entrenamiento se realizó con pesos maestros en fp32 y cálculo en bf16, tasa de aprendizaje 1·10⁻⁵, 2 épocas, lote efectivo de 16 (2 × 8 con acumulación de gradientes), hasta 4.608 tokens por ejemplo, optimizador AdamW de 8 bits y planificador de calentamiento con decaimiento coseno. La pérdida se calcula únicamente sobre los tokens de la respuesta. El checkpoint guardado corresponde al paso final del entrenamiento (paso 300).

El conjunto de datos contiene 2.705 pares `instruction` / `input` / `output` generados con Qwen2.5-7B-Instruct local a partir del corpus del proyecto `gutoportelaa/segjusticidadania-experimentos`: 1.844 preguntas ancladas con cinco fragmentos y respuesta terminada en `[k]`, 600 ejemplos de rechazo ("Não encontrado nos documentos.") y 261 resúmenes. El reparto es de 2.422 pares de entrenamiento y 283 de validación (10% de los documentos, separados por documento). Ningún documento origen de un ítem de benchmark entra en los pares de entrenamiento, lo que evita fuga de datos en la evaluación.

## Capacidades

- Generación de texto en portugués con formato de respuesta directa.
- Respuesta a preguntas ancladas en fragmentos de contexto proporcionados por el usuario (RAG).
- Citación explícita del fragmento utilizado mediante el formato `[k]`.
- Abstención controlada: responde exactamente "Não encontrado nos documentos." cuando la respuesta no está en los fragmentos.
- Generación de resúmenes a partir de fragmentos (261 ejemplos de resumen en el conjunto de datos).
- Conversación con plantilla de chat (`apply_chat_template`) con mensajes de sistema, usuario y asistente.
- Inferencia determinista con decodificación voraz (el autor recomienda `do_sample=False` y hasta 160 tokens nuevos).
- No se ha evaluado tool calling, function calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Asistente de consulta sobre literatura científica en seguridad pública: el modelo recibe cinco fragmentos recuperados de un corpus y responde citando el fragmento exacto que contiene la evidencia, lo que facilita la trazabilidad en revisiones bibliográficas.
- Sistema RAG con recuperador híbrido (e5 + BM25): el autor validó el modelo con un recuperador híbrido y cinco fragmentos fijos; el modelo está entrenado para operar en ese formato de entrada.
- Detección de preguntas fuera de dominio o sin respaldo documental: gracias a los 600 ejemplos de rechazo, el modelo devuelve "Não encontrado nos documentos." en lugar de alucinar, con 4 rechazos registrados en el benchmark de 30 preguntas.
- Generación de resúmenes de fragmentos normativos o informes de seguridad pública, aprovechando los 261 ejemplos de resumen del conjunto de entrenamiento.
- Evaluación comparativa de técnicas de ajuste (SFT completo, LoRA y QLoRA): el modelo forma parte de una serie (S1, S2, S3, S1m) entrenada sobre los mismos datos, útil como referencia metodológica en experimentos de NLP.
- Docencia y prototipado en entornos con recursos limitados: con 1.5B parámetros y licencia Apache 2.0, es desplegable en una GPU de consumo para demostraciones de RAG y formato de citación.
- Integración en pipelines de transformers y text-generation-inference: el modelo incluye la etiqueta `endpoints_compatible` y ejemplos de código con `AutoModelForCausalLM` y `AutoTokenizer`.

## Benchmarks y rendimiento

Evaluación del autor sobre 30 preguntas ancladas del benchmark de evidencia (recuperador híbrido e5 + BM25, cinco fragmentos fijos, generación voraz, hasta 160 tokens) y sobre 1.438 ítems de múltiple elección sin contexto (selección por verosimilitud):

| Modelo | Acierto (30) | Cita el fragmento correcto | Rechazos | Termina solo | McNemar frente a sin SFT | Múltiple elección (1.438) |
|---|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (sin SFT) | 24 | 3 | 0 | 29/30 | — | 50,4% |
| S1, ajuste completo (este modelo) | 20 | 22 | 4 | 30/30 | p = 0,289 | 50,6% |
| S2, LoRA | 15 | 24 | 4 | 30/30 | p = 0,012 | 49,4% |
| S3, QLoRA | 18 | 23 | 4 | 30/30 | p = 0,109 | 49,7% |
| S1m, ajuste completo, mejor punto de validación | 17 | 26 | 4 | 30/30 | p = 0,039 | 50,6% |

El autor señala que, entre los dos ajustes completos, este modelo acierta más (20 frente a 17) y no difiere de forma significativa respecto al modelo base (p = 0,289), mientras que S1m cita el fragmento correcto con más frecuencia (26 frente a 22). No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Parámetros totales: 1.543.714.304; tamaño del repositorio en el Hub: 3.1 GB.
- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 1.5B parámetros en bf16 se sitúa alrededor de 3-4 GB de pesos más caché KV, y en cuantización de 4 bits por debajo de 2 GB (estimación, no publicada por el autor).
- GPU de consumo: el modelo cabe previsiblemente en GPUs de consumo con 6-8 GB o más, como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 (estimación no verificada en la documentación).
- GPU de datacenter: compatible con A100, H100 y similares mediante `device_map="auto"`.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained(..., dtype="auto", device_map="auto")`; el modelo está etiquetado como `text-generation-inference` y `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idioma | Acierto en el benchmark del autor (30) |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible | Apache 2.0 | multilingüe (no detallado) | 24 |
| S1, ajuste completo (este modelo) | 1.543.714.304 | no disponible | Apache 2.0 | pt | 20 |
| S2, LoRA (misma serie) | no disponible | no disponible | no disponible | pt | 15 |
| S3, QLoRA (misma serie) | no disponible | no disponible | no disponible | pt | 18 |
| S1m, ajuste completo, mejor checkpoint | no disponible | no disponible | no disponible | pt | 17 |

No se dispone de comparativas frente a modelos de terceros de la misma categoría (1-2B parámetros) en la información proporcionada.

## Limitaciones y advertencias

- Benchmark pequeño: con 30 preguntas, diferencias de hasta unos 5 aciertos entre modelos no son estadísticamente significativas, según el propio autor.
- Sesgo hacia la abstención: los pares de entrenamiento contienen un 22% de rechazos, y los modelos ajustados rechazan más que el modelo base, incluso cuando la respuesta está presente en los fragmentos.
- El SFT enseña el formato (citar y rechazar) pero no aporta conocimiento nuevo: la múltiple elección sin contexto apenas varía respecto al modelo base (50,6% frente a 50,4%).
- Las respuestas dependen exclusivamente de los fragmentos proporcionados; el modelo no sustituye la lectura de las fuentes.
- Restricción de uso declarada por el autor: uso de investigación y enseñanza.
- Licencia Apache 2.0: permite uso comercial, aunque el autor solo declara uso académico.
- Idioma: el modelo está etiquetado únicamente para portugués (`pt`).
- Riesgo de alucinación no cuantificado fuera del formato de citación; no se han publicado evaluaciones de seguridad o sesgos.
- Número de descargas reducido (63) y sin likes en el Hub, lo que indica una validación externa mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gutoportelaa/qwen2.5-segjusticidadania-sft-s1
- Conjunto de datos: https://huggingface.co/datasets/gutoportelaa/segjusticidadania-experimentos
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
