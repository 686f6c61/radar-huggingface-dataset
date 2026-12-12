# broken-ice/synthetic-image-forensics

## Resumen

ForenRoute es un modelo multimodal especializado en forensia de imagenes sinteticas, desarrollado por el usuario broken-ice y publicado en Hugging Face bajo el identificador `broken-ice/synthetic-image-forensics`. Su tarea no es generar imagenes, sino analizarlas: dada una imagen de entrada, predice si es real o sintetica y, cuando la clasifica como sintetica, genera una descripcion textual de los artefactos visibles y una mascara binaria que localiza dichos artefactos en la imagen. El modelo se presenta como el artefacto asociado al articulo "ForenRoute: Integrating Image-Level and Local Forensic Cues for Synthetic Image Detection and Perceptual Artifact Localization".

Tecnicamente combina un codificador visual congelado (CLIP ViT-L/14 a 336 px), modulos forenses especificos y un decodificador de mascaras dentro de un unico paquete de pesos multimodales. El repositorio contiene tokenizer, configuracion del modelo y pesos shardeados, con un total de 7.756.553.795 parametros segun los metadatos de safetensors, y un tamano de repositorio de 35,3 GB. El modelo esta etiquetado unicamente para ingles y su licencia no aparece especificada en los metadatos de Hugging Face, remitiendo a los ficheros LICENSE y NOTICE del repositorio.

Su relevancia actual reside en la deteccion y explicabilidad frente a contenido generado por IA: no solo emite una etiqueta binaria, sino que aporta evidencia localizada (mascara) y una justificacion en lenguaje natural, lo que resulta util en pipelines de moderacion, verificacion periodistica o auditoria de datos. El modelo tiene un uso muy especifico y no es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: codificador visual CLIP ViT-L/14 (336 px, congelado) + modulos forenses + decodificador de mascaras |
| Parametros totales | 7.756.553.795 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible en metadatos; ver LICENSE y NOTICE del repositorio |
| Formato de pesos | safetensors (pesos shardeados) |

## Arquitectura y entrenamiento

La arquitectura es multimodal y esta orientada a una tarea de clasificacion con explicacion y segmentacion. El componente visual principal es CLIP ViT-L/14 a 336 px, cargado como modelo congelado en la revision indicada en `config.json`; sobre el se anaden modulos forenses y un decodificador de mascaras que produce la localizacion de artefactos. El paquete incluye tokenizer, configuracion y pesos shardeados del modelo multimodal completo.

El entrenamiento se apoya en el dataset in-domain `broken-ice/synthetic-image-forensics`, enlazado desde la model card. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la integracion en un solo modelo de senales a nivel de imagen (deteccion real/sintetica) y a nivel local (localizacion de artefactos perceptibles), con generacion de texto explicativo ademas de la mascara.

## Capacidades

- Deteccion binaria de imagenes reales frente a sinteticas.
- Localizacion de artefactos perceptibles mediante mascara binaria de salida.
- Generacion de descripcion textual de los artefactos visibles en imagenes sinteticas.
- Procesamiento multimodal imagen-texto con soporte de tokenizer propio.
- Ejecucion offline mediante `--local-files-only` una vez cacheados los pesos y el codificador CLIP.
- Seleccion de revision del modelo en el Hub mediante `--revision`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni vision mas alla del analisis forense descrito.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede clasificar imagenes subidas por usuarios como reales o sinteticas y adjuntar una mascara con las zonas sospechosas, lo que facilita la revision humana de las decisiones automatizadas.
- Verificacion periodistica y fact-checking: ante una imagen viral, el modelo aporta una etiqueta y una descripcion de artefactos que el redactor puede citar como evidencia preliminar antes de una verificacion manual.
- Auditoria de datasets de entrenamiento: permite filtrar imagenes sinteticas dentro de corpus recopilados de la web y localizar los artefactos que delatan su origen, util para limpiar datos antes de entrenar otros modelos.
- Analisis forense digital en investigacion: la salida combinada de clase, texto y mascara sirve como punto de partida documentado en informes periciales sobre autenticidad de imagenes.
- Integracion en pipelines de CI/CD de contenidos: mediante el script `scripts/infer.py` y la salida en `predictions.jsonl` y `masks/`, el modelo puede encadenarse en procesos automatizados de revision de assets graficos.
- Investigacion academica en deteccion de deepfakes e imagenes generadas: el modelo y su dataset in-domain permiten reproducir las evaluaciones de deteccion y de localizacion descritas en el articulo.
- Formacion y demostraciones: el ejemplo incluido (`examples/wooden-signs.jpg`) y la salida estructurada permiten ilustrar como se comporta un sistema de forensia de imagenes en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de resultados del repositorio de GitHub y a las guias de evaluacion de deteccion in-domain y de las dos tareas de artefactos, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7.756.553.795 parametros y pesos en safetensors (repo de 35,3 GB), la inferencia en precision completa requiere del orden de decenas de GB de VRAM, y sera necesario cuantizar o usar offloading para GPUs de menor capacidad.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo, orientado a GPUs de datacenter tipo A100/H100 o equivalentes.
- Compatibilidad con GPU de consumo: no confirmada; probablemente requiere cuantizacion y no hay datos publicados sobre su comportamiento en RTX 4090 u otras consumer.
- Opciones de despliegue: el repositorio proporciona `scripts/infer.py` como via oficial de inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repo ocupa 35,3 GB, mas el codificador CLIP ViT-L/14-336 que se descarga aparte y se cachea.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: la salida textual describe artefactos; no hay garantia de que la descripcion se corresponda exactamente con la mascara generada, por lo que conviene validar ambas salidas de forma conjunta.
- Limitacion de idioma: el modelo esta etiquetado solo para ingles, lo que afecta a la descripcion textual de artefactos en otros idiomas.
- Ambito restringido: no es un modelo de proposito general; solo realiza deteccion y localizacion forense de imagenes sinteticas.
- Licencia: no especificada en los metadatos de Hugging Face; antes de un uso comercial es imprescindible revisar los ficheros LICENSE y NOTICE del repositorio.
- Dependencia externa: requiere descargar y cachear el codificador CLIP ViT-L/14-336 en la revision fijada en `config.json`; sin esos ficheros no funciona en modo offline.
- Madurez: el modelo tiene un numero muy bajo de descargas (28) y ningun like, sin resultados de benchmarks publicados en la informacion disponible, por lo que su validacion independiente es limitada.
- Produccion: al no haber datos de latencia, throughput ni cuantizacion, el dimensionamiento de un despliegue productivo debe hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/broken-ice/synthetic-image-forensics
- Codigo e instalacion: https://github.com/brokeniceice/synthetic-image-forensics
- Dataset in-domain: https://huggingface.co/datasets/broken-ice/synthetic-image-forensics
- Resultados: https://github.com/brokeniceice/synthetic-image-forensics#results
- Guia de evaluacion de localizacion y explicacion: https://github.com/brokeniceice/synthetic-image-forensics/blob/main/docs/evaluation.md
- Codificador CLIP ViT-L/14-336: https://huggingface.co/openai/clip-vit-large-patch14-336
