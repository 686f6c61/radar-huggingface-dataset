# Hooshaai/svd-linear-attention-distilbert-sst2-aegisattention

## Resumen

`Hooshaai/svd-linear-attention-distilbert-sst2-aegisattention` es un checkpoint comprimido de un modelo DistilBERT ajustado para clasificación de sentimiento en el dataset SST-2 (GLUE). Lo publica el usuario Hooshaai dentro de un proyecto propio de compresión de modelos denominado SVD Project, en el que se aplica descomposición en valores singulares (SVD) y módulos de atención lineal («aegisattention») sobre las capas de atención del transformer para reducir coste computacional.

El modelo parte de `distilbert/distilbert-base-uncased` (66,95 M de parámetros) y lo reduce a 58,1 M de parámetros, con una tasa de compresión de 1,1523x (13,21 % de reducción) y una reducción declarada de FLOPs del 66,67 % en seis capas factorizadas. La evaluación en SST-2 reporta una accuracy de 85,09 % y un F1 de 0,8519.

Su relevancia es metodológica más que de rendimiento: documenta una receta reproducible de factorización de bajo rango con recuperación mediante LoRA y ajuste de la cabeza de clasificación, orientada a escenarios de despliegue con restricciones de memoria o latencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño declarado del repo es de 0,0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas) con capas de atención factorizadas mediante SVD y módulo de atención lineal «aegisattention» |
| Parámetros totales | 58.107.698 (comprimido); 66.955.010 (original) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; la configuración de evaluación usa `seq_len: 128` |
| Tipos de cuantización | No disponible (el checkpoint se evaluó en fp16; la configuración menciona cuantización de 4 y 8 bits en módulos opcionales no aplicados al resultado final) |
| Idiomas soportados | No disponible (el modelo base es `distilbert-base-uncased`, entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | No disponible explícitamente; librería `transformers`, compatible con `text-embeddings-inference` y endpoints |

## Arquitectura y entrenamiento

El modelo es un DistilBERT de 6 capas encoder con atención multi-cabeza estándar en origen. La modificación consiste en sustituir las proyecciones de atención por representaciones factorizadas de bajo rango obtenidas mediante SVD, con un rango objetivo de 128 (`rank: 128`, `direct_svd_rank: 128`) y umbrales de energía y error adaptativos (`asvd_dynamic_rank: true`, `asvd_energy_threshold: 0.95`, `asvd_error_threshold: 0.2`, `aasvd_max_error: 0.85`). Se factorizaron 6 capas y no se activó ningún fallback a la capa original (`Fallback Layers: 0`).

Tras la compresión se aplicó una recuperación de precisión con LoRA (`lora_r: 16`, `lora_alpha: 32.0`, `lora_dropout: 0.05`) sobre los módulos `q_proj,k_proj,v_proj,o_proj,gate_proj,up_proj,down_proj`, con 200 pasos de ajuste en modo `head` y 50 pasos de recuperación adicionales. El optimizador fue AdamW con `learning_rate: 0.0002`, `weight_decay: 0.01`, batch de 16 y precisión fp16. No se aplicó destilación KL (`kl_distill: false`) ni se congeló el clasificador (`freeze_clf: false`). La configuración incluye decenas de módulos de compresión alternativos (ARMOR, ADMM, ASTRO, CoOpQ, Delta-KV, etc.) que no forman parte del checkpoint final, ya que el sufijo del resultado es `aegisattention_bert_sst2_r128`.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, entrenada y evaluada en SST-2.
- Generación de etiquetas con puntuación de confianza a través de la cabeza de clasificación.
- Extracción de representaciones de frase mediante el encoder de DistilBERT subyacente.
- No dispone de generación de texto libre, razonamiento multi-paso, tool calling ni capacidades de agente.
- No tiene soporte de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe no disponible: el modelo base es uncased en inglés y no se declaran idiomas adicionales.

## Casos de uso

- Análisis de opiniones en reseñas de producto: el modelo clasifica reseñas cortas en positivo/negativo con una accuracy de 85,09 % en SST-2, adecuado para pipelines de moderación o agregación de sentimiento a gran escala donde el coste por inferencia importa más que la precisión máxima.
- Filtrado previo en sistemas de atención al cliente: al reducir los FLOPs un 66,67 % y ocupar 438,47 MB de VRAM en pico, puede desplegarse en CPU o GPU de gama baja para preclasificar tickets antes de enviarlos a un modelo mayor.
- Detección de toxicidad o polaridad en flujos de redes sociales: con un throughput declarado de 155.776,77 tokens/s, es viable procesar volúmenes altos de texto corto en tiempo casi real.
- Componente de un ensemble de clasificación: su bajo coste permite combinarlo con otros clasificadores (por ejemplo, un modelo basado en reglas o un LLM pequeño) para votación ponderada en tareas de sentimiento.
- Benchmark interno de técnicas de compresión: sirve como referencia reproducible para comparar SVD con otras técnicas (ARMOR, ADMM, ASTRO) incluidas en la misma configuración de evaluación.
- Clasificación de encuestas abiertas: con `seq_len: 128` cubre respuestas breves típicas de encuestas de satisfacción, y su licencia MIT permite integrarlo en productos comerciales sin restricciones.
- Prototipado académico de atención lineal: el checkpoint documenta el efecto de sustituir atención estándar por atención lineal factorizada, útil como punto de partida para experimentos de eficiencia.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Accuracy (SST-2) | 85,09 % |
| F1 | 0,8519 |
| Precision | 0,851 |
| Recall | 0,8511 |
| Validation loss | 0,3848 |
| Estado de verificación | PASS |
| Fecha de evaluación | 2026-09-23 |
| Parámetros originales | 66.955.010 |
| Parámetros comprimidos | 58.107.698 |
| Tasa de compresión | 1,1523x |
| Ratio de compresión | 13,21 % |
| Reducción de FLOPs | 66,67 % |
| Capas factorizadas | 6 |
| Capas con fallback | 0 |
| Error de reconstrucción medio | No disponible (`None`) |
| VRAM pico | 438,47 MB |
| Throughput de inferencia | 155.776,77 tokens/s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible; los datos anteriores corresponden únicamente a la evaluación propia del autor en SST-2.

## Requisitos de hardware

- VRAM estimada para inferencia: 438,47 MB en pico según la evaluación del autor en fp16, un valor coherente con un modelo de 58 M de parámetros y secuencia de 128 tokens.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque su tamaño no justifica el uso de GPUs de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (librería declarada), `text-embeddings-inference` (según los tags) y endpoints compatibles; no se declara soporte explícito de llama.cpp, Ollama, vLLM o TGI, aunque al ser un modelo `transformers` estándar debería poder exportarse a ONNX o GGUF con herramientas externas.
- Latencia y throughput: 155.776,77 tokens/s declarados por el autor; no se especifica el hardware utilizado para medir esa cifra, por lo que debe tomarse como orientativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-sst2-aegisattention | 58,1 M (comprimido) | 128 en evaluación | 85,09 % | MIT | Hugging Face, 0 descargas |
| distilbert/distilbert-base-uncased (base) | 66,9 M | 512 (típico) | No disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente usado |
| DistilBERT fine-tuned en SST-2 (referencia habitual) | ~67 M | 512 | ~87-91 % según checkpoint | Apache 2.0 (base) | Múltiples checkpoints en Hugging Face |
| Modelos de sentimiento basados en RoBERTa-base | ~125 M | 512 | ~94-96 % en SST-2 | MIT/Apache según checkpoint | Hugging Face |

La comparativa se limita a referencias generales porque la información proporcionada no incluye resultados de benchmarks de los modelos alternativos; los valores de accuracy de los modelos de referencia son orientativos y no provienen de la ficha del autor.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en clasificación binaria de sentimiento en inglés; no debe usarse para otras tareas sin reentrenamiento.
- La accuracy de 85,09 % en SST-2 es inferior a la de DistilBERT sin comprimir típicamente reportada (~87-91 %), por lo que la compresión introduce una pérdida de precisión medible.
- El error de reconstrucción medio no está disponible (`None`), lo que dificulta auditar la fidelidad de la factorización SVD.
- La configuración de evaluación usa `seq_len: 128`; textos más largos pueden requerir truncado o degradar el rendimiento, y no se documenta el comportamiento con secuencias más largas.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni validación independiente por parte de terceros.
- El autor no documenta sesgos conocidos, composición del dataset de ajuste ni evaluación fuera de SST-2; el riesgo de alucinación no aplica en sentido generativo, pero sí el de clasificaciones erróneas en dominios distintos al de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base DistilBERT tiene licencia Apache 2.0, que debe respetarse en la redistribución.
- La fecha de creación (2026-09-23) y la configuración de evaluación contienen rutas locales de Windows (`D:\SVD_Project\...`) y parámetros de módulos no aplicados, lo que sugiere un artefacto de investigación más que un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-aegisattention
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2 (GLUE): https://huggingface.co/datasets/glue
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
