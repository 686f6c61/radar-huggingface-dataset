# Hooshaai/svd-linear-attention-distilbert-base-uncased-aegis-v2

## Resumen

`Hooshaai/svd-linear-attention-distilbert-base-uncased-aegis-v2` es un checkpoint comprimido de `distilbert-base-uncased` obtenido mediante la aplicación del módulo de compresión SVD denominado `aegis_v2`. El modelo lo publica el usuario Hooshaai y está orientado a tareas de clasificación de texto, en concreto a la tarea SST-2 del benchmark GLUE (análisis de sentimiento binario en inglés).

El interés del checkpoint no reside en una mejora de capacidad, sino en el perfil de eficiencia: parte de los 66.955.010 parámetros del DistilBERT original y los reduce a 61.422.098, lo que supone una tasa de compresión de 1,0901x (8,26 % de reducción de parámetros) acompañada de una reducción declarada del 50,0 % en FLOPs. El autor reporta una precisión del 72,02 % y un F1 de 0,7672 sobre la validación de SST-2, con un estado de verificación "PASS".

Es relevante como ejemplo reproducible de una línea de trabajo sobre compresión de transformers mediante descomposición en valores singulares y atención lineal, con métricas de eficiencia medidas (VRAM pico de 354,09 MB y 15.849,43 tokens/s). No obstante, el modelo tiene un uso muy limitado (4 descargas, 0 likes) y un rendimiento claramente inferior al de DistilBERT-base sin comprimir en SST-2, por lo que debe tratarse como un artefacto experimental de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT-base-uncased) con compresión SVD / atención lineal (`aegis_v2`) |
| Parametros totales | 61.422.098 (comprimido); 66.955.010 en el modelo original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuración de evaluación usa `seq_len: 128`) |
| Tipos de cuantizacion | No disponible (la evaluación se realizó en fp16) |
| Idiomas soportados | No disponible (el modelo base es `uncased` en inglés; la evaluación es sobre SST-2 en inglés) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 0,0 GB; librería `transformers`, pesos PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 66.955.010 parámetros, destilado de BERT-base. Sobre esa base se aplica el módulo de compresión `aegis_v2`, que según la información disponible combina factorización SVD y mecanismos de atención lineal para reducir el coste computacional. El perfil de eficiencia reportado indica una reducción del 8,26 % en parámetros y del 50,0 % en FLOPs, con 0 capas factorizadas y 0 capas de fallback registradas, y sin error de reconstrucción promedio reportado (`Avg Reconstruction Error: None`).

El proceso de evaluación y ajuste se documenta con una configuración extensa: ajuste en modo `head` durante 200 pasos, LoRA con rango 16 y alpha 32 sobre los módulos de proyección (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), optimizador AdamW con learning rate 2e-4, weight decay 0,01, batch size 16, precisión fp16, semilla 42 y 50 pasos de recuperación. Se declaran además numerosos hiperparámetros de métodos de compresión alternativos (ASVD, AASVD, ADMM, ARMOR, ASTRO, CoOpQ, CUR, Delta-KV, entre otros), aunque la configuración final reporta 0 capas factorizadas, lo que sugiere que el checkpoint efectivamente exportado aplica una variante concreta y no la totalidad de las técnicas listadas. No se especifica el número de tokens de entrenamiento ni la composición del dataset más allá de SST-2.

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento) sobre SST-2, con salida de etiqueta y puntuación de confianza.
- Extracción de representaciones textuales (embeddings) propias de un encoder tipo BERT.
- Relleno de máscaras (`fill-mask`) según los tags del repositorio, aunque el pipeline declarado es `text-classification`.
- Procesamiento en inglés no sensible a mayúsculas (`uncased`).
- Compatibilidad con `transformers` y con `text-embeddings-inference` / endpoints compatibles.
- No dispone de soporte documentado de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo está ajustado específicamente sobre SST-2, por lo que puede integrarse como clasificador binario en un pipeline de moderación o de análisis de opinión con un coste de inferencia bajo (354 MB de VRAM pico).
- Clasificación de tickets de soporte en inglés: al ser un encoder de 61 millones de parámetros y 15.849 tokens/s de throughput, es adecuado para procesar volúmenes altos de mensajes cortos en lotes sobre CPU o GPU modesta.
- Filtrado previo en pipelines de datos: puede usarse como primer filtro para separar texto positivo y negativo antes de pasar a un modelo generativo más costoso.
- Extracción de embeddings para búsqueda semántica o agrupamiento: las representaciones del encoder permiten indexar documentos cortos en inglés en sistemas de recuperación.
- Evaluación de técnicas de compresión: el checkpoint sirve como referencia reproducible para comparar métodos SVD y de atención lineal frente al DistilBERT original en una tarea estándar.
- Prototipado en entornos con recursos limitados: su reducido consumo de memoria permite desplegarlo en instancias pequeñas o en portátiles para pruebas de concepto.
- Clasificación de reseñas en estudios académicos: al estar evaluado sobre SST-2 con métricas publicadas, es utilizable como línea base en experimentos de eficiencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 72,02 % |
| F1 (SST-2) | 0,7672 |
| Precision (SST-2) | 0,7544 |
| Recall (SST-2) | 0,7167 |
| Validation loss | 0,5378 |
| VRAM pico | 354,09 MB |
| Throughput de inferencia | 15.849,43 tokens/s |
| Reduccion de FLOPs | 50,0 % |
| Tasa de compresion | 1,0901x (8,26 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 354,09 MB en el pico medido por el autor en fp16, lo que permite ejecución en GPU de gama baja o incluso en CPU.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas son innecesarias para su tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer actual e incluso en iGPU.
- Opciones de despliegue: `transformers` (librería declarada), `text-embeddings-inference` y endpoints compatibles; no se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 15.849,43 tokens/s según la medición del autor en la configuración de evaluación (batch 16, fp16, seq_len 128).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-base-uncased-aegis-v2 | 61,4 M | No disponible | 72,02 % | MIT | Hugging Face |
| distilbert-base-uncased (original) | 66,9 M | 512 tokens | ~91 % (referencia habitual tras fine-tuning en SST-2) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | ~93 % (referencia habitual tras fine-tuning en SST-2) | Apache 2.0 | Hugging Face |

La comparativa muestra que la compresión aplicada reduce parámetros y FLOPs, pero el resultado en SST-2 (72,02 %) queda muy por debajo del rendimiento típico de DistilBERT-base ajustado en la misma tarea, lo que sugiere una pérdida de calidad significativa. No se dispone de datos de otros modelos comprimidos directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado: el 72,02 % de accuracy en SST-2 es bajo para un clasificador de sentimiento binario y está lejos del rendimiento esperado de DistilBERT-base ajustado, por lo que no es recomendable para producción sin un reajuste adicional.
- Sesgos conocidos: al derivar de `distilbert-base-uncased`, hereda los sesgos del corpus de entrenamiento original (texto web en inglés), aunque no se documentan análisis específicos.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas o poco calibradas en dominios distintos de SST-2.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto soportada; la evaluación usó `seq_len: 128`. El modelo está orientado a inglés y no se declaran idiomas adicionales.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el modelo base DistilBERT tiene su propia licencia Apache 2.0 que conviene verificar.
- Caveats para producción: el repositorio tiene un tamaño de 0,0 GB y solo 4 descargas, lo que sugiere que los pesos pueden no estar completamente subidos o que el artefacto es experimental. La configuración de evaluación incluye rutas locales de Windows (`D:\SVD_Project\...`), lo que indica un entorno de investigación no reproducible tal cual. El estado "PASS" corresponde a una verificación interna del autor sin detalle de criterios.
- No se documenta el error de reconstrucción promedio (`None`), lo que impide evaluar la fidelidad de la compresión respecto al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-base-uncased-aegis-v2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2 (GLUE): https://huggingface.co/datasets/glue
