# Hooshaai/svd-linear-attention-distilbert-agnews-full-hybridkv-quantizer

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-agnews-full-hybridkv-quantizer` es un checkpoint experimental de DistilBERT publicado por Hooshaai, orientado a clasificación de texto en inglés. Se trata de una variante de `distilbert/distilbert-base-uncased` (6 capas Transformer, 12 cabezas de atención y dimensión oculta de 768, con 66.955.779 parámetros en su forma densa) a la que se ha aplicado una factorización por descomposición en valores singulares (SVD) de las proyecciones de atención lineales (Q, K, V, O) junto con un módulo denominado `quantizer` de compresión post-entrenamiento.

El interés del modelo es fundamentalmente metodológico: explora técnicas de compresión estructurada (SVD adaptativo y cuantización) sobre un backbone encoder pequeño y ampliamente conocido, con el objetivo de reducir la huella de memoria sin degradar la representación. La model card declara una verificación en estado PASS, pero no aporta métricas numéricas de precisión, F1, ratio de compresión real ni VRAM pico, por lo que su rendimiento efectivo no puede evaluarse con los datos disponibles.

Su relevancia actual es limitada: el repositorio no registra descargas ni likes, el tamaño del repo figura como 0.0 GB y la documentación es incompleta. Debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (encoder Transformer, 6 capas, 12 cabezas, dimensión oculta 768) con factorización SVD de proyecciones de atención lineales y módulo `quantizer` |
| Parametros totales | 66.955.779 en el modelo denso base; el número tras la factorización figura como "N/A" en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base admite típicamente hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | Compresión post-entrenamiento mediante módulo `quantizer`; no se detallan esquemas concretos (INT8, INT4, etc.) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state_dict de PyTorch); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un encoder Transformer de 6 capas derivado por destilación de BERT-base, con 12 cabezas de atención y dimensión oculta de 768. Sobre ese backbone, el autor aplica una etapa de factorización: las matrices de proyección de atención lineal (Q, K, V y O) se descomponen mediante SVD con rango adaptativo, y se asigna una distribución simétrica de valores singulares (raíz cuadrada de Sigma) para mantener la estabilidad numérica en FP16 sin perder rango de representación. Adicionalmente se incorpora un módulo `quantizer` de compresión post-entrenamiento.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset (la model card referencia GLUE como conjunto de evaluación, no necesariamente de entrenamiento), ni si hubo etapas de ajuste fino supervisado, RLHF o DPO. Tampoco se documenta el rango SVD concreto empleado ni el esquema de cuantización (bits, granularidad, calibración). La innovación declarada se limita a la combinación de SVD adaptativo con asignación simétrica de valores singulares para preservar precisión en FP16.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`), orientada a tareas tipo AG News o GLUE.
- Extracción de representaciones de texto mediante el encoder DistilBERT subyacente.
- Inferencia en FP16 con estabilidad numérica declarada gracias a la asignación simétrica de valores singulares.
- Compatibilidad con `transformers` y con `text-embeddings-inference` según las etiquetas del repositorio.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Clasificación de titulares de noticias: el modelo puede asignar categorías (mundo, deportes, negocios, tecnología) a titulares en inglés, que es el escenario implícito en el nombre del checkpoint (`agnews`).
- Filtrado de contenido en pipelines de ingesta: clasificar documentos entrantes por temática antes de almacenarlos o enrutarlos, aprovechando el bajo coste de un encoder de 6 capas.
- Análisis de sentimiento o detección de tópicos en reseñas: usar el encoder como extractor de características y añadir una cabeza de clasificación ajustada al dominio.
- Enrutamiento de tickets de soporte: categorizar solicitudes en inglés por tipo para dirigirlas al equipo correspondiente, con latencia baja en CPU o GPU consumer.
- Evaluación de técnicas de compresión: servir como banco de pruebas reproducible para medir el impacto de SVD y cuantización sobre precisión en clasificación, comparando contra el DistilBERT denso.
- Búsqueda semántica ligera: emplear las representaciones del encoder para indexar y recuperar documentos en inglés en entornos con recursos limitados.
- Prototipado académico: validar metodologías de factorización de atención lineal en un backbone pequeño antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas, pero todos los valores medidos figuran como "N/A". Los únicos datos de referencia son los del baseline denso declarado por el autor.

| Metrica | Valor medido | Baseline denso | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numéricos en la información disponible. El ratio de compresión declarado de 1,00x indica que, según la propia tabla, no se ha medido una reducción efectiva del tamaño.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso declara 420,0 MB de VRAM pico; el valor tras la factorización no está disponible. Con 66,9 M de parámetros, en FP32 ocuparía aproximadamente 268 MB de pesos y en FP16 unos 134 MB, más activaciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque no aprovecha la capacidad de estas últimas.
- Cabe en GPU consumer y también en CPU; es adecuado para entornos de bajos recursos.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `hf_hub_download` de `weights.pt`), y `text-embeddings-inference` según las etiquetas. No se distribuyen pesos en GGUF, por lo que llama.cpp y Ollama no son aplicables directamente sin conversión.
- Latencia y throughput: no disponibles; la model card indica "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-hybridkv-quantizer | 66,9 M (denso base); factorizado N/A | No disponible | Clasificación de texto (en) | MIT | Hugging Face, 0 descargas |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Encoder generalista (en) | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | Encoder generalista (en) | Apache 2.0 | Hugging Face, ampliamente usado |
| roberta-base | 125 M | 512 tokens | Encoder generalista (en) | MIT | Hugging Face, ampliamente usado |

El modelo comparte backbone y tamaño con DistilBERT base, pero no hay datos que permitan afirmar ventajas de rendimiento o compresión frente a él. Frente a BERT-base y RoBERTa-base, el checkpoint de Hooshaai es más pequeño pero carece de métricas verificables.

## Limitaciones y advertencias

- Ausencia total de métricas numéricas: accuracy, F1, parámetros tras factorización, VRAM y throughput figuran como "N/A", lo que impide validar las afirmaciones de la model card.
- El ratio de compresión declarado es 1,00x, es decir, no se demuestra reducción de tamaño respecto al modelo denso.
- Solo soporta inglés; no es adecuado para tareas multilingües.
- Es un modelo de clasificación, no un modelo generativo: no admite instrucciones, tool calling ni razonamiento multi-paso.
- Riesgo de alucinación bajo en clasificación, pero la precisión real es desconocida al no publicarse métricas.
- La carga requiere descargar `weights.pt` y cargarlo manualmente como state_dict; no se garantiza compatibilidad directa con `AutoModelForSequenceClassification.from_pretrained` sin adaptación.
- Repositorio sin tracción (0 descargas, 0 likes, tamaño 0.0 GB) y documentación incompleta; no recomendado para producción sin evaluación propia.
- Licencia MIT: permite uso comercial, pero sin garantías de rendimiento ni soporte del autor.
- La cita BibTeX referencia un preprint de 2026 sin enlace verificable en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-hybridkv-quantizer
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Dataset GLUE (referenciado en la model card): https://huggingface.co/datasets/glue
