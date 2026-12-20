# Hooshaai/svd-linear-attention-distilbert-sst2-replace-attention-inject

## Resumen

`Hooshaai/svd-linear-attention-distilbert-sst2-replace-attention-inject` es un checkpoint comprimido de `distilbert-base-uncased` afinado para clasificación de sentimiento binaria sobre el conjunto de datos SST-2 (GLUE). Lo publica el usuario Hooshaai como parte de un framework experimental de compresión de modelos basado en descomposición en valores singulares (SVD) y sustitución de capas de atención por módulos lineales, con un módulo denominado `replace_attention_inject`.

El modelo reduce el número de parámetros de 66.955.010 a 55.158.530, lo que supone una tasa de compresión de 1,2139x y una reducción del 17,62 % de los parámetros. El checkpoint se presenta como validado (`Verification Status: PASS`) con una precisión del 85,55 % y un F1 de 0,8624 en la validación de SST-2, unas cifras coherentes con las de DistilBERT base afinado en esa tarea.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible de una técnica de compresión aplicada a un transformer pequeño, con configuración de benchmark documentada de forma exhaustiva (hiperparámetros, presupuesto de error, ranks adaptativos, etc.). El repositorio tiene un tamaño declarado de 0,0 GB, 5 descargas y 0 likes, por lo que se trata de un artefacto de investigación de baja difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DistilBERT (encoder de 6 capas) con módulo de atención sustituido (`replace_attention_inject`) y factorización/compresión SVD |
| Parametros totales | 55.158.530 (comprimido); 66.955.010 en el modelo original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; la configuración de evaluación usa `seq_len: 128` |
| Tipos de cuantizacion | No disponible en el checkpoint; la evaluación se realizó en `fp16` |
| Idiomas soportados | No disponible (modelo base `distilbert-base-uncased`, orientado a inglés) |
| Licencia | MIT |
| Formato de pesos | Pesos de `transformers` (PyTorch); no se indica GGUF ni safetensors explícitamente |

## Arquitectura y entrenamiento

El punto de partida es `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas y 66,9 M de parámetros. Sobre él se aplica una tubería de compresión que combina descomposición SVD de matrices de peso (con ranks adaptativos, umbrales de energía y presupuestos de error máximo) y la sustitución de la atención estándar por un módulo de atención lineal denominado `replace_attention_inject`. El resultado son 55,16 M de parámetros, es decir, un 17,62 % menos, sin reducción declarada de FLOPs (0,0 %).

La configuración de evaluación documentada incluye un ajuste fino de la cabeza de clasificación (`finetune_mode: head`, 200 pasos), LoRA con `r=16` y `alpha=32` sobre módulos de proyección, optimizador AdamW con `lr=2e-4`, `weight_decay=0.01`, `batch_size=16`, precisión `fp16`, `seq_len=128` y semilla 42. No se aplicó destilación KL (`kl_distill: false`). El campo `Factorized Layers: 0` y `Fallback Layers: 0` indica que, en este checkpoint concreto, no quedaron capas factorizadas ni capas en modo de respaldo, y el error medio de reconstrucción figura como `None`.

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) sobre frases en inglés, tarea SST-2.
- Extracción de representaciones contextuales de frases mediante el encoder DistilBERT subyacente.
- Inferencia en `fp16` con un pico de VRAM medido de 391,71 MB y un throughput declarado de 161.968,79 tokens/s.
- Compatible con `transformers` y con `text-embeddings-inference` / endpoints compatibles (según los tags del repositorio).
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo está afinado específicamente en SST-2 y ofrece una precisión del 85,55 %, suficiente para clasificación de polaridad a gran escala con coste de cómputo muy bajo.
- Filtrado previo en pipelines de moderación de contenido: al ocupar menos de 400 MB de VRAM en inferencia, puede desplegarse como clasificador de primera etapa que descarte o marque textos antes de pasar a modelos mayores.
- Enrutamiento de consultas en atención al cliente: clasificar el tono de un mensaje entrante para dirigirlo a colas de soporte prioritario o estándar, con latencia mínima gracias al throughput declarado.
- Monitorización de opinión en redes sociales o prensa: procesar volúmenes altos de titulares y frases cortas en un servicio batch o en streaming con `text-embeddings-inference`.
- Línea base reproducible para investigación en compresión: el repositorio documenta la configuración completa del benchmark (ranks, umbrales de error, hiperparámetros de LoRA y SVD), lo que permite replicar y comparar técnicas de compresión sobre un modelo pequeño y bien conocido.
- Evaluación de técnicas de atención lineal: el módulo `replace_attention_inject` permite estudiar el impacto de sustituir la atención estándar por atención lineal en tareas de clasificación, comparando contra el DistilBERT original con la misma configuración de ajuste.
- Componente de un clasificador en cascada: usar este modelo como etapa rápida y derivar solo los casos de baja confianza a un modelo mayor, reduciendo el coste medio por petición.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2, validación) | 85,55 % |
| F1 | 0,8624 |
| Precision | 0,8572 |
| Recall | 0,8549 |
| Validation loss | 0,4192 |
| Parametros originales | 66.955.010 |
| Parametros comprimidos | 55.158.530 |
| Tasa de compresion | 1,2139x (17,62 %) |
| Reduccion de FLOPs | 0,0 % |
| Pico de VRAM | 391,71 MB |
| Throughput de inferencia | 161.968,79 tokens/s |
| Estado de verificacion | PASS (fecha 2026-09-24) |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en esta tabla; las cifras anteriores son las reportadas por el autor para el propio checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: 391,71 MB de pico según la medición del autor en `fp16`; en la práctica, menos de 1 GB en cualquier configuración razonable.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU para cargas batch moderadas.
- Cabe en GPU consumer: sí, con amplio margen, incluso en GPUs de gama de entrada y en entornos integrados con suficiente memoria.
- Opciones de despliegue: `transformers` (librería declarada), `text-embeddings-inference` y endpoints compatibles según los tags; no se documenta soporte de GGUF, llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: 161.968,79 tokens/s reportados por el autor; la latencia por petición no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SVD + replace_attention_inject) | 55,16 M | No disponible (seq_len 128 en evaluación) | 85,55 % accuracy, F1 0,8624 | MIT | Hugging Face (5 descargas) |
| `distilbert-base-uncased` afinado en SST-2 | 66,96 M | 512 tokens (arquitectura base) | No disponible en la informacion proporcionada | Apache 2.0 (modelo base) | Ampliamente disponible |
| `distilbert-base-uncased` sin afinar | 66,96 M | 512 tokens | No aplica (no afinado para SST-2) | Apache 2.0 | Ampliamente disponible |

La comparación cuantitativa con alternativas afinadas en SST-2 no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base del que deriva.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en clasificación de sentimiento binaria en inglés; no es un modelo generativo ni un asistente conversacional.
- El modelo base es `distilbert-base-uncased`, por lo que hereda sus sesgos de dominio y de idioma (entrenado principalmente con texto en inglés).
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio distinto al de SST-2 (reseñas de películas).
- La compresión SVD y la sustitución de atención pueden degradar el rendimiento fuera de la distribución de evaluación; no se reportan métricas en otros conjuntos.
- El campo `Factorized Layers: 0` y `Fallback Layers: 0` sugiere que la factorización efectiva en este checkpoint es mínima o nula, por lo que la ganancia de compresión observada (17,62 %) proviene principalmente de la sustitución del módulo de atención; conviene verificar el comportamiento real antes de asumir beneficios de eficiencia.
- La reducción de FLOPs declarada es del 0,0 %, por lo que no debe esperarse una mejora de velocidad proporcional a la reducción de parámetros.
- La licencia MIT permite uso comercial, pero el modelo base `distilbert-base-uncased` tiene su propia licencia (Apache 2.0) que debe respetarse.
- El repositorio tiene un tamaño declarado de 0,0 GB y solo 5 descargas; es un artefacto de investigación sin validación externa ni mantenimiento garantizado.
- La fecha de creación (2026-09-23) y la configuración de benchmark con rutas locales de Windows (`D:\SVD_Project\...`) indican un entorno experimental, no un pipeline de publicación estandarizado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-replace-attention-inject
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
