# Kushrishi/capsule-gut-position

## Resumen

Capsule gut position es un modelo de clasificacion de imagen derivado de `timm/convnext_tiny.fb_in22k_ft_in1k` y ajustado por Kushrishi para estimar la posicion anatomica de la capsula en imagenes de endoscopia capsular. El modelo puntua cada imagen individual en tres clases: tracto superior (de la boca al estomago), intestino delgado y colon. Combinado con una regla de ordenacion implementada en el proyecto CapsuleCompass, permite inferir donde abandona la capsula el estomago y donde entra en el colon a lo largo de una grabacion completa.

El modelo no es un modelo de lenguaje: es un clasificador visual de 3 clases, con pesos de aproximadamente 0,1 GB, entrenado sobre imagenes de endoscopia capsular de dos hospitales de Rhode Island (EE. UU.) y datos publicos de Galar (Alemania). Su relevancia radica en que sirve como componente de un pipeline de investigacion abierto para localizar transiciones anatomicas en video de capsula endoscopica, sin depender de modelos propietarios.

El propio autor advierte explicitamente que se trata de un modelo solo para investigacion, no validado clinicamente y que no debe usarse como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN con bloques convolucionales depthwise y diseno tipo transformer), backbone `timm/convnext_tiny.fb_in22k_ft_in1k` con cabeza de clasificacion de 3 clases |
| Parametros totales | no disponible en la informacion proporcionada (corresponde al tamano de ConvNeXt-Tiny, pero no se indica cifra) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224x224 tras recorte central 240x240) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificacion de imagen) |
| Licencia | cc-by-4.0 |
| Formato de pesos | checkpoint PyTorch (`final60.pt`) cargado con `torch.load` y `timm.create_model` |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura ConvNeXt-Tiny de la libreria `timm`, partiendo del backbone preentrenado `timm/convnext_tiny.fb_in22k_ft_in1k` (ImageNet-22k con fine-tuning en ImageNet-1k). Sobre ese backbone se anade una cabeza de tres clases y se ajusta para clasificar imagenes de endoscopia capsular en tracto superior, intestino delgado y colon.

El pipeline de preprocesado empleado en evaluacion (y replicado en el codigo de uso del autor) consiste en: conversion a RGB, redimensionado del lado corto a 256 pixeles, recompresion JPEG de calidad 95, recorte central de 240x240, redimensionado a 224x224 con interpolacion bilineal, y normalizacion con la media y la desviacion tipica de ImageNet. No se informa en la informacion proporcionada del numero de imagenes de entrenamiento, la composicion exacta del dataset, ni si se empleo tecnicas como RLHF/DPO (no aplicables a un clasificador de imagen). El directorio de resultados menciona datos de dos hospitales de Rhode Island (incluyendo 421 examenes y un subconjunto de 100 examenes usados para desarrollar el aviso de incertidumbre) y datos de Galar (Alemania, examenes 61-80 en el conjunto de test). El proyecto menciona tambien un modelo ResNet-18 mas pequeno con rendimiento cercano.

## Capacidades

- Clasificacion de una imagen individual de endoscopia capsular en tres categorias anatomicas: tracto superior (boca a estomago), intestino delgado y colon.
- Generacion de puntuaciones de probabilidad por clase (logits de 3 salidas) consultables desde Python.
- Integracion con la regla de ordenacion de CapsuleCompass para estimar los puntos de salida del estomago y entrada al colon en una grabacion.
- Aviso de incertidumbre (warning) implementado en CapsuleCompass para marcar transiciones donde el modelo duda, con metricas de deteccion de errores grandes publicadas.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision generativa ni modo think.
- Preparado para ejecucion en CPU con `torch` y `timm` (probado por el autor con torch 2.12.1 y timm 1.0.22).

## Casos de uso

- Investigacion academica en endoscopia capsular: el modelo permite obtener etiquetas de posicion anatomica por fotograma para estudios retrospectivos, combinado con la regla de ordenacion de CapsuleCompass para segmentar grabaciones completas.
- Desarrollo y comparacion de algoritmos de localizacion de transiciones gastrointestinales: sirve como linea base reproducible y abierta frente a baselines publicados (ResNet-50 del dataset de Galar, modelos con decodificacion ordenada).
- Prototipado de herramientas de navegacion de video clinico en entornos de investigacion no regulados: el aviso de incertidumbre puede priorizar revision humana de grabaciones donde el modelo duda.
- Evaluacion de tecnicas de deteccion de errores: los datos de comparacion del aviso (AUROC 0,846 frente a 0,635 de vistas volteadas/rotadas, 0,837 de entropia softmax y 0,827 de un ensemble de siete modelos) permiten validar metodologias de incertidumbre en clasificacion medica.
- Docencia y formacion técnica en vision medica: ejemplo completo de fine-tuning de ConvNeXt-Tiny con `timm` para clasificacion de imagenes medicas, incluyendo codigo de preprocesado y evaluacion.
- Generacion de conjuntos de datos anotados en investigacion: a partir de las predicciones por fotograma y la regla de ordenacion se pueden construir etiquetas de transiciones estomago-intestino y intestino-colon para estudios no clinicos.
- Integracion en pipelines de analisis retrospectivo de video: procesamiento por lotes en CPU o GPU para anotar miles de examenes de investigacion antes de analisis estadistico.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre examenes no vistos en entrenamiento, con plan de evaluacion fijado de antemano. "Colocada correctamente" significa en la parte etiquetada del tracto (esofago contado como tracto superior), promediado sobre examenes.

| Test | Colocada correctamente | Mejor conjetura o fija | Mal colocada (error grave) |
|---|---|---|---|
| 321 examenes, dos hospitales de Rhode Island (EE. UU.) | 97,3% (IC 95%: 96,3–98,2) | no medido | 35 con una transicion desviada mas del 5% de la grabacion |
| 100 examenes previos, mismos dos hospitales (usados despues para desarrollar el aviso) | 97,7% (96,5–98,7) | 84,4% | 10 con una transicion desviada mas del 5% de la grabacion |
| 20 examenes, Galar 61–80 (Alemania) | 92,9% (85,0–99,1) | 72,7% | 3 que solo alcanzaron 41%, 61% y 69% |

Comparacion con trabajos publicados (cifras publicadas por terceros, no reejecutadas):

| Referencia | Resultado | Contexto | Notas |
|---|---|---|---|
| Baseline ResNet-50 del dataset de Galar (DOI 10.1038/s41597-025-05112-7) | F1 0,93 intestino delgado y 0,75 colon (publicado) | Mismos examenes Galar 61–80 | El modelo de este repo obtiene F1 0,90 en colon y 0,96 en intestino delgado; configuraciones distintas (5 secciones frente a 3 clases, uso de cada quinta imagen y regla de ordenacion) |
| Red con decodificacion ordenada (DOI 10.1007/978-3-031-45676-3_18) | 98,04% | 85 examenes de test no nombrados, coleccion Rhode Island | Entrenada en la coleccion; este modelo no; sin diferencia estadistica bajo regla fijada de antemano |
| Autores de la coleccion (DOI 10.1038/s41597-022-01726-3) | 97,1% | 85 examenes de test no nombrados, coleccion Rhode Island | Igual que arriba; este modelo obtuvo 97,0% en 421 examenes con todos los fotogramas de esofago contados como error, extremo conservador |

Rendimiento del aviso de incertidumbre: detecto 27 de los 35 errores grandes (77%, IC 95%: 61–88) y senalo el 26% de los restantes. De los examenes sin aviso, el 3,6% seguian siendo gravemente erroneos. En datos de desarrollo alemanes fue mas debil: detecto 8 de 15 errores grandes y senalo 13 de 45 otros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del repo (0,1 GB) y el backbone ConvNeXt-Tiny, cabe facilmente en GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el autor probo inferencia en CPU con torch 2.12.1 y timm 1.0.22.
- Si cabe en GPU consumer: si, por el reducido tamano del checkpoint y la arquitectura ConvNeXt-Tiny; el autor habla de uso en CPU sin incidencias.
- Opciones de despliegue: carga directa via `huggingface_hub` y `timm`, con `torch` y `Pillow`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ConvNeXt-Tiny fine-tuned) | no disponible | imagen 224x224, 3 clases | 97,3% en 321 examenes Rhode Island; 92,9% en Galar 61–80 | cc-by-4.0 | Hugging Face, 0 descargas, 0 likes |
| Baseline ResNet-50 del dataset de Galar | no disponible | 5 secciones | F1 0,93 intestino y 0,75 colon (publicado) | no disponible | Referencia en paper |
| Red con decodificacion ordenada (DOI 10.1007/978-3-031-45676-3_18) | no disponible | examenes completos | 98,04% en 85 examenes de test | no disponible | Referencia en paper |
| Modelo de los autores de la coleccion Rhode Island | no disponible | examenes completos | 97,1% en 85 examenes de test | no disponible | Referencia en paper |
| ResNet-18 mas pequeno (mencionado en la card) | no disponible | imagenes | Casi igual de bueno que este modelo en validacion cruzada | no disponible | No disponible |

## Limitaciones y advertencias

- Modelo solo para investigacion: no es un dispositivo medico, no ha sido validado clinicamente y puede fallar gravemente. El propio autor indica que el aviso de incertidumbre no captura todos los fallos y que una persona debe revisar cada sugerencia.
- Sesgos y generalizacion: los datos de desarrollo provienen en parte de los mismos dos hospitales de Rhode Island que el conjunto de test, por lo que la generalizacion a otros entornos no esta demostrada. En datos alemanes el aviso fue mas debil.
- Riesgo de errores graves: en 321 examenes, 35 tuvieron una transicion desviada mas del 5% de la grabacion; en Galar 61–80, 3 examenes solo alcanzaron 41%, 61% y 69% de colocacion correcta.
- Etiquetas potencialmente imprecisas: en validacion cruzada sobre examenes 1–60, 15 de 60 tuvieron transiciones desviadas mas del 5% de su etiqueta; el autor advierte que algunas etiquetas pueden estar mal y no han sido revisadas por un clinico.
- Dependencia de la regla de ordenacion: el modelo clasifica imagenes individuales; la localizacion de transiciones requiere la regla de CapsuleCompass, y los resultados publicados la incluyen.
- Restricciones de licencia: cc-by-4.0 permite uso comercial con atribucion, pero la card prohibe uso clinico; verificar condiciones antes de cualquier aplicacion en produccion.
- Idiomas: no aplica (modelo de vision), pero no hay soporte multilingue ni procesamiento de texto.
- Uso de herramientas: no dispone de function calling, agentes ni modos de razonamiento; su salida se limita a tres puntuaciones por imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kushrishi/capsule-gut-position
- Repositorio CapsuleCompass: https://github.com/Kushrishi/capsulecompass
- Pagina del proyecto: https://kushrishi.com/research/capsulecompass
- Resultados del aviso en Rhode Island: https://github.com/Kushrishi/capsulecompass/blob/main/research/docs/GUT_POSITION_WARNING_2_RESULTS.md
- Resultados de posicion en Rhode Island: https://github.com/Kushrishi/capsulecompass/blob/main/research/docs/RHODE_ISLAND_POSITION_RESULTS.md
- Resultados de posicion en Galar: https://github.com/Kushrishi/capsulecompass/blob/main/research/docs/GUT_POSITION_RESULTS.md
- Comparacion con trabajos publicados (Rhode Island): https://github.com/Kushrishi/capsulecompass/blob/main/research/docs/RHODE_ISLAND_PUBLISHED_RANK_RESULTS.md
- Comparacion de avisos y baselines: https://github.com/Kushrishi/capsulecompass/blob/main/research/docs/POSITION_WARNING_BASELINES_RESULTS.md
- Resultados completos: https://github.com/Kushrishi/capsulecompass/blob/main/docs/RESULTS.md
- Paper del dataset de Galar: https://doi.org/10.1038/s41597-025-05112-7
- Paper de red con decodificacion ordenada: https://doi.org/10.1007/978-3-031-45676-3_18
- Paper de la coleccion Rhode Island: https://doi.org/10.1038/s41597-022-01726-3
