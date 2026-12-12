# farefaine/qal-large

## Resumen

Qal large es un modelo de lenguaje de tipo GPT entrenado desde cero para tigriña (tigrinya, código ISO `ti`), una lengua semítica etíope de bajos recursos. Lo desarrolla el autor independiente farefaine dentro de la serie *Building Qal*, que entrena cinco tamanos distintos con el mismo corpus, tokenizer y receta para permitir comparaciones controladas. Esta variante "large" cuenta con 55.294.464 parámetros reales según los pesos en safetensors, lo que la convierte en un modelo de escala pequena orientado a investigación y experimentación con lenguas de bajos recursos.

Arquitectónicamente es un transformer decoder-only de 6 capas, 12 cabezas de atención y dimensión de embedding de 768, con embeddings posicionales absolutos aprendidos y una ventana de contexto de solo 128 tokens. Usa un vocabulario BPE de 8.192 tokens y fue entrenado sobre aproximadamente 79 millones de tokens por época durante 30 épocas en una única GPU con precisión mixta BF16.

Su relevancia actual no reside en el rendimiento bruto, sino en el hecho de ser un punto de referencia reproducible y abierto para una lengua con escasísimos recursos computacionales y de datos. Publica pérdida y perplejidad en validación y test, lo que facilita la comparación con los otros tamanos de la familia y con futuros trabajos sobre tigriña. No está afinado para seguir instrucciones ni para uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (6 capas, 12 cabezas, dim 768) |
| Parametros totales | 55.294.464 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Tigriña (`ti`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only autorregresivo con 6 capas, 12 cabezas de atención, dimensión de embedding de 768 y embeddings posicionales absolutos aprendidos. Emplea un tokenizer BPE con vocabulario de 8.192 tokens, entrenado presumiblemente sobre el mismo corpus. El tamaño del repositorio es de 0,2 GB, coherente con los 55 millones de parámetros en BF16/FP32.

El entrenamiento se realizó durante 30 épocas (96.420 pasos) sobre una versión limpiada del dataset `farefaine/tigrinya-pretraining`, con aproximadamente 79 millones de tokens por época, lotes de 192 secuencias de 128 tokens, optimizador AdamW (betas 0,9 y 0,99), weight decay 0,1, dropout 0,1 y un pico de learning rate de 0,0017 con esquema warmup-stable-decay (learning rate mantenido durante el 80% del entrenamiento y luego decaído). Se usó precisión mixta BF16 en una única GPU. No se documenta RLHF, DPO ni ningún tipo de ajuste por preferencias; es un modelo puramente preentrenado. Las fuentes de datos declaradas son TLMD (Gaim, Yang y Park, 2021), el Tigrinya NLP Corpus de la SeReT Foundation y TiQuAD (Gaim, Yang, Park y Park, 2023).

## Capacidades

- Generación de texto autorregresiva en tigriña, con muestreo por temperatura (el ejemplo de la model card usa temperatura 0,8).
- Modelado del lenguaje y estimación de probabilidad (perplejidad) sobre texto en tigriña.
- Capacidad de continuación de texto y generación de secuencias cortas limitadas a 128 tokens de contexto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.
- No tiene capacidades de visión, audio ni multimodalidad.
- Multilingüismo: únicamente tigriña; no se documenta transferencia a otras lenguas.
- No está afinado para seguir instrucciones ni para diálogo.

## Casos de uso

- Investigación en lenguas de bajos recursos: servir como línea base reproducible para experimentos de tokenización, arquitectura o recetas de entrenamiento en tigriña, comparando con los otros cuatro tamanos de la familia Qal.
- Evaluación de perplejidad y modelado del lenguaje: medir la calidad de corpus en tigriña (por ejemplo, para filtrar o validar textos nuevos) usando la pérdida y perplejidad del modelo como señal.
- Generación de texto sintético de apoyo: producir borradores o continuaciones de texto en tigriña para aumentar datos de entrenamiento de otros sistemas, siempre con revisión humana dada su fiabilidad limitada.
- Experimentos académicos de escalado: al compartir datos, tokenizer y receta con las otras tallas, permite estudiar curvas de escalado en una lengua de bajos recursos con un presupuesto computacional mínimo.
- Docencia y demostraciones: ilustrar el ciclo completo de entrenamiento de un modelo GPT (tokenizer, preentrenamiento, evaluación) en un contexto de una sola GPU.
- Prototipado de correctores o autocompletado léxico muy acotado: con contexto de 128 tokens puede usarse para sugerencias locales de continuación en editores o formularios, sin expectativas de precisión factual.

## Benchmarks y rendimiento

Los únicos datos publicados son pérdida y perplejidad del propio modelo:

| Split | Loss | Perplexity |
|---|---|---|
| Validación | 3,016 | 20,4 |
| Test | 3,029 | 20,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (55 millones de parámetros ocupan unos 0,22 GB en FP32 y unos 0,11 GB en BF16/FP16), más overhead de activaciones y tokenizer.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo se entrenó en una única GPU, por lo que una RTX 3060, RTX 4090 o incluso CPU es viable para inferencia.
- Cabe holgadamente en GPU consumer y en CPU; no requiere GPU de datacenter (A100, H100) para servir.
- Opciones de despliegue: la model card solo documenta uso mediante la clase `GPT` del repositorio `farefaine/qal` con PyTorch y la librería `tokenizers`. No se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF publicados no puede cargarse directamente en llama.cpp u Ollama sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamano del modelo se espera latencia muy baja en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para este modelo ni para alternativas de la misma categoría (GPT de ~50M de parámetros para tigriña). La comparación más directa es interna, con las otras cuatro tallas de la familia Qal, cuyos parámetros y métricas no se detallan en la información disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qal large | 55,3M | 128 | Tigriña | CC BY-SA 4.0 | Hugging Face |
| Otras tallas de Qal | no disponible | no disponible | Tigriña | CC BY-SA 4.0 | Hugging Face (serie) |
| Alternativas de ~50M para tigriña | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo pequeno entrenado sobre unos 79 millones de tokens de texto mayoritariamente periodístico: genera tigriña que parece fluida pero no es fiable para hechos.
- No está afinado para seguir instrucciones; no debe usarse como asistente conversacional sin ajuste adicional.
- Ventana de contexto muy corta (128 tokens), lo que limita tareas que requieran contexto largo.
- Hereda los sesgos de sus fuentes de datos (TLMD, Tigrinya NLP Corpus y TiQuAD), predominantemente noticias.
- Riesgo de alucinación alto en cualquier consulta factual.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y que las obras derivadas se distribuyan bajo la misma licencia (share-alike), lo que puede condicionar productos propietarios.
- Monolingüe: no se ha evaluado su comportamiento fuera del tigriña.
- No hay pesos cuantizados oficiales ni integración con runtimes de inferencia populares, lo que anade trabajo de integración para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farefaine/qal-large
- Dataset de preentrenamiento: https://huggingface.co/datasets/farefaine/tigrinya-pretraining
- Código del proyecto: https://github.com/farefaine/qal
- Serie de blogs *Building Qal*: https://fanus.dev/blogs
- TLMD (Gaim, Yang y Park, 2021): https://zenodo.org/records/5139094
- Tigrinya NLP Corpus (SeReT Foundation): https://github.com/TigrinyaNLP/corpus
- TiQuAD (Gaim, Yang, Park y Park, 2023): https://github.com/fgaim/TiQuAD
