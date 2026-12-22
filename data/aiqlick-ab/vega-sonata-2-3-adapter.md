# aiqlick-ab/vega-sonata-2.3-adapter

## Resumen

Vega Sonata 2.3 Adapter es un adaptador LoRA publicado por aiqlick-ab que convierte el modelo base vega-sonata-2.2 en la versión 2.3, orientada a tareas de recursos humanos y reclutamiento en sueco e inglés. Se distribuye como repositorio PEFT de 0,7 GB y requiere cargar primero el modelo base para aplicar el adaptador, o bien usar la build fusionada de 4 bits vega-sonata-2.3-awq. La familia deriva de Qwen3.5 (Apache-2.0), y el adaptador se entrenó con 127 pasos de optimización GRPO sobre 4 GPU H100.

La relevancia de esta ficha es limitada: el propio autor la marca como "archive release", una versión antigua publicada solo como referencia, y recomienda usar vega-symphony-3.0 o vega-sonata-2.6-awq para trabajo nuevo. Además, los resultados internos reportados muestran un retroceso en ranking de candidatos (de 81,3 a 72,0 y de 82,7 a 74,7) y una caída leve del índice HR de seis carriles (de 72,98 a 71,18), sin cambio claro en el resto de métricas.

El adaptador tiene rango 64 y alpha 128, y el entrenamiento se detuvo por un falso positivo de un mecanismo de guarda contra colapso de recompensa. Se trata, por tanto, de un artefacto de investigación con fines de trazabilidad más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer; modelo base derivado de Qwen3.5 |
| Parametros totales | No disponible (adaptador LoRA de rango 64; tamaño de repo 0,7 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (respuestas de entrenamiento de hasta 16.384 tokens) |
| Tipos de cuantizacion | Adaptador en safetensors; build fusionada AWQ de 4 bits disponible (vega-sonata-2.3-awq) |
| Idiomas soportados | Sueco (sv) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128 que se aplica sobre el modelo base vega-sonata-2.2, cuya arquitectura subyacente es un transformer derivado de Qwen3.5 con licencia Apache-2.0. El entrenamiento consistió en 127 pasos de optimización con GRPO sobre 4 GPU H100, con 16 prompts de 4 respuestas por paso, tasa de aprendizaje de 2e-5 y respuestas de hasta 16.384 tokens. La ejecución se detuvo por un falso positivo del mecanismo de guarda contra colapso de recompensa.

El sistema de recompensa combinaba un programa que calificaba la mayoría de las respuestas con un modelo juez separado (Qwen4-35B-A3B-FP8) para las respuestas de habilidades de entrevista. Los datos de entrenamiento no se publican: proceden de documentos suecos e ingleses del ámbito de reclutamiento (CV sintéticos, anuncios de empleo y documentos de RR. HH. generados para el proyecto, datasets de licencia abierta como JobTech Sweden CC0, Djinni MIT, resume-atlas MIT, Resume-Dataset Apache-2.0, EMSCAD CC0, ESCO y TechWolf CC BY 4.0, además de CV y anuncios reales de la plataforma AIQLick). Parte de las etiquetas fueron escritas por modelos de pesos abiertos (Qwen3.8-27B, gpt-oss-120b, DeepSeek, Inkling-2-Mini) y 70 filas por un modelo Claude.

## Capacidades

- Generación de texto en sueco e inglés orientada a documentos de RR. HH.: CV, anuncios de empleo, correos y documentación de reclutamiento.
- Razonamiento y evaluación de respuestas en contextos de entrevista y habilidades profesionales.
- Parseo y estructuración de información de CV y anuncios.
- Ranking de candidatos (aunque los resultados reportados empeoran respecto a 2.2).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a sueco e inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Clasificación y extracción de datos de CV: el adaptador puede estructurar nombres de puesto, fechas, habilidades y experiencia a partir de CV en sueco o inglés, aprovechando que el entrenamiento incluyó datasets de parseo de currículums.
- Redacción asistida de anuncios de empleo: generación de descripciones de puesto coherentes con el estilo de los anuncios suecos del dataset JobTech, con revisión humana obligatoria.
- Evaluación de respuestas de entrevista: dado que el entrenamiento incluyó un juez específico para habilidades de entrevista, el adaptador puede puntuar respuestas abiertas en un flujo de selección, siempre con supervisión humana.
- Extracción de requisitos de ofertas de empleo: identificación de habilidades y requisitos en anuncios para alimentar sistemas de matching, con validación posterior contra el texto fuente.
- Soporte a reclutadores en consultas documentales: resumen y respuesta sobre correos y documentos de RR. HH. en sueco, con contexto de hasta 16.384 tokens en entrenamiento.
- Prototipado de pipelines de selección en investigación: útil como punto de partida para experimentos de RL aplicados a RR. HH., no para decisiones automatizadas de empleo.
- Trazabilidad y reproducibilidad de la familia Vega Sonata: al ser un release de archivo, sirve para reproducir los resultados intermedios de la línea 2.x.

## Benchmarks y rendimiento

Evaluación interna del autor frente a vega-sonata-2.2 (50 partes, 8.308 casos, bootstrap emparejado):

| Metrica | vega-sonata-2.2 | vega-sonata-2.3 | Observacion |
|---|---|---|---|
| Partes claramente superiores | — | 22 de 50 | Frente a 2.2 |
| Partes claramente inferiores | — | 2 de 50 | Frente a 2.2 |
| Partes sin diferencia clara | — | 26 de 50 | Frente a 2.2 |
| Ranking de candidatos (par 1) | 81,3 | 72,0 | Empeora |
| Ranking de candidatos (par 2) | 82,7 | 74,7 | Empeora |
| Indice HR de seis carriles | 72,98 | 71,18 | Sin cambio claro |
| IFBench | 0,4522 | 0,4622 | Mejora leve |
| IFEval | No medido | No medido | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador pesa 0,7 GB; el modelo base debe cargarse aparte. La build AWQ de 4 bits reduce el requisito del base.
- GPU recomendadas: el entrenamiento se realizó en 4x H100. Para inferencia del adaptador, cualquier GPU capaz de cargar el modelo base (el tamaño exacto del base no se indica en la información disponible).
- Cabe en GPU de consumo: no disponible; depende del modelo base vega-sonata-2.2.
- Opciones de despliegue: PEFT (carga del base más adaptador) o la build fusionada AWQ vega-sonata-2.3-awq. No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Estado |
|---|---|---|---|---|
| vega-sonata-2.3-adapter | Adaptador LoRA (rango 64) sobre 2.2 | sv, en | Apache-2.0 | Release de archivo |
| vega-sonata-2.2 | Modelo base de la familia | sv, en | Apache-2.0 | Versión anterior |
| vega-sonata-2.6-awq | Modelo 4-bit, último 2.x | sv, en | Apache-2.0 | Recomendado para trabajo nuevo |
| vega-symphony-3.0 | Modelo actual de la familia | No disponible | No disponible | Recomendado para trabajo nuevo |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Release de archivo: el autor recomienda no usar esta versión para trabajo nuevo; sugiere vega-symphony-3.0 o vega-sonata-2.6-awq.
- Regresión en ranking de candidatos: las métricas internas caen de 81,3 a 72,0 y de 82,7 a 74,7 respecto a 2.2.
- Ámbito de alto riesgo bajo el Reglamento Europeo de IA (empleo): el modelo es un componente, no un decisor; no debe usarse para clasificar, rechazar o puntuar personas sin supervisión humana y registro de decisiones.
- Sin evaluación de equidad demográfica: el modelo refleja el lenguaje, el formato y los estereotipos de los CV, anuncios y salidas de modelos docentes presentes en el entrenamiento.
- Alucinación: puede afirmar hechos ausentes en la entrada; validar siempre contra la fuente.
- Inyección de prompts: los textos de CV, correos y anuncios son de terceros y pueden contener instrucciones; no permitir acciones automáticas sin validación y aprobación.
- Privacidad: los datos de entrenamiento no se publican y pueden contener datos personales reales (nombres, correos, teléfonos). El propio modelo no ha sido sometido a pruebas de extracción de datos de entrenamiento; su hermano menor Vega Base 2.1 (0,8B) sí, con memorización parcial de correos y números de teléfono. No usar el modelo para intentar recuperar datos personales.
- Restricciones de licencia derivadas de modelos docentes: la licencia de Inkling-2-Mini incluye una política de uso aceptable sobre decisiones automatizadas de empleo; revisar los términos aplicables.
- Idiomas: solo sueco e inglés.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/aiqlick-ab/vega-sonata-2.3-adapter
- Modelo base: https://huggingface.co/aiqlick-ab/vega-sonata-2.2
- Build fusionada AWQ: https://huggingface.co/aiqlick-ab/vega-sonata-2.3-awq
- Modelo actual recomendado: https://huggingface.co/aiqlick-ab/vega-symphony-3.0
- Última release 2.x recomendada: https://huggingface.co/aiqlick-ab/vega-sonata-2.6-awq
- Release 2.5: https://huggingface.co/aiqlick-ab/vega-sonata-2.5-nvfp4
- Release 2.4: https://huggingface.co/aiqlick-ab/vega-sonata-2.4 y https://huggingface.co/aiqlick-ab/vega-sonata-2.4-awq
- Release 2.2 AWQ: https://huggingface.co/aiqlick-ab/vega-sonata-2.2-awq
- Release 2.1: https://huggingface.co/aiqlick-ab/vega-sonata-2.1 y https://huggingface.co/aiqlick-ab/vega-sonata-2.1-awq
- Release 2.0: https://huggingface.co/aiqlick-ab/vega-sonata-2.0 y https://huggingface.co/aiqlick-ab/vega-sonata-2.0-awq
