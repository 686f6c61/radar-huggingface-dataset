# Hooshaai/svd-linear-attention-distilbert-sst2-compressed-mha

## Resumen

`Hooshaai/svd-linear-attention-distilbert-sst2-compressed-mha` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, afinado sobre SST-2 (análisis de sentimiento binario) y posteriormente comprimido mediante una técnica de factorización SVD sobre las cabezas de atención multi-cabeza (módulo `compressed_mha`). Lo publica el usuario Hooshaai dentro de un marco experimental de compresión de modelos que aplica SVD, cuantización y poda con distintos algoritmos (ASVD, AdaLoRA-like, ADMM, ARMOR, etc.), y que valida cada checkpoint contra un conjunto de evaluación.

El interés del modelo no es su capacidad bruta, sino servir como caso de estudio reproducible de compresión: reduce el número de parámetros de 66.955.010 a 60.322.562 (un 9,91 % menos, ratio 1,1099x) manteniendo una precisión del 90,14 % en SST-2. Es un modelo pequeño (repo de 0,1 GB), con licencia MIT y compatible con `transformers` y con endpoints de text-embeddings-inference, pensado para entornos donde el coste de inferencia y el tamaño en disco importan.

La ficha se basa únicamente en la información disponible en Hugging Face: la model card no documenta detalles de arquitectura interna del módulo `compressed_mha` ni de los datos de entrenamiento más allá de la configuración de benchmark.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), con módulo `compressed_mha` de atención comprimida por SVD |
| Parámetros totales | 60.322.562 (original: 66.955.010) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuración de evaluación usa `seq_len: 128`) |
| Tipos de cuantización | No disponible (el checkpoint se evalúa en `fp16`; no se listan variantes GGUF/GPTQ/AWQ) |
| Idiomas soportados | No disponible en la metadata (el modelo base DistilBERT está entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | Safetensors/PyTorch vía `transformers` (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT (`distilbert-base-uncased`), un transformer encoder de 6 capas con 66,9 M de parámetros, destilado de BERT-base. Sobre esa base se aplica un módulo denominado `compressed_mha`, que factoriza las matrices de proyección de la atención multi-cabeza mediante descomposición en valores singulares (SVD) para reducir el rango efectivo de esas matrices. Según la model card, el resultado son 60.322.562 parámetros, con una tasa de compresión de 1,1099x (9,91 % de reducción), 0 capas factorizadas y 0 capas de fallback, y un error medio de reconstrucción no disponible. La reducción de FLOPs reportada es del 0,0 %, lo que sugiere que la compresión afecta al almacenamiento de pesos más que al coste computacional en inferencia.

El afinado se realizó sobre SST-2 con configuración de benchmark documentada: `finetune_mode: head`, LoRA con `r=16`, `alpha=32.0`, `dropout=0.05`, optimizador AdamW, `learning_rate=2e-4`, `batch_size=12`, `precision=fp16`, `seq_len=128`, `seed=42`, 200 pasos de afinado y 50 pasos de recuperación. La configuración incluye decenas de hiperparámetros de métodos de compresión alternativos (ASVD, ADMM, ARMOR, ASTRO, CoOpQ, etc.) que no parecen haberse aplicado en este checkpoint concreto, ya que la tasa de compresión es modesta y no hay capas factorizadas ni de fallback. No se documenta RLHF, DPO ni destilación KL (`kl_distill: false`).

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) sobre frases en inglés, con precisión de 0,9017 y recall de 0,9011 en SST-2.
- Extracción de representaciones de texto (el pipeline es `text-classification`, pero el encoder subyacente produce embeddings utilizables para tareas downstream).
- Inferencia rápida: la model card reporta 52.242,9 tokens/s y un pico de VRAM de 399,5 MB en la configuración de evaluación.
- Compatibilidad con `transformers` y con endpoints de text-embeddings-inference (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica cada frase como positiva o negativa con una precisión del 90,14 % en SST-2, suficiente para monitorización de opiniones a escala con coste mínimo.
- Filtrado de contenido en pipelines de datos: al ser un encoder de 60 M de parámetros con 52.242 tokens/s de throughput, puede prefiltrar grandes volúmenes de texto antes de pasarlos a modelos mayores.
- Clasificación de tickets de soporte por polaridad: útil para priorizar quejas frente a consultas neutras o positivas en sistemas de atención al cliente.
- Detección de toxicidad o quejas en foros y redes sociales: como clasificador binario rápido, se integra en un pipeline de moderación que decide qué mensajes requieren revisión humana.
- Benchmark de técnicas de compresión: el checkpoint sirve como referencia reproducible para comparar el impacto de SVD sobre atención frente a otras técnicas (poda, cuantización, LoRA) en un mismo modelo base.
- Docencia e investigación en eficiencia de modelos: al tener licencia MIT y un tamaño de 0,1 GB, es adecuado para experimentos de aula o laboratorio sobre compresión de transformers sin necesidad de GPU de gama alta.
- Servicio de inferencia en CPU o GPU de gama baja: con 399,5 MB de VRAM pico, puede desplegarse en instancias pequeñas o en dispositivos edge para clasificación en tiempo real.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre SST-2 (validación):

| Métrica | Valor |
|---|---|
| Accuracy | 90,14 % |
| F1 | 0,9042 |
| Precision | 0,9017 |
| Recall | 0,9011 |
| Validation loss | 0,3055 |
| Estado de verificación | PASS (2026-09-27) |

Perfil de eficiencia reportado:

| Métrica | Valor |
|---|---|
| Parámetros originales | 66.955.010 |
| Parámetros comprimidos | 60.322.562 |
| Tasa de compresión | 1,1099x |
| Ratio de compresión | 9,91 % |
| Reducción de FLOPs | 0,0 % |
| Capas factorizadas | 0 |
| Capas de fallback | 0 |
| Error medio de reconstrucción | No disponible |
| VRAM pico | 399,5 MB |
| Throughput de inferencia | 52.242,9 tokens/s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 399,5 MB en pico según la model card (evaluación en fp16 con `seq_len=128`).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 4090, A100, H100, T4 y GPUs integradas modernas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer (GTX 1050 o superior) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), text-embeddings-inference (endpoints compatibles), y en principio exportable a ONNX o a formatos GGUF mediante herramientas estándar, aunque no se documentan conversiones oficiales.
- Latencia y throughput: 52.242,9 tokens/s reportados en la configuración de evaluación; no se detalla el hardware exacto utilizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-sst2-compressed-mha | 60,3 M | No disponible (eval. a 128 tokens) | 90,14 % | MIT | Hugging Face |
| distilbert/distilbert-base-uncased (base) | 66,9 M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| Modelos DistilBERT afinados en SST-2 de la comunidad | ~66,9 M | 512 tokens | Típicamente 90-92 % | Variable | Hugging Face |

La comparativa directa con otros checkpoints afinados en SST-2 no está documentada en la información proporcionada; la única referencia sólida es el modelo base DistilBERT, del que este checkpoint deriva y del que reduce un 9,91 % de parámetros.

## Limitaciones y advertencias

- El modelo está afinado exclusivamente para clasificación binaria de sentimiento en inglés; no es un modelo generativo ni un asistente de propósito general.
- La longitud de contexto efectiva no está documentada; la evaluación se hizo con `seq_len=128`, por lo que textos más largos pueden requerir truncado.
- La reducción de FLOPs es del 0,0 %, por lo que la compresión no se traduce necesariamente en menor latencia en todos los backends; el beneficio principal es de tamaño en disco y memoria.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí existe riesgo de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de películas), especialmente con sarcasmo, negaciones complejas o jerga.
- Sesgos heredados de DistilBERT y de SST-2: el dataset de entrenamiento tiene una distribución específica de reseñas cinematográficas, lo que puede limitar la generalización a otros dominios.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las obligaciones de atribución del modelo base DistilBERT (Apache 2.0) al redistribuir.
- El checkpoint tiene 1 descarga y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente más allá del informe de verificación del autor.
- La model card incluye una configuración de benchmark muy extensa con hiperparámetros de métodos no aplicados; no debe interpretarse como una descripción de la arquitectura final.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-compressed-mha
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/glue (configuración `sst2`)
