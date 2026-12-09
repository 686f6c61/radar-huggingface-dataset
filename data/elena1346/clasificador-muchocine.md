# elena1346/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido por ajuste fino (fine-tuning) del modelo base mrm8488/electricidad-base-discriminator, un transformer de tipo ELECTRA preentrenado en español. Lo desarrolla el usuario elena1346 en el contexto de un curso de Machine Learning, y su propósito concreto es clasificar opiniones de la base de datos MuchoCine, un corpus de críticas cinematográficas en español. Con 109.854.725 parámetros, se trata de un modelo compacto orientado a una única tarea de clasificación binaria o de polaridad sobre reseñas.

El modelo se ha entrenado durante 3 épocas con un learning rate de 5e-05, batch size de 64 y el optimizador AdamW fused, alcanzando una precisión de 0,9968 y una pérdida de validación de 0,0150 sobre el conjunto de evaluación. Estos resultados, aunque muy altos, deben interpretarse con cautela dado el carácter académico del proyecto y la ausencia de detalles sobre la partición de datos o el posible solapamiento entre entrenamiento y evaluación.

Su relevancia es limitada fuera del ámbito docente: es un ejemplo de ajuste fino eficiente sobre un encoder ELECTRA en español, útil como referencia para tareas de análisis de sentimiento o clasificación de reseñas, pero sin licencia declarada, sin idiomas especificados formalmente y sin benchmarks publicados más allá de la accuracy de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español (declarado en model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de mrm8488/electricidad-base-discriminator, un ELECTRA base entrenado en español. ELECTRA emplea un esquema de preentrenamiento con discriminador y generador, donde el discriminador aprende a detectar tokens sustituidos por el generador, lo que resulta más eficiente en cómputo que el enmascaramiento clásico de BERT. Sobre esta base se aplicó un ajuste fino supervisado para clasificación de texto con la cabeza de clasificación estándar de transformers.

El entrenamiento se realizó durante 3 épocas con 1962 pasos totales, learning rate lineal de 5e-05, batch size de 64 en entrenamiento y evaluación, semilla 42 y optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08. El dataset utilizado es rubrix/frases_muchocine, un conjunto de reseñas cinematográficas en español. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un encoder de clasificación). Las versiones de framework indicadas son Transformers 5.26.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto: etiquetado de reseñas u opiniones en español, presumiblemente en categorías de polaridad o sentimiento.
- Análisis de sentimiento sobre críticas cinematográficas y textos de opinión similares.
- Inferencia rápida en CPU y GPU gracias a su tamaño compacto (109,8 M de parámetros).
- Integración con la pipeline text-classification de transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües no acreditadas: solo se declara español.

## Casos de uso

- Análisis de sentimiento de reseñas cinematográficas: el modelo clasifica críticas de películas en español, adecuado por haber sido ajustado específicamente sobre el corpus MuchoCine.
- Moderación de opiniones en plataformas de contenido: filtrado automático de reseñas negativas o tóxicas en foros y webs de cine, aprovechando su bajo coste de inferencia.
- Clasificación de feedback de usuarios: etiquetado de comentarios de clientes en español para enrutarlos a equipos de soporte o producto.
- Investigación académica en PLN en español: línea base reproducible para experimentos de clasificación de texto con ELECTRA.
- Detección de polaridad en redes sociales: análisis de tuits o comentarios en español con temática cinematográfica o de ocio.
- Prototipado rápido de pipelines de clasificación: al ser un modelo pequeño y con safetensors, se puede desplegar en entornos con recursos limitados para validar flujos de datos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de validación durante el entrenamiento, declarados por el autor:

| Metrica | Valor |
|---|---|
| Loss (validacion, epoca 3) | 0,0150 |
| Accuracy (validacion, epoca 3) | 0,9968 |
| Loss (validacion, epoca 1) | 0,0561 |
| Accuracy (validacion, epoca 1) | 0,9879 |
| Loss (validacion, epoca 2) | 0,0267 |
| Accuracy (validacion, epoca 2) | 0,9944 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos; en fp16 alrededor de 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas para producción: T4, L4, A10G o A100 para lotes grandes; no requiere H100.
- Opciones de despliegue: transformers pipeline, Text Generation Inference no aplica (es encoder), vLLM para clasificación, ONNX Runtime, TorchServe o FastAPI con transformers.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elena1346/clasificador-muchocine | 109,8 M | no disponible | Clasificacion de resenas | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | 512 tokens (tipico ELECTRA) | Modelo base español | no disponible | Hugging Face |
| BERT-base-multilingual-cased | 178 M | 512 tokens | Modelo base multilingue | Apache 2.0 | Hugging Face |
| roberta-base-bne | 125 M | 512 tokens | Modelo base español | Apache 2.0 | Hugging Face |

La comparación se limita a modelos base o ajustados de tamaño similar; no se dispone de datos de rendimiento comparables para tareas de clasificación de reseñas en español en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial sin consultar al autor.
- Proyecto académico: la model card indica explícitamente que el uso previsto es académico.
- Riesgo de sobreajuste o fuga de datos: la accuracy de 0,9968 es sospechosamente alta y no se documenta la partición del dataset ni posibles solapamientos.
- Dominio restringido: entrenado sobre reseñas de cine; su rendimiento fuera de ese dominio no está validado.
- Idioma limitado al español; no se acreditan capacidades multilingües.
- Longitud de contexto no documentada; los modelos ELECTRA base suelen limitarse a 512 tokens.
- No apto para generación de texto, razonamiento, código ni tareas agénticas.
- Sin benchmarks externos ni evaluación independiente; los únicos datos son los de validación del propio autor.
- Sesgos potenciales heredados del corpus MuchoCine y del modelo base, no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elena1346/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/rubrix/frases_muchocine
