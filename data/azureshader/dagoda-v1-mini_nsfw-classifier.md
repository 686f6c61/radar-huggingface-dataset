# azureshader/dagoda-v1-mini_nsfw-classifier

## Resumen

Dagoda V1-mini es un clasificador de imágenes especializado en la detección de contenido NSFW (not safe for work) y moderación de contenido. Lo desarrolla el usuario azureshader (publicado también bajo el identificador imperialwool en la model card) como un fine-tuning del modelo vision-language google/siglip2-base-patch16-384, un encoder SigLIP 2 de Google con resolución de entrada de 384x384 píxeles. El modelo resuelve el problema de clasificar imágenes en cuatro categorías de seguridad: safe, nsfw, gore y sexy.

Con 93,18 millones de parámetros, es un modelo compacto pensado para desplegarse como filtro previo en pipelines de moderación de contenido, donde el coste computacional y la latencia importan más que la profundidad de razonamiento. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) frente a clasificadores propietarios de moderación, con un 97,44 % de accuracy declarada sobre una muestra de validación de 4302 imágenes.

Es importante señalar que se trata de un modelo experimental, según advierte el propio autor, y que los resultados declarados no están verificados de forma independiente (el campo verified del model-index es false).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer con cabecera de clasificación de imagen) |
| Parametros totales | 93.179.140 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto; entrada 384x384 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | no disponible (clasificador de imagen, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-base-patch16-384, un encoder de visión SigLIP 2 con parches de 16x16 píxeles y resolución de entrada de 384x384. Sobre esa base se ha realizado un fine-tuning para convertir el encoder en un clasificador de cuatro clases (safe, nsfw, gore, sexy), sustituyendo la cabeza original por una cabecera de clasificación de imagen.

El conjunto de entrenamiento declarado consta de 28 676 imágenes. La validación se realizó sobre una muestra de 4302 imágenes, con métricas desglosadas por clase. No se documentan en la información disponible el número de épocas, la composición exacta del dataset, el uso de aumentación de datos ni si se aplicaron técnicas de ajuste fino como LoRA o full fine-tuning. Tampoco se detalla si hubo etapas de RLHF o DPO, algo poco habitual en un clasificador de imagen.

## Capacidades

- Clasificación de imágenes en cuatro categorías: safe, nsfw, gore y sexy.
- Detección de contenido sexual explícito (nsfw) y de contenido sugerente (sexy) como clases separadas.
- Detección de contenido gore (violencia explícita).
- Integración directa con la librería transformers mediante el pipeline image-classification.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de capacidades multilingües en sentido estricto, al operar sobre imagen.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Moderación previa en plataformas de contenido generado por usuarios: el modelo actúa como filtro de primera línea para marcar o bloquear imágenes antes de su publicación, con una latencia baja gracias a sus 93 millones de parámetros y su entrada de 384x384.
- Filtrado en pipelines de scraping y curación de datasets: permite descartar automáticamente imágenes NSFW o gore al construir corpus de entrenamiento para modelos de visión, reduciendo el riesgo de contaminación del dataset.
- Moderación en aplicaciones de mensajería y redes sociales: clasificación en tiempo real de imágenes adjuntas en chats, con la clase sexy como categoría intermedia para aplicar políticas graduadas en lugar de un bloqueo binario.
- Control parental y filtrado en buscadores internos: integración como servicio de clasificación que decide si una imagen es apta para audiencias generales, aprovechando la separación entre safe, sexy y nsfw.
- Auditoría de contenido en plataformas de e-commerce o marketplaces: detección de imágenes de producto que incumplen las políticas de la plataforma (desnudos, violencia) antes de la revisión humana.
- Pre-filtrado para revisión humana: dado su tamaño reducido, puede desplegarse en CPU o GPU de gama baja para priorizar la cola de revisión manual, enviando solo las imágenes dudosas a moderadores.
- Filtrado en herramientas de generación de imágenes: comprobación posterior de las salidas de modelos texto-a-imagen para bloquear resultados NSFW antes de mostrarlos al usuario.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Validation accuracy (global) | 97,44 % |
| Muestra de validación | 4302 imágenes |
| Imágenes de entrenamiento | 28 676 |

Desglose por clase:

| Clase | Precision | Recall | F1-score | Muestras |
|---|---|---|---|---|
| safe | 97,15 % | 97,21 % | 97,18 % | 1719 |
| nsfw | 97,42 % | 97,42 % | 97,42 % | 1664 |
| gore | 98,91 % | 98,91 % | 98,91 % | 92 |
| sexy | 97,94 % | 97,82 % | 97,88 % | 827 |

No se han publicado resultados comparativos con otros clasificadores NSFW en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB solo para pesos (93,18 M de parámetros × 4 bytes), más overhead de activaciones y del pipeline.
- VRAM estimada en fp16/bf16: aproximadamente 0,2 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Puede ejecutarse en CPU con latencias aceptables para moderación por lotes, dado el reducido número de parámetros.
- Opciones de despliegue: transformers (pipeline image-classification), endpoints de Hugging Face (tag endpoints_compatible), y exportación a ONNX u otros runtimes compatibles con transformers.
- No se documentan cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Accuracy declarada |
|---|---|---|---|---|---|
| Dagoda V1-mini (este modelo) | 93,18 M | 384x384 | 4 (safe, nsfw, gore, sexy) | Apache 2.0 | 97,44 % |
| google/siglip2-base-patch16-384 (base) | ~93 M (encoder) | 384x384 | no es clasificador NSFW | Apache 2.0 | no aplica |
| Clasificadores NSFW comerciales | no disponible | no disponible | variable | propietaria | no disponible |

La comparación con alternativas específicas de clasificación NSFW no está disponible en la información proporcionada. El modelo base SigLIP 2 se incluye como referencia arquitectónica, no como competidor directo en la tarea.

## Limitaciones y advertencias

- Modelo experimental: el propio autor advierte de que puede no estar entrenado de forma completamente adecuada y producir falsos positivos "absurdos".
- Resultados no verificados de forma independiente: el model-index marca la accuracy como no verificada.
- Desequilibrio en el dataset de validación: la clase gore solo cuenta con 92 muestras frente a las 1719 de safe, por lo que su métrica del 98,91 % tiene un intervalo de confianza amplio y puede no generalizar bien.
- Riesgo de falsos positivos en imágenes ambiguas (por ejemplo, piel, trajes de baño, arte o contenido médico) que podrían clasificarse erróneamente como sexy o nsfw.
- No se documentan sesgos demográficos, culturales ni de representación en el dataset de entrenamiento.
- No hay información sobre el idioma ni sobre el origen geográfico de las imágenes de entrenamiento, lo que limita evaluar su robustez transcultural.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No apto como único mecanismo de moderación: se recomienda combinarlo con revisión humana y con otras señales (texto, metadatos) en entornos de producción.
- El modelo está marcado como not-for-all-adversaries y el contenido de su temática (NSFW, gore) requiere cumplimiento normativo en la jurisdicción de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azureshader/dagoda-v1-mini_nsfw-classifier
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-384
- Model card alternativa referenciada en el model-index: imperialwool/dagoda-v1-mini_nsfw-classifier (no se dispone de URL directa en la información proporcionada)
