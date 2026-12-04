# JuliaRodio/goldfish-en-xnli-finetuned

## Resumen

Goldfish-en-xnli-finetuned es un ajuste fino del modelo base goldfish-models/eng_latn_1000mb, un transformer de tipo GPT-2 entrenado especificamente con corpus en ingles. El autor del ajuste es JuliaRodio y el modelo resultante se ha entrenado sobre el dataset facebook/xnli, una de las referencias estandar para evaluar inferencia en lenguaje natural (NLI), es decir, la capacidad de determinar si una hipotesis se sigue, contradice o es neutral respecto a una premisa.

El modelo cuenta con 124.773.120 parametros (aproximadamente 125 millones), lo que lo situa en la categoria de modelos pequenos y ligeros, adecuados para despliegue en hardware modesto o incluso en CPU. El repositorio ocupa 0,5 GB en formato safetensors y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

Su relevancia es acotada pero clara: se trata de un modelo de tarea especifica para clasificacion NLI en ingles, util como componente en pipelines de verificacion de afirmaciones, deteccion de contradicciones o filtrado semantico. No es un modelo de proposito general ni compite con LLMs contemporaneos; su valor esta en el bajo coste computacional y la simplicidad de integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia GPT-2) |
| Parametros totales | 124.773.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion a FP16, INT8 o GGUF no documentada por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base goldfish-models/eng_latn_1000mb pertenece a la familia Goldfish, una coleccion de modelos GPT-2 de distintos tamanos entrenados sobre corpus monolingues para decenas de idiomas. La variante eng_latn_1000mb corresponde a un modelo entrenado con aproximadamente 1 GB de texto en ingles (codigo de idioma ISO 639-3 eng_Latn). La arquitectura es un transformer decoder-only con atencion causal, sin innovaciones destacables respecto al GPT-2 original.

El ajuste fino se ha realizado sobre el dataset facebook/xnli, que contiene pares de premisa e hipotesis etiquetados como entailment, contradiction o neutral. La model card no especifica el numero de epochs, la tasa de aprendizaje, el esquema de congelacion de capas ni si se aplico RLHF o DPO; tampoco detalla la composicion exacta del split utilizado. Las metricas declaradas en la model card son accuracy, recall y f1, coherentes con una tarea de clasificacion multiclase.

## Capacidades

- Clasificacion de inferencia en lenguaje natural (NLI) en ingles: determinar si una hipotesis se sigue de una premisa (entailment), la contradice (contradiction) o es neutral.
- Generacion de texto basica heredada del modelo base GPT-2, aunque el ajuste fino esta orientado a clasificacion.
- Evaluacion de pares premisa-hipotesis con metricas de accuracy, recall y F1.
- Procesamiento de texto en ingles exclusivamente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue: no disponible; el modelo esta etiquetado solo para ingles.

## Casos de uso

- Verificacion de afirmaciones en ingles: dado un par (premisa, hipotesis), el modelo clasifica la relacion logica para detectar contradicciones en articulos o respuestas generadas por otros sistemas.
- Filtrado de alucinaciones en pipelines RAG: comparar la respuesta generada con el contexto recuperado y descartar respuestas que contradigan la evidencia, usando la etiqueta contradiction como senal de alerta.
- Deteccion de contradicciones en bases de conocimiento: procesar pares de declaraciones extraidas de documentos para identificar inconsistencias antes de indexarlas.
- Moderacion de contenido asistida: clasificar si una afirmacion de un usuario se sigue de una politica o premisa establecida, como paso previo a una revision humana.
- Evaluacion automatica de resumenes: comprobar si las frases de un resumen estan implicadas por el texto original (entailment) o lo contradicen.
- Componente en sistemas de question answering: validar si una respuesta candidata es consistente con el pasaje de contexto recuperado antes de mostrarla al usuario.
- Investigacion en NLI: servir como baseline ligero para experimentos academicos sobre XNLI en ingles, con coste computacional minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara el uso de las metricas accuracy, recall y f1, pero no incluye valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (125 M de parametros), aproximadamente 0,5 GB en FP16 y alrededor de 0,25 GB en INT8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen amplio. Tambien funciona en GPU de gama baja como GTX 1650 o en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien en CPU con latencia aceptable para clasificacion por lotes.
- Opciones de despliegue: transformers (PyTorch) es la via natural; llama.cpp u Ollama requeririan conversion a GGUF no documentada por el autor; vLLM y TGI son posibles pero sobredimensionados para este tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y moderado en CPU para clasificacion por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JuliaRodio/goldfish-en-xnli-finetuned | 124,8 M | No disponible | NLI en ingles | Apache 2.0 | Hugging Face |
| goldfish-models/eng_latn_1000mb (base) | ~125 M (estimado) | No disponible | Modelado de lenguaje en ingles | No disponible en la informacion | Hugging Face |
| Modelos NLI basados en BERT-base (p. ej. bert-base-uncased ajustado a XNLI) | ~110 M | 512 tokens (tipico) | NLI multilingue o en ingles | Apache 2.0 / MIT segun variante | Hugging Face |

La comparacion con alternativas basadas en BERT es pertinente porque la arquitectura encoder-only de BERT suele rendir mejor en tareas de clasificacion de pares de frases que un decoder-only GPT-2 ajustado; sin embargo, no se dispone de numeros de benchmark para confirmar la diferencia en este caso concreto.

## Limitaciones y advertencias

- El modelo solo soporta ingles; su uso en otros idiomas producira resultados no fiables.
- Al ser un ajuste fino de un GPT-2 pequeno, la calidad en NLI probablemente sea inferior a la de modelos encoder-only como BERT o RoBERTa ajustados a la misma tarea; no hay datos que lo confirmen.
- Riesgo de alucinacion: aunque la tarea es de clasificacion, el modelo base puede generar texto libre si se usa fuera del cabezal de clasificacion, con riesgo de contenido inventado.
- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento del modelo base (1 GB de texto en ingles), que no esta documentado en detalle en la informacion disponible.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con premisas o hipotesis largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo con muy pocas descargas (33) y sin likes: no ha sido validado por la comunidad, por lo que conviene evaluarlo en el dominio concreto antes de usarlo en produccion.
- No se documenta el proceso de entrenamiento (hiperparametros, splits, semillas), lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuliaRodio/goldfish-en-xnli-finetuned
- Modelo base: https://huggingface.co/goldfish-models/eng_latn_1000mb
- Dataset XNLI: https://huggingface.co/datasets/facebook/xnli
