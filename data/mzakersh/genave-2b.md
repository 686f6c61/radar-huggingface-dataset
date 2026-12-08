# mzakersh/Genave-2B

## Resumen

Genave 2B es un modelo de corrección y reescritura de texto en persa (farsi) desarrollado por Neural Intelligence Labs (bajo la cuenta de Hugging Face `mzakersh`). Su función es reescribir pasajes formales o recargados hacia un "فارسی سره" (persa puro o depurado) contemporáneo y legible, preservando el significado, el tono, los nombres, los números, las fechas, las citas y los identificadores. Se trata de un ajuste fino supervisado completo sobre `google/gemma-2-2b-it`.

El modelo resuelve un problema muy concreto: la normalización estilística del persa escrito, una tarea en la que los modelos generalistas suelen alterar datos sensibles o dejar intactos pasajes que sí requerían edición. Con 2.614.341.888 parámetros, una ventana de entrenamiento de 384 tokens y pesos en BF16 exportados en formato MLX safetensors, está pensado para ejecutarse en Apple Silicon.

Es relevante por su especialización estrecha y por la transparencia de su evaluación: el autor publica una comparación ciega contra el Gemma base en un conjunto de 40 pasajes, con métricas de preservación de significado y de idoneidad estilística. La licencia es la Gemma Terms of Use, y el modelo solo declara soporte para persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), ajuste fino supervisado completo sobre google/gemma-2-2b-it |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 384 tokens en entrenamiento (contexto nativo del Gemma 2 base no especificado en la informacion disponible) |
| Tipos de cuantizacion | BF16 en pesos, tensores de normalizacion en FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | persa (fa) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (exportacion MLX) |
| Tamano del repo | 5.3 GB |
| Libreria | mlx |
| Dataset de entrenamiento | mzakersh/Farsi-Sare |
| Modelo base | google/gemma-2-2b-it |

## Arquitectura y entrenamiento

Genave 2B hereda la arquitectura del transformer decoder-only de Gemma 2 2B IT y se obtiene mediante un ajuste fino supervisado a pesos completos (full-weight SFT). El entrenamiento se ejecuto con Unsloth Studio sobre Apple Silicon usando MLX: una epoca completa, 12.000 conversaciones de entrenamiento y 6.000 actualizaciones, con SGD, tamano de lote 2, contexto de 384 tokens y perdida calculada solo sobre la completacion (completion-only loss). La tasa de aprendizaje maxima fue de 1e-4, con 100 actualizaciones de calentamiento y decaimiento lineal. La perdida final en el split de validacion de 40 filas fue de 0.8115.

Los pasajes de entrenamiento y evaluacion son sinteticos. El autor documento dos continuaciones de 200 actualizaciones (una de replay y otra de entrenamiento dirigido) cuyos resultados no superaron al primer checkpoint, lo que motivo la seleccion de este. Los pesos se exportan como safetensors MLX en BF16, con los tensores de normalizacion en FP32; las evaluaciones reportadas usaron la salida de normalizacion de Unsloth convertida al dtype de activacion. No se documenta uso de RLHF ni DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Reescritura estilistica de texto persa hacia un registro contemporaneo y depurado (فارسی سره).
- Preservacion de entidades sensibles: nombres, identificadores, citas, numeros, fechas y montos.
- Capacidad de devolver sin cambios un pasaje que ya cumple el estilo objetivo.
- Generacion de texto conversacional en persa mediante plantilla de chat del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al persa segun la model card.

## Casos de uso

- Correccion editorial de articulos y notas de prensa en persa: el modelo reescribe parrafos formales o recargados hacia un registro mas natural, manteniendo citas y cifras, lo que reduce el trabajo de un editor humano en la fase de pulido estilistico.
- Normalizacion de documentacion tecnica y manuales: permite homogeneizar el tono de textos procedimentales sin tocar identificadores de producto, versiones ni valores numericos, gracias a su entrenamiento especifico en preservacion de cadenas numericas.
- Preparacion de contenido institucional y administrativo: reescritura de comunicados y avisos oficiales hacia un persa mas claro, con la advertencia de revisar manualmente cualquier condicion o procedimiento que el modelo pudiera alterar.
- Preprocesado en pipelines de publicacion: integracion como paso de post-edicion en un CMS o en un flujo de CI documental que aplique la plantilla de chat y valide con reglas la conservacion de numeros y fechas.
- Asistencia a traductores y linguistas: uso como borrador de reescritura que el profesional revisa, aprovechando que el modelo puede devolver intactos los pasajes ya adecuados y concentrar el esfuerzo en los que requieren cambio.
- Filtrado y limpieza de corpus persas: normalizacion estilistica de textos recolectados antes de usarlos en otros entrenamientos o en analisis linguistico, con supervision humana por el riesgo de cambio de significado.
- Prototipado local en Apple Silicon: al estar exportado en MLX, sirve para experimentar con edicion de texto persa en un portatil Mac sin depender de infraestructura GPU en la nube.

## Benchmarks y rendimiento

Evaluacion ciega sobre 40 pasajes sinteticos, con identidades de checkpoint ocultas y una revision por pasaje:

| Medida | Gemma 2 2B IT original | Genave 2B |
|---|---:|---:|
| Significado preservado | 20/40 | 35/40 |
| Persa sere contemporaneo adecuado | 7/40 | 19/40 |
| Significado y estilo correctos | 4/40 | 17/40 |
| Ambos en pasajes que requerian edicion | 3/33 | 10/33 |
| Pasajes ya adecuados copiados exactamente | 1/7 | 7/7 |
| Cadenas numericas exactas preservadas | 7/9 | 9/9 |

En una revision ciega separada sobre 80 pasajes nuevos, el checkpoint preservo el significado en 73/80, realizo una edicion util y fiel en 15/48 pasajes que requerian edicion y copio exactamente 28/32 pasajes ya adecuados. Las dos continuaciones de 200 actualizaciones preservaron el significado en 66/80 (replay) y 59/80 (entrenamiento dirigido), con 14/48 ediciones utiles y fieles cada una. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 5,2 GB solo para pesos, mas overhead de activaciones y cache KV; el repo ocupa 5.3 GB.
- GPU recomendadas: el modelo esta exportado para MLX, por lo que el entorno objetivo son chips Apple Silicon (series M1, M2, M3, M4); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo con al menos 8 GB de memoria unificada en Mac; en GPUs NVIDIA requeriria conversion previa a otro runtime, no documentada por el autor.
- Opciones de despliegue: `mlx_lm` (load y generate) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genave 2B | 2,61 B | 384 tokens en entrenamiento | Edicion de texto persa | Gemma Terms of Use | Hugging Face (MLX safetensors) |
| google/gemma-2-2b-it | 2,61 B | no disponible en la informacion | Asistente generalista | Gemma Terms of Use | Hugging Face |
| NIL Parsi Sare | no disponible | no disponible | Edicion de texto persa | no disponible | Referenciado en la evaluacion del autor |

La comparacion directa con Gemma 2 2B IT esta respaldada por la evaluacion ciega del autor: Genave 2B preserva el significado en 35/40 frente a 20/40, y copia exactamente 7/7 pasajes ya adecuados frente a 1/7. No se dispone de datos de otros modelos especializados en persa para una comparativa mas amplia.

## Limitaciones y advertencias

- Puede dejar sin corregir ediciones necesarias: solo realizo ediciones utiles y fieles en 15/48 pasajes que las requerian en la revision ampliada.
- Puede alterar el significado; el autor documenta un caso en que una reescritura invirtio una condicion para ampliar una reserva.
- La evaluacion se hizo con paneles sinteticos pequenos y jueces automaticos; la fiabilidad sobre persa natural real no esta medida.
- Requiere revision humana de cualquier edicion que afecte a condiciones factuarias, financieras o procedimentales.
- Ventana de contexto de entrenamiento de solo 384 tokens, lo que limita el procesamiento de pasajes largos en una sola pasada.
- Soporte unicamente en persa; no se declara capacidad multilingue.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a dichos terminos y a la Prohibited Use Policy de Google.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- El formato MLX limita el despliegue fuera del ecosistema Apple Silicon sin conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzakersh/Genave-2B
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Dataset Farsi Sare: https://huggingface.co/datasets/mzakersh/Farsi-Sare/tree/36ba71351223ce1dfb3c2cfd84371ea0aef5e160
- Gemma Terms of Use: https://gemma.ai/resources/terms/
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy
