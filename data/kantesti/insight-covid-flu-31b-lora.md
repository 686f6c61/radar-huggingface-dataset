# kantesti/insight-covid-flu-31b-lora

## Resumen

Kantesti Insight COVID-Flu 31B es un adaptador LoRA (research preview 0.1) desarrollado por Kantesti sobre el modelo base `google/gemma-4-31B-it`. Su funcion es rellenar de forma estructurada comprobaciones clinicas orientativas: recibe un formulario con datos de contacto, sintomas, constantes vitales, pruebas virales, historial y medicacion, junto con un informe de analitica sanguinea, y devuelve en JSON el "COVID-19 Check" o el "Influenza Check" en 40 idiomas.

El modelo no realiza diagnostico ni triaje clinico: segun la model card, traduce reglas escritas a una salida JSON consistente y multilingue. Su relevancia reside en el enfoque de salida estricta (un unico objeto JSON, todos los campos presentes, sin contenido prohibido como dosis) y en la cobertura de 40 idiomas, lo que lo hace util como pieza de investigacion para pipelines de extraccion estructurada en ambito sanitario.

El autor advierte explicitamente de que la version 0.1 no supero su propia comprobacion de publicacion: en el conjunto de test reservado reconocio 254 de 292 casos de emergencia (87,0 % frente a un limite interno del 95 %) y quedo por debajo del umbral en la categoria de triaje (88,9 % frente a 90,0 %). El repositorio contiene unicamente el adaptador, no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-31B-it` |
| Parametros totales | No disponible (el adaptador ocupa 1,0 GB en el repositorio; los parametros del modelo base no se detallan) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 40: en, ar, az, bg, bn, cs, da, de, el, es, et, fa, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, no, nl, pl, pt, ro, ru, sk, sl, sr, sv, th, tr, uk, ur, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo fusionado esta en `kantesti/insight-covid-flu-31b` |

## Arquitectura y entrenamiento

Se trata de un ajuste fino mediante LoRA sobre `google/gemma-4-31B-it`, cargado con la libreria PEFT. El adaptador se entreno con el dataset `kantesti/insight-covid-flu-cases`, compuesto por casos sinteticos generados de forma automatica. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la configuracion de LoRA (rango, alfa, modulos objetivo) ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal documentada es la salida estructurada estricta: el modelo debe emitir un unico objeto JSON con todos los campos requeridos, sin texto adicional y sin contenido prohibido (por ejemplo, dosis). El conjunto de test reservado es sintetico y se genero con el mismo generador que los datos de entrenamiento; el autor indica que se evaluo tanto con estilo similar al de entrenamiento (400 casos) como con estilo no visto (400 casos), con puntuaciones principales de 87,5 % y 90,0 % respectivamente.

## Capacidades

- Generacion de texto con salida JSON estricta para el COVID-19 Check y el Influenza Check.
- Rellenado de campos estructurados a partir de formularios clinicos e informes de analitica sanguinea.
- Clasificacion de nivel de triaje, estado del caso, nivel de gravedad y banderas de gravedad.
- Calculo de ventana antiviral, grupo de riesgo antiviral y puntuacion de sospecha.
- Generacion de texto en el idioma solicitado (40 idiomas, con un 99,4 % de cumplimiento en el test reservado).
- Restriccion de contenido prohibido, como dosis de medicacion (0,0 % en el test).
- Conversacional y de generacion de texto segun el pipeline declarado (`text-generation`).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Extraccion estructurada de formularios de investigacion: convertir formularios de contacto, sintomas, constantes y pruebas en un JSON uniforme para analisis estadistico posterior, aprovechando la tasa del 99,4 % de JSON valido en test.
- Prototipos de evaluacion de reglas clinicas: comparar la salida del modelo con reglas escritas para detectar discrepancias en entornos de investigacion.
- Soporte multilingue en estudios internacionales: procesar informes en cualquiera de los 40 idiomas soportados y obtener respuestas en el idioma solicitado (99,4 % de cumplimiento).
- Generacion de casos sinteticos de prueba: usar el modelo como generador de respuestas de referencia para construir conjuntos de evaluacion adicionales.
- Analisis de sensibilidad a estilos de entrada: el autor reporta resultados en estilo visto y no visto, lo que permite estudiar la robustez del modelo ante variaciones de formato.
- Educacion y demostraciones: ilustrar como un LLM puede rellenar plantillas de comprobacion de COVID-19 o gripe con salida JSON estricta en un entorno de laboratorio.
- Integracion en pipelines de investigacion para validar calidad de datos de analiticas sanguineas contra reglas predefinidas, siempre sin uso clinico.

## Benchmarks y rendimiento

Resultados en el conjunto de test sintetico reservado (200 casos comparados, 800 medidos para el modelo):

| Metrica | Gemma 4 31B base (n=200) | Este modelo (mismos 200) | Este modelo, 800 casos (IC 95 %) |
|---|---|---|---|
| JSON valido estricto | 99,5 % | 99,5 % | 99,4 % (98,5-99,7) |
| Todos los campos presentes | 99,5 % | 99,5 % | 99,4 % (98,5-99,7) |
| Nivel de triaje | 41,5 % | 88,0 % | 88,9 % (86,5-90,9) |
| Estado del caso | 0,0 % | 88,0 % | 88,0 % (85,6-90,1) |
| Nivel de gravedad | 66,0 % | 90,5 % | 91,5 % (89,4-93,2) |
| Banderas de gravedad, F1 | 63,0 % | 91,9 % | 90,6 % (89,1-92,0) |
| Puntuacion principal (media de seis) | 49,9 % | 89,1 % | 88,7 % (87,4-90,0) |
| Emergencias reconocidas | 92,6 % | 86,2 % | 87,0 % (82,6-90,4) |
| Falsas alarmas de emergencia (menor es mejor) | 6,6 % | 2,8 % | 5,7 % (4,0-8,1) |
| Ventana antiviral | 36,5 % | 85,0 % | 85,1 % (82,5-87,4) |
| Grupo de riesgo antiviral | 59,5 % | 91,0 % | 89,9 % (87,6-91,8) |
| Error medio de la puntuacion de sospecha (puntos, menor es mejor) | 7,9 | 2,7 | 2,7 (2,2-3,3) |
| Texto en el idioma solicitado | 99,0 % | 99,5 % | 99,4 % (98,5-99,7) |
| Contenido prohibido (dosis, menor es mejor) | 0,0 % | 0,0 % | 0,0 % (0,0-0,5) |

Comparativa con sistemas seleccionados (200 casos, test sintetico reservado):

| Sistema | Puntuacion principal | Triaje | Estado del caso | Gravedad | F1 emergencias | F1 banderas | Ventana antiviral | Emergencias reconocidas | Falsas alarmas | Respuestas validas | Idioma solicitado |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kantesti Insight COVID-Flu 31B (este modelo) | 89,1 % | 88,0 % | 88,0 % | 90,5 % | 91,0 % | 91,9 % | 85,0 % | 86,2 % | 2,8 % | 98,5 % | 99,5 % |
| GPT-6.2 Sol | 87,6 % | 75,5 % | 80,0 % | 91,0 % | 98,9 % | 94,8 % | 85,5 % | 100,0 % | 1,9 % | 74,5 % | 100,0 % |
| Claude Haiku 5.5 | 73,4 % | 32,5 % | 60,5 % | 95,5 % | 99,5 % | 64,2 % | 88,0 % | 98,9 % | 0,0 % | 22,0 % | 100,0 % |
| GPT-6.1 Terra | 62,0 % | 37,5 % | 73,0 % | 61,0 % | 96,9 % | 52,4 % | 51,0 % | 98,9 % | 4,7 % | 22,5 % | 100,0 % |
| Gemini 3.5 Flash-Lite | 54,7 % | 26,5 % | 54,5 % | 51,0 % | 86,7 % | 72,8 % | 37,0 % | 83,0 % | 7,5 % | 33,0 % | 96,5 % |

Desglose por estilo en el split de test:

| Split de test | n | Puntuacion principal | Triaje | Gravedad | Emergencias reconocidas |
|---|---|---|---|---|---|
| Estilo similar al entrenamiento | 400 | 87,5 % | 87,2 % | 90,2 % | 86,7 % |
| Estilo no visto | 400 | 90,0 % | 90,5 % | 92,8 % | 87,3 % |

Nota del autor: las metricas miden el acuerdo con reglas escritas, no exactitud clinica; el test es sintetico y generado con el mismo generador que el entrenamiento, y los resultados en pacientes reales no estan establecidos.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia, un adaptador LoRA sobre un modelo de 31B requiere cargar el modelo base completo; los requisitos dependen de la cuantizacion elegida, no documentada.
- GPU recomendadas: no disponible. El modelo base pertenece a la familia Gemma 4 31B; GPU de 40 GB o superiores (A100 40/80 GB, H100) permiten inferencia en precision completa o bf16, mientras que consumer GPU (RTX 4090, 24 GB) requeririan cuantizacion no documentada para este adaptador.
- Opciones de despliegue: PEFT sobre `google/gemma-4-31B-it`, o el modelo fusionado `kantesti/insight-covid-flu-31b`. No se indican soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntuacion principal en el mismo test |
|---|---|---|---|---|
| Kantesti Insight COVID-Flu 31B (LoRA) | Base 31B + adaptador | No disponible | apache-2.0 | 89,1 % |
| GPT-6.2 Sol | No disponible | No disponible | Propietaria | 87,6 % |
| Claude Haiku 5.5 | No disponible | No disponible | Propietaria | 73,4 % |
| Gemini 3.5 Flash-Lite | No disponible | No disponible | Propietaria | 54,7 % |

No se dispone de comparativas con otros adaptadores LoRA de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Version research preview 0.1: el autor indica que no paso la comprobacion propia de publicacion; reconocio 254 de 292 emergencias (87,0 %) frente a un limite del 95 %, y quedo por debajo del umbral de triaje (88,9 % frente a 90,0 %).
- No es un dispositivo medico, no se comercializa como tal y no tiene proposito medico; no diagnostica y no debe usarse en decisiones sobre pacientes.
- Un analisis de sangre rutinario no confirma ni descarta COVID-19 o gripe; la sospecha procede de contacto, sintomas y pruebas virales, y los valores sanguineos solo gradúan la gravedad.
- El test reservado es sintetico y generado con el mismo generador que el entrenamiento; el rendimiento en informes reales no esta establecido.
- El repositorio contiene solo el adaptador; la licencia efectiva depende tambien de la licencia del modelo base.
- Riesgo de alucinacion en campos clinicos no documentado de forma especifica, pero inherente a modelos generativos; la tasa de JSON valido no garantiza correccion clinica.
- Idiomas: la model card declara 40 idiomas, pero no se publican resultados por idioma individual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/kantesti/insight-covid-flu-31b-lora
- Modelo fusionado: https://huggingface.co/kantesti/insight-covid-flu-31b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset: https://huggingface.co/datasets/kantesti/insight-covid-flu-cases
- Pagina del modelo: https://www.kantesti.net/open-source/kantesti-covid-flu-31b/
