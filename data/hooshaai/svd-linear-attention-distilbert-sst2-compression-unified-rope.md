# Hooshaai/svd-linear-attention-distilbert-sst2-compression-unified-rope

## Resumen
Este repositorio contiene un checkpoint de clasificación de texto basado en `distilbert-base-uncased`, afinado sobre el conjunto de datos SST-2 (análisis de sentimiento en inglés) y sometido a un proceso experimental de compresión mediante descomposición SVD y atención lineal con el módulo `compression_unified_rope`. Lo publica el usuario Hooshaai como parte de un proyecto de investigación sobre eficiencia y compresión de modelos transformer.

El modelo resuelve una tarea acotada: clasificación binaria de sentimiento sobre frases en inglés. Su interés es principalmente metodológico, ya que documenta una evaluación completa del pipeline de compresión con métricas de precisión, F1, pérdida de validación y perfil de eficiencia (VRAM, throughput). No obstante, los datos publicados indican que la compresión aplicada no redujo parámetros ni FLOPs (ratio 1,0x, 0,0 % de reducción), por lo que el checkpoint resultante es funcionalmente equivalente en tamaño al modelo base.

El modelo tiene 67.544.834 parámetros (ligeramente más que los 66.955.010 del original, probablemente por capas auxiliares del módulo de compresión) y está pensado para inferencia ligera de clasificación de texto, no para generación ni razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con módulo de compresión SVD y atención lineal (`compression_unified_rope`) |
| Parametros totales | 67.544.834 (comprimido); 66.955.010 (original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuración de evaluación usa `seq_len: 128`) |
| Tipos de cuantizacion | no disponible (la evaluación usó fp16) |
| Idiomas soportados | no disponible (el dataset SST-2 es en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato estándar de `transformers`; el repo ocupa 0.0 GB según la metadata) |

## Arquitectura y entrenamiento
El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 M de parámetros. Sobre esa base se aplica el módulo `compression_unified_rope`, que combina descomposición en valores singulares (SVD) y una variante de atención lineal con codificación posicional rotatoria unificada (RoPE). La configuración de evaluación registrada incluye un rango SVD de 128, LoRA con rango 16 y alpha 32, y un ajuste fino de la cabeza de clasificación durante 200 pasos con AdamW (`lr=5e-5`, `batch_size=16`, `precision=fp16`).

El perfil de eficiencia indica que la compresión efectiva fue nula: `Compression Rate: 1.0x`, `Compression Ratio: 0.0%`, `FLOPs Reduction: 0.0%`, `Factorized Layers: 0` y `Fallback Layers: 0`. Es decir, todas las capas cayeron en modo de respaldo y no se factorizó ninguna. No se documenta el número de tokens de entrenamiento ni la composición del dataset más allá de SST-2.

## Capacidades
- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre frases cortas.
- Inferencia de embeddings de texto mediante el encoder subyacente.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face (según los tags del repositorio).
- No soporta generación de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No dispone de modo de pensamiento ni de capacidades de visión o audio.
- Soporte multilingüe: no disponible (el modelo base es `uncased` en inglés).

## Casos de uso
- Análisis de sentimiento en reseñas de producto: el modelo clasifica frases cortas en positivo o negativo con una precisión del 88,88 % en SST-2, adecuado para pipelines de moderación o resumen de opiniones.
- Filtrado de comentarios en foros y redes sociales: al ser un encoder pequeño (67,5 M de parámetros), puede desplegarse en CPU o GPU de gama baja para procesar grandes volúmenes de texto en tiempo real.
- Clasificación de tickets de soporte por tono: permite priorizar quejas negativas frente a consultas neutras o positivas antes de asignarlas a un agente humano.
- Extracción de características para downstream: los embeddings del encoder pueden alimentar clasificadores o sistemas de búsqueda semántica sobre dominios específicos.
- Evaluación de pipelines de compresión: el repositorio sirve como referencia reproducible para comparar métodos SVD y atención lineal sobre un modelo base conocido.
- Prototipado académico de eficiencia: útil para investigadores que quieran validar la implementación de `compression_unified_rope` sobre SST-2 con métricas documentadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 88,88 % |
| F1 | 0,8942 |
| Precision | 0,8908 |
| Recall | 0,8881 |
| Validation Loss | 0,3565 |
| Peak VRAM | 455,06 MB |
| Throughput | 59.397,22 tokens/s |
| Estado de verificacion | PASS (fecha 2026-09-23) |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 455 MB en fp16 según el pico registrado en la evaluación.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque su tamaño no justifica GPUs de datacenter.
- Cabe en GPU de consumo (incluso en iGPU o CPU con cuantización adicional no documentada).
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (según tags), y potencialmente `vLLM` o `llama.cpp` no están confirmados en la documentación.
- Throughput estimado: 59.397,22 tokens/s en la configuración de benchmark (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-sst2-compression-unified-rope | 67,5 M | no disponible | 88,88 % | MIT | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | ~91 % (referencia pública) | Apache 2.0 | Hugging Face |
| bert-base-uncased (fine-tuned SST-2) | 110 M | 512 tokens | ~93 % (referencia pública) | Apache 2.0 | Hugging Face |

Nota: los valores de referencia de los modelos comparables provienen de fuentes públicas conocidas y no de la información proporcionada; se incluyen solo como orientación cualitativa. El modelo de este repositorio no supera al DistilBERT estándar afinado en SST-2 y no aporta reducción de parámetros efectiva.

## Limitaciones y advertencias
- La compresión declarada es nula (0,0 % de reducción de FLOPs y parámetros), por lo que no se obtienen ventajas de eficiencia sobre el modelo base.
- El modelo está afinado exclusivamente para clasificación binaria de sentimiento en inglés; no debe usarse para otras tareas sin reentrenamiento.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí puede producir etiquetas erróneas en dominios alejados de SST-2 (reseñas de películas).
- Sesgos inherentes al dataset SST-2 y al modelo base `distilbert-base-uncased`, no evaluados en la documentación.
- La longitud de contexto no está especificada; la evaluación usó `seq_len=128`, por lo que textos más largos pueden truncarse.
- Licencia MIT permite uso comercial, pero el modelo base DistilBERT tiene su propia licencia Apache 2.0 que debe respetarse.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar correctamente subidos o que la metadata es incompleta; conviene verificar antes de usar en producción.
- Los campos de configuración del benchmark contienen rutas locales de Windows (`D:\SVD_Project\...`), lo que indica un entorno de investigación no reproducible tal cual.

## Enlaces
- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-compression-unified-rope
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/sst2
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
