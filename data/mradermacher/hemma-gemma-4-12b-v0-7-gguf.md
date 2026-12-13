# mradermacher/hemma-gemma-4-12b-v0.7-GGUF

## Resumen

hemma-gemma-4-12b-v0.7 es un modelo de lenguaje de aproximadamente 11.900 millones de parametros desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y afinado especificamente para el idioma sueco. Parte de la familia Gemma de Google y ha sido ajustado mediante tecnicas de aprendizaje por refuerzo (GRPO y RLVR) para mejorar su comportamiento en tareas de razonamiento y generacion en sueco, con especial enfasis en datos abiertos suecos como los del SCB (Statistiska centralbyran) y Kolada.

Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y otras herramientas compatibles. El repositorio incluye un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta Q8_0), ademas de archivos mmproj para funcionalidad multimodal, lo que sugiere que el modelo base incorpora capacidad de vision.

El modelo es relevante para la comunidad de PLN nordica porque aborda la escasez de modelos de gran tamano bien alineados para el sueco, un idioma con relativamente pocos recursos en comparacion con el ingles. Su licencia Gemma impone restricciones de uso que conviene revisar antes de un despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma, detalles no disponibles) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (original en safetensors) |

## Arquitectura y entrenamiento

El modelo base es naiss-se/hemma-gemma-4-12b-v0.7, una derivacion de la familia Gemma de Google con aproximadamente 11.900 millones de parametros. Segun las etiquetas de la model card, el ajuste se ha realizado mediante GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), tecnicas de aprendizaje por refuerzo que buscan mejorar el razonamiento y la fidelidad de las respuestas. El entrenamiento incorpora datos abiertos suecos, con mencion explicita a fuentes como Kolada (base de datos de indicadores municipales) y SCB (estadisticas oficiales de Suecia), y se evalua con EuroEval, el marco de referencia para benchmarks en lenguas europeas.

La presencia de archivos mmproj en las cuantizaciones indica que el modelo base incluye un componente multimodal (probablemente vision), aunque la model card no detalla la arquitectura exacta del encoder ni la composicion completa del dataset de entrenamiento. No se especifican el numero de tokens de entrenamiento ni los detalles del proceso de alineacion mas alla de las etiquetas GRPO y RLVR.

## Capacidades

- Generacion de texto en sueco e ingles con enfasis en calidad linguistica para el sueco.
- Razonamiento de multiples pasos, reforzado mediante GRPO y RLVR.
- Capacidad multimodal: los archivos mmproj adjuntos permiten procesar imagenes junto con texto (segun la estructura del repositorio).
- Manejo de datos estadisticos y de dominio publico sueco (SCB, Kolada) gracias al entrenamiento especifico.
- Conversacion multi-turno (etiqueta conversational en Hugging Face).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al ciudadano en sueco: el modelo puede gestionar consultas sobre estadisticas oficiales y datos municipales, aprovechando su entrenamiento con fuentes del SCB y Kolada para responder con terminologia y referencias correctas.
- Analisis de datos publicos suecos: integrado en pipelines que ingestan indicadores de Kolada o SCB, el modelo puede resumir series de datos, redactar informes y explicar tendencias en sueco natural.
- Generacion de contenido editorial en sueco: redaccion de articulos, notas de prensa y documentacion tecnica con calidad linguistica nativa, un nicho poco cubierto por modelos multilingues genericos.
- Asistente de investigacion para PLN nordica: util como modelo de referencia en experimentos de EuroEval y para comparar tecnicas de RLHF/RLVR en lenguas de bajos recursos.
- Traduccion asistida sueco-ingles: aunque no es su funcion principal, su bilinguismo declarado permite tareas de traduccion y postedicion en entornos profesionales.
- Procesamiento de documentos con imagenes: gracias al componente mmproj, puede extraer y describir informacion de graficos, tablas escaneadas o capturas relacionadas con estadisticas.
- Despliegue en local para prototipado: las cuantizaciones Q4_K_M (7,5 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo para pruebas de concepto sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona EuroEval como marco de evaluacion, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de las tareas de EuroEval.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del archivo GGUF y overhead de contexto):
  - Q2_K (4,9 GB): unos 6-7 GB de VRAM.
  - Q4_K_M (7,5 GB): unos 9-10 GB de VRAM.
  - Q5_K_M (8,6 GB): unos 10-11 GB de VRAM.
  - Q6_K (9,9 GB): unos 12-13 GB de VRAM.
  - Q8_0 (12,8 GB): unos 15-16 GB de VRAM.
  - mmproj (0,2-0,3 GB adicionales) para funcionalidad multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q5_K_M o Q6_K; RTX 4060 Ti 16 GB o RTX 3080 12 GB para Q4_K_M; A100/H100 para despliegues de produccion con alta concurrencia.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 8 GB (con contexto reducido) hasta Q8_0 en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo original en safetensors, vLLM o TGI (no confirmado en la informacion).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.7 (este) | 11,9 B | no disponible | sv, en | gemma | GGUF, safetensors |
| Gemma 2 9B (Google) | 9 B | 8.192 tokens | multilingue | gemma | safetensors, GGUF |
| Gemma 3 12B (Google) | 12 B | 128.000 tokens | multilingue | gemma | safetensors, GGUF |
| EuroLLM 9B (Unbabel) | 9 B | no disponible | 24 lenguas europeas | apache-2.0 | safetensors, GGUF |

La comparativa con Gemma 3 12B es la mas directa por tamano y linaje, aunque hemma esta especializado en sueco y no se dispone de datos de contexto ni benchmarks para comparar rendimiento de forma objetiva. EuroLLM 9B es la alternativa europea de licencia mas permisiva (Apache 2.0), lo que puede ser decisivo para uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos oficiales suecos, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: presente como en cualquier LLM, especialmente en consultas sobre estadisticas o cifras concretas; conviene verificar datos numericos contra la fuente original.
- Limitaciones de idioma: el soporte se declara unicamente para sueco e ingles; el rendimiento en castellano u otras lenguas no esta garantizado.
- Restricciones de licencia: la licencia Gemma de Google impone condiciones de uso (incluida una politica de uso aceptable y obligaciones de atribucion); es necesario revisar los terminos antes de un despliegue comercial.
- La model card de esta version cuantizada es generada automaticamente por mradermacher y no incluye informacion detallada sobre contexto, alineacion o evaluacion; para datos completos hay que consultar el modelo base.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre el proceso de seguridad, filtros de contenido ni evaluaciones de robustez.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.7-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.7-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#hemma-gemma-4-12b-v0.7-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- NAISS: https://www.naiss.se/
