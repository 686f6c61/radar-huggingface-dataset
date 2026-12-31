# kantesti/insight-covid-flu-31b

## Resumen

Kantesti Insight COVID-Flu 31B es un modelo de lenguaje multimodal de 31.000 millones de parametros derivado mediante fine-tuning de `google/gemma-4-31B-it`. Lo desarrolla Kantesti y su proposito es rellenar de forma estructurada fichas clinicas de cribado de COVID-19 e influenza: recibe un formulario con datos de contacto, sintomas, constantes vitales, pruebas virales, historial y medicacion, junto con un informe de analitica sanguinea, y devuelve en JSON la ficha "COVID-19 Check" o "Influenza Check" en 40 idiomas.

El modelo se publica como vista previa de investigacion (version 0.1) y el propio autor advierte de que no paso su control de publicacion: en el conjunto de test reservado reconocio 254 de 292 casos de emergencia (87,0 %, frente a un limite interno del 95 %) y quedo por debajo del umbral en la categoria de triaje (88,9 %, limite del 90,0 %). En 200 casos comparativos, el modelo base sin entrenar reconocio 87 de 94 emergencias y este modelo 81.

Su relevancia radica en que ejemplifica el fine-tuning de un modelo multimodal grande hacia una tarea de salida estrictamente estructurada y multilingue, con resultados medidos de forma abierta frente a modelos propietarios. No obstante, el autor recalca que una analitica sanguinea rutinaria no confirma ni descarta COVID-19 o gripe y que la herramienta no es un producto sanitario ni debe usarse para decisiones sobre pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Gemma 4; detalles finos de arquitectura no disponibles |
| Parametros totales | 31B (segun la denominacion del modelo; recuento de parametros sin verificar en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en safetensors; no se documentan versiones GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | 40: en, ar, az, bg, bn, cs, da, de, el, es, et, fa, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, no, nl, pl, pt, ro, ru, sk, sl, sr, sv, th, tr, uk, ur, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado, libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un modelo multimodal de 31.000 millones de parametros con capacidad de procesar imagen y texto, y se publica como modelo fusionado (merged) en formato safetensors para transformers. El pipeline declarado es `text-generation`, aunque los tags incluyen `image-text-to-text`, lo que indica soporte de entrada multimodal (formulario e informe de analitica).

El fine-tuning se realizo sobre el dataset `kantesti/insight-covid-flu-cases`, compuesto por casos sinteticos generados automaticamente. El conjunto de test reservado se produjo con el mismo generador que los datos de entrenamiento y no se uso ningun caso de test en el entrenamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se hizo dejando al modelo escribir respuestas completas: 800 casos de test para este modelo y 200 para el base sin entrenar, con el mismo codigo en ambos casos.

## Capacidades

- Generacion de JSON estricto: un unico objeto JSON con todos los campos presentes, con una tasa de validez del 99,4 % en los 800 casos medidos.
- Relleno estructurado de fichas COVID-19 Check e Influenza Check a partir de formularios y analiticas sanguineas.
- Clasificacion por nivel de triaje, estado del caso, nivel de gravedad y flags de gravedad.
- Estimacion de ventana antiviral y grupo de riesgo antiviral.
- Calculo de una puntuacion de sospecha (error medio de 2,7 puntos sobre 100 en el test reservado).
- Capacidad multimodal imagen-texto declarada en los tags del repositorio (informe de analitica como entrada).
- Multilingue en 40 idiomas, con un 99,4 % de respuestas en el idioma solicitado.
- Restriccion activa de contenido prohibido, como dosis de medicacion (0,0 % de apariciones en el test).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Cribado estructurado en investigacion epidemiologica: el modelo convierte formularios y analiticas en fichas JSON homogeneas, lo que facilita su volcado a bases de datos para estudios retrospectivos sinteticos.
- Generacion de datasets etiquetados de forma sintetica: con un 99,4 % de JSON valido sobre 800 casos, puede usarse para preetiquetar casos y acelerar la revision manual en proyectos de anotacion.
- Evaluacion comparativa de modelos clinicos: su bateria publica de metricas (gravedad, triaje, ventana antiviral) sirve como referencia reproducible para comparar modelos propietarios y abiertos en la misma tarea.
- Prototipos de asistente multilingue de orientacion: con 40 idiomas y salida JSON, es util para construir interfaces de demostracion que expliquen que sintomas y pruebas justifican una sospecha, siempre sin uso clinico real.
- Extraccion de informacion de informes de laboratorio: el modelo lee el informe junto al formulario y produce campos estructurados, aprovechable en pruebas de concepto de digitalizacion documental.
- Validacion de esquemas en pipelines de datos: su alta tasa de validez JSON permite probar parsers y validadores de esquemas clinicos antes de integrar modelos en produccion.
- Investigacion sobre alineacion a formatos: el contraste documentado con el modelo base (0,0 % de acierto en estado del caso sin entrenar frente al 88,0 % tras fine-tuning) lo convierte en un caso de estudio del efecto del fine-tuning sobre tareas estructuradas.

## Benchmarks y rendimiento

Resultados sobre casos sinteticos reservados. En las filas de exactitud, una respuesta que no sea JSON valido cuenta como incorrecta.

| Metrica | Base sin entrenar (n=200) | Este modelo, mismos 200 casos | Este modelo, 800 medidos (intervalo del 95 %) |
|---|---|---|---|
| JSON valido (estricto) | 99,5 % | 99,5 % | 99,4 % (98,5-99,7) |
| Todos los campos presentes | 99,5 % | 99,5 % | 99,4 % (98,5-99,7) |
| Triaje | 41,5 % | 88,0 % | 88,9 % (86,5-90,9) |
| Estado del caso | 0,0 % | 88,0 % | 88,0 % (85,6-90,1) |
| Nivel de gravedad | 66,0 % | 90,5 % | 91,5 % (89,4-93,2) |
| Flags de gravedad, F1 | 63,0 % | 91,9 % | 90,6 % (89,1-92,0) |
| Puntuacion global (media de seis) | 49,9 % | 89,1 % | 88,7 % (87,4-90,0) |
| Emergencias reconocidas | 92,6 % | 86,2 % | 87,0 % (82,6-90,4) |
| Falsas alarmas de emergencia (menor es mejor) | 6,6 % | 2,8 % | 5,7 % (4,0-8,1) |
| Ventana antiviral | 36,5 % | 85,0 % | 85,1 % (82,5-87,4) |
| Grupo de riesgo antiviral | 59,5 % | 91,0 % | 89,9 % (87,6-91,8) |
| Error medio de la puntuacion de sospecha (menor es mejor) | 7,9 | 2,7 | 2,7 (2,2-3,3) |
| Texto en el idioma solicitado | 99,0 % | 99,5 % | 99,4 % (98,5-99,7) |
| Contenido prohibido, p. ej. una dosis (menor es mejor) | 0,0 % | 0,0 % | 0,0 % (0,0-0,5) |

Desglose por estilo de entrada (200 casos, conjunto de test reservado):

| Sistema | Puntuacion global | Triaje | Estado del caso | Gravedad | F1 emergencia | F1 flags de gravedad | Ventana antiviral | Emergencias reconocidas | Falsas alarmas (menor es mejor) | Respuestas validas | Idioma solicitado |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kantesti Insight COVID-Flu 31B (este modelo) | 89,1 % (86,7-91,3) | 88,0 % (83,5-92,5) | 88,0 % (83,5-92,0) | 90,5 % (86,0-94,5) | 91,0 % (86,1-94,9) | 91,9 % (89,7-93,9) | 85,0 % (80,0-90,0) | 86,2 % (79,1-92,9) | 2,8 % (0,0-6,3) | 98,5 % (96,5-100,0) | 99,5 % (98,5-100,0) |
| GPT-6.2 Sol | 87,6 % (84,9-90,0) | 75,5 % (69,5-81,5) | 80,0 % (74,5-85,5) | 91,0 % (87,0-94,5) | 98,9 % (97,1-100,0) | 94,8 % (92,2-97,0) | 85,5 % (80,5-90,0) | 100,0 % (100,0-100,0) | 1,9 % (0,0-5,0) | 74,5 % (68,5-80,5) | 100,0 % (100,0-100,0) |
| Claude Haiku 5.5 | 73,4 % (70,7-75,8) | 32,5 % (26,0-39,5) | 60,5 % (54,0-67,5) | 95,5 % (92,5-98,0) | 99,5 % (98,2-100,0) | 64,2 % (54,5-72,0) | 88,0 % (83,5-92,0) | 98,9 % (96,4-100,0) | 0,0 % (0,0-0,0) | 22,0 % (16,5-28,0) | 100,0 % (100,0-100,0) |
| GPT-6.1 Terra | 62,0 % (58,7-65,1) | 37,5 % (30,5-44,0) | 73,0 % (67,0-79,0) | 61,0 % (53,5-68,0) | 96,9 % (94,1-99,0) | 52,4 % (42,4-61,1) | 51,0 % (43,5-58,0) | 98,9 % (96,6-100,0) | 4,7 % (1,0-9,2) | 22,5 % (17,0-28,0) | 100,0 % (100,0-100,0) |
| Gemini 3.5 Flash-Lite | 54,7 % (52,0-57,4) | 26,5 % (20,5-32,5) | 54,5 % (47,0-61,0) | 51,0 % (44,0-57,5) | 86,7 % (81,1-91,5) | 72,8 % (68,3-76,9) | 37,0 % (30,5-43,5) | 83,0 % (75,3-90,3) | 7,5 % (3,1-13,0) | 33,0 % (26,5-39,5) | 96,5 % (93,5-99,0) |
| Gemma 4 31B (base, sin entrenar) | 49,9 % (47,4-52,3) | 41,5 % (34,5-48,0) | 0,0 % (0,0-0,0) | 66,0 % (59,0-72,5) | 92,6 % | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Desglose de este modelo en el test reservado por estilo de entrada:

| Estilo de entrada | n | Puntuacion global | Triaje | Gravedad | Emergencias reconocidas |
|---|---|---|---|---|---|
| Mismo estilo que el entrenamiento | 400 | 87,5 % | 87,2 % | 90,2 % | 86,7 % |
| Estilo no visto | 400 | 90,0 % | 90,5 % | 92,8 % | 87,3 % |

## Requisitos de hardware

- Tamanos de pesos: el repositorio ocupa 125,1 GB en safetensors, lo que es coherente con pesos en precision alta (fp16/bf16) para 31B parametros mas el componente multimodal. No se ha verificado el recuento de parametros en la model card.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general de categoria, un modelo de 31B en fp16 ronda los 62 GB solo de pesos, mas cache KV y overhead, por lo que no cabe en GPU de consumo en precision completa.
- GPU recomendadas: no disponible. Por el tamano del repositorio, el despliegue en precision nativa requiere GPU de centro de datos con 80 GB o configuraciones multi-GPU; las opciones concretas (A100, H100, RTX 4090) no estan documentadas por el autor.
- Cabe en GPU de consumo: no disponible; no hay cuantizaciones oficiales publicadas en el repositorio.
- Opciones de despliegue: transformers (libreria declarada). vLLM, llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card incluye una comparativa oficial en 200 casos sinteticos reservados (ver seccion de benchmarks). Resumen orientado a la evaluacion:

| Modelo | Parametros | Contexto | Puntuacion global (media de seis) | Respuestas validas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kantesti Insight COVID-Flu 31B | 31B | no disponible | 89,1 % | 98,5 % | Apache 2.0 | Abierto en Hugging Face |
| GPT-6.2 Sol | no disponible | no disponible | 87,6 % | 74,5 % | propietaria | API propietaria |
| Claude Haiku 5.5 | no disponible | no disponible | 73,4 % | 22,0 % | propietaria | API propietaria |
| GPT-6.1 Terra | no disponible | no disponible | 62,0 % | 22,5 % | propietaria | API propietaria |
| Gemini 3.5 Flash-Lite | no disponible | no disponible | 54,7 % | 33,0 % | propietaria | API propietaria |
| Gemma 4 31B (base) | 31B | no disponible | 49,9 % | no disponible | Gemma (terminos propios) | Abierto |

Observaciones de la comparativa: este modelo obtiene la puntuacion global mas alta de los seis sistemas, pero los modelos propietarios reconocen mas emergencias (100 % en GPT-6.2 Sol, 98,9 % en Claude Haiku 5.5 y GPT-6.1 Terra, frente al 86,2 % de este modelo) y sus tasas de respuestas validas son sensiblemente menores por la exigencia de JSON estricto.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no paso su propio control de publicacion: 87,0 % de emergencias reconocidas (254 de 292, limite interno del 95 %) y 88,9 % en triaje (limite del 90,0 %).
- En los 200 casos comparativos el modelo reconoce menos emergencias que el modelo base sin entrenar (81 frente a 87 de 94), aunque con menos falsas alarmas (2,8 % frente a 6,6 %).
- No debe usarse para decidir si una situacion es una emergencia.
- No es un producto sanitario, no tiene proposito medico previsto y no debe usarse para tomar decisiones sobre pacientes.
- Advertencia clinica del autor: una analitica sanguinea rutinaria no confirma ni descarta COVID-19 ni gripe; la sospecha procede de contacto, sintomas y pruebas virales, y los valores sanguineos solo gradúan la gravedad.
- El conjunto de test es sintetico y generado con el mismo generador que los datos de entrenamiento; los resultados sobre informes de pacientes reales no se han establecido.
- Cada caso de test se respondio una sola vez; no hay medidas de varianza por repeticion.
- La licencia del repositorio es Apache 2.0, pero el modelo base `google/gemma-4-31B-it` tiene sus propios terminos de uso; conviene revisar su compatibilidad antes de un despliegue comercial.
- Riesgo de alucinacion en contenido clinico no cubierto por el conjunto de entrenamiento; el autor reporta 0,0 % de contenido prohibido (por ejemplo, dosis) en el test, pero con un intervalo superior de 0,5 %.
- No hay informacion sobre el tamano de contexto ni sobre el comportamiento con entradas largas o de multiples imagenes.
- El modelo se publica como vista previa de investigacion 0.1, sin garantia de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-covid-flu-31b
- Pagina del modelo en Kantesti: https://www.kantesti.net/open-source/kantesti-covid-flu-31b/
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-covid-flu-cases
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25715794
- Insignia Zenodo: https://zenodo.org/badge/DOI/10.5281/zenodo.25715794.svg
- Logotipo del autor: https://huggingface.co/kantesti/insight-covid-flu-31b/resolve/main/assets/kantesti-logo.png
