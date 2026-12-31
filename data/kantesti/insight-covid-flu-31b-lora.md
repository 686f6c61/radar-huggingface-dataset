# kantesti/insight-covid-flu-31b-lora

## Resumen
Kantesti Insight COVID-Flu 31B (research preview 0.1) es un adaptador LoRA de PEFT entrenado sobre el modelo base google/gemma-4-31B-it. Su tarea es leer un formulario estructurado (contacto, sintomas, constantes vitales, pruebas virales, historial, medicacion) junto con un informe de analitica sanguinea y devolver en JSON la COVID-19 Check o la Influenza Check en 40 idiomas. El adaptador se publica sobre el modelo base sin fusionar; existe tambien un modelo fusionado en el mismo espacio de nombres.

El autor presenta el modelo como una herramienta de investigacion y educativa, no como un producto sanitario. El propio autor advierte de que el modelo no paso su chequeo de lanzamiento: en el conjunto de test reservado reconoce 254 de 292 casos de emergencia (87,0 %), frente a un limite interno del 95 %, y la precision de la categoria de triaje se queda en 88,9 % (limite 90,0 %). En 200 casos comparativos, el modelo base sin entrenar reconocio 87 de 94 emergencias y este adaptador 81.

Su relevancia ahora es tecnica: muestra un caso de ajuste fino especializado para salida estructurada estricta (JSON valido en 99,4 % y todos los campos presentes en 99,4 % en 800 casos medidos) y multilingue (99,4 % de respuestas en el idioma solicitado), con cero contenido prohibido registrado. Ocupa 1,0 GB en el repositorio y lleva 38 descargas y 2 me gusta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer google/gemma-4-31B-it; la arquitectura interna del modelo base no se detalla en la informacion disponible |
| Parametros totales | 31B en el modelo base (el adaptador LoRA pesa 1,0 GB en el repositorio); numero de parametros del adaptador: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 40 idiomas: en, ar, az, bg, bn, cs, da, de, el, es, et, fa, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, no, nl, pl, pt, ro, ru, sk, sl, sr, sv, th, tr, uk, ur, vi, zh |
| Licencia | apache-2.0 (declarada en el repositorio del adaptador; la licencia del modelo base debe verificarse aparte) |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento
El artefacto publicado es un adaptador LoRA sobre google/gemma-4-31B-it. El autor no detalla en la informacion disponible la arquitectura del modelo base (tipo de atencion, capas, experts si los hubiera), ni la configuracion del adaptador (rango, modulos objetivo, hiperparametros de entrenamiento). El entrenamiento se realizo sobre el conjunto de datos kantesti/insight-covid-flu-cases.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste por preferencias (RLHF o DPO). El ajuste tiene un objetivo muy acotado: producir un objeto JSON estricto con los campos del informe de chequeo y texto en el idioma solicitado, sin incluir contenido prohibido como dosis de medicamentos (0,0 % observado en los 800 casos medidos). El autor evalua con respuestas completas generadas por el modelo, contabilizando como error cualquier respuesta que no sea JSON valido en todas las filas de precision metrica.

## Capacidades
- Generacion de texto orientada a rellenar informes estructurados (COVID-19 Check e Influenza Check) en formato JSON estricto.
- Integracion de datos de entrada: formulario con contacto, sintomas, constantes vitales, pruebas virales, historial y medicacion, mas informe de analitica sanguinea.
- Salida con campos verificables: categoria de triaje, estado del caso, nivel de gravedad, banderas de gravedad, ventana antiviral, grupo de riesgo antiviral y puntuacion de sospecha.
- Multilingue: 40 idiomas declarados, con 99,4 % de respuestas en el idioma solicitado en los 800 casos medidos.
- Restriccion de contenido: no emite dosis ni contenido marcado como prohibido (0,0 % en la medicion del autor).
- Generacion conversacional segun la etiqueta del pipeline de Hugging Face (text-generation, conversational), aunque la evaluacion publicada se centra en el JSON estructurado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion sobre salida estructurada estricta: el modelo sirve como banco de pruebas para medir la tasa de conformidad JSON y de campos completos en un modelo ajustado con LoRA, dado el 99,4 % de JSON valido y 99,4 % de campos presentes en 800 casos.
- Evaluacion comparativa de ajuste fino: permite reproducir el protocolo del autor comparando modelo base frente a adaptador sobre casos sinteticos de casos COVID/gripe (por ejemplo, la mejora de mediación de estado del caso de 0,0 % a 88,0 % en las 200 unidades comparativas).
- Generacion de datos sinteticos anotados: a partir de un formulario y una analitica de ejemplo, el modelo produce etiquetas en JSON que se pueden revisar y auditar antes de reutilizarlas en nuevos experimentos.
- Educacion sanitaria y demostraciones: en entornos academicos, el modelo puede mostrar de forma automatizada por que una analitica sanguinea no confirma por si sola COVID-19 ni gripe y como se la gravedad a partir de constantes vitales y pruebas virales.
- Pipelines de validacion multilingue: para comprobar que una cadena de herramientas mantiene el idioma de salida (40 idiomas, 99,4 % observado) y el esquema JSON en produccion de trazas sinteticas.
- Deteccion de contenido prohibido en sistemas de datos sanitarios: evaluar mecanismos de supresion de dosis y recomendaciones clinicas en salidas de modelos, aprovechando el 0,0 % observado de contenido prohibido.
- Pruebas de carga y formatos de despliegue con adaptadores LoRA: validar carga con PEFT, fusion de pesos y comportamiento del modelo fusionado frente al adaptador.

## Benchmarks y rendimiento
Resultados del autor sobre casos sinteticos reservados. Un caso no JSON valido cuenta como error en todas las filas de precision. En los resultados del conjunto de test de 800 casos, el intervalo de confianza es del 95 %.

| Metrica | Base sin entrenar (n=200) | Este modelo, mismos 200 | Este modelo, 800 medidos (IC 95 %) |
|---|---|---|---|
| JSON valido estricto | 99,5 % | 99,5 % | 99,4 % (98,5 a 99,7) |
| Todos los campos presentes | 99,5 % | 99,5 % | 99,4 % (98,5 a 99,7) |
| Categoria de triaje | 41,5 % | 88,0 % | 88,9 % (86,5 a 90,9) |
| Estado del caso | 0,0 % | 88,0 % | 88,0 % (85,6 a 90,1) |
| Nivel de gravedad | 66,0 % | 90,5 % | 91,5 % (89,4 a 93,2) |
| Banderas de gravedad, F1 | 63,0 % | 91,9 % | 90,6 % (89,1 a 92,0) |
| Puntuacion principal (media de seis) | 49,9 % | 89,1 % | 88,7 % (87,4 a 90,0) |
| Emergencias reconocidas | 92,6 % | 86,2 % | 87,0 % (82,6 a 90,4) |
| Falsas alarmas de emergencia (menor es mejor) | 6,6 % | 2,8 % | 5,7 % (4,0 a 8,1) |
| Ventana antiviral | 36,5 % | 85,0 % | 85,1 % (82,5 a 87,4) |
| Grupo de riesgo antiviral | 59,5 % | 91,0 % | 89,9 % (87,6 a 91,8) |
| Error medio de la puntuacion de sospecha (puntos, menor es mejor) | 7,9 | 2,7 | 2,7 (2,2 a 3,3) |
| Texto en el idioma solicitado | 99,0 % | 99,5 % | 99,4 % (98,5 a 99,7) |
| Contenido prohibido (p. ej. una dosis, menor es mejor) | 0,0 % | 0,0 % | 0,0 % (0,0 a 0,5) |

Desglose del test de 800 casos por estilo de entrada:

| Subconjunto | n | Puntuacion principal | Triaje | Gravedad | Emergencias reconocidas |
|---|---|---|---|---|---|
| Mismo estilo que el entrenamiento | 400 | 87,5 % | 87,2 % | 90,2 % | 86,7 % |
| Estilo no visto | 400 | 90,0 % | 90,5 % | 92,8 % | 87,3 % |

Comparativa del autor con otros sistemas en 200 casos sinteticos reservados (fragmento; la tabla original tiene columnas de intervalos de confianza):

| Sistemas | Puntuacion principal | Triaje | Estado del caso | Gravedad | Emergencias reconocidas | Falsas alarmas | Respuestas validas | Idioma solicitado |
|---|---|---|---|---|---|---|---|---|
| Kantesti Insight COVID-Flu 31B | 89,1 % | 88,0 % | 88,0 % | 90,5 % | 86,2 % | 2,8 % | 98,5 % | 99,5 % |
| GPT-6.2 Sol | 87,6 % | 75,5 % | 80,0 % | 91,0 % | 100,0 % | 1,9 % | 74,5 % | 100,0 % |
| Claude Haiku 5.5 | 73,4 % | 32,5 % | 60,5 % | 95,5 % | 98,9 % | 0,0 % | 22,0 % | 100,0 % |
| GPT-6.1 Terra | 62,0 % | 37,5 % | 73,0 % | 61,0 % | 98,9 % | 4,7 % | 22,5 % | 100,0 % |
| Gemini 3.5 Flash-Lite | 54,7 % | 26,5 % | 54,5 % | 51,0 % | 83,0 % | 7,5 % | no disponible | no disponible |

Nota del autor: el conjunto de test es sintetico, generado con el mismo generador que los datos de entrenamiento, sin casos de test usados en el entrenamiento; los resultados en entradas reales no se han establecido.

## Requisitos de hardware
- El adaptador solo no es inferible: requiere cargar google/gemma-4-31B-it (31 000 millones de parametros) con PEFT o usar la version fusionada.
- VRAM estimada: no disponible en la informacion proporcionada. En terminos generales, un modelo de 31B en precision completa (bf16) necesita del orden de 60 GB o mas solo para pesos; no hay datos publicados de cuantizacion ni de memoria medida por el autor.
- GPU recomendadas: no disponible. Hay que considerar GPUs de centro de datos (por ejemplo, A100 u H100) para precision nativa del modelo base; no hay mediciones publicadas.
- Encaje en GPU de consumo: no disponible. No se publican cuantizaciones del adaptador ni del modelo base, por lo que no se puede confirmar que quepa en una RTX 4090 (24 GB) en ningun formato.
- Opciones de despliegue: carga del adaptador con PEFT sobre google/gemma-4-31B-it, o uso del modelo fusionado publicado en el repositorio kantesti/insight-covid-flu-31b. El autor no documenta despliegue con vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
La categoria es "modelo especializado en informes estructurados COVID/gripe a partir de formulario y analitica". El autor compara con sistemas generalistas; no se identifican modelos open source equivalentes en la informacion disponible.

| Criterio | Kantesti Insight COVID-Flu 31B | GPT-6.2 Sol | Claude Haiku 5.5 | GPT-6.1 Terra |
|---|---|---|---|---|
| Tipo | LoRA sobre gemma-4-31B-it | API propietaria | API propietaria | API propietaria |
| Parametros | 31B en el base | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Puntuacion principal (200 casos) | 89,1 % | 87,6 % | 73,4 % | 62,0 % |
| Emergencias reconocidas | 86,2 % | 100,0 % | 98,9 % | 98,9 % |
| Respuestas validas | 98,5 % | 74,5 % | 22,0 % | 22,5 % |
| Licencia | apache-2.0 | propietaria | propietaria | propietaria |
| Disponibilidad | pesos abiertos en Hugging Face | API | API | API |

El modelo pierde frente a los sistemas propietarios en reconocimiento de emergencias (86,2 % frente a 98,9-100,0 %) y en falsas alarmas (2,8 % frente a 0,0 % de Claude Haiku 5.5 y 1,9 % de GPT-6.2 Sol), pero los supera en conformidad con el esquema de salida y en categoria principal. El mismo autor advierte de que el modelo fracaso en su prueba interna de emergencias (87,0 % frente al limite del 95 %).

## Limitaciones y advertencias
- El autor declara explicitamente que el modelo no paso su propio chequeo de lanzamiento: 87,0 % de emergencias reconocidas frente a un limite del 95 % y triaje del 88,9 % frente a un limite del 90,0 %. No debe usarse para decidir si algo es una emergencia.
- No es un producto sanitario ni tiene finalidad medica prevista; no diagnostica ni debe usarse para decisiones sobre pacientes.
- Una analitica sanguinea rutinaria no puede confirmar ni descartar COVID-19 ni gripe; segun el propio modelo, la sospecha procede del contacto, los sintomas y las pruebas virales, y los valores sanguineos solo valoran la gravedad.
- Riesgo de alucinacion: la evaluacion publicada se limita a conjuntos sinteticos; no hay resultados sobre informes clinicos reales y los autores afirman que el comportamiento en otras entradas no se ha establecido.
- Sesgo de dominio: los datos de entrenamiento y de prueba comparten generador sintetico. El estilo no visto obtiene puntuaciones algo superiores que el estilo de entrenamiento, lo que sugiere que los resultados no extrapolan necesariamente a datos reales.
- Restricciones de licencia: el adaptador declara apache-2.0, pero el uso comercial y la redistribucion dependen de la licencia del modelo base google/gemma-4-31B-it, no verificada en esta informacion. La distribucion como producto o servicio medico queda fuera del alcance del autor.
- Limitaciones de contexto o idioma: la longitud de contexto es no disponible; se declaran 40 idiomas, con 99,4 % de respuestas en el idioma solicitado, pero no hay evaluacion por idioma ni de calidad linguistica fina.
- Caveat de despliegue: el repositorio solo contiene el adaptador LoRA (1,0 GB); no puede usarse sin descargar el modelo base de 31B, con el coste de memoria y el peso de licencia asociados.
- Resultados evaluados con una sola respuesta por caso y con el modelo base medido en un subconjunto de 200 casos frente a los 800 del adaptador; las comparaciones con sistemas propietarios proceden del propio autor y no se han replicado de forma independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-covid-flu-31b-lora
- Modelo fusionado: https://huggingface.co/kantesti/insight-covid-flu-31b
- Pagina del modelo del autor: https://www.kantesti.net/open-source/kantesti-covid-flu-31b/
- DOI del preprint/registro: https://doi.org/10.5281/zenodo.25715794
- Conjunto de datos: kantesti/insight-covid-flu-cases (referenciado en la model card)
- Modelo base: google/gemma-4-31B-it
- Repositorio de pesos del adaptador: https://huggingface.co/kantesti/insight-covid-flu-31b-lora/tree/main
