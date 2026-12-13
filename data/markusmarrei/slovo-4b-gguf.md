# MarkusMarrei/slovo-4b-GGUF

## Resumen

Slovo-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo Slovo-4B, desarrollado por MarkusMarrei. Se trata de un modelo de generacion de texto de aproximadamente 4.022 millones de parametros, especializado en 46 lenguas indigenas, regionales y minoritarias de la Federacion Rusa (Caucaso, Siberia, Volga-Ural y Extremo Oriente), ademas de ruso e ingles como lenguas ancla. El repositorio ofrece dos cuantizaciones oficiales, Q4_K_M y Q8_0, generadas con las herramientas de llama.cpp a partir de los pesos consolidados en FP16 del modelo base.

La relevancia de este lanzamiento radica en su enfoque: la mayoria de los modelos multilingues de gran escala cubren lenguas de altos recursos y dejan fuera idiomas como el tatar, el checheno, el chuvasio, el yakuto o el udmurto. Slovo-4B se posiciona como una alternativa ligera y desplegable localmente para tareas de generacion y traduccion en estas lenguas, con un tamano que permite inferencia en portatiles y equipos de consumo sin GPU dedicada.

El paquete GGUF anade valor practico al permitir ejecucion en llama.cpp, Ollama, LM Studio y Jan, con plantilla de chat ChatML y contexto de hasta 4096 tokens. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en productos comerciales, siempre que se respeten las condiciones de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de la familia Qwen3, segun la nomenclatura de los archivos) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens (recomendado en la model card) |
| Tipos de cuantizacion | Q4_K_M (2,33 GB) y Q8_0 (3,99 GB) |
| Idiomas soportados | 46 lenguas: ru, tt, ba, cv, sah, ce, inh, av, lez, dar, lbe, tab, kum, krc, nog, kbd, ady, abq, os, tyv, bxr, xal, alt, kjh, chm, myv, mdf, udm, kpv, koi, krl, vep, yrk, eve, evn, gld, ckl, kpy, itl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3), compatible con llama.cpp, Ollama, LM Studio y Jan |

## Arquitectura y entrenamiento

La model card identifica los archivos como `slovo-qwen3-4b-v3`, lo que sugiere que el modelo base parte de una arquitectura transformer decoder-only de la familia Qwen3 con aproximadamente 4.000 millones de parametros. No se detalla en la informacion disponible la composicion exacta del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron fases de RLHF, DPO u otros ajustes de alineamiento. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal.

Lo que si documenta el autor es el proceso de cuantizacion: las dos variantes GGUF se generaron directamente desde los pesos consolidados en FP16 mediante las herramientas modernas de llama.cpp. La variante Q8_0 se presenta como referencia de calidad practicamente identica al modelo original, mientras que Q4_K_M se ofrece como opcion por defecto para equilibrar velocidad, huella de memoria y fidelidad linguistica. El modelo emplea plantilla de chat ChatML y recomienda temperaturas bajas (0,2-0,5) y penalizacion por repeticion de 1,10-1,15 para evitar la repeticion de sufijos en lenguas aglutinantes.

## Capacidades

- Generacion de texto conversacional en ruso, ingles y 44 lenguas indigenas y regionales de Rusia.
- Traduccion y generacion multilingue entre las lenguas cubiertas, con enfasis en fidelidad morfologica.
- Razonamiento basico y respuesta a instrucciones en formato ChatML.
- Soporte de conversaciones multi-turno dentro de una ventana de 4096 tokens.
- Capacidad de generar refranes, saludos y textos breves en lenguas como tatar, chuvasio, checheno o yakuto, segun los ejemplos de la model card.
- Ejecucion local en CPU, GPU integrada o GPU dedicada mediante llama.cpp, Ollama, LM Studio, Jan y llama-cpp-python.
- Compatibilidad con servidores OpenAI-compatible a traves de `llama-server`.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentos administrativos y educativos a lenguas minoritarias de Rusia: el modelo puede traducir textos del ruso a tatar, chuvasio o udmurto y viceversa, aprovechando su especializacion en estas lenguas y su contexto de 4096 tokens para parrafos completos.
- Preservacion linguistica y digitalizacion: investigadores pueden generar corpus sinteticos o normalizar textos en lenguas con pocos recursos, ejecutando el modelo en local con Q4_K_M en un portatil.
- Asistentes conversacionales para comunidades indigenas: despliegue de un chatbot en Ollama con la plantilla ChatML para responder preguntas en la lengua local, sin depender de servicios en la nube.
- Educacion y aprendizaje de idiomas: generacion de ejercicios, saludos, refranes y explicaciones gramaticales en lenguas como el checheno, el avar o el buryato, con temperatura baja para mantener correccion gramatical.
- Investigacion linguistica comparada: analisis de morfologia aglutinante y evaluacion de calidad de traduccion entre las 46 lenguas cubiertas, usando la variante Q8_0 como referencia de alta fidelidad.
- Despliegue en entornos con hardware limitado: integracion en aplicaciones de escritorio o moviles mediante llama.cpp o LM Studio, donde Q4_K_M ocupa 2,33 GB y requiere unos 2,8 GB de RAM o VRAM libres.
- Prototipado de servicios OpenAI-compatible: levantar `llama-server` en el puerto 8080 para conectar el modelo a frameworks existentes que esperan una API compatible con OpenAI.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks comparando Q4_K_M, Q8_0 y el modelo base Qwen3-4B sobre subconjuntos de evaluacion, pero el contenido de esa tabla aparece truncado en la informacion proporcionada. No se dispone de las cifras numericas completas, por lo que no se presentan resultados concretos.

| Modelo / cuantizacion | Hold-out no visto | Notas |
|---|---|---|
| Q4_K_M | no disponible (tabla truncada) | Evaluado con llama-cpp-python en CPU |
| Q8_0 | no disponible (tabla truncada) | Referencia de calidad |
| Qwen3-4B base | no disponible (tabla truncada) | Comparativa de referencia |

Datos de velocidad documentados por el autor en AMD Ryzen 7 con Radeon 780M (graficos integrados, con offload a CPU):

| Cuantizacion | Velocidad | RAM/VRAM recomendada |
|---|---|---|
| Q4_K_M | 18-19 tokens/s | ~2,8 GB libres |
| Q8_0 | 14-16 tokens/s | ~4,5 GB libres |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,8 GB libres para Q4_K_M y 4,5 GB libres para Q8_0.
- GPU integradas: funciona en Radeon 780M e Intel Iris Xe, segun el autor.
- GPU dedicadas: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100; no se requieren GPU de datacenter.
- Consumer GPU: si, practicamente cualquier GPU de consumo moderna puede ejecutar ambas cuantizaciones.
- CPU: viable en CPU pura con llama.cpp, aunque con menor throughput.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan y llama-cpp-python.
- Latencia y throughput: 18-19 tokens/s con Q4_K_M y 14-16 tokens/s con Q8_0 en Ryzen 7 con Radeon 780M; no se documentan cifras para GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Slovo-4B-GGUF | ~4,02 B | 4096 | 46 lenguas de Rusia + en | Apache 2.0 | GGUF |
| Qwen3-4B | ~4 B | no disponible en la informacion | Multilingue general | no disponible en la informacion | safetensors, GGUF |
| Modelos multilingues generales de ~4 B (p. ej. Gemma, Llama) | ~4 B | variable | Lenguas de altos recursos | licencias propias | safetensors, GGUF |

La comparativa cuantitativa con alternativas no puede completarse porque la informacion proporcionada no incluye resultados de benchmarks cerrados ni especificaciones detalladas de los modelos competidores. La principal diferencia de Slovo-4B frente a modelos generalistas del mismo tamano es la cobertura explicita de 44 lenguas minoritarias de Rusia, ausentes en la mayoria de los modelos de ~4 B.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de sesgo; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a un modelo de 4 B, especialmente en lenguas con pocos datos de entrenamiento.
- Ventana de contexto limitada a 4096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- La calidad por lengua puede variar significativamente; las 46 lenguas no cuentan necesariamente con la misma cobertura en el entrenamiento.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines agenticos.
- La tabla de benchmarks aparece truncada en la informacion disponible, por lo que no se pueden verificar las afirmaciones de calidad del autor.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial a gran escala.
- El modelo esta orientado principalmente al ruso y a lenguas de la Federacion Rusa; su rendimiento en castellano no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MarkusMarrei/slovo-4b-GGUF
- Modelo base: https://huggingface.co/MarkusMarrei/slovo-4b
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, demos o repositorios adicionales.
