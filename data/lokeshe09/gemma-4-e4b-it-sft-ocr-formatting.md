# lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting

## Resumen

`lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting` es un ajuste fino (SFT) del modelo multimodal `unsloth/gemma-4-E4B-it`, publicado por el usuario lokeshe09 en Hugging Face. Segun el nombre del repositorio, el ajuste se orienta a tareas de OCR y formateo de texto extraido de imagenes, aunque la model card no documenta el dataset, el procedimiento ni los resultados del entrenamiento.

El modelo base pertenece a la familia Gemma 4 en su variante E4B "it" (instruction-tuned), con 7.996.156.490 parametros segun los metadatos del Hub y un pipeline `image-text-to-text`, lo que indica capacidad de entrada de imagen y salida de texto. El repositorio ocupa 16,0 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia practica es limitada pero concreta: sirve como ejemplo de ajuste fino ligero con Unsloth y TRL sobre un modelo multimodal pequeno, y como punto de partida para quien necesite un modelo especializado en extraccion y formateo de texto a partir de imagenes. El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, y la model card es minima (plantilla generada por Unsloth), por lo que la mayor parte de las especificaciones tecnicas no estan documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, multimodal image-text-to-text; detalles de arquitectura no documentados en la model card) |
| Parametros totales | 7.996.156.490 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles, segun metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Los metadatos indican que se trata de un modelo de la familia Gemma 4 con pipeline `image-text-to-text`, es decir, acepta imagenes y texto como entrada y genera texto. El modelo base es `unsloth/gemma-4-E4B-it`, una variante instruction-tuned de Gemma 4 con aproximadamente 8.000 millones de parametros.

El ajuste fino se realizo mediante SFT (supervised fine-tuning) utilizando Unsloth y la libreria TRL de Hugging Face, segun la propia model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la duracion del entrenamiento, la tasa de aprendizaje ni si hubo etapas posteriores de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del uso de Unsloth para acelerar el entrenamiento (la model card afirma "trained 2x faster with Unsloth").

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline `image-text-to-text`).
- Extraccion de texto de imagenes (OCR) y formateo del texto extraido, segun el nombre del repositorio y la intencion declarada del ajuste.
- Conversacion multi-turno (tag `conversational`), heredada del modelo base instruction-tuned.
- Compatibilidad con Text Generation Inference (`text-generation-inference` en los tags) y `endpoints_compatible`.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking, vision avanzada o audio: no disponible (no documentado en la informacion proporcionada).

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo recibe la imagen de un documento y devuelve el texto extraido con un formato consistente, util para pipelines de ingestion documental donde se requiere normalizar la salida.
- Extraccion de texto de capturas de pantalla o fotos de documentos: al estar ajustado para OCR y formateo, puede convertir imagenes de recibos, tickets o formularios en texto estructurado para su posterior procesamiento.
- Preprocesado para RAG sobre documentos fisicos: integrado en un pipeline que digitaliza PDFs escaneados o imagenes y alimenta una base vectorial con texto limpio y formateado.
- Automatizacion de entrada de datos: transcripcion de formularios o tablas en imagen a texto editable, reduciendo la intervencion manual en tareas repetitivas.
- Procesamiento de correspondencia en papel: conversion de cartas o notificaciones escaneadas a texto para clasificacion y enrutamiento automatico.
- Prototipado de asistentes visuales en ingles: al ser un modelo de ~8B parametros con licencia Apache 2.0, es adecuado para experimentar con asistentes que responden preguntas sobre imagenes en entornos de desarrollo con recursos moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia orientativa para un modelo de ~8.000 millones de parametros en safetensors (16 bits), se requeririan del orden de 16 GB de VRAM solo para los pesos, mas memoria para el procesador de vision y el contexto; estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria esperar ejecucion en GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A10G, L4) en precision completa o con cuantizacion, y en A100/H100 para despliegues de mayor throughput; no confirmado por el autor.
- Cabe en GPU de consumo: no disponible de forma confirmada; con cuantizacion a 8 o 4 bits seria plausible en GPUs de 16-24 GB, pero el repositorio no publica versiones cuantizadas.
- Opciones de despliegue: transformers (libreria declarada), Text Generation Inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). No se documentan soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting | ~8.000 M | no disponible | Apache 2.0 | Hugging Face (2 descargas) | Ajuste SFT para OCR/formateo; model card minima |
| unsloth/gemma-4-E4B-it (modelo base) | ~8.000 M | no disponible | no disponible en la informacion | Hugging Face | Modelo base instruction-tuned del que deriva el ajuste |
| Otros modelos OCR multimodales de ~8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card es una plantilla generada por Unsloth: no documenta dataset de entrenamiento, hiperparametros, evaluacion ni casos de fallo.
- Riesgo de alucinacion en OCR: al ser un modelo generativo, puede inventar o corregir texto en lugar de transcribirlo literalmente; no hay evaluacion publicada de fidelidad.
- Idiomas: solo ingles segun los metadatos; el rendimiento en espanol u otros idiomas no esta documentado.
- Sesgos conocidos: no disponibles; hereda los del modelo base Gemma 4, no documentados en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/gemma-4-E4B-it` y de la familia Gemma original, ya que la informacion proporcionada no detalla su licencia.
- Repositorio con muy poca traccion (2 descargas, 0 likes) y sin mantenimiento documentado; no es un modelo validado para produccion.
- No se publican versiones cuantizadas ni guias de despliegue, lo que complica su integracion en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
