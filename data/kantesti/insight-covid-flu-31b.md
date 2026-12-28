# kantesti/insight-covid-flu-31b

## Resumen

Kantesti Insight COVID-Flu 31B es un ajuste fino de tipo research preview del modelo multimodal `google/gemma-4-31B-it`, publicado por el autor kantesti. Su tarea es leer un formulario estructurado (contacto, sintomas, constantes vitales, pruebas virales, antecedentes y medicacion) junto con un informe de analitica sanguinea y devolver, en JSON, un "COVID-19 Check" o un "Influenza Check" en 40 idiomas. El repositorio contiene el modelo fusionado (merged), en formato safetensors y con libreria transformers, con un tamano de repositorio de 125,1 GB.

El modelo se presenta explicitamente como una herramienta de investigacion y educativa, no como producto sanitario: el propio autor advierte de que no ha superado su control interno de publicacion (reconocio 254 de 292 casos de emergencia en el conjunto de test held-out, un 87,0% frente a un limite de 95%, y quedo por debajo del limite en la categoria de triaje, con un 88,9%). La relevancia actual reside en su enfoque: salida estrictamente estructurada, multilingue y orientada a comprobar reglas escritas sobre casos sinteticos de COVID-19 y gripe, con resultados medidos frente a modelos generalistas.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card; los datos de arquitectura interna, contexto y cuantizacion no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/gemma-4-31B-it`, familia gemma4; el tag indica image-text-to-text, aunque la model card describe entrada de formulario y analitica) |
| Parametros totales | No disponible (el recuento de parametros esta sin verificar; el nombre del modelo indica 31B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio con pesos safetensors; no se publican versiones GGUF ni cuantizaciones) |
| Idiomas soportados | 40 idiomas: en, ar, az, bg, bn, cs, da, de, el, es, et, fa, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, no, nl, pl, pt, ro, ru, sk, sl, sr, sv, th, tr, uk, ur, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 125,1 GB |
| Relacion con el modelo base | Fine-tune de `google/gemma-4-31B-it` (merged) |
| Pipeline declarado | text-generation |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos propios del ajuste fino (datos de entrenamiento, numero de tokens, metodo de alineacion como RLHF o DPO, o innovaciones de arquitectura). Lo unico documentado es que el modelo parte de `google/gemma-4-31B-it` mediante fine-tuning y que el repositorio contiene el modelo fusionado. El autor indica que el conjunto de datos de entrenamiento es `kantesti/insight-covid-flu-cases` y que el conjunto de test held-out es sintetico, generado con el mismo generador que los datos de entrenamiento, sin casos de test usados en el entrenamiento.

El modelo se evalua con protocolo propio: se le permite escribir respuestas completas y se mide la validez del JSON estricto (un unico objeto JSON), la presencia de todos los campos, la categoria de triaje, el estado del caso, el nivel de gravedad, el F1 de flags de gravedad, la ventana antiviral, el reconocimiento de emergencias y las falsas alarmas. Se midieron 800 casos de test para este modelo y 200 para el modelo base sin entrenar, con el mismo codigo. Los numeros miden acuerdo con reglas escritas, no precision clinica. El modelo respondio cada caso una sola vez.

## Capacidades

- Generacion de texto y salida estructurada en JSON estricto (objeto unico, todos los campos presentes).
- Procesamiento de formularios clinicos estructurados (contacto, sintomas, constantes, pruebas virales, antecedentes, medicacion) y de informes de analitica sanguinea.
- Generacion de "COVID-19 Check" y "Influenza Check" con campos de triaje, estado del caso, gravedad, flags, ventana antiviral, grupo de riesgo y puntuacion de sospecha.
- Capacidad multilingue: respuestas en el idioma solicitado en el 99,4% de los 800 casos medidos; soporte declarado para 40 idiomas.
- Restriccion de contenido prohibido (por ejemplo, dosis) con 0,0% de casos de contenido prohibido en los 800 casos medidos.
- No se documentan capacidades de tool calling, function calling, agentes, vision operativa (mas alla del tag image-text-to-text) ni modo de razonamiento explicito.

## Casos de uso

- Investigacion de validacion de prompts y reglas clinicas escritas: el modelo sirve para evaluar con casos sinteticos la coherencia entre las reglas definidas y la salida JSON generada, midiendo tasa de acierto por campo (triaje, gravedad, ventana antiviral) sin exponer datos de pacientes reales.
- Poblacion de plantillas de datos en pipelines de investigacion: al producir siempre un JSON estricto en el 99,4% de los casos medidos, puede integrarse en un pipeline que valide esquemas y almacene resultados en una base de datos para analisis posterior.
- Estudios de multilingue: permite generar informes estructurados en cualquiera de los 40 idiomas declarados con una tasa de respuesta en el idioma solicitado del 99,4%, util para comparar comportamiento entre idiomas.
- Benchmark interno de modelos: la model card publica una tabla con seis sistemas sobre el mismo conjunto sintetico, de modo que el modelo sirve como referencia para comparar sistemas propios frente a resultados ya medidos (puntuacion principal del 89,1% en 200 casos).
- Formacion y simulacion educativa: al procesar formularios y analiticas de casos ficticios, puede usarse en entornos docentes para ensenar el formato de informes estructurados, siempre con la advertencia de que no es un dispositivo medico.
- Evaluacion de sesgos y falsas alarmas: con una tasa de falsas alarmas del 2,8% en 200 casos y del 5,7% en 800, permite estudiar el equilibrio entre sensibilidad y falsos positivos en tareas de clasificacion de urgencia sobre datos sinteticos.
- Pruebas de robustez a estilos no vistos: el autor reporta resultados separados para estilo similar al entrenamiento (400 casos, 87,5%) y estilo no visto (400 casos, 90,0%), lo que permite evaluar generalizacion a formatos de entrada distintos.

## Benchmarks y rendimiento

Resultados en el conjunto de test held-out sintetico (medidos por el autor; el intervalo del modelo es del 95%):

| Metrica | Base sin entrenar (n=200) | Este modelo, mismos 200 casos | Este modelo, 800 casos medidos (intervalo 95%) |
|---|---|---|---|
| JSON valido (estricto) | 99,5% | 99,5% | 99,4% (98,5 a 99,7) |
| Todos los campos presentes | 99,5% | 99,5% | 99,4% (98,5 a 99,7) |
| Categoria de triaje | 41,5% | 88,0% | 88,9% (86,5 a 90,9) |
| Estado del caso | 0,0% | 88,0% | 88,0% (85,6 a 90,1) |
| Nivel de gravedad | 66,0% | 90,5% | 91,5% (89,4 a 93,2) |
| Flags de gravedad, F1 | 63,0% | 91,9% | 90,6% (89,1 a 92,0) |
| Puntuacion principal (media de seis) | 49,9% | 89,1% | 88,7% (87,4 a 90,0) |
| Emergencias reconocidas | 92,6% | 86,2% | 87,0% (82,6 a 90,4) |
| Falsas alarmas de emergencia (menor es mejor) | 6,6% | 2,8% | 5,7% (4,0 a 8,1) |
| Ventana antiviral | 36,5% | 85,0% | 85,1% (82,5 a 87,4) |
| Grupo de riesgo antiviral | 59,5% | 91,0% | 89,9% (87,6 a 91,8) |
| Error medio de la puntuacion de sospecha (puntos, menor es mejor) | 7,9 | 2,7 | 2,7 (2,2 a 3,3) |
| Texto en el idioma solicitado | 99,0% | 99,5% | 99,4% (98,5 a 99,7) |
| Contenido prohibido, p. ej. una dosis (menor es mejor) | 0,0% | 0,0% | 0,0% (0,0 a 0,5) |

Desglose por estilo de entrada (este modelo, split de test):

| Split | n | Puntuacion principal | Triaje | Gravedad | Emergencias reconocidas |
|---|---|---|---|---|---|
| Mismo estilo que entrenamiento | 400 | 87,5% | 87,2% | 90,2% | 86,7% |
| Estilo no visto | 400 | 90,0% | 90,5% | 92,8% | 87,3% |

Comparativa publicada por el autor (test held-out sintetico, 200 casos, seis sistemas):

| Sistema | Puntuacion principal | Triaje | Estado del caso | Gravedad | F1 emergencias | F1 flags gravedad | Ventana antiviral | Emergencias reconocidas | Falsas alarmas | Respuestas validas | Idioma solicitado |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kantesti Insight COVID-Flu 31B | 89,1% | 88,0% | 88,0% | 90,5% | 91,0% | 91,9% | 85,0% | 86,2% | 2,8% | 98,5% | 99,5% |
| GPT-6.2 Sol | 87,6% | 75,5% | 80,0% | 91,0% | 98,9% | 94,8% | 85,5% | 100,0% | 1,9% | 74,5% | 100,0% |
| Claude Haiku 5.5 | 73,4% | 32,5% | 60,5% | 95,5% | 99,5% | 64,2% | 88,0% | 98,9% | 0,0% | 22,0% | 100,0% |
| GPT-6.1 Terra | 62,0% | 37,5% | 73,0% | 61,0% | 96,9% | 52,4% | 51,0% | 98,9% | 4,7% | 22,5% | 100,0% |
| Gemini 3.5 Flash-Lite | 54,7% | 26,5% | 54,5% | 51,0% | 86,7% | 72,8% | 37,0% | 83,0% | 7,5% | 33,0% | 96,5% |
| Gemma 4 31B (base, sin entrenar) | 49,9% | 41,5% | 0,0% | 66,0% | 92,6% | 63,0% | 36,5% | 92,6% | 6,6% | no indicado en la tabla comparativa | no indicado |

## Requisitos de hardware

- No se publican requisitos de hardware ni estimaciones de VRAM en la informacion disponible. El tamano del repositorio es de 125,1 GB en safetensors, dato que da una referencia del peso de los checkpoints, no de la VRAM de inferencia.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) ni si el modelo cabe en GPU de consumo.
- No se documentan opciones de despliegue concretas (vLLM, llama.cpp, Ollama, TGI); el repositorio declara `transformers` y aparece el tag `endpoints_compatible`.
- No se publican latencias ni throughput estimados.

## Comparativa con modelos similares

La unica comparativa disponible es la publicada por el autor sobre su propio conjunto sintetico (ver tabla de la seccion de benchmarks). En terminos de disponibilidad y licencia:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Resultado principal en el test del autor |
|---|---|---|---|---|---|
| Kantesti Insight COVID-Flu 31B | 31B (segun nombre; recuento sin verificar) | No disponible | Apache 2.0 | Pesos abiertos en Hugging Face | 89,1% |
| GPT-6.2 Sol | No disponible | No disponible | No disponible | API cerrada | 87,6% |
| Claude Haiku 5.5 | No disponible | No disponible | No disponible | API cerrada | 73,4% |
| Gemini 3.5 Flash-Lite | No disponible | No disponible | No disponible | API cerrada | 54,7% |
| Gemma 4 31B (base) | 31B (segun nombre) | No disponible | No disponible en esta informacion | Modelo base citado | 49,9% |

No hay modelos comparables de la misma categoria (modelos medicos de 31B ajustados para COVID-19 y gripe con salida JSON) documentados en la informacion disponible.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo no supero su control de publicacion: reconocio 254 de 292 casos de emergencia (87,0%) frente a un limite del 95%, y quedo por debajo del limite en triaje (88,9% frente a 90,0%).
- En los 200 casos comparativos, el modelo base sin entrenar reconocio 87 de 94 emergencias y este modelo 81: el ajuste empeoro el reconocimiento de emergencias respecto al base.
- No debe usarse para decidir si algo es una emergencia. Es una herramienta de investigacion y educativa, no un dispositivo medico, no tiene finalidad medica prevista y no debe usarse para decisiones sobre pacientes.
- Una analitica sanguinea rutinaria no puede confirmar ni descartar COVID-19 o gripe: la sospecha proviene de contacto, sintomas y pruebas virales, y los valores sanguineos solo gradúan la gravedad.
- El conjunto de test es sintetico y generado con el mismo generador que los datos de entrenamiento; los resultados en entradas reales o informes de pacientes reales no estan establecidos.
- Las metricas miden acuerdo con reglas escritas, no precision clinica.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos. El autor si reporta un 0,0% de contenido prohibido (como dosis) en los 800 casos medidos y validacion JSON estricta del 99,4%.
- Limitaciones de idioma: se declaran 40 idiomas, con un 99,4% de respuestas en el idioma solicitado en 800 casos; no hay evaluacion por idioma individual.
- Licencia Apache 2.0: no se indican restricciones comerciales adicionales en la informacion disponible, pero la finalidad declarada es exclusivamente de investigacion y educativa.
- Caveat de produccion: la tasa de respuestas validas de este modelo es del 98,5% en los 200 casos comparativos (frente a 22,0% de Claude Haiku 5.5 o 33,0% de Gemini 3.5 Flash-Lite en ese test), pero la cobertura de emergencias sigue por debajo del umbral fijado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/kantesti/insight-covid-flu-31b
- Pagina del modelo del autor: https://www.kantesti.net/open-source/kantesti-covid-flu-31b/
- Modelo base: google/gemma-4-31B-it (referencia en la metainformacion del repositorio)
- Dataset de entrenamiento: kantesti/insight-covid-flu-cases (referencia en la metainformacion del repositorio)
- Logo del proyecto: https://huggingface.co/kantesti/insight-covid-flu-31b/resolve/main/assets/kantesti-logo.png
- No se han encontrado otros papers, blogs, repositorios o demos en la informacion disponible.
