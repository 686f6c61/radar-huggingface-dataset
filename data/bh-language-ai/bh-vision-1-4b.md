# BH-Language-AI/bh-vision-1-4b

## Resumen

BH-Vision-1-4B es un adaptador multimodal de la familia BH-Vision desarrollado por BH-Language-AI para el entendimiento de imágenes y documentos en bosnio (código de idioma `bs`). Se construye sobre el modelo base Qwen2.5-VL-3B-Instruct mediante un ajuste fino con QLoRA sobre 3.015 ejemplos que cubren documentos bosnios, gráficos y publicaciones de la Agencia de Estadística de Bosnia y Herzegovina (BHAS). El resultado es un modelo orientado a OCR, extracción de datos de tablas, lectura de gráficos y respuesta a preguntas concretas sobre el contenido de documentos.

La relevancia del proyecto radica en su enfoque en un idioma de bajos recursos como el bosnio, para el que existen pocos modelos multimodales especializados. El modelo reporta una precisión del 90,3 % en su conjunto de desarrollo (217 ejemplos), frente al 87,6 % del modelo base, y del 92,2 % cuando se emplea la instrucción de sistema recomendada. En un primer conjunto independiente de 73 documentos reales, tanto el base como el adaptador alcanzan el 49,3 % sin instrucción, mientras que BH-Vision-1-4B llega al 54,8 % con la instrucción recomendada, una mejora de 5,5 puntos porcentuales.

El modelo se distribuye como adaptador QLoRA bajo licencia Apache-2.0, aunque el modelo base Qwen2.5-VL-3B-Instruct conserva su propia Qwen Research License, lo que condiciona el uso comercial del conjunto. La nomenclatura "4B" hace referencia a la clase de tamaño de la familia, no al número de parámetros del adaptador, que se aplica sobre un modelo de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) heredada de Qwen2.5-VL; adaptador QLoRA |
| Parametros totales | Modelo base Qwen2.5-VL-3B-Instruct (3B); el adaptador QLoRA anade un numero reducido de parametros (no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | QLoRA implica cuantizacion en 4 bits durante el entrenamiento; no se detallan formatos de inferencia publicados |
| Idiomas soportados | Bosnio (`bs`) |
| Licencia | Adaptador: Apache-2.0. Modelo base: Qwen Research License |
| Formato de pesos | safetensors (adaptador PEFT/QLoRA) |

## Arquitectura y entrenamiento

BH-Vision-1-4B no es un modelo entrenado desde cero, sino un adaptador QLoRA montado sobre Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje. El ajuste se realizo con QLoRA (cuantizacion en 4 bits de los pesos del base durante el entrenamiento y adaptadores de bajo rango entrenables), lo que permite especializar el modelo con un coste computacional reducido. El conjunto de entrenamiento consta de 3.015 ejemplos que cubren documentos bosnios, graficos y publicaciones estadisticas de la Agencia de Estadistica de Bosnia y Herzegovina (BHAS).

La evaluacion se realizo sobre dos regimenes: un conjunto de desarrollo sintetico (v03-val, 217 ejemplos) y conjuntos independientes de documentos reales (held-out v01 con 73 documentos y un segundo conjunto de 87 documentos que incluye materiales mas recientes del Instituto Federal de Estadistica). La model card subraya que el modelo base ya poseia solidas capacidades de comprension documental, y que el ajuste adicional mejora los resultados en el conjunto de desarrollo y, con la instruccion de sistema adecuada, en documentos independientes. Se requiere `transformers==5.22.2` y `peft==0.21.2` para su carga. La model card menciona una correccion del tokenizer con fecha 2026-12-05.

## Capacidades

- OCR y lectura de documentos en bosnio: extraccion de texto de imagenes y documentos escaneados.
- Comprension de documentacion empresarial: lectura y analisis de documentos de negocio.
- Extraccion de datos de tablas: conversion de tablas en imagenes a datos estructurados.
- Interpretacion de graficos: lectura y analisis de graficos y diagramas.
- Procesamiento de informes estadisticos: manejo de publicaciones del BHAS y del Instituto Federal de Estadistica.
- Respuesta a preguntas concretas sobre el contenido de documentos e imagenes (image-text-to-text).
- Modo conversacional con plantilla de chat y soporte de instruccion de sistema para respuestas concisas (solo el numero, nombre o Si/No solicitado).
- Capacidades multilingues limitadas al bosnio como idioma objetivo declarado.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de documentos oficiales bosnios: el modelo puede aplicarse al OCR y la extraccion de campos de documentos escaneados, aprovechando su ajuste sobre documentacion del BHAS y su capacidad de responder con el dato exacto solicitado mediante la instruccion de sistema.
- Automatizacion de la lectura de informes estadisticos: permite extraer cifras concretas de publicaciones estadisticas en bosnio sin revision manual, adecuado por su entrenamiento especifico sobre materiales del BHAS.
- Extraccion de datos de tablas en imagenes: conversion de tablas de documentos a formato estructurado para su volcado en bases de datos o hojas de calculo, gracias a su capacidad de comprension de tablas.
- Analisis de graficos en informes: interpretacion de diagramas y graficos para responder preguntas sobre tendencias o valores representados.
- Atencion al cliente o consultas documentales internas: integrado en un flujo conversacional, puede responder preguntas sobre el contenido de documentos aportados como imagen, con respuestas concisas si se configura la instruccion de sistema.
- Verificacion de inventario y precios: la model card incluye un ejemplo de consulta sobre existencias y precio de un articulo, lo que sugiere su uso en sistemas de consulta de catalogo o stock a partir de capturas o documentos.
- Integracion en sistemas analiticos y agentes de IA: la model card menciona explicitamente la posibilidad de integrarlo en aplicaciones propias, sistemas analiticos y agentes de IA para convertir informacion de documentos en datos utilizables.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Modelo base | BH-Vision-1-4B (sin instruccion) | BH-Vision-1-4B (con instruccion de sistema) |
|---|---|---|---|
| Desarrollo v03-val (217 ejemplos, sintetico) | 87,6 % | 90,3 % | 92,2 % |
| Held-out v01 (73 documentos reales) | 49,3 % | 49,3 % | 54,8 % |
| Segundo conjunto independiente (87 documentos) | No disponible | No disponible | 52,9 % |

La model card indica que cada cifra publicada va acompanada de un comando, un fichero o la palabra "card-reported". No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un modelo de 3B, la inferencia requiere cargar el base Qwen2.5-VL-3B-Instruct mas el adaptador. En cuantizacion de 4 bits, el modelo base ocupa del orden de 2-3 GB; en precision completa (fp16/bf16) del orden de 6-7 GB solo para pesos, mas el codificador visual y las activaciones (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no especificadas en la informacion proporcionada. Por tamano, una GPU consumer con 8-12 GB de VRAM podria alojar el modelo en cuantizacion reducida; GPU de datacenter (A100, H100) para mayor throughput o precision completa.
- Cabe en GPU consumer: previsiblemente si en cuantizacion de 4 bits en GPUs de 8 GB o mas (no confirmado por el autor).
- Opciones de despliegue: la model card documenta carga con `transformers` y `peft` (PeftModel sobre el base). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-1-4B | Base 3B + adaptador QLoRA | No disponible | 90,3 % val / 54,8 % held-out con instruccion | Adaptador Apache-2.0; base Qwen Research License | Hugging Face |
| BH-Vision-1-2b | Clase ligera (base no detallado) | No disponible | No disponible (adaptador experimental) | No disponible | Hugging Face |
| BH-Vision-1-8b | Clase fuerte (base no detallado) | No disponible | 93,5 % val / 58,6 % held-out | No disponible | Hugging Face |
| Qwen2.5-VL-3B-Instruct (base) | 3B | No disponible | 87,6 % val / 49,3 % held-out | Qwen Research License | Hugging Face |

## Limitaciones y advertencias

- El rendimiento en documentos reales independientes es notablemente inferior al del conjunto de desarrollo (54,8 % frente a 92,2 %), lo que indica una brecha de generalizacion relevante para produccion.
- El modelo esta especializado en bosnio; su rendimiento en otros idiomas no esta documentado y probablemente sea limitado.
- La licencia del modelo base (Qwen Research License) condiciona el uso comercial del conjunto, aunque el adaptador sea Apache-2.0; es necesario revisar los terminos del base antes de un despliegue comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de extraccion de datos de documentos conviene validar las respuestas.
- La model card advierte de que los espejos en GitCode, AtomGit, CSDN y similares no se actualizan; solo la version de Hugging Face es oficial, incluida la correccion del tokenizer de 2026-12-05.
- Requiere versiones concretas de dependencias (`transformers==5.22.2`, `peft==0.21.2`), lo que puede complicar la integracion en entornos con otras versiones.
- No se documentan capacidades de tool calling ni de agentes multi-paso; el uso en pipelines de agentes requeriria orquestacion externa.
- El conjunto de evaluacion held-out es pequeno (73 y 87 documentos), por lo que las cifras tienen un margen de error considerable.
- No se dispone de informacion sobre sesgos especificos, latencia ni limites de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-1-4b
- Modelo hermano bh-vision-1-2b: https://huggingface.co/BH-Language-AI/bh-vision-1-2b
- Modelo hermano bh-vision-1-8b: https://huggingface.co/BH-Language-AI/bh-vision-1-8b
- Coleccion BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Dataset held-out: https://huggingface.co/datasets/BH-Language-AI/bs-vision-ocr-heldout-v01
- Repositorio GitHub del proyecto: https://github.com/BH-Language-AI/bh-vision
- Documentacion de entrenamiento: https://github.com/BH-Language-AI/bh-vision/blob/main/docs/TRAINING.md
- Repositorio del benchmark CUA: https://github.com/gamai-io/cua
- DOI benchmark ScreenSpot-Pro: https://doi.org/10.5281/zenodo.24732632
- DOI evidencia gama-mandate: https://doi.org/10.5281/zenodo.24732646
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
