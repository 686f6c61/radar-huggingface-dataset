# fovi-pytorch/fovi-dinov3-splus_a-60.94_res-64_in1k

## Resumen

`fovi-dinov3-splus_a-60.94_res-64_in1k` es un modelo de vision por computador con percepcion foveada (foveated vision) desarrollado por `fovi-pytorch`, derivado del backbone DINOv3 ViT-S/16+ de `facebook/dinov3-vits16plus-pretrain-lvd1689m` y ajustado sobre ImageNet-1k. El modelo adapta la entrada de un Vision Transformer a una representacion foveada, en la que la resolucion espacial decae desde el centro del campo visual hacia la periferia segun una funcion de magnificacion cortical parametrizada por `a = 60.94`, con una resolucion de sensor de 64.

La propuesta resuelve un problema concreto: procesar imagenes con una asignacion de recursos computacionales no uniforme, concentrando tokens en la region central y reduciendo el coste en la periferia, de forma inspirada biologicamente. La libreria `fovi` (MIT) expone el modelo mediante `get_model_from_base_fn` y `get_trainer_from_base_fn`, por lo que se descarga automaticamente desde el Hugging Face Hub.

El modelo esta pensado para extraccion de caracteristicas de imagen (`image-feature-extraction`) y como backbone preentrenado, no como modelo generativo. Su relevancia actual reside en que permite estudiar y desplegar variantes de DINOv3 con muestreo foveado, un enfoque poco comun en la literatura de vision por computador y util para tareas con presupuesto computacional restringido o con interes en vision periferica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16+ adaptado a entradas foveadas (Vision Transformer) |
| Parametros totales | no disponible (variante ViT-S/16+; cifra exacta no publicada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; resolucion de sensor 64 y variante ViT-S/16+ |
| Tipos de cuantizacion | no disponible (pesos en el repo, 0.1 GB; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | DINOv3 license (`dinov3-license`, campo `other`); codigo de la libreria FOVI bajo MIT |
| Formato de pesos | PyTorch (libreria `fovi`); safetensors no confirmado |

Otros datos relevantes: hiperparametro de magnificacion cortical `a = 60.94`; resolucion de sensor 64; dataset ImageNet-1k; tamano del repositorio 0,1 GB; descargas registradas 25; likes 0; creado el 2026-02-03 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo parte del backbone DINOv3 ViT-S/16+ preentrenado (`facebook/dinov3-vits16plus-pretrain-lvd1689m`) y lo adapta para procesar entradas foveadas. La vision foveada se implementa mediante una funcion de magnificacion cortical con hiperparametro `a = 60.94`, que determina como decae la densidad de muestreo desde el centro hacia la periferia, y una resolucion de sensor de 64. El resultado es una variante del ViT que opera sobre una representacion de imagen no uniforme en lugar de una rejilla uniforme.

El ajuste indicado es sobre ImageNet-1k (`ILSVRC/imagenet-1k`). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, el numero de epocas ni el uso de tecnicas de alineacion como RLHF o DPO (no aplicables a un modelo de extraccion de caracteristicas). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La implementacion esta en la libreria `fovi` (codigo MIT, disponible en GitHub) y el articulo de referencia es `Blauch et al., 2026, "FOVI: A biologically-inspired foveated interface for deep vision models"` (arXiv).

## Capacidades

- Extraccion de caracteristicas de imagen (`pipeline_tag: image-feature-extraction`) como caso de uso principal.
- Backbone preentrenado de vision, reutilizable para clasificacion, recuperacion de imagenes o tareas aguas abajo.
- Procesamiento de entradas con muestreo foveado controlado por la funcion de magnificacion cortical (`a = 60.94`).
- Integracion con la libreria `fovi` mediante `get_model_from_base_fn` y `get_trainer_from_base_fn`.
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues, ni soporte de vision generativa o audio.
- No es un modelo instructivo ni conversacional; no existe un modo de razonamiento ni etiquetas think.

## Casos de uso

- Extraccion de embeddings de imagen para busqueda y recuperacion visual: se usa el modelo como extractor de caracteristicas y se almacenan los embeddings en un indice vectorial para busqueda por similitud.
- Clasificacion de imagenes aguas abajo: reentrenar una cabeza de clasificacion sobre los embeddings del modelo en lugar de usar un ViT uniforme, aprovechando la muestra foveada cuando el interes se concentra en la region central.
- Investigacion en vision periferica y sistemes de percepcion biologamente inspirados: replica y experimenta con el parametro de magnificacion cortical `a` para estudiar el impacto de la foveacion en el rendimiento de la tarea.
- Preentrenamiento base para dominios donde el objeto de interes suele centrarse en la imagen: reentrenamiento con datasets propios para ajustar el modelo a tareas de inspeccion visual o deteccion.
- Segmentacion o localizacion asistida: usar los mapas de caracteristicas foveados para tareas de atencion espacial en imagenes de alta resolucion donde la region central es la mas relevante.
- Prototipado de pipelines de vision con presupuesto computacional limitado: al concentrar tokens en el centro y reducir el muestreo periferico, el modelo ofrece un coste distinto al de un ViT uniforme, adecuado para experimentos de eficiencia.
- Comparativa de arquitecturas en investigacion: servir como linea base foveada frente a DINOv3 ViT-S/16+ uniforme en estudios de ablation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El identificador del modelo incluye `60.94` (hiperparametro de magnificacion cortical) y `res-64` (resolucion de sensor), no una metrica de precision. No se han encontrado cifras de ImageNet top-1 ni de otras tareas en la model card ni en los resultados de busqueda.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 0,1 GB, lo que indica un modelo pequeno (familia ViT-S/16+) apto para ejecucion en tarjetas consumer.
- GPU recomendadas: no disponibles en la informacion suministrada; por tamano de la familia ViT-S, cabe previsiblemente en tarjetas consumer como RTX 3060 o superiores, aunque no hay datos oficiales.
- Cabe en GPU consumer: probablemente si, segun el tamano del repo (0,1 GB); sin mediciones oficiales.
- Opciones de despliegue: la via documentada es la libreria `fovi` en PyTorch (`pip install git+https://github.com/nblauch/fovi.git`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (modelo de vision, no de texto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fovi-dinov3-splus_a-60.94_res-64_in1k | ViT-S/16+ (cifra no disponible) | resolucion de sensor 64; entrada foveada | no disponible | DINOv3 license | Hugging Face Hub, libreria `fovi` |
| facebook/dinov3-vits16plus-pretrain-lvd1689m | ViT-S/16+ | no disponible en la informacion | no disponible | DINOv3 license | Hugging Face Hub |
| Otras variantes fovi sobre DINOv3 | variantes ViT | dependen de `a` y resolucion | no disponible | DINOv3 license | Hugging Face Hub |

La comparativa se limita al modelo base DINOv3 ViT-S/16+ y a las variantes del proyecto `fovi`; no se dispone de resultados de rendimiento para comparar objetivamente con alternativas como CLIP o SigLIP.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica como tal (modelo extractor de caracteristicas), pero los embeddings pueden reflejar sesgos del backbone DINOv3 preentrenado.
- Sesgos conocidos: no documentados en la informacion disponible; heredados potencialmente del preentrenamiento de DINOv3 sobre datos web.
- Limitaciones de contexto o idioma: no aplica lenguaje; la resolucion de sensor (64) y el muestreo foveado reducen informacion periferica, lo que puede degradar tareas que requieren detalle en los bordes de la imagen.
- Restricciones de licencia: los pesos DINOv3 se distribuyen bajo la DINOv3 license (`other`/`dinov3-license`), no MIT; revisar `LICENSE.md` antes de uso comercial. El codigo de la libreria FOVI es MIT.
- El modelo no es generativo ni conversacional; no debe usarse para tareas de texto ni de razonamiento.
- La model card no documenta el proceso completo de entrenamiento, por lo que no es posible evaluar reproducibilidad ni regimen de datos.
- Requiere instalar la libreria `fovi` desde GitHub; no hay paquete en PyPI documentado.
- Advertencia de nombre: en resultados de busqueda web, "FOVI" tambien designa un tipo de fraude bancario (faux ordres de virement); no confundir con este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fovi-pytorch/fovi-dinov3-splus_a-60.94_res-64_in1k
- Modelo base DINOv3 ViT-S/16+: https://huggingface.co/facebook/dinov3-vits16plus-pretrain-lvd1689m
- Libreria FOVI (GitHub): https://github.com/nblauch/fovi
- Licencia del codigo FOVI (MIT): https://github.com/nblauch/fovi/blob/main/LICENSE
- Dataset ImageNet-1k: https://huggingface.co/datasets/ILSVRC/imagenet-1k
- Articulo: Blauch, N. M., Alvarez, G. A. y Konkle, T., "FOVI: A biologically-inspired foveated interface for deep vision models", arXiv, 2026 (sin enlace directo proporcionado).
