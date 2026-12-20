# Hooshaai/svd-linear-attention-distilbert-agnews-full-subspace-projection

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-subspace-projection` es un checkpoint de clasificacion de texto derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai. El modelo aplica una factorizacion por descomposicion en valores singulares (SVD) sobre las proyecciones de atencion (Q, K, V y O) del backbone DistilBERT, con el objetivo de reducir la huella estructurada del modelo manteniendo la representacion aprendida. El autor lo presenta como un ejemplo de compresion post-entrenamiento con atencion factorizada, validado sobre tareas de GLUE.

El checkpoint se distribuye como un unico fichero `weights.pt` (state dict de PyTorch) y no como un paquete `transformers` completo, por lo que requiere cargar el tokenizador y la configuracion del modelo base por separado. El repositorio tiene un tamano de 0,0 GB, una descarga y cero likes en el momento de la consulta, lo que indica que se trata de una publicacion experimental de investigacion mas que de un modelo listo para produccion.

Su relevancia es metodologica: ilustra una tecnica de compresion de bajo rango aplicada a un transformer pequeno (66,9 millones de parametros) con asignacion simetrica de valores singulares para mantener estabilidad numerica en FP16. No obstante, la model card no publica metricas finales ni el numero de parametros resultante tras la factorizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, 768 de dimension oculta) con proyecciones de atencion factorizadas mediante SVD |
| Parametros totales | 66.955.779 antes de la factorizacion; despues: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base DistilBERT admite 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state dict de PyTorch); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas, 12 cabezas de atencion y 768 dimensiones ocultas, con 66.955.779 parametros en su version densa. Sobre ese backbone, el autor aplica una etapa de factorizacion post-entrenamiento: las matrices de proyeccion de atencion Q, K, V y O se descomponen mediante SVD y se truncan a un rango adaptativo ("subspace projection"). Para evitar perdida de rango y problemas numericos en FP16, se reparte el factor singular de forma simetrica mediante la raiz cuadrada de Sigma ($\sqrt{\Sigma}$) entre las dos matrices factorizadas.

La model card no detalla el corpus de entrenamiento ni si hubo ajuste fino adicional tras la factorizacion. El unico dato de datos de entrenamiento es la referencia al dataset GLUE en las etiquetas y metadatos, y la tarea declarada en el nombre del repositorio es clasificacion sobre AG News. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo encoder de clasificacion. Tampoco se especifica el rango SVD elegido ni el criterio de truncamiento.

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Clasificacion de noticias por categoria, segun el identificador del repositorio (AG News).
- Generacion de embeddings de secuencia aprovechables para tareas derivadas de clasificacion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan modos especiales (thinking, vision, audio).
- No se documenta la cabecera de clasificacion concreta ni el numero de clases del checkpoint.

## Casos de uso

- Clasificacion de titulares y noticias en ingles: el checkpoint puede emplearse para asignar categorias tematicas a articulos, aprovechando que el backbone DistilBERT esta preentrenado en ingles y que el autor lo valida sobre AG News.
- Enrutado de contenido en pipelines editoriales: con 66,9 millones de parametros y una huella de memoria baja (el baseline se cita en 420 MB de VRAM pico), es adecuado para prefiltrar articulos antes de un modelo generativo mayor.
- Moderacion y triaje de tickets: la clasificacion de texto corto en ingles permite etiquetar incidencias por tipo antes de escalarlas a un agente humano.
- Experimentacion en compresion de modelos: sirve como referencia reproducible para investigar factorizacion SVD de proyecciones de atencion y su impacto en la precision.
- Analisis de sentimiento o deteccion de temas en corpus de investigacion: al ser un encoder pequeno, se puede ejecutar en CPU para procesar lotes grandes de documentos.
- Base para destilacion o ajuste fino posterior: al cargar el state dict factorizado sobre la arquitectura DistilBERT, se puede continuar el entrenamiento en una tarea especifica con menos parametros efectivos.
- Inferencia en entornos con recursos limitados: el modelo cabe en GPU consumer y en CPU, lo que facilita despliegues de bajo coste para clasificacion por lotes.

## Benchmarks y rendimiento

La model card incluye una tabla de metricas, pero los valores medidos del modelo factorizado aparecen como "N/A" en todos los casos. Solo se proporciona la referencia del baseline denso.

| Metrica | Modelo factorizado | Baseline denso |
|---|---|---|
| Accuracy | N/A | ~82,00% |
| F1 | N/A | ~0,8190 |
| Rango SVD | adaptativo | 768 (completo) |
| Ratio de compresion | 1,00x | 1,00x |
| Parametros antes | 66.955.779 | 66.955.779 |
| Parametros despues | N/A | 66.955.779 |
| VRAM pico | N/A MB | 420,0 MB |
| Throughput | N/A tok/s | baseline |

No se han publicado resultados de benchmarks completos del modelo factorizado en la informacion disponible. El ratio de compresion declarado (1,00x) sugiere que, en la configuracion publicada, no se ha conseguido reduccion neta de parametros respecto al modelo denso.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso se cita con 420 MB de VRAM pico; el modelo factorizado no reporta cifra, pero al no superar el tamano del denso deberia mantenerse en el mismo orden.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: al distribuirse como `weights.pt` y no como repositorio `transformers` completo, no es directamente compatible con vLLM, Ollama o llama.cpp sin conversion previa. Requiere cargar el state dict manualmente con PyTorch y reconstruir la arquitectura DistilBERT. La etiqueta `text-embeddings-inference` y `endpoints_compatible` aparece en los metadatos, pero no se documenta un procedimiento de despliegue estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-subspace-projection | 66,9 M antes de factorizar; despues no disponible | no disponible (base: 512) | Accuracy y F1 no publicados; baseline ~82,00% / ~0,8190 | MIT | Hugging Face, solo `weights.pt` |
| distilbert/distilbert-base-uncased | 66,9 M | 512 | GLUE completo publicado por el autor original | Apache 2.0 | Hugging Face, formato `transformers` completo |
| bert-base-uncased | 110 M | 512 | GLUE completo publicado | Apache 2.0 | Hugging Face, formato `transformers` completo |
| roberta-base | 125 M | 512 | GLUE completo publicado | MIT | Hugging Face, formato `transformers` completo |

Frente al DistilBERT original, este checkpoint anade la factorizacion SVD pero no publica mejoras de rendimiento ni reduccion efectiva de parametros (ratio 1,00x). Frente a BERT-base y RoBERTa-base, es mas pequeno pero tambien menos capaz en tareas generales de GLUE, y su distribucion en un unico state dict complica su integracion directa.

## Limitaciones y advertencias

- La model card no publica accuracy ni F1 del modelo factorizado; no hay evidencia cuantitativa de que la factorizacion preserve el rendimiento del baseline.
- El ratio de compresion declarado es 1,00x, por lo que no se demuestra una reduccion real de parametros o memoria en la version publicada.
- El checkpoint se distribuye como `weights.pt` sin configuracion ni cabecera de clasificacion documentada; es necesario reconstruir la arquitectura y la cabeza de clasificacion manualmente, lo que incrementa el riesgo de errores de integracion.
- El modelo solo soporta ingles; su uso en otros idiomas degradara el rendimiento.
- El contexto maximo no se documenta en la ficha; hereda el limite de 512 tokens de DistilBERT.
- La licencia MIT permite uso comercial, pero al derivar de DistilBERT conviene revisar tambien las condiciones de la licencia Apache 2.0 del modelo base.
- Es un modelo de clasificacion, no generativo: no debe emplearse para tareas de generacion de texto, razonamiento o agentes.
- El repositorio tiene un tamano de 0,0 GB y una unica descarga, lo que sugiere que los pesos pueden no estar completos o que el modelo no ha sido validado por terceros.
- Riesgo de alucinacion no aplica en sentido estricto, pero si existe riesgo de clasificaciones erroneas en dominios distintos de AG News.
- No se documenta el procedimiento de validacion ("Verification PASS") ni que pruebas concretas lo respaldan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-subspace-projection
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita del autor (arXiv preprint, 2026, sin enlace directo disponible): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team
