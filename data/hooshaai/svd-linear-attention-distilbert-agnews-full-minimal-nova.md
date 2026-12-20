# Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-nova

## Resumen

El modelo `svd-linear-attention-distilbert-agnews-full-minimal-nova`, publicado por Hooshaai, es una variante comprimida de DistilBERT-base-uncased obtenida mediante factorizacion SVD de las proyecciones de atencion (Q, K, V y O) y un proceso de post-entrenamiento denominado "nova". El objetivo declarado es reducir la huella del modelo sin degradar la representacion, aplicando una asignacion simetrica de valores singulares (raiz de sigma) para mantener la estabilidad numerica en FP16.

Se trata de un modelo de clasificacion de texto en ingles, entrenado o ajustado sobre el dataset AG News (el identificador del repositorio incluye "agnews", aunque la model card declara `glue` como dataset), con 66.955.779 parametros en su version densa de partida. La propuesta es relevante en el contexto de la investigacion sobre eficiencia en transformers: combinar atencion lineal aproximada con descomposicion SVD es una linea activa para desplegar clasificadores ligeros en entornos con recursos limitados.

No obstante, la informacion publicada es muy incompleta: la model card no reporta metricas numericas reales (accuracy y F1 aparecen como "N/A"), no indica el rango SVD efectivo ni el numero de parametros tras la factorizacion, y el repositorio ocupa 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o estar referenciados de forma externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimension oculta 768) con factorizacion SVD de proyecciones de atencion |
| Parametros totales | 66.955.779 (modelo denso de partida); tras factorizacion: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT-base-uncased admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state_dict); no se indica safetensors ni GGUF |
| Tarea | text-classification |
| Dataset declarado | glue (el nombre del repo sugiere AG News) |
| Metricas declaradas | accuracy, f1 (valores no publicados) |

## Arquitectura y entrenamiento

El backbone es DistilBERT-base-uncased, un transformer encoder de 6 capas con 12 cabezas de atencion y dimension oculta de 768, derivado de BERT-base mediante destilacion. Sobre esa base, el autor aplica una etapa de factorizacion SVD a las proyecciones lineales de atencion (Q, K, V y O), lo que aproxima la atencion estandar por una atencion lineal de rango reducido. La asignacion de valores singulares se realiza de forma simetrica con raiz de sigma para preservar el rango de representacion en precision FP16.

El pipeline de compresion se denomina "nova" y se describe como post-training compression. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo ajuste fino supervisado, RLHF o DPO. Tampoco se detalla el rango SVD adaptativo empleado ni la reduccion efectiva de parametros. La unica referencia bibliografica es un preprint de 2026 titulado "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", atribuido a Hoosha AI Research Team, sin enlace verificable.

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Codificacion de representaciones textuales mediante el encoder DistilBERT factorizado.
- Inferencia en CPU y GPU con PyTorch y la libreria `transformers`.
- Compatibilidad declarada con Text Embeddings Inference y endpoints compatibles.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision, audio, tool calling ni modo de razonamiento extendido.
- Capacidad multilingue: limitada al ingles segun la etiqueta de idioma.

## Casos de uso

- Clasificacion de titulares de noticias por categoria (mundo, deportes, negocio, ciencia/tecnologia): el modelo se ajusta a la tarea AG News y puede etiquetar flujos de titulares en tiempo real con un encoder de 6 capas y bajo coste computacional.
- Moderacion de contenido en foros o comentarios: clasificacion binaria o multiclase de texto corto en ingles, aprovechando la ligereza del modelo para procesar lotes grandes en CPU.
- Enrutamiento de tickets de soporte: asignar categorias a mensajes de usuarios en ingles antes de pasarlos a un sistema de gestion, con latencia baja al tratarse de un modelo de ~67M de parametros.
- Filtrado previo en pipelines de recuperacion: usar las representaciones del encoder para descartar documentos irrelevantes antes de un reranker mas costoso.
- Analisis de sentimiento en resenas de producto: ajuste ligero de la cabeza de clasificacion sobre datos propios, manteniendo el backbone factorizado congelado.
- Experimentacion academica en compresion de modelos: servir como punto de partida reproducible para comparar atencion lineal por SVD frente a atencion densa en tareas de clasificacion.
- Despliegue en dispositivos perifericos o entornos sin GPU: el tamano reducido del backbone permite inferencia en CPU con requisitos de memoria muy bajos.

## Benchmarks y rendimiento

La model card incluye una tabla de metricas, pero todos los valores medidos aparecen como "N/A". No se han publicado resultados de benchmarks verificables en la informacion disponible.

| Metrica | Valor medido | Baseline denso |
|---|---|---|
| Accuracy | N/A | ~82,00 % |
| F1 | N/A | ~0,8190 |
| Rango SVD | adaptativo | 768 (completo) |
| Ratio de compresion | 1,00x | 1,00x |
| Parametros antes | 66.955.779 | 66.955.779 |
| Parametros despues | N/A | 66.955.779 |
| VRAM pico | N/A MB | 420,0 MB |
| Throughput | N/A tok/s | baseline |

El ratio de compresion declarado de 1,00x indica que, segun los propios datos de la model card, no se ha producido reduccion efectiva del tamano en la version publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 420 MB en el baseline denso segun la model card; el valor tras factorizacion no esta disponible.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para un modelo de ~67M de parametros en FP32; no se requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier RTX moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch con `transformers`, Text Embeddings Inference (declarado en los tags), y potencialmente ONNX Runtime o llama.cpp si se convierte, aunque no se documenta soporte GGUF.
- Latencia y throughput estimados: no disponibles; la model card los marca como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-nova | 66.955.779 (denso de partida) | no disponible | MIT | Hugging Face, repo de 0.0 GB |
| distilbert/distilbert-base-uncased | ~66M | 512 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | ~110M | 512 tokens | Apache 2.0 | Hugging Face |
| MiniLM-L6 (sentence-transformers) | ~22M | 256-512 tokens | Apache 2.0 | Hugging Face |

Frente a DistilBERT-base-uncased, el modelo de Hooshaai anade factorizacion SVD y atencion lineal, pero no publica metricas que demuestren una ventaja de rendimiento o de tamano. Frente a MiniLM, es aproximadamente tres veces mas grande y no se reporta superioridad en benchmarks.

## Limitaciones y advertencias

- Ausencia de metricas verificables: accuracy y F1 aparecen como "N/A", por lo que no se puede confirmar que la factorizacion SVD preserve el rendimiento del baseline.
- El ratio de compresion declarado es 1,00x, lo que sugiere que la version publicada no reduce el numero de parametros respecto al modelo denso.
- El repositorio ocupa 0.0 GB y el codigo de carga espera un archivo `weights.pt` que no consta en el listado de archivos; existe riesgo de que los pesos no esten realmente disponibles.
- Ambiguedad en el dataset: la model card declara `glue` pero el nombre del repositorio indica AG News; no se especifica la tarea exacta de clasificacion.
- Solo soporta ingles; no hay evaluacion multilingue.
- No se documentan sesgos, pero al derivar de DistilBERT-base-uncased hereda los sesgos conocidos de BERT entrenado en BookCorpus y Wikipedia en ingles.
- Riesgo de alucinacion no aplicable en sentido estricto al ser un clasificador, pero si existe riesgo de clasificaciones erroneas en dominios fuera de la distribucion de entrenamiento.
- Licencia MIT: permite uso comercial, pero el modelo base DistilBERT-base-uncased esta bajo Apache 2.0, por lo que conviene verificar la compatibilidad de atribuciones.
- La referencia bibliografica del preprint de 2026 no incluye enlace ni DOI verificable.
- Para produccion, se recomienda validar el modelo en un conjunto de evaluacion propio antes de sustituir a un DistilBERT denso, dado que no hay evidencia publicada de equivalencia funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-minimal-nova
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo ni demos.
