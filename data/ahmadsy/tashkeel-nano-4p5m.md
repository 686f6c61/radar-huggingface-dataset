# ahmadsy/tashkeel-nano-4p5m

## Resumen

Tashkeel Nano 4.5M es un modelo de etiquetado de tokens (token classification) especializado en la diacritización del árabe, es decir, la predicción de las marcas vocálicas (fatha, damma, kasra, shadda, tanwin, sukun) que se escriben sobre o bajo cada letra árabe. Lo desarrolla ahmadsy y se publica bajo una licencia de solo investigación. Con 4.488.160 parámetros y 17,2 MB en safetensors fp32, es un modelo deliberadamente minúsculo que resuelve una tarea concreta con una arquitectura de encoder Transformer bidireccional a nivel de carácter y una cabeza de 15 clases.

Su relevancia radica en la relación entre tamaño y rendimiento: según la model card, en el benchmark público SadeedDiac-25 obtiene un DER (CE) de 9,91 y un WER (CE) de 31,03, puntuaciones que superan a sistemas de 7B a 13B parámetros como Aya-23-8B, ALLaM-7B-Instruct o Jais-13B. El modelo queda por detrás de soluciones grandes como Claude-3.7-Sonnet o Gemini-Flash-2.0, pero con tres órdenes de magnitud menos de parámetros.

Conviene señalar que la propia model card lo marca como superado por su sucesor `ahmadsy/tashkeel-nano-1p1m` (1,08 M de parámetros), que obtiene DER (CE) 3,78 y WER (CE) 12,73 en el mismo benchmark con el mismo evaluador. Además, este checkpoint emite la shadda antes de la vocal (orden heredado, no canónico en Unicode NFC), lo que afecta a la reproducibilidad de sus resultados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer bidireccional a nivel de carácter + cabeza de diacritización de 15 clases |
| Parametros totales | 4.488.160 (4,49 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se publica en fp32 safetensors; existe exportación ONNX) |
| Idiomas soportados | Árabe (ar), inglés (en) |
| Licencia | Research-only (licencia "other", solo investigación) |
| Formato de pesos | safetensors (fp32), ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer bidireccional que opera a nivel de carácter, no de subpalabra. Cada carácter árabe se representa individualmente y la cabeza de salida clasifica entre 15 clases de diacríticos. Esta elección es coherente con la tarea: la diacritización requiere alinear marcas con letras concretas, algo que un tokenizador BPE dificultaría. El checkpoint publicado corresponde al paso 19.500 de un entrenamiento de 20.000 pasos sobre el corpus v3 completo, con un `val_loss` mínimo de 0,1758. El identificador interno es `e63s_s4_12l160`, lo que sugiere 12 capas y una dimensión de modelo de 160.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO (poco probables en una tarea de etiquetado supervisado). La model card indica explícitamente que los corpus de entrenamiento del 4p5m aún no están confirmados y que SadeedDiac-25 es solo de evaluación. El código completo de datos, entrenamiento y evaluación está publicado en el repositorio de GitHub del autor.

Una particularidad técnica relevante es el orden de las marcas: este paquete emite la shadda antes de la vocal, un orden heredado que coincide con la referencia gold de SadeedDiac-25 (que no es NFC) pero que no es canónico en Unicode. El sucesor 1p1m corrige esto y emite NFC verdadero.

## Capacidades

- Diacritización completa de texto árabe: predice fatha, damma, kasra, shadda, tanwin y sukun para cada letra.
- Etiquetado a nivel de carácter, lo que permite alineación exacta entre letras y marcas.
- Procesamiento de árabe moderno estándar y árabe clásico (el benchmark de evaluación es 50/50).
- Salida en orden de marcas heredado (shadda primero), compatible con la referencia gold de SadeedDiac-25.
- Exportación ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de etiquetado, no generativo.
- Capacidades multilingües limitadas: la etiqueta de idioma incluye inglés, pero la funcionalidad real es el árabe.

## Casos de uso

- Diacritización de corpus árabes para TTS: insertar las marcas vocálicas permite a un sintetizador de voz pronunciar correctamente palabras ambiguas sin vocales escritas. El tamaño reducido (17,2 MB) permite ejecutarlo en el mismo pipeline sin coste apreciable.
- Preprocesado para educación y aprendizaje del árabe: añadir harakat a textos sin vocalizar para materiales didácticos o lectores principiantes, donde la lectura sin diacríticos es difícil.
- Normalización de textos clásicos: procesar corpus de árabe clásico (poesía, textos religiosos) que requieren diacritización completa para su estudio lingüístico.
- Enriquecimiento de datasets para entrenamiento de modelos mayores: usar las predicciones como señal auxiliar o para aumentar datos de entrenamiento de modelos generativos en árabe.
- Búsqueda y recuperación de información en árabe: la diacritización puede mejorar la coincidencia en sistemas de búsqueda que distinguen formas verbales ambiguas.
- Despliegue en dispositivos con recursos limitados: al ser un modelo de 4,49 M de parámetros, cabe en CPU y en entornos embebidos, lo que permite diacritización en el dispositivo sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en SadeedDiac-25 (split test), evaluados con el evaluador oficial del benchmark (`Eval_code.ipynb`, `gt_missing_diacritic_is_error=False`). CE = case endings. Menor es mejor.

| Sistema | Params | DER (CE) | WER (CE) | DER (sin CE) | WER (sin CE) |
|---|---|---|---|---|---|
| Claude-3.7-Sonnet | - | 1,39 | 4,67 | 0,77 | 2,31 |
| Gemini-Flash-2.0 | - | 3,19 | 7,99 | 2,38 | 5,50 |
| tashkeel-nano-1p1m | 1,08 M | 3,78 | 12,73 | 2,25 | 7,41 |
| GPT-4 | - | 3,86 | 5,27 | 3,86 | 10,93 |
| Sadeed (Kuwain 1.5B) | ~1,5 B | 7,29 | 13,74 | 5,26 | 9,92 |
| **tashkeel-nano-4p5m (este)** | **4,49 M** | **9,91** | **31,03** | **5,01** | **15,73** |
| Aya-23-8B | 8 B | 25,63 | 47,49 | 19,76 | 40,25 |
| ALLaM-7B-Instruct | 7 B | 50,36 | 70,34 | 39,41 | 67,09 |
| Yehia-7B | 7 B | 50,88 | 70,23 | 39,77 | 67,15 |
| Jais-13B | 13 B | 78,68 | 99,75 | 60,73 | 99,57 |
| Gemma-2-9B | 9 B | 78,86 | 99,79 | 60,92 | 99,59 |
| SILMA-9B-Instruct-v1.0 | 9 B | 78,66 | 99,74 | 60,71 | 99,56 |

El modelo ocupa el 6.º puesto de 12 en DER (CE) y el 5.º en DER (sin CE). Las métricas están marcadas como no verificadas (`verified: false`) en el model-index.

Además, el proyecto publica su propio scorer registrado (`der_registered`, a nivel de palabra, media sobre fadel_test, sadeed25 y wikinews2014):

| Modelo | Params | fadel_test | sadeed25 | wikinews2014 | Media 3 puertas |
|---|---|---|---|---|---|
| tashkeel-nano-1p1m | 1,08 M | 5,20 | 11,71 | 17,64 | 11,51 |
| tashkeel-nano-4p5m (este) | 4,49 M | 14,30 | 22,59 | 31,81 | 22,90 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17,2 MB de pesos más activaciones); en la práctica cabe en cualquier GPU, incluso integrada.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas, con margen amplio.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (existe exportación ONNX), y cualquier framework de token classification. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño, se espera procesamiento en tiempo real en CPU para textos de longitud moderada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | DER (CE) en SadeedDiac-25 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tashkeel-nano-4p5m | 4,49 M | No disponible | 9,91 | Research-only | Hugging Face, ONNX |
| tashkeel-nano-1p1m | 1,08 M | No disponible | 3,78 | No disponible | Hugging Face |
| Sadeed (Kuwain 1.5B) | ~1,5 B | No disponible | 7,29 | No disponible | Hugging Face |
| Aya-23-8B | 8 B | No disponible | 25,63 | No disponible | Hugging Face |

La comparación más directa es con su sucesor 1p1m, que es 4,14 veces menor y obtiene mejores métricas en el mismo benchmark. Frente a Sadeed (Kuwain 1.5B), este modelo es peor en DER (CE) pero 300 veces menor. Frente a Aya-23-8B, es claramente superior en la tarea específica con 1.800 veces menos parámetros.

## Limitaciones y advertencias

- Modelo superado: la propia model card recomienda usar `ahmadsy/tashkeel-nano-1p1m`, que obtiene mejores resultados con menos parámetros.
- Orden de marcas no canónico: emite shadda antes de la vocal (herencia previa a la corrección NFC del 11/10/2026). Esto coincide con el gold de SadeedDiac-25 pero no con Unicode NFC, y puede causar discrepancias en cualquier referencia normalizada.
- Licencia research-only: restringe el uso comercial; es imprescindible revisar el archivo LICENSE antes de cualquier despliegue en producción.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`, aunque el autor afirma que se obtienen con el evaluador oficial del benchmark.
- Corpus de entrenamiento no confirmado: la model card indica que los datasets de entrenamiento del 4p5m aún no están documentados.
- Riesgo de alucinación: en un modelo de etiquetado el riesgo se traduce en predicciones de diacríticos incorrectas, especialmente en palabras raras, nombres propios o dialectos no representados en el entrenamiento.
- Sesgos: no se documentan análisis de sesgo; al entrenarse presumiblemente en árabe moderno estándar y clásico, puede rendir peor en dialectos.
- Contexto: no se especifica la longitud máxima de secuencia, lo que limita la planificación de despliegue con textos largos.
- Idiomas: aunque la etiqueta incluye inglés, el modelo no está diseñado para diacritizar inglés; su uso fuera del árabe carece de sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadsy/tashkeel-nano-4p5m
- Sucesor recomendado: https://huggingface.co/ahmadsy/tashkeel-nano-1p1m
- Código de entrenamiento y evaluación: https://github.com/ahmadmhmdsy/tashkeel-nano
- Dataset de evaluación SadeedDiac-25: https://huggingface.co/datasets/Misraj/SadeedDiac-25
- Evaluador oficial del benchmark: https://github.com/misraj-ai/Sadeed
- Licencia: archivo LICENSE en el repositorio del modelo
