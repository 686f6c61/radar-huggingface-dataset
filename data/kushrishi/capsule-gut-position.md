# Kushrishi/capsule-gut-position

## Resumen

`Kushrishi/capsule-gut-position` es un clasificador de imagenes de endoscopia por capsula desarrollado por el usuario Kushrishi. Toma una imagen individual de capsula endoscopica y asigna una puntuacion a tres tramos anatomicos: tracto superior (de la boca al estomago), intestino delgado y colon. Combinado con una regla de ordenacion del proyecto Capsule Review, sugiere donde la capsula abandona el estomago y donde entra en el colon.

El modelo es un fine-tuning de ConvNeXt-Tiny (`timm/convnext_tiny.fb_in22k_ft_in1k`) con una nueva capa de salida de tres clases, entrenado sobre las exploraciones 1-60 del dataset Galar v2. Su relevancia radica en que ofrece una alternativa ligera (repo de 0,1 GB) a los enfoques de segmentacion temporal mas pesados para localizar transiciones anatomicas en grabaciones largas, con resultados reportados del 97,3 % de colocacion correcta en 321 exploraciones de dos hospitales de Rhode Island.

Se distribuye bajo licencia CC BY 4.0 y esta marcado explicitamente como material de investigacion, no como dispositivo medico ni uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN, familia ConvNeXt) |
| Parametros totales | no disponible (ConvNeXt-Tiny tiene aproximadamente 28 M, dato no indicado en la ficha del autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen unica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch checkpoint (`final60.pt`, SHA-256 `814a30e8c99c4a3afd60289760bc19552845bbeaf23385ebcb0822da9cf6feb3`) |

## Arquitectura y entrenamiento

El modelo parte de `timm/convnext_tiny.fb_in22k_ft_in1k`, un ConvNeXt-Tiny preentrenado en ImageNet-22k y afinado en ImageNet-1k. Sobre esa base se sustituye la cabeza de clasificacion por una capa de tres clases (tracto superior, intestino delgado, colon) y se realiza un fine-tuning supervisado.

El entrenamiento se llevo a cabo sobre las exploraciones 1-60 del dataset Galar v2 (Le Floch et al., CC BY 4.0), durante 3.000 pasos con lotes de 66 imagenes, optimizador AdamW, tasa de aprendizaje 1e-4 y semilla 17. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador de vision. La innovacion practica no esta en la arquitectura sino en el postprocesado: una regla de ordenacion que impone monotonicidad en la secuencia de tramos para estimar los puntos de cruce estomago-intestino y intestino-colon.

## Capacidades

- Clasificacion de imagenes de capsula endoscopica en tres clases anatomicas: tracto superior, intestino delgado y colon.
- Puntuacion por imagen individual, pensada para aplicarse sobre submuestreos de la grabacion (cada quinta imagen en la evaluacion reportada).
- Integracion con una regla de ordenacion externa (Capsule Review) para sugerir los puntos de transicion entre tramos.
- Mecanismo de aviso de incertidumbre ("warning") que senala cuando el modelo duda de la ubicacion de un cruce.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador puro de vision.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Revision asistida de grabaciones de capsula endoscopica: el modelo puntua cada imagen y, junto con la regla de ordenacion, propone donde termina el tracto superior y donde empieza el colon, reduciendo el tiempo de revision manual del personal sanitario.
- Triaje y priorizacion de estudios: al estimar la posicion del recorrido, permite segmentar automaticamente la grabacion en tramos para que el revisor vaya directamente a las zonas de interes.
- Investigacion en analisis automatico de capsula endoscopica: sirve como linea base ligera (0,1 GB) frente a modelos de segmentacion temporal mas complejos en experimentos academicos.
- Control de calidad de anotaciones: el aviso de incertidumbre puede senalar exploraciones con etiquetas dudosas o cruces mal anotados, como se menciona en la validacion cruzada sobre las exploraciones 1-60.
- Prototipado de pipelines de vision medica: al ser un checkpoint PyTorch con la configuracion de entrenamiento incluida (`final60.pt`), facilita reproducir y extender el entrenamiento en nuevos conjuntos de datos.
- Evaluacion comparativa de metodos de localizacion anatomica: sus resultados publicados (97,3 % en 321 exploraciones de Rhode Island) permiten contrastar enfoques alternativos bajo protocolos fijados de antemano.

## Benchmarks y rendimiento

| Test | Colocacion correcta | Mejor conjetura fija | Errores graves |
|---|---:|---:|---|
| 321 exploraciones, dos hospitales de Rhode Island (EE. UU.) | 97,3 % (IC 95 %: 96,3-98,2) | no medido | 35 con un cruce desviado mas del 5 % de la grabacion |
| 100 exploraciones previas, mismos dos hospitales | 97,7 % (IC 95 %: 96,5-98,7) | 84,4 % | 10 con un cruce desviado mas del 5 % |
| 20 exploraciones, Galar 61-80 (Alemania) | 92,9 % (IC 95 %: 85,0-99,1) | 72,7 % | 3 que solo alcanzaron 41 %, 61 % y 69 % |

Comparaciones publicadas por el autor (cifras de terceros, no reejecutadas):

- Frente a la linea base ResNet-50 de los autores del dataset en Galar 61-80: F1 de 0,96 frente a 0,93 en intestino delgado y 0,90 frente a 0,75 en colon. Los protocolos difieren: ellos separan cinco secciones y este modelo usa cada quinta imagen con regla de ordenacion.
- Contexto cruzado en Rhode Island (421 exploraciones, todas las imagenes agrupadas, contando como error toda imagen de esofago): 97,0 % (IC 95 %: 95,7-98,0). Una red con decodificacion ordenada reporta 98,04 % y los autores del conjunto 97,1 %, ambos sobre 85 exploraciones de test no identificadas y entrenados en esa misma coleccion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de 1-2 GB en precision completa para un ConvNeXt-Tiny de aproximadamente 28 M de parametros; no se proporciona cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch o `timm`; el script de referencia es `scripts/gut_position.py` del repositorio Capsule Review. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Kushrishi/capsule-gut-position` | ConvNeXt-Tiny | no disponible (~28 M) | no aplica | 97,3 % en 321 exploraciones (Rhode Island); 92,9 % en Galar 61-80 | CC BY 4.0 | Hugging Face |
| ResNet-50 de los autores de Galar v2 | ResNet-50 | no disponible | no aplica | F1 0,93 (intestino delgado) y 0,75 (colon) en Galar 61-80 | CC BY 4.0 (dataset) | Publicado en articulo |
| Red con decodificacion ordenada (Rhode Island) | no disponible | no disponible | no aplica | 98,04 % en 85 exploraciones de test | no disponible | Publicado en articulo |
| ResNet-18 (mencionado por el autor) | ResNet-18 | no disponible | no aplica | "casi igual de bien" en validacion cruzada 1-60 | no disponible | no disponible |

## Limitaciones y advertencias

- Marcado explicitamente como solo investigacion: no es un dispositivo medico, no ha sido validado clinicamente y puede equivocarse gravemente; una persona debe revisar cada sugerencia.
- Entrenado con imagenes de dos centros de Sajonia (Alemania) y evaluado en un unico modelo de capsula (PillCam SB3); imagenes de otras capsulas pueden puntuarse mal.
- Las exploraciones no estan verificadas como pacientes distintos.
- El aviso de incertidumbre capturo 27 de 35 errores graves (77 %, IC 95 %: 61-88) y marco el 26 % de los casos correctos; entre las exploraciones sin aviso, el 3,6 % seguia gravemente equivocada. El limite inferior del intervalo queda por debajo del umbral del 66 % fijado, por lo que la tasa real podria ser menor.
- En los datos alemanes de desarrollo el aviso fue mas debil: capturo 8 de 15 errores graves y marco 13 de 45 casos correctos.
- Parte de los datos de desarrollo proviene de los mismos dos hospitales, por lo que no demuestra generalizacion a otros centros.
- En validacion cruzada sobre las exploraciones 1-60, 15 de 60 tuvieron un cruce desviado mas del 5 % respecto a su etiqueta; algunas etiquetas podrian estar mal colocadas y no han sido revisadas por un clinico.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero la advertencia de "solo investigacion, no uso clinico" limita su aplicacion en entornos asistenciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kushrishi/capsule-gut-position
- Repositorio Capsule Review: https://github.com/Kushrishi/capsule-review-public
- Resultados del aviso (321 exploraciones): https://github.com/Kushrishi/capsule-review-public/blob/main/research/docs/GUT_POSITION_WARNING_2_RESULTS.md
- Resultados Rhode Island (100 exploraciones): https://github.com/Kushrishi/capsule-review-public/blob/main/research/docs/RHODE_ISLAND_POSITION_RESULTS.md
- Resultados Galar 61-80: https://github.com/Kushrishi/capsule-review-public/blob/main/research/docs/GUT_POSITION_RESULTS.md
- Comparativa completa: https://github.com/Kushrishi/capsule-review-public/blob/main/docs/RESULTS.md
- Comparacion con trabajos publicados en Rhode Island: https://github.com/Kushrishi/capsule-review-public/blob/main/research/docs/RHODE_ISLAND_PUBLISHED_RANK_RESULTS.md
- Comparacion de lineas base del aviso: https://github.com/Kushrishi/capsule-review-public/blob/main/research/docs/POSITION_WARNING_BASELINES_RESULTS.md
- Articulo del dataset Galar v2: https://doi.org/10.1038/s41597-025-05112-7
- Datos Galar v2: https://doi.org/10.25452/figshare.plus.25304616.v2
- Articulo del conjunto de Rhode Island: https://doi.org/10.1038/s41597-022-01726-3
- Red con decodificacion ordenada: https://doi.org/10.1007/978-3-031-45676-3_18
- Modelo base ConvNeXt-Tiny: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k
