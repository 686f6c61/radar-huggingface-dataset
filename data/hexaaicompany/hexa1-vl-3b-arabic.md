# HexaAiCompany/Hexa1-VL-3B-Arabic

## Resumen

Hexa-1-VL-3B-Arabic es un ajuste fino experimental del modelo Qwen/Qwen2.5-VL-3B-Instruct, desarrollado por HexaAiCompany, que adapta un modelo multimodal de 3.000 millones de parametros al arabe. Su proposito es describir imagenes en arabe, responder preguntas sobre ellas y leer lineas de texto arabe (OCR), tres tareas en las que el modelo base rinde de forma deficiente en este idioma.

El modelo se entrenó mediante LoRA sobre los datasets toloka/JEEM (descripciones y preguntas, incluidos cuatro dialectos) y gagan3012/NewArOCRDatasetv3 (OCR en arabe). Segun la model card, la tasa de error de caracteres en OCR arabe baja del 137,2 % del base al 27,7 %, y la puntuacion chrF en descripciones y respuestas sube de 19,1 a 25,6 sobre 80 ejemplos.

Es relevante porque cubre un hueco poco poblado: modelos de vision-lenguaje con competencia real en arabe y OCR arabe, con un tamano de 3B que permite despliegue en hardware modesto. Su licencia qwen-research y su caracter experimental lo orientan a investigacion mas que a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen2_5_vl), ajuste fino con LoRA sobre Qwen/Qwen2.5-VL-3B-Instruct |
| Parametros totales | 3B (segun el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo de 3B permite cuantizaciones habituales, pero no se documentan) |
| Idiomas soportados | arabe (ar) |
| Licencia | qwen-research (etiqueta license: other) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 7,5 GB |
| Descargas / likes | 1 / 0 |
| Fecha de creacion | 2026-12-31 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen2.5-VL-3B-Instruct: un transformer multimodal que procesa imagen y texto conjuntamente para generar respuestas de texto. HexaAiCompany realiza un ajuste fino con LoRA sobre el modelo Instruct, sin cambios de arquitectura documentados. El pipeline declarado es image-text-to-text y la libreria transformers.

Los datos de entrenamiento son dos datasets publicos: toloka/JEEM, con descripciones y preguntas en arabe que incluyen cuatro dialectos, y gagan3012/NewArOCRDatasetv3, orientado a OCR en arabe. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros ni si hubo etapas de RLHF o DPO. La model card advierte de que las imagenes de test proceden de los mismos datasets que las de entrenamiento, por lo que parte de la mejora es esperable y las cifras no deben leerse como generalizacion limpia a dominios nuevos.

## Capacidades

- Descripcion de imagenes en arabe (escenas, objetos, personas, texto visible).
- Respuesta a preguntas sobre imagenes en arabe, incluidas preguntas de opcion o comparacion (por ejemplo, edificios nuevos frente a antiguos).
- OCR de lineas de texto arabe impreso, con nivel de error mucho menor que el modelo base.
- Comprension de arabe dialectal en las tareas de descripcion y pregunta, segun los datasets de entrenamiento.
- Generacion de texto en arabe derivada de la entrada visual.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): vision si (image-text-to-text); modo thinking y audio no disponibles.

## Casos de uso

- Digitalizacion de documentos arabes: extraer lineas de texto de escaneos, facturas o formularios en arabe y volcarlas a un sistema de gestion documental, aprovechando la reduccion del error de caracteres en OCR.
- Accesibilidad para usuarios araboparlantes: generar descripciones en arabe de fotografias subidas por el usuario para lectores de pantalla o aplicaciones de asistencia visual.
- Moderacion de contenido con imagenes: clasificar y describir en arabe imagenes subidas a una plataforma para revision humana o filtrado previo.
- Atencion al cliente en mercado araboparlante: responder consultas sobre fotos de productos (estado de un envio, defectos, etiquetas) con respuestas en arabe y dialecto.
- Analisis de imagen en investigacion sobre vision-lenguaje: modelo base de bajo coste (3B) para experimentos de OCR arabe, dialectos y evaluacion comparativa con modelos mayores.
- Prototipado de asistentes visuales en edge: con un modelo de 3B, es viable desplegarlo en una GPU de consumo para demos de captura de imagen y respuesta en arabe, por ejemplo en aplicaciones de turismo o comercio local.
- Anotacion asistida de datasets: preetiquetar descripciones y transcripciones de imagenes arabes para revision posterior.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre imagenes no usadas en el entrenamiento:

| Metrica | Qwen2.5-VL-3B-Instruct | Hexa-1-VL-3B-Arabic |
|---|---|---|
| OCR arabe, tasa de error de caracteres, 100 lineas (menor es mejor) | 137,2 % | 27,7 % |
| Descripciones y respuestas, chrF, 80 ejemplos (mayor es mejor) | 19,1 | 25,6 |

Advertencias del autor: las imagenes de test proceden de los mismos datasets que las de entrenamiento, asi que parte de la mejora es esperable; chrF compara redaccion con una referencia humana y no mide si la respuesta es correcta. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 3B de parametros en safetensors, el repositorio ocupa 7,5 GB; la inferencia en precision nativa requeriria del orden de la decena de GB incluyendo la torre de vision, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. Por tamano del modelo, un modelo de 3B encaja en tarjetas de consumo, pero no se documenta ninguna.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: transformers; la lista de tags incluye text-generation-inference y endpoints_compatible, lo que apunta a TGI y a endpoints compatibles. No se documentan llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OCR arabe (CER) | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hexa-1-VL-3B-Arabic | 3B | no disponible | 27,7 % | arabe | qwen-research | Hugging Face, 1 descarga |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible | 137,2 % | multilingue (no detallado) | qwen-research | Hugging Face |
| Otros modelos VL 3B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre alternativas equivalentes de 3B especializadas en arabe en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de la model card se obtuvieron sobre imagenes del mismo origen que las de entrenamiento; la mejora en dominios nuevos puede ser menor.
- chrF no mide correccion: las respuestas pueden ser fluidas y factualmente incorrectas.
- Sesgos conocidos: no disponibles. Los datasets incluyen cuatro dialectos, lo que puede introducir sesgo hacia los registros presentes en ellos.
- Riesgo de alucinacion: los ejemplos de la model card muestran descripciones inventadas (por ejemplo, atribuir una escena a un pais o un lugar concreto) y OCR con errores en lineas largas.
- Cobertura de idioma limitada al arabe; no se garantiza comportamiento en otros idiomas.
- Licencia qwen-research (etiqueta license: other): restringe el uso comercial, que requiere revisar el fichero LICENSE del repositorio y los terminos de Qwen.
- Modelo experimental: 1 descarga, 0 likes, sin validacion externa conocida.
- El repositorio pesa 7,5 GB, compatible con safetensors en precision nativa, pero sin cuantizaciones publicadas.
- No se documentan context length ni soporte de tool calling y agentes, por lo que no debe asumirse en produccion.
- La model card muestra ejemplos de salida del modelo con mezclas de caracteres chinos, lo que evidencia contaminacion de idioma en la generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HexaAiCompany/Hexa1-VL-3B-Arabic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset toloka/JEEM: https://huggingface.co/datasets/toloka/JEEM
- Dataset gagan3012/NewArOCRDatasetv3: https://huggingface.co/datasets/gagan3012/NewArOCRDatasetv3
- Licencia: fichero LICENSE en el repositorio del modelo
