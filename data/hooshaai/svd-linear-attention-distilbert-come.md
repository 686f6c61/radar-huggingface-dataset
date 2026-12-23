# Hooshaai/svd-linear-attention-distilbert-come

## Resumen

`Hooshaai/svd-linear-attention-distilbert-come` es un checkpoint derivado de DistilBERT (`distilbert-base-uncased`) al que se ha aplicado una factorizacion por descomposicion en valores singulares (SVD) de las proyecciones de atencion (Q, K, V, O), junto con un proceso de compresion post-entrenamiento denominado "come". El autor es Hooshaai y el modelo se publica bajo licencia MIT con pipeline de clasificacion de texto en ingles.

El objetivo declarado es reducir la huella estructural del backbone mediante truncado de subespacios, manteniendo la representacion numerica en FP16 gracias a una asignacion simetrica de valores singulares (raiz de Sigma). El modelo se presenta como validado ("Verification: PASS") y orientado a inferencia eficiente en transformers.

La relevancia practica es limitada por ahora: el repositorio tiene 17 descargas y 0 likes, la model card no publica metricas numericas reales (accuracy y F1 figuran como "N/A") y el tamano del repo aparece como 0.0 GB, lo que sugiere que los pesos factorizados pueden no estar efectivamente subidos o estan en un formato no estandar (`weights.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 dimension oculta) con proyecciones de atencion factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso base); parametros tras factorizacion: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (PyTorch state dict); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas, 12 cabezas y 768 dimensiones ocultas, y aplica una etapa de factorizacion sobre las proyecciones lineales de atencion (Q, K, V y O) mediante SVD. El rango de descomposicion se describe como "adaptativo" y se recurre a una asignacion simetrica de raiz de Sigma para mantener estabilidad numerica en FP16 sin perder rango de representacion. El modulo de compresion se denomina "come".

No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo ajuste fino posterior o tecnicas de alineacion como RLHF o DPO. El unico dataset referenciado es GLUE, empleado para evaluacion. Tampoco se especifica el proceso de calibracion o validacion mas alla de una etiqueta "Verification: PASS".

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Codificacion de secuencias mediante un encoder DistilBERT con proyecciones de atencion factorizadas.
- Inferencia en FP16 con estabilidad numerica declarada por el autor.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling ni agentes.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidad multilingue: limitada al ingles segun la etiqueta de idioma.

## Casos de uso

- Clasificacion de sentimiento o analisis de resenas en ingles: el modelo puede integrarse en un pipeline de `transformers` para etiquetar textos cortos, aprovechando la huella reducida del backbone factorizado.
- Filtrado de spam o moderacion de contenido: como clasificador binario o multiclase sobre mensajes en ingles, con despliegue en CPU o GPU de baja capacidad.
- Enrutamiento de tickets de soporte: clasificacion de consultas entrantes por categoria antes de derivarlas a un agente humano o a un sistema automatizado.
- Clasificacion de documentos en pipelines de extraccion: etiquetado de fragmentos de texto en procesos ETL o de indexacion documental.
- Evaluacion comparativa de tecnicas de compresion: el checkpoint sirve como referencia para investigar el impacto de la factorizacion SVD en tareas de GLUE frente al DistilBERT denso.
- Prototipado de inferencia eficiente: validacion de despliegues con `text-embeddings-inference` o endpoints compatibles, dado que el repo declara compatibilidad con endpoints.
- Deteccion de toxicidad o discurso de odio en foros en ingles: clasificacion rapida de comentarios en entornos de moderacion con requisitos de baja latencia.

## Benchmarks y rendimiento

La model card incluye una tabla con valores de referencia, pero las metricas del modelo aparecen como "N/A" en todos los casos relevantes. Los unicos datos numericos son los del baseline denso y los parametros antes de la factorizacion.

| Metrica | Valor medido | Baseline (denso) |
|---|---|---|
| Accuracy | N/A% | ~82,00% |
| F1 Score | N/A | ~0,8190 |
| Rango SVD | adaptativo | 768 (completo) |
| Ratio de compresion | 1,00x | 1,00x |
| Parametros (antes) | 66.955.779 | 66.955.779 |
| Parametros (despues) | N/A | 66.955.779 |
| VRAM pico | N/A MB | 420,0 MB |
| Throughput | N/A tok/s | Baseline |

No se han publicado resultados de benchmarks medidos en la informacion disponible. El ratio de compresion declarado de 1,00x indica que, segun la propia tabla, no se ha logrado reduccion efectiva de parametros o huella en la version publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma medida; el baseline denso de 66,9 M de parametros ocupa aproximadamente 420 MB en FP32 segun la model card, y en FP16 rondaria la mitad.
- GPU recomendadas: no se especifican. Por tamano, el modelo cabe en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano de 66,9 M de parametros del backbone base.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `weights.pt`), y el repo declara compatibilidad con `text-embeddings-inference` y endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `weights.pt` no es directamente compatible con GGUF.
- Latencia y throughput estimados: no disponibles; la tabla de la model card los deja como "N/A".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-come | 66,9 M (base); factorizado: no disponible | no disponible | MIT | Hugging Face, 17 descargas | Factorizacion SVD de proyecciones de atencion; metricas no publicadas |
| distilbert-base-uncased | 66,9 M | 512 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base original; referencia densa |
| bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Hugging Face | Encoder BERT completo, mayor tamano |
| MiniLM-L6-H384 | 22,7 M | 512 tokens | MIT | Hugging Face | Alternativa mas ligera para clasificacion |

La comparativa se limita a datos estructurales: el modelo factorizado no publica metricas que permitan contrastar su rendimiento frente a las alternativas.

## Limitaciones y advertencias

- Ausencia de metricas reales: accuracy, F1, parametros tras factorizacion, VRAM y throughput figuran como "N/A", por lo que no hay evidencia publicada del rendimiento efectivo.
- Ratio de compresion declarado de 1,00x: segun la propia model card no se ha producido reduccion de parametros ni de huella respecto al baseline.
- Tamano del repo de 0,0 GB: los pesos pueden no estar disponibles o estar en un formato no estandar (`weights.pt`), lo que complica la carga directa con `AutoModelForSequenceClassification`.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas sin metricas que las acoten.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de `distilbert-base-uncased` hereda los sesgos del corpus de entrenamiento original (no especificado).
- Licencia MIT: permite uso comercial, pero conviene verificar la compatibilidad con la licencia del modelo base (Apache 2.0) y con los terminos de GLUE.
- Repositorio con muy baja adopcion (17 descargas, 0 likes) y fechas de creacion y actualizacion en 2026: no hay evidencia de mantenimiento ni de soporte comunitario.
- La cita bibtex referencia un preprint de arXiv de 2026 del que no se proporciona enlace ni identificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-come
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Repositorio de `transformers`: https://github.com/huggingface/transformers
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
