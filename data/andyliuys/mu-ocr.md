# AndyLiuys/Mu-OCR

## Resumen

Mu-OCR es un modelo multimodal de tipo image-text-to-text especializado en el parseo de documentos, desarrollado por AndyLiuys y publicado bajo licencia Apache 2.0. Se trata de un destilado del modelo ATH-MaaS/OvisOCR2 mediante una tecnica de destilacion on-policy multi-profesor (MOPD), cuyo objetivo es mejorar el reconocimiento de formulas matematicas sin degradar la calidad del reconocimiento de tablas ni del parseo general de documentos. Conserva la arquitectura y el pipeline de inferencia del modelo original, por lo que es un fine-tune directo sobre OvisOCR2.

El modelo cuenta con 852.985.920 parametros (aproximadamente 853 millones) y un repositorio de 1,7 GB en formato safetensors. Su etiqueta de arquitectura es `qwen3_5`, lo que sugiere una base de tipo transformer multimodal con integracion de vision, aunque la model card no detalla la configuracion interna. La longitud de contexto no se especifica en la informacion disponible.

La relevancia actual de Mu-OCR reside en su enfoque de destilacion multi-profesor: en lugar de reentrenar desde cero, inicializa el estudiante desde OvisOCR2 y utiliza MiniCPM-OCR 1.0 como profesor de formulas y el propio OvisOCR2 congelado como profesor de tablas. Esto permite especializar el modelo en un dominio concreto (formulas y tablas en documentos) manteniendo el resto de capacidades, algo relevante para pipelines de digitalizacion documental en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `qwen3_5`), image-text-to-text |
| Parametros totales | 852.985.920 (~853 M) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia reportada en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Mu-OCR es un fine-tune de OvisOCR2 que conserva la arquitectura original y el pipeline de inferencia. El entrenamiento se basa en Multi-Teacher On-Policy Distillation (MOPD): el estudiante se inicializa desde OvisOCR2 y genera sus propias secuencias de tokens a partir de imagenes de formulas y tablas. Sobre esos prefijos generados por el estudiante, dos profesores especializados proporcionan supervision a nivel de token: MiniCPM-OCR 1.0 actua como profesor de formulas y el OvisOCR2 original congelado como profesor de tablas. Los vocabularios del estudiante y los profesores se alinean cuando es necesario, y se minimiza la divergencia KL inversa sobre los 64 candidatos principales alineados del estudiante.

Los datos de entrenamiento combinan imagenes de formulas matematicas de IBEM-v1-cropped (formulas en display o aisladas) e imagenes de tablas de PubTabNet. Para las tablas se seleccionan muestras en las que OvisOCR2 supera a un modelo destilado solo en formulas, con el fin de preservar la capacidad de reconocimiento de tablas que podria degradarse durante la especializacion. Las perdidas de destilacion de formulas y tablas se calculan por separado y se combinan con pesos especificos por tarea. El ajuste se realiza con LoRA y los pesos adaptados se fusionan para inferencia. La model card no especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Parseo de documentos a Markdown, incluyendo texto, orden de lectura, tablas y formulas.
- Reconocimiento de formulas matematicas en imagenes, con mejora respecto al modelo base segun los benchmarks reportados.
- Reconocimiento de tablas en formato estructurado (evaluado con TEDS y TEDS-S).
- Procesamiento multimodal image-text-to-text: recibe imagenes de paginas o elementos y genera texto estructurado.
- Manejo de documentos en condiciones reales: escaneos, deformacion (warping), fotografias de pantalla, iluminacion variable y rotacion (skew), segun Real5-OmniDocBench.
- Capacidad conversacional segun la etiqueta `conversational` del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Digitalizacion de articulos cientificos: el modelo convierte paginas con formulas y tablas a Markdown estructurado, preservando la notacion matematica y la estructura tabular, gracias a su especializacion en formulas y tablas.
- Extraccion de tablas de informes financieros: a partir de imagenes de tablas de estilo PubTabNet, genera representaciones estructuradas evaluables con TEDS, adecuadas para pipelines de ingestion de datos.
- Procesamiento de documentos escaneados en produccion: su rendimiento en Real5-OmniDocBench (escaneo, warping, fotografia de pantalla, iluminacion, skew) lo hace apto para lotes de documentos con calidad variable.
- Conversion de apuntes y libros de texto a Markdown: el reconocimiento de formulas en display permite transformar material academico en texto reutilizable para plataformas de estudio.
- Construccion de bases de conocimiento documentales: el parseo con orden de lectura permite trocear documentos en secciones coherentes para sistemas de recuperacion (RAG).
- Evaluacion y benchmark de pipelines OCR: al incluir scripts de reproduccion sobre OmniDocBench con vLLM, sirve como referencia para validar infraestructuras de parseo documental.
- Preprocesado en pipelines de accesibilidad: conversion de documentos con formulas y tablas a Markdown para su lectura por lectores de pantalla o sistemas de sintesis de voz.

## Benchmarks y rendimiento

Resultados en OmniDocBench (evaluacion local del autor, mismas condiciones para ambos modelos):

| Modelo | Overall ↑ | Text Edit ↓ | Formula CDM ↑ | Table TEDS ↑ | Table TEDS-S ↑ | Read Order Edit ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Mu-OCR | 96,6436 | 0,026530 | 97,8038 | 94,7800 | 97,1515 | 0,111771 |
| OvisOCR2 | 96,5586 | 0,026492 | 97,5317 | 94,7933 | 97,1697 | 0,111737 |

Real5-OmniDocBench (evaluador oficial v1.5):

| Modelo | Average ↑ | Scanning ↑ | Warping ↑ | Screen-Photography ↑ | Illumination ↑ | Skew ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Mu-OCR | 92,35 | 93,77 | 91,52 | 92,98 | 93,13 | 90,37 |
| OvisOCR2 | 92,23 | 93,73 | 91,27 | 93,05 | 92,90 | 90,22 |

Wild-OmniDocBench, nivel de pagina (evaluador oficial v1.6):

| Modelo | Overall ↑ | Text Edit ↓ | Formula CDM ↑ | Table TEDS ↑ | Table TEDS-S ↑ | Read Order Edit ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Mu-OCR | 87,75 | 0,128 | 90,03 | 86,00 | 90,19 | 0,195 |
| OvisOCR2 | 87,56 | 0,131 | 90,28 | 85,52 | 89,50 | 0,199 |

Wild-OmniDocBench, nivel de elemento:

| Modelo | Overall ↑ | Text Edit ↓ | Formula CDM ↑ | Table TEDS ↑ | Table TEDS-S ↑ | Read Order Edit ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Mu-OCR | 78,24 | 0,366 | 92,03 | 79,33 | 83,35 | 0,195 |
| OvisOCR2 | 77,71 | 0,375 | 91,69 | 78,97 | 82,95 | 0,199 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 853 M de parametros, en BF16 el modelo ocupa aproximadamente 1,7 GB de pesos; sumando activaciones y cache de vision, el consumo es moderado y cabe en GPUs de consumo.
- GPU recomendadas: los experimentos reportados usan NVIDIA A100 80GB, pero por tamano el modelo es viable en RTX 4090, RTX 3090 y GPUs con 8-16 GB de VRAM.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 8 GB de VRAM en BF16 o cuantizado.
- Opciones de despliegue: vLLM 0.25.1 (configuracion usada en la evaluacion, BF16, batch 8, decodificacion greedy, maximo 16.384 tokens de generacion); al ser compatible con transformers, tambien es desplegable con TGI u otras pilas que soporten safetensors.
- Latencia y throughput: no disponible de forma explicita; la evaluacion usa batch de 8 en A100 80GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mu-OCR | ~853 M | no disponible | OCR/parseo documental destilado | Apache 2.0 | Hugging Face |
| OvisOCR2 (modelo base) | no disponible | no disponible | OCR/parseo documental | no disponible | Hugging Face (ATH-MaaS) |
| MiniCPM-OCR 1.0 (profesor) | no disponible | no disponible | OCR de formulas | no disponible | Hugging Face (openbmb) |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible mas alla de los resultados frente a OvisOCR2 recogidos en la seccion de benchmarks.

## Limitaciones y advertencias

- El modelo es un destilado especializado en formulas y tablas; su rendimiento fuera de ese dominio (texto general, vision no documental) no esta documentado.
- Los resultados de benchmarks son evaluaciones locales del autor bajo sus propias condiciones; pueden existir diferencias numericas segun hardware y entorno de ejecucion.
- En Wild-OmniDocBench a nivel de pagina, la metrica Formula CDM de Mu-OCR (90,03) es ligeramente inferior a la de OvisOCR2 (90,28), aunque mejora a nivel de elemento; conviene validar en el dominio concreto de uso.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingue es incierto.
- Riesgo de alusiones incorrectas en formulas y tablas complejas: el parseo OCR puede producir errores en notacion ambigua o tablas con celdas combinadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base OvisOCR2 y los datos de entrenamiento (IBEM-v1-cropped, PubTabNet) pueden tener sus propias condiciones que conviene revisar.
- No hay informacion sobre sesgos, tool calling ni capacidades de agente; no debe asumirse su disponibilidad en produccion.
- El repositorio tiene muy pocas descargas y likes en el momento de la ficha, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndyLiuys/Mu-OCR
- Repositorio GitHub: https://github.com/AndyLiuYS-AI/Mu-OCR
- Modelo base OvisOCR2: https://huggingface.co/ATH-MaaS/OvisOCR2
- Profesor de formulas MiniCPM-OCR 1.0: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Dataset IBEM-v1-cropped: https://huggingface.co/datasets/deepcopy/IBEM-v1-cropped
- Dataset PubTabNet: https://github.com/ibm-aur-nlp/PubTabNet
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
- Evaluador oficial OmniDocBench: https://github.com/opendatalab/OmniDocBench
- Paper referenciado (arXiv): https://arxiv.org/abs/2607.13639
