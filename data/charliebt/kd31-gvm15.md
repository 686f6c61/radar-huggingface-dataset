# CharlieBT/kd31-gvm15

## Resumen

CharlieBT/kd31-gvm15 es un modelo de la familia Gemma 4 publicado en Hugging Face por el usuario CharlieBT, con un total de 31.273.088.876 parametros (aproximadamente 31,3 mil millones) almacenados en formato safetensors. Se trata de un modelo derivado mediante tecnicas de merge o destilacion (el identificador "kd" sugiere knowledge distillation) a partir de dos modelos base: Victory61/dm-31b-c y whynotBeTop/gemma4-31b-choice-ft, ambos tambien variantes de Gemma 4 de 31B. La ficha de Hugging Face lo etiqueta simultaneamente como image-text-to-text y text-classification, lo que indica un uso multimodal con cabeza de clasificacion.

El modelo se distribuye bajo licencia Apache 2.0, pero el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 62,6 GB, coherente con pesos en precision completa (probablemente bf16) para 31B parametros. No se han publicado resultados de benchmarks, idiomas soportados ni detalles de entrenamiento en la informacion disponible.

Por su tamano y su naturaleza multimodal, se posiciona en la gama de modelos de 30B con vision, compitiendo con alternativas como Gemma 3 27B, Qwen2.5-VL 32B o Llama 3.2 Vision. Su relevancia actual radica en la posibilidad de obtener un modelo de clasificacion y comprension imagen-texto de 31B bajo licencia permisiva, aunque la ausencia de documentacion tecnica limita su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4; detalles no disponibles |
| Parametros totales | 31.273.088.876 (31,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (tambien etiquetado image-text-to-text) |
| Modelos base | Victory61/dm-31b-c, whynotBeTop/gemma4-31b-choice-ft |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 62,6 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la pertenencia a la familia Gemma 4 y su caracter multimodal (image-text-to-text). Por el numero de parametros (31,3B) y el tamano del repositorio (62,6 GB), los pesos parecen estar en bf16 o fp16 sin cuantizar. El prefijo "kd" en el nombre y la presencia de dos modelos base en las etiquetas sugieren que el modelo se ha obtenido mediante knowledge distillation o merge de los modelos Victory61/dm-31b-c y whynotBeTop/gemma4-31b-choice-ft, ambos variantes de Gemma 4 31B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Tampoco se documenta si el modelo conserva la torre de vision del Gemma 4 original o si se ha modificado para la tarea de clasificacion.

## Capacidades

- Generacion de texto y comprension de lenguaje natural, heredadas de la familia Gemma 4.
- Procesamiento imagen-texto (image-text-to-text): el pipeline declarado permite entrada conjunta de imagenes y texto.
- Clasificacion de texto: el pipeline principal es text-classification, lo que sugiere una cabeza de clasificacion entrenada o adaptada.
- Razonamiento y codigo: no confirmado en la informacion disponible, aunque es esperable en un modelo Gemma 4 de 31B.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Clasificacion de documentos con contexto visual: el modelo puede recibir pares imagen-texto y asignar etiquetas, util para digitalizar y clasificar facturas, formularios o tickets escaneados en pipelines documentales.
- Moderacion de contenido multimodal: clasificacion de imagenes y texto asociado para detectar contenido no permitido en plataformas, aprovechando la cabeza de text-classification.
- Analisis de imagenes medicas o tecnicas con etiquetado: al ser image-text-to-text, puede emplearse para clasificar imagenes con descripciones textuales asociadas en entornos de investigacion.
- Extraccion de informacion estructurada de capturas y documentos: combinando vision y texto para clasificar y etiquetar contenido en flujos de automatizacion.
- Clasificacion de resenas y feedback de usuario: uso puramente textual del pipeline text-classification para analisis de sentimiento o categorizacion de opiniones a escala.
- Prototipado de asistentes multimodales: al estar basado en Gemma 4 31B, puede servir como base para experimentar con comprension imagen-texto en entornos de investigacion, siempre que se acepten las condiciones de acceso.
- Fine-tuning especifico: al ser Apache 2.0 y de 31B, es candidato para ajuste en tareas de clasificacion verticales (por ejemplo, clasificacion de defectos en fabricacion) con datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para inferencia comoda.
- Cuantizacion: no se ofrecen pesos GGUF/AWQ/GPTQ en el repositorio; seria necesario generarlos. En 4 bits (GPTQ/AWQ) los pesos ocuparian en torno a 16-18 GB, lo que permitiria ejecucion en una RTX 4090 de 24 GB con contexto limitado.
- GPU recomendadas: A100 80GB, H100 80GB, o multiples GPU consumer (2x RTX 4090 24GB) para precision completa.
- Cabe en consumer GPU: solo con cuantizacion agresiva (4 bits) en RTX 4090, RTX 3090 o similares de 24 GB; en fp16 no cabe en una sola GPU consumer.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente vLLM, TGI o llama.cpp tras conversion a GGUF, aunque no se documenta soporte explicito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| CharlieBT/kd31-gvm15 | 31,3B | no disponible | Apache 2.0 | Gated | Multimodal, text-classification |
| Gemma 3 27B (Google) | 27B | 128K | Gemma Terms | Abierto | Multimodal, referencia de la familia |
| Qwen2.5-VL 32B | 32B | 128K | Apache 2.0 | Abierto | Vision-lenguaje, benchmarks publicados |
| Llama 3.2 Vision 11B/90B | 11B / 90B | 128K | Llama License | Gated | Vision-lenguaje |

La comparacion es orientativa: no hay datos de contexto ni benchmarks del modelo evaluado, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se especifican datos de entrenamiento, contexto, idiomas ni benchmarks, lo que impide una evaluacion rigurosa.
- Riesgo de alucinacion: inherente a los modelos generativos de esta familia; no se ha caracterizado su tasa de error.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en produccion o en entornos automatizados.
- Posibles sesgos: al derivar de modelos base no documentados, los sesgos de esos modelos pueden propagarse sin que se hayan publicado evaluaciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que los modelos base (Victory61/dm-31b-c y whynotBeTop/gemma4-31b-choice-ft) no impongan restricciones adicionales, ya que la ficha no lo aclara.
- Modelo con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- Sin pesos cuantizados oficiales: el despliegue eficiente requiere conversion manual.
- Fecha de creacion futura (2026-12-06) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieBT/kd31-gvm15
- Modelo base 1: https://huggingface.co/Victory61/dm-31b-c
- Modelo base 2: https://huggingface.co/whynotBeTop/gemma4-31b-choice-ft
