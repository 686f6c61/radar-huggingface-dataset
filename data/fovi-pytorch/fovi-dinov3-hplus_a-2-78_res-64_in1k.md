# fovi-pytorch/fovi-dinov3-hplus_a-2.78_res-64_in1k

## Resumen

fovi-dinov3-hplus_a-2.78_res-64_in1k es un modelo de vision por computador preentrenado y ajustado sobre ImageNet-1k que adapta el backbone DINOv3 ViT-H/16+ (variante *huge*) a entradas foveadas mediante la libreria FOVI (Foveated Vision Interface). Lo publica el usuario fovi-pytorch, vinculado al proyecto academico de Nicholas M. Blauch, George A. Alvarez y Talia Konkle (arXiv, 2026), y se distribuye en Hugging Face con la etiqueta de pipeline `image-feature-extraction`.

El modelo parte de `facebook/dinov3-vith16plus-pretrain-lvd1689m` y aplica una interfaz de vision foveada con funcion de magnificacion cortical parametrizada por `a = 2.78` y una resolucion de sensor de 64. El objetivo es reproducir el muestreo no uniforme de la retina humana (alta resolucion en el centro del campo visual, baja en la periferia) manteniendo el backbone transformer de DINOv3, de modo que el modelo procese entradas con un presupuesto de pixeles mucho menor que una imagen densa equivalente.

Su relevancia es metodologica: permite estudiar como afecta la foveacion biologica al rendimiento de un backbone ViT de gran escala ya preentrenado, y sirve como pieza reutilizable para experimentos de vision eficiente, atencion selectiva y modelado bioinspirado. El repositorio ocupa 3,4 GB y registra 13 descargas y 0 me gusta en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-H/16+ (transformer de vision, variante huge) adaptado a entradas foveadas |
| Parametros totales | no disponible (el backbone ViT-H/16+ de DINOv3 es de escala *huge*; el numero exacto no se indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de sensor 64 con muestreo foveado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | dinov3-license (pesos derivados de DINOv3); codigo de la libreria FOVI bajo MIT |
| Formato de pesos | no disponible (repositorio PyTorch de 3,4 GB; la libreria es `fovi`) |

Parametros adicionales relevantes: hiperparametro de magnificacion cortical `a = 2.78`, resolucion de sensor 64, conjunto de datos de ajuste ILSVRC/imagenet-1k, modelo base `facebook/dinov3-vith16plus-pretrain-lvd1689m`, libreria `fovi`, creado el 2026-02-03 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo es un ViT-H/16+ de DINOv3 (transformer de vision con parches de 16x16 y escala *huge*) cuyo mecanismo de entrada se sustituye por una interfaz foveada de la libreria FOVI. En lugar de muestrear la imagen en una rejilla uniforme, FOVI aplica una funcion de magnificacion cortical con parametro `a = 2.78`: la densidad de muestreo decrece desde el centro del campo visual hacia la periferia, imitando la distribucion de fotorreceptores de la retina. La resolucion de sensor es 64, lo que fija el presupuesto de muestras por imagen.

El punto de partida es el checkpoint preentrenado `facebook/dinov3-vith16plus-pretrain-lvd1689m` (DINOv3 preentrenado sobre LVD-1689M), y el ajuste se realiza sobre ILSVRC/imagenet-1k. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset de ajuste, ni si se emplearon tecnicas de optimizacion como RLHF o DPO (no aplicables en un modelo de vision). Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal. La innovacion principal es, por tanto, la propia interfaz foveada: un esquema de muestreo no uniforme compatible con backbones ViT estandar, que permite comparar directamente contra el backbone denso original con el mismo preentrenamiento.

## Capacidades

- Extraccion de caracteristicas de imagen (`image-feature-extraction`) para tareas de vision por computador.
- Clasificacion y representacion de imagenes ajustadas sobre ImageNet-1k (1000 clases).
- Procesamiento de entradas foveadas con muestreo no uniforme controlado por el hiperparametro de magnificacion cortical `a`.
- Compatibilidad con el ecosistema DINOv3: al derivar de un backbone ViT-H/16+, las representaciones son reutilizables en pipelines que esperan features de DINOv3.
- Integracion con la libreria `fovi` mediante `get_model_from_base_fn` y `get_trainer_from_base_fn`, con descarga automatica desde Hugging Face Hub.
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue: es exclusivamente un modelo de vision.
- No se documentan modos especiales como *thinking mode*, vision de video, audio ni decodificacion especulativa.

## Casos de uso

- Investigacion en vision bioinspirada: comparar el rendimiento de un backbone DINOv3 ViT-H/16+ con entrada foveada frente al mismo backbone con entrada densa, variando `a` y la resolucion de sensor, para estudiar el impacto de la magnificacion cortical en la representacion.
- Extraccion de features para clasificacion de imagenes: usar el modelo como extractor congelado y entrenar un cabezal lineal o un clasificador ligero sobre las representaciones de ImageNet-1k.
- Vision eficiente con presupuesto reducido de pixeles: aprovechar el muestreo foveado (resolucion de sensor 64) para procesar imagenes con muchas menos muestras que una rejilla densa equivalente, en escenarios donde el centro de la escena concentra la informacion relevante.
- Experimentos de atencion selectiva y *gaze* artificial: simular fijaciones sobre una imagen desplazando el centro foveado y agregando las representaciones resultantes, util en estudios de percepcion visual artificial.
- Benchmarking de backbones de vision: incorporar el modelo como linea base en comparativas de ViT preentrenados con DINOv3, evaluando la perdida o ganancia de precision al introducir foveacion.
- Docencia y reproduccion de resultados: el paquete `fovi` permite cargar el modelo y el *trainer* con una sola llamada, lo que facilita replicar el articulo de Blauch et al. (2026) en entornos academicos.
- Prototipado de sistemas de vision periferica: emplear el modelo como modulo de percepcion en robots o sistemas embebidos donde interese un campo visual amplio con alta resolucion central.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de precision (top-1/top-5 en ImageNet-1k, transferencia lineal, etc.) ni comparaciones numericas con el backbone DINOv3 original u otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, el repositorio pesa 3,4 GB y el backbone es ViT-H/16+ de escala *huge*; en precision FP16 se situaria en el orden de varios GB de VRAM, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible. Por el tamano del backbone (escala *huge*), son razonables GPU de datacenter como A100 o H100, aunque la model card no lo especifica.
- Compatibilidad con GPU de consumo: no disponible. No se documenta si cabe en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: la via documentada es la libreria `fovi` (`pip install git+https://github.com/nblauch/fovi.git`) con carga automatica desde Hugging Face Hub mediante `get_model_from_base_fn`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fovi-dinov3-hplus_a-2.78_res-64_in1k | no disponible (backbone ViT-H/16+ *huge*) | sensor 64, muestreo foveado | image-feature-extraction | dinov3-license | Hugging Face (fovi-pytorch) |
| facebook/dinov3-vith16plus-pretrain-lvd1689m | no disponible (ViT-H/16+ *huge*) | rejilla densa estandar | image-feature-extraction | dinov3-license | Hugging Face (facebook) |
| Otros modelos DINOv3 ViT-H/16+ ajustados a ImageNet-1k | no disponible | rejilla densa estandar | clasificacion / features | dinov3-license | Hugging Face |

La comparativa directa mas pertinente es con el modelo base `facebook/dinov3-vith16plus-pretrain-lvd1689m`: comparten backbone y licencia, y difieren en la interfaz de entrada (foveada con `a = 2.78` y sensor 64 frente a rejilla densa) y en el ajuste sobre ImageNet-1k. No se dispone de datos numericos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar ajustado sobre ImageNet-1k hereda las limitaciones de sesgo de ese conjunto (clases desbalanceadas, sesgos de representacion geografica y cultural).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las representaciones pueden ser poco fiables fuera de la distribucion de ImageNet-1k.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene capacidades multilingues; su entrada es exclusivamente visual y con muestreo foveado.
- Restricciones de licencia: los pesos derivados de DINOv3 se distribuyen bajo `dinov3-license`, que no es una licencia permisiva estandar; es necesario revisar `LICENSE.md` antes de cualquier uso comercial. El codigo de la libreria FOVI es MIT.
- Caveat para produccion: el modelo tiene un proposito principalmente de investigacion (13 descargas, 0 me gusta, publicacion academica de 2026) y no se documentan pruebas de robustez, latencia ni despliegue en produccion.
- Dependencia de la libreria `fovi`: la carga del modelo requiere instalar el paquete desde GitHub, lo que anade una dependencia no estandar frente a transformers.
- La resolucion de sensor 64 y el parametro `a = 2.78` son especificos de esta variante; cambiar esos valores implica usar otro checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/fovi-pytorch/fovi-dinov3-hplus_a-2.78_res-64_in1k
- Repositorio de la libreria FOVI: https://github.com/nblauch/fovi
- Licencia MIT de FOVI: https://github.com/nblauch/fovi/blob/main/LICENSE
- Modelo base: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Articulo citado: Blauch, N. M., Alvarez, G. A., Konkle, T. (2026). "FOVI: A biologically-inspired foveated interface for deep vision models", arXiv.
- Dataset: https://huggingface.co/datasets/ILSVRC/imagenet-1k
