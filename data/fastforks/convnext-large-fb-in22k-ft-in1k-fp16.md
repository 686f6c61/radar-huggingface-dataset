# fastforks/convnext-large-fb-in22k-ft-in1k-fp16

## Resumen

El modelo `fastforks/convnext-large-fb-in22k-ft-in1k-fp16` es una conversion a precision mixta (FP16) del checkpoint `timm/convnext_large.fb_in22k_ft_in1k`, una red neuronal convolucional ConvNeXt-Large entrenada por el equipo de ConvNeXt y distribuida a traves de la libreria `timm`. No se trata de un modelo de lenguaje, sino de un backbone de vision por computador para tareas de clasificacion de imagenes.

La conversion, realizada por el autor `fastforks` el 17 de diciembre de 2026, no implica reentrenamiento: se limita a reducir la precision de la mayoria de tensores a FP16 mientras mantiene en FP32 los pesos de salida de las capas MLP y la cabeza de clasificacion, que son sensibles a la precision por la multiplicacion con LayerScale en el trunk CUDA. El resultado es un checkpoint que pasa de 791,10 MB a 587,60 MB, lo que reduce el tamano de descarga y almacenamiento sin alterar las salidas numericas.

El modelo es relevante porque permite desplegar un backbone de vision de alto rendimiento en GPUs con FP16 acelerado (por ejemplo, RTX 5060 Ti) con un ahorro de aproximadamente el 26 % en peso en disco, manteniendo equivalencia funcional verificada frente al checkpoint original. La licencia es Apache-2.0, con un aviso MIT adicional del proyecto ConvNeXt original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red neuronal convolucional pura, diseno tipo transformer) |
| Parametros totales | no disponible (el checkpoint original ConvNeXt-Large ronda los 197,7 M, pero no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 con tensores sensibles retenidos en FP32 |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clasificacion dependen del dataset de entrenamiento) |
| Licencia | Apache-2.0 (con aviso MIT del proyecto ConvNeXt original en NOTICE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ConvNeXt es una arquitectura de red neuronal convolucional disenada para competir con transformers de vision (ViT) manteniendo la eficiencia de las CNN. El modelo base `convnext_large.fb_in22k_ft_in1k` fue preentrenado en ImageNet-22k y posteriormente afinado en ImageNet-1k, lo que le confiere capacidades de clasificacion de imagenes en 1.000 clases. La arquitectura emplea bloques con convoluciones depthwise de kernel 7x7, normalizacion LayerNorm, activacion GELU, LayerScale y un MLP invertido con ratio de expansion 4, siguiendo el diseno ConvNeXt original.

El proceso de conversion aplicado por `fastforks` no modifica los pesos originales ni realiza reentrenamiento. Se convierten a FP16 los tensores generales del checkpoint y se mantienen en FP32 los pesos de salida de las capas MLP (`mlp.fc2`) de todos los bloques y la cabeza de clasificacion (`head.fc`), porque el trunk CUDA multiplica esos pesos por LayerScale antes del redondeo y perderian precision. La validacion realizada en una RTX 5060 Ti confirma que el checkpoint original cargado en CUDA FP16 y esta copia producen tensores de salida y resultados golden identicos en los modos `portable` (344 tensores, 1 llamada golden) y `kernels` (381 tensores, 1 llamada golden). El SHA-256 esperado del archivo convertido es `4d4ea256b23daab08fa4565e10dfe9ac05723259190314878bf80ac0fdd5fec5`.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k (el checkpoint base fue afinado en `in1k`).
- Extraccion de caracteristicas visuales como backbone para tareas downstream (deteccion, segmentacion, retrieval) si se reemplaza o elimina la cabeza de clasificacion.
- Inferencia en precision mixta FP16 en GPU CUDA con aceleracion de kernels.
- Ejecucion en modo `portable` y modo `kernels` segun el runner de FastForks.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede etiquetar imagenes en las 1.000 clases de ImageNet-1k con un backbone ConvNeXt-Large, adecuado cuando se necesita un clasificador de alta precision y no se requiere generacion de texto.
- Moderacion de contenido visual: como clasificador previo en pipelines de moderacion, filtrando imagenes por categoria antes de pasar a modelos mas costosos o a revision humana.
- Extraccion de embeddings para busqueda visual: eliminando la cabeza de clasificacion se obtienen representaciones de imagen utiles para sistemas de recuperacion o deduplicacion, aprovechando el ahorro de memoria del checkpoint FP16.
- Backbone para fine-tuning en dominios especificos: el checkpoint sirve como punto de partida para reentrenar en datasets propios (medico, industrial, satelital) con menor huella de almacenamiento que el original.
- Clasificacion en el borde con GPU consumer: al ocupar 587,60 MB en disco y requerir FP16, cabe en GPUs de gama media como la RTX 5060 Ti empleada en la validacion, permitiendo inferencia local.
- Pipelines de vision en CI/CD: integrable como paso de verificacion de imagenes en pruebas automatizadas o en procesos de etiquetado por lotes, con descarga reducida respecto al checkpoint original.
- Prototipado rapido en investigacion: investigadores que comparan backbones pueden usar esta version FP16 para reducir tiempos de descarga y almacenamiento sin cambiar el comportamiento numerico del original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la equivalencia funcional frente al checkpoint original en una RTX 5060 Ti, con tensores y llamadas golden identicos en los modos `portable` y `kernels`, pero sin metricas de exactitud (top-1, top-5) ni de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 587,60 MB en disco en FP16, por lo que la inferencia en FP16 requiere del orden de 0,6-1 GB de VRAM mas el overhead de activaciones, que depende del tamano de lote y de la resolucion de entrada (no especificados).
- GPU recomendadas: la validacion se realizo en una RTX 5060 Ti; el modelo cabe en GPUs consumer con soporte FP16, como la propia RTX 5060 Ti o superiores.
- Cabe en GPU consumer: si, al menos en la RTX 5060 Ti usada para la validacion.
- Opciones de despliegue: el modelo se distribuye en safetensors y se carga mediante el runner de FastForks; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/convnext-large-fb-in22k-ft-in1k-fp16` | no disponible (ConvNeXt-Large) | no aplica | Apache-2.0 | safetensors (FP16 mixto) | Hugging Face, 0 descargas, 0 likes |
| `timm/convnext_large.fb_in22k_ft_in1k` | no disponible (ConvNeXt-Large) | no aplica | Apache-2.0 | safetensors (FP32, 791,10 MB) | Hugging Face, checkpoint original |
| ConvNeXt-Large en otras distribuciones (p. ej. variantes FP32 de `timm`) | no disponible | no aplica | Apache-2.0 / MIT | safetensors | Hugging Face |

La comparativa se limita al checkpoint original y a sus variantes de distribucion; no se dispone de datos de rendimiento (top-1/top-5) en la informacion proporcionada para comparar con alternativas como ViT-Large o Swin-Large.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo hereda los sesgos del dataset ImageNet-22k/1k con el que se entreno el checkpoint base.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero un clasificador puede asignar etiquetas erroneas con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el aviso MIT del proyecto ConvNeXt original debe conservarse en NOTICE.
- Caveat para produccion: el checkpoint es una conversion FP16 sin reentrenamiento; si se necesita maxima precision numerica, debe usarse el checkpoint original en FP32. La equivalencia se valido en una RTX 5060 Ti con los modos `portable` y `kernels`, pero no se han publicado pruebas en otras GPUs ni con otros lotes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin adopcion verificada por la comunidad.
- La libreria declarada es `fastforks`, no `timm`; para cargarlo con `timm` puede ser necesario adaptar el formato o usar las herramientas de conversion incluidas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/convnext-large-fb-in22k-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/convnext_large.fb_in22k_ft_in1k
- README del modelo base: https://huggingface.co/timm/convnext_large.fb_in22k_ft_in1k/blob/dc2e53fad264aa1fb4e5940e0d1c9b79ac6e0854/README.md
- Checkpoint original: https://huggingface.co/timm/convnext_large.fb_in22k_ft_in1k/resolve/dc2e53fad264aa1fb4e5940e0d1c9b79ac6e0854/model.safetensors
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/0432b01e2f2acfe6705d1c9f8a892da156bfe70f/tools
- Licencia: https://huggingface.co/fastforks/convnext-large-fb-in22k-ft-in1k-fp16/blob/main/LICENSE
- Licencia de conversion: https://huggingface.co/fastforks/convnext-large-fb-in22k-ft-in1k-fp16/blob/main/LICENSE-conversion
- Aviso NOTICE: https://huggingface.co/fastforks/convnext-large-fb-in22k-ft-in1k-fp16/blob/main/NOTICE
