# CIVE5699/course-models

## Resumen

CIVE5699/course-models es un repositorio de checkpoints docentes creado por el instructor del curso CIVE 5699 "AI Applications in Architecture, Engineering, and Construction" (Northeastern University, primavera de 2027). No se trata de un modelo generativo ni de un LLM, sino de un conjunto de tres artefactos de vision por computador orientados a la deteccion de fisuras en hormigon: un clasificador CNN pequeno (fisura / sin fisura), una U-Net de segmentacion de mascaras de fisura y la cabeza de salida de un clasificador basado en ResNet-18.

El proposito es exclusivamente educativo: los cuadernos Colab del curso descargan estos ficheros sin autenticacion para que el alumnado pueda evaluarlos, incluidos sus fallos. El autor advierte explicitamente de que no son herramientas de inspeccion validadas y no deben usarse para decisiones estructurales reales.

En el momento de la consulta el repositorio no contiene pesos subidos (la model card indica "planned; none uploaded yet"), por lo que la descarga real de checkpoints no esta disponible. La relevancia actual es, por tanto, la de un material didactico de referencia para ensenar pipelines de clasificacion y segmentacion en ingenieria civil, no la de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres artefactos: CNN pequena (clasificacion), U-Net (segmentacion), cabeza de salida sobre ResNet-18 con backbone torchvision congelado |
| Parametros totales | No disponible (la cabeza ResNet-18 ocupa unos pocos kB; el backbone no se distribuye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`) para los checkpoints; `.py` para definiciones de modelo; `.json` para ajustes; `MANIFEST.sha256` para verificacion |

## Arquitectura y entrenamiento

El repositorio agrupa tres componentes. `small-cnn/` contiene una CNN pequena entrenada para clasificar parches de hormigon en fisura / sin fisura, con pesos `small_cnn_metu.pt`, definicion en `model_def.py` y `settings.json`. `unet/` contiene una U-Net de segmentacion entrenada a escala de trabajo 0.5 y pensada para inferencia por teselas sobre fotos a resolucion completa mediante `predict_tiled`. `resnet18-head/` contiene unicamente la capa de salida (`resnet18_metu_head.pt`, unos pocos kB) de un clasificador ResNet-18; el backbone es el modelo `IMAGENET1K_V1` de torchvision, se mantiene congelado durante el entrenamiento y se descarga en tiempo de ejecucion desde torchvision, no se redistribuye en el repositorio.

Los datos de entrenamiento provienen del Concrete Crack Segmentation Dataset de Ozgenel (2019, Mendeley Data, CC BY 4.0), con particion por fotografia para evitar fuga de informacion entre train y test. SDNET2018 se emplea para evaluacion y experimentos de ajuste fino. La atribucion incluye tambien el articulo ISARC 2018 de Ozgenel y Gonenc Sorguc y la arquitectura ResNet-18 de He et al. (2016). No se documentan en la informacion disponible el numero de tokens (no aplica), el tamano exacto del dataset, ni si hubo tecnicas de aumento de datos o regularizacion mas alla de la particion por foto.

## Capacidades

- Clasificacion binaria de imagenes de hormigon en fisura / sin fisura mediante la CNN pequena.
- Segmentacion de mascaras de fisura pixel a pixel con la U-Net, incluyendo inferencia por teselas sobre imagenes de resolucion completa (`predict_tiled`).
- Clasificacion con backbone ResNet-18 preentrenado en ImageNet y cabeza entrenada especificamente para fisuras.
- Verificacion de integridad de artefactos mediante `MANIFEST.sha256` (comando `shasum -a 256 -c`).
- Carga programatica desde Hugging Face Hub sin token mediante `hf_hub_download`.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento: es un conjunto de modelos de vision de proposito especifico.

## Casos de uso

- Docencia en pipelines de vision: el alumnado descarga los checkpoints en cuadernos Colab y reproduce el flujo completo de clasificacion y segmentacion, comparando resultados entre la CNN pequena, la U-Net y la cabeza ResNet-18.
- Evaluacion critica de modelos: el propio autor plantea los modelos como objetos de analisis, incluidos sus fallos, de modo que sirven para ensenar a identificar falsos positivos y negativos en deteccion de fisuras.
- Practica de segmentacion por teselas: la U-Net entrenada a escala 0.5 permite ilustrar como se trocea una foto de alta resolucion y se recomponen las mascaras, una tecnica habitual en inspeccion de infraestructuras.
- Estudio de transferencia de aprendizaje: la cabeza ResNet-18 sobre backbone ImageNet congelado permite comparar el rendimiento de un extractor preentrenado frente a una CNN entrenada desde cero con datos limitados.
- Experimentos de ajuste fino: SDNET2018 se usa en el curso para evaluacion y ajuste fino, de modo que los modelos sirven de base para practicas de reentrenamiento y validacion cruzada por fotografia.
- Reproducibilidad y buenas practicas: los ficheros `ATTRIBUTION.md` y `MANIFEST.sha256` permiten ensenar trazabilidad de datos, licencias y verificacion de integridad de artefactos en un flujo de ML.
- Prototipado academico de inspeccion asistida: como paso previo a un sistema real, los modelos permiten montar una demo de clasificacion de parches y visualizacion de mascaras, siempre con la advertencia de que no estan validados para decisiones estructurales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los resultados de ajuste fino de la red completa aparecen en el curso solo como numeros precalculados y que esos pesos no se distribuyen, pero no se proporcionan cifras concretas (accuracy, IoU, F1) en el material consultado.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano de los componentes (CNN pequena, U-Net a escala 0.5 y cabeza sobre ResNet-18 congelado) la inferencia es viable en GPU de consumo, aunque no se documentan cifras.
- GPU recomendadas: cualquier GPU con soporte CUDA para PyTorch; una RTX 3060 o superior es suficiente para ejecutar los tres artefactos, si bien el dato no esta confirmado en la informacion disponible.
- Cabe en GPU de consumo: si, segun el perfil de los modelos descritos, aunque no se aportan mediciones.
- Opciones de despliegue: PyTorch nativo y cuadernos Colab; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de fisuras ni resultados que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los modelos son material docente y no estan validados como herramientas de inspeccion; el autor prohibe explicitamente su uso para decisiones estructurales reales.
- En el momento de la consulta no hay pesos subidos al repositorio, por lo que la descarga de checkpoints no esta operativa.
- El backbone ResNet-18 se descarga de torchvision en tiempo de ejecucion; el repositorio no redistribuye pesos derivados de ImageNet, lo que introduce una dependencia externa y posibles variaciones si cambia la version de torchvision.
- La particion de datos es por fotografia, lo que reduce la fuga de informacion, pero no se documenta validacion externa con datasets independientes mas alla de SDNET2018.
- No se aportan datos sobre sesgos, tasas de alucinacion (no aplica a vision) ni limitaciones de idioma; al ser modelos de imagen, estas categorias no son pertinentes.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero las atribuciones de los datasets de entrenamiento (Ozgenel 2019, SDNET2018) deben respetarse igualmente.
- Cualquier uso en produccion requeriria validacion propia, calibracion de umbrales y evaluacion en el dominio concreto de inspeccion, nada de lo cual se documenta en el material disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CIVE5699/course-models
- Concrete Crack Segmentation Dataset (Ozgenel, 2019): https://doi.org/10.17632/jwsn7tfbrp.1
- Ozgenel y Gonenc Sorguc, ISARC 2018: https://doi.org/10.22260/ISARC2018/0094
- SDNET2018 (Maguire, Dorafshan y Thomas, 2018): https://doi.org/10.15142/T3TD19
- ResNet-18 (He et al., 2016): no disponible en la informacion proporcionada
- Torchvision: no disponible en la informacion proporcionada
