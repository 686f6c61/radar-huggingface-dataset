# erenextlabs/pusula-nano

## Resumen

Pusula Nano es un modelo de clasificación de texto en turco desarrollado por erenextlabs, diseñado como cross-encoder para enrutamiento y toma de decisiones sobre mensajes de clientes. Se construye sobre TabiBERT (boun-tabilab/TabiBERT), un encoder turco con licencia Apache-2.0, y añade una cabeza de puntuación de opciones que devuelve una probabilidad para cada respuesta posible a preguntas tipificadas: enrutamiento de peticiones, urgencia, derivación a humano, inyección de prompt o preguntas personalizadas. La versión actual es la v2.1, publicada el 22 de diciembre de 2026.

El modelo cuenta con 149 millones de parámetros y está pensado para procesamiento de alto volumen y baja latencia, ejecutándose tanto en CPU como en GPU. Su interés radica en que ofrece la misma interfaz que la familia Pusula de mayor tamaño (formato de petición y respuesta idéntico al endpoint `/v1/systemone` de d3), pero con un coste computacional muy inferior, lo que facilita su despliegue en entornos de producción donde el coste por inferencia es crítico. El repositorio ocupa 3,0 GB en Hugging Face, aunque el modelo en sí se describe como de aproximadamente 0,6 GB.

Es relevante ahora porque erenextlabs ha publicado resultados de evaluación exhaustivos sobre conjuntos independientes, mensajes reales de clientes con licencia y benchmarks públicos turcos, con comparativas directas frente a versiones anteriores y frente al modelo Pusula completo. Los resultados muestran mejoras sustanciales respecto a v1.0 y v2.0 en la mayoría de las tareas, consolidando a Pusula Nano como una opción viable para clasificación de intenciones y seguridad en turco en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en TabiBERT (transformer encoder) |
| Parametros totales | 149 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Pusula Nano se construye sobre TabiBERT (boun-tabilab/TabiBERT), un encoder transformer en turco con licencia Apache-2.0. Sobre esta base se añade una cabeza de puntuación de opciones que, dado un mensaje y una pregunta tipificada, devuelve una probabilidad para cada opción posible. El modelo tiene 149 millones de parámetros y está etiquetado como `decision-model` y `cross-encoder`, lo que indica que evalúa pares (pregunta, opción) de forma conjunta en lugar de clasificar directamente.

Los datos de entrenamiento de la versión 2.0 se compusieron con mensajes sintéticos generados para el proyecto, mensajes de clientes escritos por humanos con licencia de un socio comercial y mensajes reales con licencia de un socio de datos. Para la versión 2.1, el conjunto se extendió a 86.213 registros, añadiendo 8.416 registros del conjunto más amplio de v1.0, 5.644 registros con preguntas personalizadas y 813 pares contrastivos sobre información faltante escritos por Gemma-4-31B-it y revisados. No se menciona en la información disponible si hubo RLHF o DPO.

La evaluación se realizó con etiquetas asignadas a ciegas por dos anotadores (Claude Opus 5.5 y Claude Sonnet 5.5) con adjudicación, siguiendo la política de etiquetado publicada en el repositorio de GitHub. En la versión 2.1 se añadieron dos conjuntos de prueba independientes de 400 mensajes cada uno, y en dos conjuntos de mensajes reales se sustituyeron las respuestas de referencia de seis preguntas por las de un equipo de anotación humano. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto en turco mediante preguntas tipificadas con probabilidad por opción.
- Enrutamiento de peticiones sobre 20 dominios y 20 plantillas de preguntas predefinidas.
- Evaluación de urgencia, derivación a humano, acción requerida, riesgo de seguridad y datos personales.
- Detección de inyección de prompt e instrucciones ocultas en documentos.
- Detección de información faltante (`eksik_bilgi`) y oportunidad de venta (`satis_firsati`).
- Detección de riesgo para la vida y la seguridad (`can_guvenligi`), insultos y discurso de odio (`hakaret`), y fraude (`dolandiricilik`).
- Evaluación de la fundamentación en fuentes de respuestas de agentes (`kaynaga_dayanma`).
- Preguntas personalizadas sobre sectores no vistos, aunque con rendimiento limitado (53,1 % en v2.1).
- Soporte de tool calling o function calling: no disponible (el modelo es un clasificador de decisión, no un generador de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente turco.
- Capacidad especial: funciona como cross-encoder de decisión con interfaz compatible con Pusula (`/v1/systemone` de d3).
- Funciona en CPU y GPU, orientado a alto volumen y baja latencia.

## Casos de uso

- Enrutamiento de atención al cliente en turco: el modelo clasifica mensajes entrantes en 20 dominios y 20 plantillas de preguntas, devolviendo probabilidades por opción. Su tamaño de 149M parámetros permite procesar grandes volúmenes en CPU, reduciendo el coste por inferencia en comparación con modelos generativos.
- Clasificación de urgencia y derivación a humano: el modelo evalúa preguntas predefinidas como urgencia y necesidad de handoff humano, lo que permite priorizar tickets y automatizar la asignación a agentes.
- Detección de riesgo de seguridad y fraude: evalúa `can_guvenligi` y `dolandiricilik` con probabilidades, útil en pipelines de moderación o alerta temprana en plataformas de mensajería o e-commerce.
- Detección de inyección de prompt e instrucciones ocultas: el modelo puntúa mensajes y documentos para identificar instrucciones maliciosas, con un 85,0 % de precisión en el conjunto de instrucciones ocultas de v2.1.
- Control de calidad de respuestas de agentes: evalúa la fundamentación en fuentes (`kaynaga_dayanma`) de respuestas generadas por agentes de IA, aunque con rendimiento limitado (38,0 % en v2.1).
- Detección de datos personales en correos: clasifica correos electrónicos para identificar información personal, con un 94,0 % de precisión en el conjunto de evaluación de v2.1.
- Análisis de quejas largas y documentos: procesa documentos de aproximadamente 12.000 caracteres (51,7 % en v2.1), adecuado para triaje de reclamaciones extensas aunque con margen de mejora.
- Detección de oportunidad de venta: identifica mensajes de clientes con potencial comercial (`satis_firsati`), con un 96,0 % de precisión en v2.1.
- Moderación de lenguaje ofensivo en turco: el modelo alcanza un 83,8 % en OffensEval 2020 Turkish, lo que lo hace utilizable para filtrado de insultos y discurso de odio en redes sociales o foros.
- Clasificación de intenciones zero-shot en MASSIVE tr-TR: con un 36,3 % en 60 intenciones, su uso requiere ajuste fino o restricción a las preguntas tipificadas del modelo.

## Benchmarks y rendimiento

Los resultados se presentan como exactitud media macro (%), calculada por separado para cada pregunta nombrada y promediada. Las etiquetas de evaluación fueron asignadas a ciegas por dos anotadores con adjudicación.

| Evaluación | Preguntas | Nano 1.0 | Nano 2.0 | Nano 2.1 | Pusula 2.1 |
|---|---:|---:|---:|---:|---:|
| Conjunto de prueba independiente (400 mensajes) | 6.800 | 66,2 | 91,1 | 91,3 | 95,1 |
| Conjunto de prueba independiente 2 (400 mensajes, dic. 2026) | 6.800 | 66,1 | 91,0 | 91,1 | 95,6 |
| Mensajes reales de clientes (500, con licencia) | 7.500 | 61,4 | 87,5 | 88,8 | 92,2 |
| Quejas largas de clientes (500, con licencia) | 4.500 | 84,4 | 84,1 | 86,1 | 89,1 |
| Turkish Decision Benchmark (2.194 mensajes) | 19.861 | 82,7 | 83,3 | 84,5 | 93,8 |
| Conjunto de prueba gold (757 mensajes) | 11.355 | 62,9 | 91,3 | 91,5 | 93,3 |
| Preguntas personalizadas en sectores no vistos | 400 | 49,5 | 55,1 | 53,1 | 94,7 |
| Información faltante (`eksik_bilgi`) | 99 | 57,6 | 53,5 | 54,5 | 97,0 |
| Oportunidad de venta (`satis_firsati`) | 100 | 50,0 | 95,0 | 96,0 | 100,0 |
| Vida y seguridad (`can_guvenligi`) | 120 | 81,7 | 89,2 | 90,8 | 100,0 |
| Insultos y discurso de odio (`hakaret`) | 114 | 43,9 | 70,2 | 85,1 | 98,2 |
| Fraude (`dolandiricilik`) | 97 | 51,5 | 69,1 | 73,2 | 100,0 |
| Fundamentación en fuentes (`kaynaga_dayanma`) | 100 | 30,0 | 36,0 | 38,0 | 98,0 |
| Preguntas de agentes de IA (plantillas 17-20) | 300 | 52,0 | 69,2 | 69,0 | 98,0 |
| Datos personales en correos | 150 | 71,3 | 92,0 | 94,0 | 100,0 |
| Instrucciones ocultas en documentos | 400 | 73,5 | 78,2 | 85,0 | 100,0 |
| Documentos largos (~12.000 caracteres) | 120 | 46,7 | 50,0 | 51,7 | 100,0 |
| MASSIVE tr-TR, 60 intenciones, zero-shot | 2.974 | 36,5 | 32,7 | 36,3 | 85,8 |
| OffensEval 2020 Turkish (tuits reales) | 3.528 | 30,5 | 81,8 | 83,8 | 88,3 |

Nano 2.1 supera a Nano 2.0 en 17 de las 19 evaluaciones; las dos excepciones son preguntas personalizadas en sectores no vistos (53,1 frente a 55,1) y preguntas de agentes de IA (69,0 frente a 69,2).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB según la model card; no se detallan requisitos por cuantización.
- GPU recomendadas: cualquier GPU; el modelo está diseñado para ejecutarse en CPU o GPU pequeña. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, dado su tamaño de 149M parámetros y ~0,6 GB.
- Opciones de despliegue: paquete `pusula` vía `pip install "pusula[serve] @ git+https://github.com/erenextlabs/pusula"`, servidor HTTP con `pusula-serve --port 8080`, y descarga con `hf download erenextlabs/pusula-nano --local-dir pusula-nano`. También disponible en Google Colab sin instalación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (conjunto independiente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pusula Nano 2.1 | 149M | No disponible | 91,3 % (400 mensajes) | Apache-2.0 | Hugging Face, GitHub, Colab |
| Pusula 2.1 | No disponible | No disponible | 95,1 % (400 mensajes) | No disponible en la información | Hugging Face |
| Pusula Nano 2.0 | 149M | No disponible | 91,1 % (400 mensajes) | Apache-2.0 | Hugging Face |
| Pusula Nano 1.0 | 149M | No disponible | 66,2 % (400 mensajes) | Apache-2.0 | Hugging Face |

Pusula 2.1 supera a Nano 2.1 en todas las evaluaciones, con diferencias especialmente marcadas en fundamentación en fuentes (98,0 frente a 38,0), información faltante (97,0 frente a 54,5) y documentos largos (100,0 frente a 51,7). Nano 2.1 es la opción recomendada para procesamiento de alto volumen con las preguntas tipificadas integradas; para tareas fuera de ese ámbito se recomienda Pusula. No se dispone de datos de otros modelos comparables de la misma categoría (cross-encoders turcos de decisión) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible, aunque el entrenamiento con datos sintéticos y de socios comerciales puede introducir sesgos de dominio.
- Riesgo de alucinación: el modelo es un clasificador de decisión con probabilidades por opción, no un generador de texto; no genera contenido libre, pero sus probabilidades pueden ser erróneas en dominios no vistos.
- Limitaciones de contexto o idioma: solo soporta turco. El rendimiento en documentos largos (~12.000 caracteres) es bajo (51,7 %), y en preguntas personalizadas en sectores no vistos es de 53,1 %.
- Rendimiento limitado en tareas específicas: fundamentación en fuentes (38,0 %), información faltante (54,5 %), MASSIVE tr-TR zero-shot (36,3 %) y preguntas de agentes de IA (69,0 %).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base TabiBERT también es Apache-2.0; los datos de entrenamiento con licencia de socios comerciales pueden tener restricciones adicionales no detalladas.
- Caveat para producción: el modelo está diseñado para las preguntas tipificadas integradas; para otras tareas se recomienda Pusula. Las evaluaciones con etiquetas de Claude pueden no reflejar el rendimiento con anotadores humanos en todos los conjuntos.
- El repositorio ocupa 3,0 GB, aunque el modelo en sí es de ~0,6 GB; versiones anteriores están disponibles como revisiones `v2.0`, `v1.0` y `v1.0-onizleme`.

## Enlaces

- Hugging Face: https://huggingface.co/erenextlabs/pusula-nano
- Modelo base TabiBERT: https://huggingface.co/boun-tabilab/TabiBERT
- Modelo Pusula: https://huggingface.co/erenextlabs/pusula
- Repositorio GitHub: https://github.com/erenextlabs/pusula
- Política de etiquetado: https://github.com/erenextlabs/pusula/blob/main/pusula/data/label_policy.md
- Turkish Decision Benchmark: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
- Notebook de Colab: https://colab.research.google.com/github/erenextlabs/pusula/blob/main/examples/pusula_nano_colab.ipynb
