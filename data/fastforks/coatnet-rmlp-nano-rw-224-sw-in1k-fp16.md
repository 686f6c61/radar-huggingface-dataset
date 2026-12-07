# fastforks/coatnet-rmlp-nano-rw-224-sw-in1k-fp16

## Resumen

`coatnet-rmlp-nano-rw-224-sw-in1k-fp16` es una conversion a float16 del checkpoint `timm/coatnet_rmlp_nano_rw_224.sw_in1k`, un modelo de clasificacion de imagenes de la familia CoAtNet con atencion relativa y preentrenamiento en ImageNet-1k. Lo publica el proyecto fastforks, que se dedica a redistribuir pesos de terceros en precision reducida sin reentrenar, y no tiene vinculacion con los autores originales del modelo. El checkpoint base es el de la libreria timm, que a su vez reempaqueta pesos de CoAtNet con pesos preentrenados en ImageNet-1k.

El modelo resuelve una tarea acotada: clasificacion de imagenes a 224x224 píxeles sobre las 1000 clases de ImageNet. La variante "nano" es la mas pequena de la familia CoAtNet, pensada para inferencia rapida y bajo consumo de memoria. La relevancia de esta ficha no esta en el modelo en si (que es un checkpoint de vision consolidado y ampliamente usado como backbone), sino en que esta version concreta ocupa la mitad que el original (31,1 MB frente a 60,7 MB) y ha sido verificada tensor a tensor contra el original en float32.

La arquitectura combina convoluciones y atencion (CoAtNet), con atencion relativa multi-cabecera en las etapas superiores. El contexto es de vision, no de texto: no hay ventana de tokens ni capacidades generativas. La licencia es Apache-2.0 y el formato de pesos es safetensors en float16 parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (convoluciones + atencion relativa multi-cabecera, variante RMLP nano) |
| Parametros totales | no disponible (checkpoint de 31,1 MB en float16 parcial; el original es de 60,7 MB en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | float16 parcial (62 de 300 tensores en float16; el resto permanece en float32) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`coatnet-rmlp-nano-rw-224-sw-in1k-fp16.safetensors`) |

## Arquitectura y entrenamiento

CoAtNet es una arquitectura hibrida que apila bloques convolucionales en las etapas iniciales y bloques de atencion relativa en las etapas finales, buscando combinar la eficiencia inductiva de las convoluciones con la capacidad de modelado global de la atencion. La variante RMLP anade capas feed-forward con conexiones residuales de tipo MLP, y el sufijo "rw" indica pesos preentrenados en ImageNet-1k mediante recetas de entrenamiento de timm. La entrada es una imagen RGB de 224x224 y la salida es un vector de 1000 logits.

Esta publicacion concreta no entrena nada: es una conversion determinista de float32 a float16 del checkpoint original. El script `convert_fp16.py` de fastforks redondea cada valor float32 a float16, pero mantiene en float32 las estadisticas de normalizacion, los embeddings de posicion y token, los tensores de dimension 0 y 1, y cualquier matriz que float16 alteraria de forma perceptible (valores absolutos mayores que 65504 o error relativo superior a 1e-3). Tambien conserva en float32 las convoluciones de las etapas 0 y 1 y la convolucion del stem, porque el runner de fastforks las calcula en float32 (plegado y reempaquetado de kernels). Los nombres de claves, las formas y los tensores enteros no cambian.

La verificacion publicada compara la salida del archivo float16 con la del original float32 en CUDA sobre una RTX 5060 Ti con torch 2.14.1+cu130: los logits son identicos en modo portable y en modo kernels, con un error medio de 0,001255 y maximo de 0,005127 frente a la referencia (limite 0,0024 / 0,011). El test golden del modelo pasa en ambos modos.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k a resolucion 224x224.
- Extraccion de caracteristicas visuales como backbone para tareas downstream (deteccion, segmentacion, recuperacion visual) mediante ajuste fino.
- Inferencia en precision reducida: el archivo esta pensado para ejecutarse en float16 sobre CUDA sin perdida medible de exactitud frente al original.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion.
- No hay soporte nativo de function calling ni de razonamiento multi-paso.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo asigna una de las 1000 clases de ImageNet a una imagen de 224x224; su tamano (31,1 MB) y su inferencia en float16 lo hacen adecuado para servicios de bajo coste y alta concurrencia.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias amplias (animales, objetos, escenas) antes de pasarlas a un modelo mas costoso o a revision humana.
- Backbone para ajuste fino: congelar las primeras etapas y entrenar una cabeza de clasificacion especifica sobre un dataset propio, aprovechando que el checkpoint es pequeno y el entrenamiento cabe en una GPU de consumo.
- Etiquetado automatico de datasets: preanotar grandes colecciones de imagenes con las clases de ImageNet para acelerar la revision manual y el entrenamiento posterior.
- Inferencia en el borde (edge): el tamano reducido permite desplegarlo en dispositivos con poca memoria, siempre que se disponga de soporte para safetensors y operaciones de convolucion y atencion.
- Experimentacion y docencia: servir como ejemplo reproducible de conversion float16 verificada y de evaluacion de modelos de vision en entornos academicos.
- Pipeline de recuperacion visual: usar los embeddings intermedios como descriptor de imagen para busqueda por similitud, dado el bajo coste de extraccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica publicada es la verificacion de equivalencia numerica frente al checkpoint original en float32:

| Modo | Error medio (logits) | Error maximo (logits) | Limite | Resultado |
|---|---|---|---|---|
| Portable | 0,001255 | 0,005127 | 0,0024 / 0,011 | PASS |
| Kernels | 0,001168 | 0,005627 | 0,0024 / 0,011 | PASS |

La salida del archivo float16 es identica a la del original float32 en ambos modos. No se proporcionan datos de exactitud top-1 ni top-5 sobre ImageNet para esta conversion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16, dado que el checkpoint ocupa 31,1 MB y la activacion para una imagen de 224x224 es pequena.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y compute capability suficiente para float16; la verificacion se realizo en una RTX 5060 Ti. Tambien es viable en GPUs de gama baja y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 5060 y superiores), asi como en iGPU con soporte adecuado.
- Opciones de despliegue: el archivo esta pensado para el runner de fastforks (modo portable y modo kernels). Sin fastforks, es un safetensors estandar que se puede cargar con `load_state_dict` en PyTorch, que convierte los tensores float16 al dtype del modelo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| coatnet-rmlp-nano-rw-224-sw-in1k-fp16 (esta ficha) | no disponible (31,1 MB) | 224x224 | Apache-2.0 | safetensors float16 parcial | Conversion verificada, sin reentrenamiento |
| timm/coatnet_rmlp_nano_rw_224.sw_in1k (original) | no disponible (60,7 MB) | 224x224 | Apache-2.0 | safetensors float32 | Checkpoint de referencia, precision completa |
| Otras variantes CoAtNet de timm (nano, tiny, small) | no disponible | 224x224 | Apache-2.0 | safetensors | Distintos tamanos y recetas de preentrenamiento |

No se dispone de datos de rendimiento comparativo (top-1, top-5, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de clasificacion cerrado a 1000 clases de ImageNet: no generaliza a categorias fuera de ese vocabulario sin ajuste fino.
- Resolucion de entrada fija de 224x224; resoluciones distintas requieren redimensionado y pueden degradar la exactitud.
- Riesgo de sesgo: hereda los sesgos del dataset ImageNet-1k y de la receta de entrenamiento original, no evaluados en esta publicacion.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si puede producir clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- La conversion float16 es parcial: 238 de 300 tensores permanecen en float32, por lo que el ahorro de memoria es aproximadamente la mitad y no el de una cuantizacion completa a float16.
- La licencia Apache-2.0 se hereda del checkpoint de timm; el titular del copyright son los autores originales, no fastforks. El uso comercial esta permitido por la licencia, pero conviene conservar el aviso de cambios (`NOTICE`) y el texto de licencia.
- fastforks no esta afiliado a los autores del modelo; la verificacion se realizo en un unico entorno (RTX 5060 Ti, torch 2.14.1+cu130) y no cubre otras GPUs ni versiones de librerias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- Sin fastforks, la carga mediante `load_state_dict` convierte los tensores float16 al dtype del modelo, lo que puede anular el ahorro de memoria si el modelo se instancia en float32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/coatnet-rmlp-nano-rw-224-sw-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/coatnet_rmlp_nano_rw_224.sw_in1k/tree/6cee1f47b202092f2e1f0d6e00be060a2ef83375
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` en el repositorio de fastforks (commit `858bf2383`)
- Referencia de licencia del checkpoint de timm: https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k
