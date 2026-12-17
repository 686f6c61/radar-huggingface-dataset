# AnishAgarwalaa4/UAS_Phenotyper-clay

## Resumen

UAS_Phenotyper-clay es un conjunto de dos clasificadores multi-etiqueta para imagenes aereas de tierras agricolas, obtenidos mediante ajuste fino del modelo fundacional geoespacial Clay v1.5 sobre el conjunto de datos Agriculture-Vision 2021. El autor, AnishAgarwalaa4, publica dos variantes: una de fusion temprana (un unico codificador Clay que procesa las cuatro bandas RGB+NIR) y otra de fusion tardia (codificadores Clay separados para RGB y para NIR). Cada variante predice que tipos de anomalia de cultivo aparecen en un tile de 512x512 pixeles entre nueve clases posibles: double_plant, drydown, endrow, nutrient_deficiency, planter_skip, storm_damage, water, waterway y weed_cluster.

El modelo es relevante porque demuestra la aplicacion de un foundation model geoespacial a una tarea de fenotipado agricola con teledeteccion, un nicho donde los modelos genericos de vision no capturan bien la informacion del infrarrojo cercano. La variante de fusion temprana alcanza un macro F1 de 0,646 y un micro F1 de 0,770 en el split de validacion de Agriculture-Vision 2021 (18.334 tiles), aunque el propio autor advierte que esas cifras son algo optimistas porque el mismo split se uso para early stopping y ajuste de umbrales.

El repositorio ocupa 8,6 GB e incluye checkpoints completos de entrenamiento en formato PyTorch (`torch.save`), no solo los pesos del modelo. La licencia es OpenRAIL-M, heredada de Clay v1.5, con sus restricciones de uso asociadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Clay v1.5 (transformer de vision geoespacial) con cabeza de clasificacion multi-etiqueta; dos variantes: fusion temprana y fusion tardia |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de tiles de 512x512 pixeles, 4 bandas RGB+NIR) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch; no se publican versiones cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; no procesa texto) |
| Licencia | OpenRAIL-M (heredada de Clay v1.5) |
| Formato de pesos | Checkpoints PyTorch `.pt` (`early_fusion_model.pt`, `late_fusion_model.pt`) mas ficheros de umbrales `early_thresholds.pt` y `late_thresholds.pt` |

## Arquitectura y entrenamiento

El modelo parte de Clay v1.5, un foundation model geoespacial de tipo transformer de vision entrenado sobre imagenes satelitales y aereas. Sobre ese codificador se anade una cabeza de clasificacion multi-etiqueta con activacion sigmoide por clase. En la variante de fusion temprana, un unico codificador Clay recibe las cuatro bandas (RGB y NIR) de forma conjunta. En la variante de fusion tardia, se emplean dos codificadores Clay independientes, uno para RGB y otro para NIR, cuyas representaciones se combinan antes de la cabeza de clasificacion.

El ajuste fino se realizo sobre el conjunto Agriculture-Vision 2021, con tiles de 512x512 pixeles y nueve clases de anomalia. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea de clasificacion). Un detalle relevante es que cada modelo se acompana de un fichero de umbrales por clase: una clase se considera presente cuando su probabilidad sigmoide supera el umbral especifico de esa clase. El autor advierte explicitamente que usar un corte unico de 0,5 produce resultados distintos a los publicados. El entrenamiento se llevo a cabo en el supercomputador SDSC Expanse, en el marco del programa REHS 2026.

## Capacidades

- Clasificacion multi-etiqueta de anomalias de cultivo en imagenes aereas de 512x512 pixeles con cuatro bandas (RGB+NIR).
- Prediccion simultanea de nueve clases: double_plant, drydown, endrow, nutrient_deficiency, planter_skip, storm_damage, water, waterway y weed_cluster.
- Uso de informacion del infrarrojo cercano (NIR), lo que permite detectar estres hidrico y diferencias de vegetacion que el RGB por si solo no resuelve.
- Umbrales por clase calibrados para cada variante (fusion temprana y fusion tardia), ajustables segun el compromiso precision-recall deseado.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente: es un modelo puramente discriminativo de vision.
- No dispone de capacidades multilingues ni de procesamiento de audio.

## Casos de uso

- Monitorizacion de parcelas con drones: el modelo se integra en un pipeline que trocea las ortofotos de un vuelo UAS en tiles de 512x512 con bandas RGB+NIR y clasifica cada tile, generando un mapa de anomalias por parcela que el agricultor puede revisar antes de la cosecha.
- Deteccion temprana de estres hidrico y deficiencias nutricionales: la variante de fusion temprana explota la banda NIR en el mismo codificador, lo que permite senalar zonas con nutrient_deficiency o drydown y dirigir inspecciones de campo o riego de precision.
- Planificacion de resiembra y correccion de siembra: las clases planter_skip y double_plant permiten cuantificar fallos y solapes de la sembradora a partir de imagenes aereas, apoyando decisiones de resiembra en las primeras semanas del cultivo.
- Gestion de malas hierbas: la clase weed_cluster permite priorizar tratamientos localizados y reducir la aplicacion de herbicida a las zonas afectadas.
- Evaluacion de danos por tormentas: aunque storm_damage es la clase mas debil (solo 89 tiles de validacion), el modelo puede usarse como primer filtro para priorizar revision humana de parcelas tras eventos meteorologicos.
- Cartografia de drenaje y cursos de agua: las clases water y waterway ayudan a identificar encharcamientos y canales en imagenes aereas, utiles para planificacion de drenaje y seguros agricolas.
- Investigacion agronomica a gran escala: el modelo permite etiquetar automaticamente grandes volumenes de imagenes historicas de Agriculture-Vision para estudios de fenotipado y analisis temporal de anomalias.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de validacion de Agriculture-Vision 2021 (18.334 tiles). El mismo split se uso para early stopping y ajuste de umbrales, por lo que las cifras son algo optimistas.

| Metrica | Fusion temprana | Fusion tardia |
|---|---:|---:|
| Macro F1, 9 clases | 0,646 | 0,614 |
| Micro F1, 9 clases | 0,770 | 0,726 |
| Macro F1, sin storm_damage | 0,720 | 0,682 |
| Micro F1, sin storm_damage | 0,771 | 0,728 |

La clase storm_damage es la mas debil con diferencia, con solo 89 tiles en validacion. No se han publicado resultados por clase individuales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 8,6 GB e incluye checkpoints completos con estado del optimizador, por lo que el peso real de los pesos del modelo es menor. La variante de fusion tardia, con dos codificadores Clay, requiere aproximadamente el doble de memoria que la de fusion temprana.
- GPU recomendadas: no se especifican en la model card. Por el tamano del codificador Clay v1.5, se espera que una GPU con 16-24 GB de VRAM sea suficiente para inferencia en precision completa o mixta; para entrenamiento se recomienda A100 o H100.
- Cabe en GPU de consumo: probablemente si en tarjetas de 16 GB o mas (por ejemplo RTX 4080/4090) para la variante de fusion temprana; la fusion tardia puede requerir mas memoria o procesar RGB y NIR en dos pasadas.
- Opciones de despliegue: no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica, es un modelo de vision). El despliegue se realiza cargando los checkpoints con `torch.load(path, map_location="cpu", weights_only=False)` y pasando `checkpoint["model_state_dict"]` a la clase `EarlyFusionModel` o `LateFusionModel` del repositorio de GitHub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia contextual, el modelo se basa en Clay v1.5, un foundation model geoespacial de codigo abierto bajo licencia OpenRAIL-M; no se dispone de datos de rendimiento de Clay v1.5 frente a alternativas como SatMAE o Prithvi en esta tarea concreta.

| Modelo | Parametros | Contexto/entrada | Rendimiento en Agriculture-Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UAS_Phenotyper-clay (fusion temprana) | no disponible | tiles 512x512 RGB+NIR | Macro F1 0,646 / Micro F1 0,770 | OpenRAIL-M | Hugging Face |
| UAS_Phenotyper-clay (fusion tardia) | no disponible | tiles 512x512 RGB+NIR | Macro F1 0,614 / Micro F1 0,726 | OpenRAIL-M | Hugging Face |
| Clay v1.5 (base) | no disponible | imagenes geoespaciales multibanda | no disponible | OpenRAIL-M | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el modelo se entrena solo con el conjunto Agriculture-Vision 2021, por lo que su rendimiento fuera de esa distribucion (otras regiones, cultivos, sensores o resoluciones) no esta garantizado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente en clases raras como storm_damage.
- Limitaciones de contexto o idioma: la entrada esta fija a tiles de 512x512 pixeles con cuatro bandas; no procesa texto ni imagenes de otras dimensiones sin preprocesado.
- Restricciones de licencia: OpenRAIL-M incluye restricciones de uso; el conjunto Agriculture-Vision tiene sus propios terminos de uso que deben respetarse.
- Caveat importante para produccion: los resultados publicados son optimistas porque el split de validacion se uso para early stopping y ajuste de umbrales; se recomienda validar con un split independiente antes de desplegar. Ademas, es obligatorio usar el fichero de umbrales correspondiente a cada modelo; un corte de 0,5 produce resultados distintos.
- Los checkpoints incluyen estado del optimizador y metadatos de entrenamiento, lo que infla el tamano del repositorio (8,6 GB) y requiere `weights_only=False` al cargarlos, con las implicaciones de seguridad que ello conlleva.
- No se publican versiones cuantizadas ni formatos alternativos (ONNX, GGUF), lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnishAgarwalaa4/UAS_Phenotyper-clay
- Repositorio de codigo y resultados: https://github.com/Anishagarwalaa4/UAS_Phenotyping
- Modelo base Clay v1.5: https://huggingface.co/made-with-clay/Clay
