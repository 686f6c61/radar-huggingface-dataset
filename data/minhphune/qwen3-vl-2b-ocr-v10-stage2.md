# minhphune/qwen3-vl-2b-ocr-v10-stage2

## Resumen

`minhphune/qwen3-vl-2b-ocr-v10-stage2` es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario minhphune, construido sobre el modelo base `unsloth/Qwen3-VL-2B-Instruct`. Se trata por tanto de un ajuste fino de tipo SFT (supervised fine-tuning) sobre un modelo multimodal de la familia Qwen3-VL de 2.000 millones de parametros, orientado segun su nombre a tareas de reconocimiento optico de caracteres (OCR). El repositorio contiene unicamente los pesos del adaptador (0,2 GB), no el modelo completo, y requiere cargar el modelo base para su uso.

El modelo hereda del Qwen3-VL-2B-Instruct la capacidad de procesar entradas de texto e imagen, lo que lo hace apto para tareas de extraccion de texto en imagenes, documentos y capturas. Sin embargo, la model card publicada es una plantilla sin cumplimentar: no documenta datos de entrenamiento, hiperparametros, evaluacion ni limitaciones. Toda la informacion tecnica disponible proviene de los metadatos del repositorio y del modelo base referenciado.

Su relevancia actual es limitada pero concreta: ofrece un punto de partida de bajo coste computacional para experimentar con OCR mediante modelos vision-language pequenos, desplegables en GPU de consumo. No obstante, la ausencia de benchmarks, licencia explicita y documentacion lo convierten en un artefacto de investigacion mas que en una solucion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL (vision-language) |
| Parametros totales | no disponible (adaptador de 0,2 GB; el modelo base Qwen3-VL-2B tiene ~2.000 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no documentada en este repositorio) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de transformers/bitsandbytes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |
| Libreria | peft 0.22.0 |
| Modelo base | unsloth/Qwen3-VL-2B-Instruct |
| Metodo de entrenamiento | SFT con LoRA (tags: lora, sft, trl, unsloth) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre el modelo `unsloth/Qwen3-VL-2B-Instruct`, un transformer multimodal de la familia Qwen3-VL con aproximadamente 2.000 millones de parametros que combina un codificador visual con un decodificador de lenguaje. El adaptador modifica un subconjunto de las matrices de pesos del modelo base mediante descomposiciones de rango bajo, lo que permite ajustar el comportamiento sin reentrenar el modelo completo. El repositorio incluye unicamente estos pesos delta, por lo que la inferencia exige descargar y cargar el modelo base.

Segun los tags del repositorio, el entrenamiento se realizo mediante SFT (supervised fine-tuning) con las librerias TRL y Unsloth, y el sufijo "ocr-v10-stage2" sugiere una segunda etapa de un pipeline de ajuste orientado a OCR. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens, la configuracion de hiperparametros (rango LoRA, alpha, learning rate) ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. La model card no aporta ningun detalle al respecto.

## Capacidades

- Generacion de texto condicionada por imagen: al heredar la arquitectura vision-language del Qwen3-VL-2B-Instruct, puede procesar pares imagen-texto y producir respuestas textuales.
- Extraccion de texto en imagenes (OCR): proposito declarado del ajuste segun el identificador del repositorio.
- Comprension de documentos: potencial lectura de capturas, formularios o paginas escaneadas, aunque sin validacion publicada.
- Conversacion multi-turno: el pipeline declarado es `text-generation` con formato conversacional.
- Soporte de tool calling: no disponible (no documentado en este repositorio; el modelo base Qwen3-VL podria soportarlo).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Digitalizacion de documentos escaneados: el adaptador puede aplicarse sobre el modelo base para extraer texto de facturas, recibos o formularios en un pipeline por lotes, aprovechando el bajo coste de un modelo de 2.000 M de parametros.
- Extraccion de texto en capturas de pantalla: util para herramientas de accesibilidad o indexacion de contenido visual en aplicaciones de escritorio, ejecutando el modelo en local.
- Procesamiento de imagenes en dispositivos con GPU de consumo: al partir de un modelo de 2B, es viable desplegarlo en estaciones de trabajo con una unica GPU consumer, lo que permite OCR offline sin enviar datos a la nube.
- Prototipado rapido de pipelines OCR: investigadores pueden usar este adaptador como punto de partida y comparar con OCR clasico (Tesseract, PaddleOCR) o con modelos VLM mayores.
- Preprocesado en sistemas de gestion documental: conversion de imagenes a texto estructurado antes de alimentar un motor de busqueda o un LLM mayor.
- Experimentacion academica con LoRA multimodal: el repositorio sirve como ejemplo reproducible de ajuste SFT con TRL y Unsloth sobre un VLM pequeno, util para estudiar el efecto del fine-tuning en tareas de OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste marginal; el modelo base Qwen3-VL-2B-Instruct requiere aproximadamente 4-5 GB en FP16 y en torno a 2-3 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la documentacion).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4 o superiores; el modelo base cabe en practicamente cualquier GPU moderna con al menos 6 GB.
- GPU de consumo: si, cabe en tarjetas consumer de gama media con cuantizacion.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el base), vLLM (si soporta el modelo base y la carga de adaptadores LoRA), TGI con soporte de adaptadores, y llama.cpp/Ollama solo si existe una conversion GGUF del modelo base (no confirmada para este adaptador).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| minhphune/qwen3-vl-2b-ocr-v10-stage2 | ~2.000 M (base) + LoRA | no disponible | Adaptador LoRA OCR sobre VLM | no disponible | Sin benchmarks ni documentacion |
| unsloth/Qwen3-VL-2B-Instruct | ~2.000 M | no disponible en esta ficha | VLM instruct base | no disponible | Modelo base sin ajuste OCR |
| Qwen2.5-VL-3B-Instruct | ~3.000 M | 32.768 tokens (segun documentacion publica de Qwen) | VLM instruct | Apache 2.0 (segun publicacion de Qwen) | Alternativa oficial con licencia clara |
| PaddleOCR / Tesseract | no aplica (no neuronal generativo) | no aplica | OCR clasico | Apache 2.0 / Apache 2.0 | Referencia tradicional para OCR, sin generacion |

La comparativa con modelos de la misma categoria se ve limitada por la falta de datos publicados sobre este adaptador; las cifras de los modelos alternativos provienen de su documentacion publica y no de una evaluacion conjunta.

## Limitaciones y advertencias

- La model card es una plantilla sin cumplimentar: no hay informacion sobre datos de entrenamiento, evaluacion ni sesgos, lo que impide valorar su calidad real.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente en documentos con baja resolucion o tipografias complejas.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador; ademas, la licencia del modelo base debe verificarse por separado.
- Idiomas no documentados: no hay garantia de soporte para castellano u otros idiomas en la tarea de OCR.
- Sin benchmarks: no existe evidencia publicada de su rendimiento frente a OCR clasico o VLMs mayores.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- El adaptador no es autonomo: requiere el modelo base `unsloth/Qwen3-VL-2B-Instruct`, cuyo comportamiento y limitaciones se heredan.
- Fecha de creacion futura en los metadatos (2026-12-09): posible inconsistencia en el registro, a verificar antes de confiar en el artefacto.
- Para produccion se recomienda validar con un conjunto propio de imagenes antes de desplegar y considerar alternativas con licencia y documentacion claras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/minhphune/qwen3-vl-2b-ocr-v10-stage2
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct
- Referencia citada en los tags (paper de Lacoste et al. sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- No se han encontrado en la busqueda web papers, blogs, repos ni demos adicionales especificos de este adaptador.
