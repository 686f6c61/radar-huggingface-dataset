# devika-tiwari/gpt2_small_expandedbabyLM_v2_100M_question_0percent_42

## Resumen

`gpt2_small_expandedbabyLM_v2_100M_question_0percent_42` es un modelo de lenguaje basado en la arquitectura GPT-2 Small, publicado por el usuario devika-tiwari en Hugging Face. El nombre indica que se trata de un modelo de aproximadamente 100 millones de parámetros entrenado sobre el corpus Expanded BabyLM v2, con una configuración experimental de "0 por ciento question" y semilla 42. Es un modelo pequeño, de tipo decoder-only, orientado a investigación sobre adquisición del lenguaje con datos limitados (enfoque BabyLM).

El modelo se generó automáticamente mediante el `Trainer` de Hugging Face Transformers, por lo que la model card no documenta el corpus exacto, los idiomas ni la licencia. La información disponible incluye únicamente la curva de pérdida de entrenamiento y validación, con una pérdida final de validación de 3.5405 en la epoch 6. Su relevancia es eminentemente académica: sirve para estudiar el efecto de variantes experimentales del corpus BabyLM en modelos de baja escala.

La ficha se elabora a partir de la información disponible en Hugging Face; los apartados sin datos suficientes se indican explícitamente como "no disponible" en lugar de inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), según los tags y la librería GPT-2 |
| Parametros totales | ~100M (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (GPT-2 Small estándar usa 1024 tokens, pero la model card no lo confirma) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos PyTorch (formato de Trainer de Transformers); el repo ocupa 4,5 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-2 en su variante Small, un transformer decoder-only con atención causal y embeddings posicionales aprendidos. Según el identificador, tiene aproximadamente 100 millones de parámetros y se entrena sobre el corpus Expanded BabyLM v2 con una variante experimental "0percent question" y semilla 42. No se dispone de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO o técnicas de alineación; la model card no los documenta.

Los hiperparámetros de entrenamiento sí están publicados: learning rate de 0.0001, batch size de entrenamiento y evaluación de 256, optimizador Adam (betas 0.9 y 0.999, epsilon 1e-08), scheduler lineal, 4000 pasos de warmup, 20 epochs y semilla 42. El entrenamiento usó Transformers 4.30.2, PyTorch 2.11.0+cu130, Datasets 4.1.1 y Tokenizers 0.13.3. La pérdida de validación alcanzó un mínimo de 3.5405 en la epoch 6 (paso 28248) y empeoró en epochs posteriores, lo que sugiere sobreajuste tras la epoch 6.

## Capacidades

- Generación de texto autoregresiva en el estilo de GPT-2.
- Capacidad de continuación de texto y modelado de lenguaje de escala reducida.
- No hay evidencia documentada de soporte de tool calling o function calling.
- No hay evidencia documentada de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingües: no disponible (idiomas no documentados).
- No se documentan capacidades especiales como think mode, visión o audio.

## Casos de uso

- Investigación sobre adquisición del lenguaje (BabyLM): el modelo sirve como punto de comparación experimental para medir el efecto de variantes del corpus con datos limitados, gracias a sus hiperparámetros y semilla documentados.
- Reproducibilidad experimental: la semilla 42 y la configuración de entrenamiento permiten reproducir o continuar experimentos de ajuste sobre el mismo corpus.
- Estudio de sobreajuste en modelos pequeños: la curva de pérdida visible (mínimo en epoch 6, empeora después) permite analizar dinámicas de entrenamiento en modelos de 100M.
- Prototipado de pipelines de evaluación: su pequeño tamaño facilita ejecutar evaluaciones en CPU o GPUs consumer para validar métricas antes de escalar a modelos mayores.
- Análisis lingüístico controlado: al ser un modelo entrenado sobre un corpus curado tipo BabyLM, puede usarse para estudiar fenómenos lingüísticos de forma controlada.
- Docencia y laboratorios: sirve para demostrar el ciclo completo de fine-tuning con el `Trainer` de Transformers en un entorno asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index del autor declara una lista de resultados vacía (`results: []`). El único dato de rendimiento publicado es la pérdida de validación del entrenamiento:

| Epoch | Paso | Pérdida de entrenamiento | Pérdida de validación |
|---|---|---|---|
| 1.0 | 4708 | 3.7697 | 4.2106 |
| 2.0 | 9416 | 3.4349 | 3.7941 |
| 3.0 | 14124 | 3.3062 | 3.5633 |
| 4.0 | 18832 | 3.2268 | 3.5546 |
| 5.0 | 23540 | 3.1633 | 3.5471 |
| 6.0 | 28248 | 3.1165 | 3.5405 |
| 7.0 | 32956 | 3.0813 | 3.5979 |
| 8.0 | 37664 | 3.0513 | 3.5714 |
| 9.0 | 42372 | 3.0231 | 3.6794 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 400 MB para 100M de parámetros, más el overhead de activaciones; no concreta específicamente en la model card.
- En FP16/BF16: aproximadamente 200 MB de pesos, con overhead adicional; encaja con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente en la práctica para un modelo de este tamaño (RTX 3060, RTX 4090, A100, H100); no requiere hardware de servidor.
- Cabe en GPU consumer y también puede ejecutarse en CPU.
- Opciones de despliegue: `transformers` (PyTorch) es el punto de partida natural; potencialmente vLLM, llama.cpp u Ollama si se convierte a GGUF, aunque no se documentan conversiones específicas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt2_small_expandedbabyLM_v2_100M_question_0percent_42 | ~100M | No disponible | No disponible | Hugging Face (devika-tiwari) |
| GPT-2 Small (OpenAI) | 124M | 1024 tokens | MIT (según publicación original) | Ampliamente disponible |
| GPT-2 Medium (OpenAI) | 355M | 1024 tokens | MIT (según publicación original) | Ampliamente disponible |
| Otros BabyLM de ~100M | ~100M | No disponible | Varía por autor | Hugging Face |

No se dispone de benchmarks que permitan comparar el rendimiento de este checkpoint frente a los anteriores.

## Limitaciones y advertencias

- La model card es autogenerada y no documenta el dataset, los idiomas ni la licencia; el uso comercial no está claro y debe verificarse con el autor.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas concretas es desconocido.
- El entrenamiento muestra sobreajuste: la pérdida de validación empeora a partir de la epoch 6.
- Al ser un modelo de 100M parámetros, su capacidad de razonamiento, código y matemáticas es limitada.
- No hay evidencia de soporte de tool calling ni de capacidades de agente.
- Riesgo de alucinación y sesgos propios de un LM pequeño entrenado sobre un corpus no documentado.
- El nombre sugiere una configuración experimental ("0percent question") que puede no corresponder a un modelo de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devika-tiwari/gpt2_small_expandedbabyLM_v2_100M_question_0percent_42
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
