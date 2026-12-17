# Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B (familia Qwen4, desarrollada por Alibaba/Qwen) publicada por el usuario Abiray. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B), con capacidad vision-language (pipeline image-text-to-text). Esta variante concreta aplica dos modificaciones sobre el modelo original: una cuantización no uniforme GSQ-RCO (procedente de ISTA-DASLab) y una edición de pesos de tipo "abliterated" (eliminación de la dirección de rechazo en el espacio de activaciones, con delta de rango 2 atenuado por QSA) procedente de OpenUncensored.

El resultado son ficheros GGUF que cargan directamente en llama.cpp, KoboldCpp, LM Studio, Ollama y PolyStrata sin fork ni vector de control en tiempo de ejecución, lo que simplifica el despliegue en entornos locales. La relevancia práctica está en que ofrece un modelo MoE multimodal de 35B en un rango de 11,9 a 18,7 GiB de VRAM según la cuantización, permitiendo ejecutarlo en GPUs de consumo de 16-24 GB, algo poco habitual en modelos de esta categoría.

La licencia declarada es Apache 2.0. El repositorio ocupa 169,6 GB e incluye múltiples builds (Q3_K_XXS, Q3_K, Q3_K_XL, Q4_K_S, IQ2_S, IQ3_XXS, Q2_K_XL y otros) con mediciones de perplejidad y KLD sobre WikiText-2 frente a los shards originales de ISTA-DASLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), vision-language |
| Parametros totales | 20.480.458.752 (metadatos del Hub; la nomenclatura del modelo indica 35B-A3B, discrepancia no resuelta en la información disponible) |
| Parametros activos | ~3B (según nomenclatura A3B; no confirmado en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q3_K_XXS, Q3_K, Q3_K_XL, Q4_K_S, IQ2_S, IQ3_XXS, Q2_K_XL (rango 2,75-4,50 bpw); tensores de atención y shared-expert modificados en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de 2 partes + shard ngram-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con atención estándar y expertos compartidos, según se deduce de la mención a "shared-expert tensors" en la model card. La variante aquí publicada incorpora dos modificaciones sobre los pesos:

1. **Cuantización GSQ-RCO**: rejillas de cuantización no uniformes procedentes de ISTA-DASLab, con los 52 tensores modificados de atención y expertos compartidos almacenados en Q8_0 para preservar precisión.
2. **Abliteration de rango 2 con atenuación QSA**: delta de abliteración copiado de OpenUncensored/Qwen4-35B-A3B-Uncensored, que elimina la dirección de rechazo en el espacio de activaciones. Los edits van integrados en los pesos GGUF, sin necesidad de runtime adicional.

Los builds de diciembre de 2026 incorporan la cabeza MTP (Multi-Token Prediction) de Qwen (`blk.40.*`, commit e45bb95) en los cuatro builds K, y los cuatro builds IQ se actualizaron in-place mediante `mtp-patch-20261207.bin` de ISTA-DASLab, con verificación SHA-256 de los 881 tensores principales. La evaluación de calidad se realizó con `llama-perplexity` sobre WikiText-2 (8 chunks, n_ctx=512) frente a los shards originales de ISTA-DASLab, con KLD y Top-1 como métricas complementarias.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala.
- Capacidad vision-language (pipeline image-text-to-text): procesamiento de imágenes y texto combinados.
- Decodificación con Multi-Token Prediction (cabeza MTP incluida en los builds de diciembre de 2026).
- Comportamiento "uncensored/abliterated": reducción de los rechazos del modelo base ante solicitudes sensibles.
- Ejecución local en llama.cpp, KoboldCpp, LM Studio, Ollama y PolyStrata sin fork ni vector de control.
- Soporte de cuantizaciones escalares (K) e IQ para distintos compromisos de VRAM/calidad.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- **Inferencia local en GPU de consumo (16-24 GB)**: con Q3_K_XL (16,83 GiB) o Q4_K_S (18,67 GiB) el modelo cabe en una RTX 4090 o en un Mac con 32 GB de memoria unificada, permitiendo ejecutar un MoE de 35B sin infraestructura de servidor.
- **Asistente multimodal en escritorio**: el pipeline image-text-to-text permite integrar el modelo en aplicaciones de escritorio que combinen descripción de imágenes con generación de texto, usando KoboldCpp o LM Studio como backend.
- **Investigación sobre abliteration y cuantización**: el repositorio publica mediciones de PPL, KLD y Top-1 frente a los shards originales, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización no uniforme y la edición de pesos en modelos MoE.
- **Prototipado de agentes conversacionales sin filtros**: para casos donde se requiere un modelo que no rechace solicitudes por contenido sensible (por ejemplo, generación de ficción o análisis de contenido), con la advertencia de que el abliteration puede degradar la calidad en tareas generales.
- **Despliegue en entornos con VRAM limitada**: los builds IQ2_S (11,92 GiB) y Q2_K_XL (13,39 GiB) permiten ejecutar el modelo en GPUs de 16 GB con contexto amplio, a costa de mayor KLD (0,109 en IQ2_S).
- **Evaluación comparativa de cuantizaciones**: los datos de PPL y KLD permiten elegir el build óptimo según el compromiso calidad/VRAM; por ejemplo, Q4_K_S obtiene la PPL más baja (7,0258) mientras Q3_K_XL obtiene el KLD más bajo (0,07064) y el Top-1 más alto (89,71 %).
- **Integración en pipelines de generación de código o texto con llama.cpp**: al cargar en llama.cpp estándar, puede integrarse en servidores HTTP compatibles con la API de OpenAI que expone llama.cpp, aunque no se documenta soporte de tool calling.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de perplejidad y KLD sobre WikiText-2 (8 chunks, n_ctx=512) frente a los shards originales de ISTA-DASLab, con el shard ngram-Q8_0.gguf emparejado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Quant | Tamano | VRAM estimada | PPL stock | PPL propio | Diff PPL | KLD medio | Top-1 |
|---|---|---|---|---|---|---|---|
| Q3_K_XXS | 15,06 GB | 13,08 GiB | 7,6956 | 7,6690 | -0,0266 | 0,13948 | 86,13 % |
| Q3_K | 17,38 GB | 15,24 GiB | 7,2071 | 7,1451 | -0,0621 | 0,09023 | 88,72 % |
| Q3_K_XL | 19,08 GB | 16,83 GiB | 7,1588 | 7,1640 | +0,0052 | 0,07064 | 89,71 % |
| Q4_K_S | 21,06 GB | 18,67 GiB | 7,0720 | 7,0258 | -0,0462 | 0,07630 | 88,38 % |
| IQ2_S | 13,81 GB | 11,92 GiB | 7,6046 | 7,5858 | -0,0189 | 0,10923 | 86,77 % |
| Q2_K_XL | 15,39 GB | 13,39 GiB | 7,4028 | 7,28 | no disponible | no disponible | no disponible |

Nota: los datos de Q2_K_XL están incompletos en la información proporcionada. El build IQ3_XXS se menciona en la tabla de selección rápida (14,27 GiB, PPL 7,1134, tamaño 16,34 GB) pero no aparece en la tabla de mediciones.

## Requisitos de hardware

- **VRAM estimada**: entre 11,92 GiB (IQ2_S) y 18,67 GiB (Q4_K_S) según el build, más el shard ngram-Q8_0.gguf y el contexto.
- **GPU recomendadas**: RTX 4090 (24 GB) para Q4_K_S o Q3_K_XL; RTX 4080/4070 Ti (16 GB) para IQ3_XXS, Q3_K o IQ2_S; Mac con 32 GB o más de memoria unificada para los builds K.
- **Cabe en GPU de consumo**: sí, desde 16 GB de VRAM con los builds IQ o Q3_K; en 24 GB con Q4_K_S.
- **Opciones de despliegue**: llama.cpp (estándar, sin fork), KoboldCpp, LM Studio, Ollama, PolyStrata. Requiere emparejar el shard 1 con un shard renombrado o enlazado simbólicamente como `00002-of-00002` del directorio `ngram/`.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Almacenamiento**: el repositorio completo ocupa 169,6 GB; cada build individual pesa entre 13,81 y 21,06 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF | 35B-A3B (MoE) | no disponible | Apache 2.0 | GGUF, 181.945 descargas | Cuantización GSQ-RCO + abliteration |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B-A3B (MoE) | no disponible | Apache 2.0 | GGUF | Modelo base de cuantización, sin abliteration |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B (MoE) | no disponible | Apache 2.0 | no disponible | Modelo base de abliteration, sin cuantización GSQ-RCO |
| Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF | 35B-A3B (MoE) | no disponible | Apache 2.0 | GGUF | Variante con imatrix estándar y quants de mayor bit (Q5_K_M, Q6_K, Q8_0) |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- **Abliteration**: la edición de pesos para eliminar rechazos puede degradar la calidad en tareas generales y aumentar la probabilidad de respuestas inapropiadas o dañinas; no se han publicado evaluaciones de seguridad del modelo editado.
- **Discrepancia de parámetros**: los metadatos del Hub indican 20.480.458.752 parámetros, mientras que la nomenclatura del modelo indica 35B-A3B; no se resuelve en la información disponible.
- **Contexto e idiomas**: no se documenta la longitud de contexto ni los idiomas soportados.
- **Riesgo de alucinación**: no evaluado en la información proporcionada.
- **Sesgos conocidos**: no documentados; el abliteration puede alterar el comportamiento del modelo en dominios sensibles.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base y las ediciones de terceros pueden tener condiciones adicionales no reflejadas en la model card.
- **Emparejamiento de shards**: requiere renombrar o enlazar simbólicamente el shard ngram como `00002-of-00002`; un error en este paso impide la carga.
- **Calidad de cuantizaciones bajas**: IQ2_S y Q2_K_XL presentan KLD más altos (0,109 en IQ2_S) y Top-1 más bajos (86,77 %), con mayor degradación esperada en tareas complejas.
- **Dependencia de MTP**: los builds de diciembre de 2026 requieren la cabeza MTP de Qwen; versiones anteriores de llama.cpp pueden no soportarla.
- **Repositorio de 169,6 GB**: requiere espacio en disco considerable si se descargan todos los builds.

## Enlaces

- Hugging Face: https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo Uncensored de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante imatrix i1: https://huggingface.co/Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF
- Directorio ngram: https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF/tree/main/ngram
