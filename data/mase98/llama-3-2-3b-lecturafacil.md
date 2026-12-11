# MASE98/Llama-3.2-3B-LecturaFacil

## Resumen

Llama-3.2-3B-LecturaFacil es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct desarrollado por Marco Sanchez Escudero, del grupo HULAT de la Universidad Carlos III de Madrid, en el marco de la microcredencial «Mas alla de ChatGPT» (UC3M, 2026). Su proposito es adaptar textos informativos en espanol a Lectura Facil, siguiendo las pautas de la norma UNE 153101 EX, que regula la adaptacion de textos para personas con dificultades de comprension lectora.

Tecnicamente se trata de un ajuste supervisado (SFT) con LoRA sobre el corpus de la subtarea 2 de CLEARS @ IberLEF 2025, con el adaptador ya fusionado en los pesos finales. El modelo conserva la arquitectura decoder-only de Llama 3.2 con 3.212.749.824 parametros (aproximadamente 3.200 millones) y esta especializado exclusivamente en espanol (es-ES).

Su relevancia actual radica en que aborda una tarea de accesibilidad cognitiva con un modelo pequeno (3B) desplegable en hardware modesto (el entrenamiento se realizo en una unica NVIDIA L4 de 24 GB), lo que lo hace accesible para administraciones publicas y entidades sociales que necesitan generar borradores de Lectura Facil sin infraestructura de gran escala. No obstante, el autor insiste en que el modelo produce unicamente un primer borrador que requiere revision humana y validacion con personas usuarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (repo separado); el repo principal en safetensors (bfloat16) |
| Idiomas soportados | Espanol (es-ES) |
| Licencia | Llama 3.2 Community License (heredada del modelo base) |
| Formato de pesos | safetensors (repo principal); GGUF (repo MASE98/Llama-3.2-3B-LecturaFacil-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.200 millones de parametros. Sobre esa base se aplico un ajuste supervisado (SFT) con LoRA, utilizando la libreria TRL, y el adaptador resultante se fusiono en los pesos finales, de modo que el repositorio contiene un modelo completo y no un adaptador separado. El entrenamiento se ejecuto en una unica GPU NVIDIA L4 de 24 GB, con emisiones estimadas de 40 kg de CO2 equivalente segun CodeCarbon, en Madrid, Espana.

Los datos de entrenamiento provienen del corpus de la subtarea 2 de CLEARS @ IberLEF 2025, compuesto por noticias municipales de la provincia de Alicante (deportes, cultura, ocio y fiestas) junto con sus adaptaciones a Lectura Facil. Las adaptaciones del corpus tienen aproximadamente el 45 % de la longitud del original, de modo que el modelo aprende implicitamente a resumir ademas de simplificar. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion destacable, el modelo aprende recursos propios de la Lectura Facil que el modelo base no produce, como el glosario final de «Palabras dificiles».

## Capacidades

- Generacion de texto en espanol orientada a la simplificacion y adaptacion a Lectura Facil.
- Aplicacion de pautas de la norma UNE 153101 EX: frases cortas, una idea por frase, voz activa, orden sujeto-verbo-complementos, evitacion de negaciones, metaforas, abreviaturas, numeros romanos y porcentajes.
- Generacion de glosarios de palabras dificiles al final del texto adaptado.
- Reduccion de longitud (resumen implicito) hasta aproximadamente el 45 % del original en el dominio de entrenamiento.
- Formato conversacional (chat template de Llama 3.2 Instruct) con soporte de mensajes de sistema para inyectar las pautas de adaptacion.
- No dispone de capacidades de vision, audio ni tool calling documentadas.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al espanol; el autor declara explicitamente que otros idiomas quedan fuera de alcance.

## Casos de uso

- Adaptacion de noticias municipales: el modelo genera un borrador en Lectura Facil de comunicados y notas de prensa de ayuntamientos, que despues revisa un adaptador profesional. Es su dominio de entrenamiento directo (noticias de la provincia de Alicante) y donde ofrece mejor rendimiento.
- Avisos y comunicaciones de servicios publicos: conversion de ordenanzas, avisos de tasas o comunicaciones administrativas en textos comprensibles para personas con discapacidad intelectual, siempre con revision humana posterior.
- Generacion de glosarios accesibles: el modelo produce listas de «Palabras dificiles» al final del texto, utiles para entidades que publican materiales divulgativos y necesitan explicar terminos tecnicos.
- Prototipado en entidades sociales: asociaciones y fundaciones pueden desplegar el modelo en local con la version GGUF Q4_K_M en hardware de consumo para generar borradores que luego valida un grupo de personas usuarias.
- Investigacion en simplificacion de textos: como punto de partida o baseline para experimentos academicos en PLN sobre Lectura Facil en espanol, dado que es un ajuste reproducible sobre un corpus publico de IberLEF.
- Formacion de adaptadores: el modelo sirve como ejemplo practico de pipeline SFT con LoRA y TRL sobre Llama 3.2, util en contextos docentes y de microcredenciales.
- Preprocesado editorial: generacion de una primera version simplificada que un editor humano pule, reduciendo el tiempo inicial de adaptacion en redacciones de boletines municipales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones internas y sobre el conjunto MER-TRANS, pero no proporciona cifras de metricas como SARI, MMLU, HumanEval o GSM8K. Se indica unicamente que en MER-TRANS las 33 entradas de 10 palabras o menos se alargaron mas del triple respecto al original, y que en textos de dominios distintos a CLEARS el rendimiento es menor.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 8-10 GB.
- VRAM estimada con GGUF Q8_0: aproximadamente 3,5 GB.
- VRAM estimada con GGUF Q4_K_M: aproximadamente 2 GB.
- GPU recomendadas: NVIDIA L4 (24 GB, usada en entrenamiento), A100, H100 para despliegues de mayor throughput; RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16, y en tarjetas con 4 GB o mas usando GGUF Q4_K_M.
- Opciones de despliegue: transformers (referencia de la model card), llama.cpp y Ollama mediante los GGUF del repo MASE98/Llama-3.2-3B-LecturaFacil-GGUF, vLLM y TGI (el modelo incluye el tag text-generation-inference y endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-LecturaFacil | 3.212.749.824 | no disponible | Lectura Facil en espanol (UNE 153101 EX) | Llama 3.2 Community License | Hugging Face (repo principal y GGUF) |
| meta-llama/Llama-3.2-3B-Instruct | 3.200 M aprox. | 128.000 tokens (segun ficha oficial del modelo base) | Instrucciones generales multilingue | Llama 3.2 Community License | Hugging Face |
| Modelos de simplificacion CLEARS @ IberLEF 2025 | no disponible | no disponible | Simplificacion de textos en espanol | variable | participantes del shared task |

La comparacion con otros sistemas especificos de Lectura Facil en espanol no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia principal es la especializacion en la tarea y el dominio, a costa de perder capacidades generales y multilingues.

## Limitaciones y advertencias

- Resume ademas de simplificar: las adaptaciones del corpus tienen aproximadamente el 45 % de la longitud del original, por lo que puede omitir informacion importante en textos donde cada dato cuenta.
- Dominio de entrenamiento estrecho: noticias municipales de la provincia de Alicante (deportes, cultura, ocio y fiestas); el rendimiento baja en otros ambitos.
- Riesgo de alucinacion: puede cambiar fechas, cifras o nombres, o anadir informacion ausente en el original.
- Inventa contenido con entradas muy cortas: entrenado con noticias de unas 400 palabras, si recibe un titulo o una frase de 3 palabras genera una noticia entera inventada. Ejemplo documentado: con la entrada «Calendario» produjo 94 palabras sobre los meses y los dias de la semana.
- Errores al copiar datos: fechas cambiadas («29 de junio» a «29 de julio») y nombres mal escritos («Queseda» por «Quesada», «Pabellenos»); parte podria deberse a la penalizacion por repeticion de 1,05 usada al generar.
- Hereda el ruido de CLEARS: algunas referencias del corpus no estan bien alineadas con su original o anaden datos, y el modelo puede imitar ese comportamiento.
- Las metricas automaticas (SARI, indices de legibilidad) no miden la comprension real ni sustituyen la validacion con lectores.
- No certifica el cumplimiento de la UNE 153101 EX: la norma exige validacion con un grupo de personas con discapacidad intelectual.
- Uso fuera de alcance: publicar sin revision humana, textos medicos, legales, financieros o de seguridad, y cualquier idioma distinto del espanol.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (incluida la denominacion «Built with Llama» y restricciones para entidades con mas de 700 millones de usuarios mensuales); revisar el texto completo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MASE98/Llama-3.2-3B-LecturaFacil
- Version GGUF: https://huggingface.co/MASE98/Llama-3.2-3B-LecturaFacil-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE.txt
- CLEARS @ IberLEF 2025: no disponible en la informacion proporcionada
- Grupo HULAT, Universidad Carlos III de Madrid: no disponible en la informacion proporcionada
- Norma UNE 153101 EX: no disponible en la informacion proporcionada
