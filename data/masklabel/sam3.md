# masklabel/sam3

## Resumen

MaskLabel SAM 3 (MLX) es una conversion a formato MLX en precision float16 de SAM 3 (Segment Anything Model 3), el modelo de segmentacion de imagenes y video desarrollado por Meta. El repositorio, publicado por el usuario `masklabel`, redistribuye los pesos como derivado de los materiales de SAM bajo la SAM License. El pipeline no esta declarado en Hugging Face y el repositorio ocupa 1,6 GB.

SAM 3 pertenece a la familia Segment Anything de Meta y resuelve la tarea de segmentacion de cualquier objeto en imagenes y video a partir de prompts (puntos, cajas o texto), sin necesidad de entrenamiento adicional por clase. La relevancia de esta publicacion concreta es que ofrece los pesos en MLX float16, el framework de aprendizaje automatico de Apple para silicio de la compania (M1/M2/M3/M4), lo que facilita la inferencia local en equipos Mac. No obstante, la model card es minima: no documenta arquitectura interna, numero de parametros ni longitud de contexto.

La ficha se completa con los datos disponibles; los apartados sin informacion se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Segment Anything Model 3 de Meta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | SAM License (`sam-license`, clase `other`) |
| Formato de pesos | MLX (float16) |

## Arquitectura y entrenamiento

La model card indica unicamente que se trata de SAM 3 (Segment Anything Model 3) de Meta, convertido a MLX en float16 para MaskLabel, y que los pesos son un derivado de SAM Materials bajo la SAM License. No se aportan detalles sobre la arquitectura interna (tipo de backbone, encoders, decoders de mascaras), el numero de parametros, el volumen de datos de entrenamiento ni si se emplearon tecnicas de alineacion como RLHF o DPO.

Tampoco se documenta el proceso de conversion a MLX, la version concreta de SAM 3 ni si la conversion incluye modificaciones de los pesos mas alla del cambio de formato y precision. Para conocer la arquitectura y el entrenamiento de SAM 3 es necesario consultar los materiales oficiales de Meta, no incluidos en este repositorio.

## Capacidades

- Segmentacion de imagenes y video mediante prompts (puntos, cajas o texto), segun la definicion de la familia SAM 3.
- Generacion de mascaras de segmentacion para objetos arbitrarios, no limitada a clases predefinidas.
- Inferencia local en Apple Silicon mediante MLX en precision float16.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la model card; la tarea de segmentacion es de vision por computador.

## Casos de uso

- Segmentacion interactiva en aplicaciones de escritorio o Mac: el modelo puede usarse con MLX para generar mascaras a partir de clics o cajas del usuario en herramientas de edicion de imagen, aprovechando la ejecucion local en Apple Silicon.
- Automatizacion de recortes y fondos: en pipelines de produccion grafica se pueden segmentar objetos para recorte automatico sin depender de servicios en la nube, dado que los pesos son de 1,6 GB y caben en un equipo Mac.
- Anotacion asistida de datasets: un flujo de etiquetado puede usar el modelo para pregenerar mascaras que los anotadores revisan, reduciendo el coste manual en proyectos de vision.
- Segmentacion de video para seguimiento de objetos: los modelos de la familia SAM 3 estan orientados a video, por lo que sirven para aislar objetos cuadro a cuadro en tareas de analisis de movimiento o postproduccion.
- Investigacion en vision por computador: el formato MLX permite experimentar con SAM 3 en laboratorios con hardware Apple, comparando resultados con implementaciones en PyTorch.
- Prototipado rapido en desarrollo local: al no requerir GPU NVIDIA ni servidores remotos, el modelo encaja en pruebas de concepto individuales sobre Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos en float16 ocupan aproximadamente 1,6 GB, por lo que se requiere al menos esa cantidad de memoria mas el margen para activaciones y el encoder de imagen; la cifra exacta no esta disponible.
- GPU recomendadas: no disponible para CUDA; el formato MLX esta pensado para Apple Silicon (M1/M2/M3/M4).
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no se documenta compatibilidad con GPU NVIDIA de consumo por tratarse de pesos MLX.
- Opciones de despliegue: entorno MLX en macOS; vLLM, llama.cpp, Ollama, TGI y similares no aplican o no estan documentados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaskLabel SAM 3 (MLX) | no disponible | no disponible | no disponible | SAM License | Hugging Face, formato MLX |
| SAM 3 oficial de Meta | no disponible en esta ficha | no disponible | no disponible | SAM License | Materiales oficiales de Meta |
| SAM 2 de Meta | no disponible en esta ficha | no disponible | no disponible | Licencia SAM | Repositorios oficiales de Meta |
| SAM (v1) de Meta | no disponible en esta ficha | no disponible | no disponible | Licencia Apache 2.0 (segun version) | Repositorios oficiales de Meta |

Los datos de los modelos comparados no provienen de la informacion proporcionada y deben verificarse en sus fuentes oficiales.

## Limitaciones y advertencias

- La model card es minima: faltan parametros, arquitectura detallada, idiomas y rendimiento, lo que impide evaluar el modelo sin consultar las fuentes oficiales de SAM 3.
- El repositorio es una conversion de terceros (`masklabel`), no una publicacion oficial de Meta; no hay garantias de fidelidad de la conversion ni de soporte.
- Licencia SAM License con clausulas especificas; es necesario revisar el archivo `LICENSE` antes de cualquier uso comercial o redistribucion.
- El formato MLX limita el despliegue a entornos Apple; no es directamente ejecutable en CUDA sin reconversion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero no hay informacion sobre errores de segmentacion, sesgos del dataset ni casos de fallo conocidos.
- No se documentan limitaciones de idioma ni de contexto; en tareas de prompt textual (si SAM 3 lo soporta) el idioma podria verse restringido al ingles, dato no confirmado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso o validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/masklabel/sam3
- Materiales oficiales de SAM 3 de Meta: no disponibles en la informacion proporcionada
- Paper, blog, repositorio de codigo o demos: no disponibles en la informacion proporcionada
