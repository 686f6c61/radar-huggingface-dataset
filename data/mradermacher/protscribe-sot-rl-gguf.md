# mradermacher/ProtScribe-SoT-RL-GGUF

## Resumen

ProtScribe-SoT-RL es un modelo de lenguaje especializado en diseno de proteinas, desarrollado originalmente por Hanlard y distribuido en formato GGUF por mradermacher. El modelo combina una arquitectura transformer de aproximadamente 9.000 millones de parametros con tecnicas de razonamiento explicito (structure-of-thought y chain-of-thought) aplicadas al dominio de la biologia estructural. Su proposito es generar y razonar sobre secuencias y estructuras proteicas, una tarea de alto valor en ingenieria de proteinas y descubrimiento cientifico.

La relevancia de este modelo radica en su enfoque hibrido: integra las capacidades de un LLM general (los tags apuntan a una base tipo Qwen 3.5) con un modulo especializado en proteinas (dplm2) y un proceso de reinforcement learning (RL) que refina la cadena de razonamiento estructural. Esto lo situa en la interseccion entre los modelos de lenguaje convencionales y los modelos cientificos de dominio especifico.

Esta ficha cubre la version cuantizada en GGUF, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, con tamanos que van desde 4,1 GB (Q2_K) hasta 18,2 GB (f16). La licencia Apache 2.0 facilita su uso comercial, aunque el rendimiento real en tareas de diseno proteico no esta documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base tipo Qwen 3.5 segun tags) con modulo de proteinas dplm2 y razonamiento structure-of-thought |
| Parametros totales | 9.019.339.264 (aprox. 9,02 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, ademas de mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de una base tipo Qwen 3.5 (segun los tags de la model card) e incorpora un componente especializado en proteinas identificado como dplm2, junto con un esquema de razonamiento denominado structure-of-thought. El sufijo RL del nombre sugiere un ajuste mediante reinforcement learning orientado a mejorar la calidad de las cadenas de razonamiento estructural. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO de forma explicita.

El proceso de cuantizacion realizado por mradermacher es estatico (no imatrix), con versiones ponderadas/imatrix disponibles en un repositorio separado (ProtScribe-SoT-RL-i1-GGUF). Se incluyen archivos mmproj, lo que indica soporte multimodal en el pipeline de llama.cpp, presumiblemente para entrada de estructuras proteicas junto al texto.

## Capacidades

- Generacion y razonamiento sobre secuencias de proteinas y estructuras proteicas.
- Razonamiento explicito mediante chain-of-thought y structure-of-thought (etiquetas think).
- Diseno de proteinas y tareas de ingenieria de proteinas.
- Descubrimiento cientifico asistido (scientific-discovery segun tags).
- Procesamiento multimodal a traves de los archivos mmproj (entrada no textual, presumiblemente estructural).
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Diseno de proteinas de novo: el modelo puede proponer secuencias candidatas a partir de especificaciones funcionales o estructurales, apoyandose en su modulo dplm2 y en el razonamiento structure-of-thought para justificar las elecciones de residuos.
- Ingenieria de proteinas existentes: dado que el modelo razona sobre estructuras, se puede emplear para sugerir mutaciones dirigidas que mejoren estabilidad o actividad, documentando el razonamiento paso a paso.
- Analisis de estructura-funcion: usar el modelo para explicar relaciones entre motivos estructurales y funcion biologica en un contexto de investigacion.
- Asistente de laboratorio en biologa computacional: integrado en un pipeline de Python, el modelo puede interpretar resultados de predicciones estructurales y proponer siguientes experimentos.
- Docencia y formacion en biologia estructural: el modo de razonamiento explicito permite generar explicaciones detalladas de por que una secuencia adopta un plegamiento concreto.
- Prototipado rapido en hardware de consumo: con cuantizaciones Q4_K_M (5,8 GB) el modelo cabe en GPUs de gama media, lo que permite iterar localmente sin depender de la nube.
- Investigacion reproducible: al ser Apache 2.0 y estar disponible en GGUF, se puede desplegar en entornos aislados con llama.cpp para experimentos que requieran confidencialidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB (Q2_K), 5,5-5,8 GB (Q4_K_S / Q4_K_M), 6,7 GB (Q5_K_M), 9,7 GB (Q8_0) y 18,2 GB (f16), sin contar el overhead de contexto y los archivos mmproj (0,7-1,0 GB adicionales si se usa entrada multimodal).
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4-Q5; RTX 4090 (24 GB) para Q8_0 o f16; A100/H100 para despliegues de mayor throughput o f16 con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y en 12 GB o mas para Q6_K/Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base (transformers) puede servirse con vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ProtScribe-SoT-RL (este) | ~9,02 B | no disponible | Apache 2.0 | GGUF, transformers | Especializado en proteinas con razonamiento estructural |
| Modelos base tipo Qwen 3.5 | no disponible | no disponible | no disponible | transformers | Base generica del LLM subyacente, sin especializacion proteica |
| dplm2 | no disponible | no disponible | no disponible | no disponible | Componente de proteinas citado en los tags, sin ficha comparativa disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta orientado al ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de diseno proteico es incierto y debe validarse experimentalmente.
- Riesgo de alucinacion: como LLM generativo, puede producir secuencias o justificaciones estructurales plausibles pero incorrectas; toda salida debe validarse con herramientas de prediccion estructural y experimentos de laboratorio.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para uso cientifico se recomienda Q5_K_M o superior.
- El modelo base proviene de un autor (Hanlard) con poca trazabilidad publica; conviene revisar la model card original antes de uso en produccion.
- Aunque la licencia es Apache 2.0, el uso comercial en aplicaciones biotecnologicas puede estar sujeto a regulaciones adicionales (por ejemplo, aprobaciones regulatorias de proteinas terapeuticas).
- No se documenta el soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ProtScribe-SoT-RL-GGUF
- Modelo base: https://huggingface.co/Hanlard/ProtScribe-SoT-RL
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/ProtScribe-SoT-RL-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#ProtScribe-SoT-RL-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
