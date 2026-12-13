# DenizDius/Bilge-9B-Talimat-GGUF

## Resumen

Bilge-9B-Talimat-GGUF es la distribucion cuantizada en formato GGUF del modelo Bilge-9B-Talimat, un ajuste fino conversacional realizado por el desarrollador independiente Deniz (DenizDius) sobre Bilge-9B-base, el modelo base de 9.000 millones de parametros desarrollado por TUBITAK BILGEM (Turquia). El modelo esta pensado para generacion de texto conversacional en turco e ingles, con un enfasis claro en el idioma turco. Esta version GGUF es la que permite ejecutar el modelo en llama.cpp y en entornos de inferencia local sin necesidad de GPU de datacenter.

El modelo cuenta con 9.031.693.312 parametros reales (segun safetensors del modelo base) y se distribuye bajo la licencia comunitaria bilge-community-1.0. El repositorio incluye siete cuantizaciones distintas (desde Q8_0 hasta IQ4_XS) generadas con el metodo imatrix, lo que permite elegir el equilibrio entre calidad y consumo de memoria. Es relevante ahora porque democratiza el acceso a un modelo de tamano medio con buen rendimiento en tareas en turco, un idioma con relativamente poca cobertura en el ecosistema open source.

La model card incluye una evaluacion detallada del impacto de la cuantizacion sobre el rendimiento, con tablas de puntuaciones en benchmarks turcos (TurkishMMLU, INCLUDE-tr, Belebele-tr, ARC-TR, PIQA-TR, GSM8K-TR) y en ingles (GSM8K-EN, IFEval), ademas de perplexity y divergencia KL. Esta transparencia es poco habitual y facilita la decision de que cuantizacion usar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta en la informacion disponible) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Bilge-9B-base en la documentacion proporcionada. Se trata de un transformer de aproximadamente 9.000 millones de parametros, ajustado por DenizDius sobre el modelo base de TUBITAK BILGEM para darle un comportamiento conversacional (el sufijo "Talimat" hace referencia a instrucciones en turco). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta ficha es el proceso de cuantizacion: las siete variantes GGUF se generaron con el metodo imatrix sobre llama.cpp b13209, e incluyen una evaluacion empirica del impacto de cada nivel de cuantizacion sobre benchmarks, perplexity y divergencia KL. El tokenizador del modelo fue anadido a llama.cpp el 11 de diciembre de 2026 (PR #34408), por lo que se requiere llama.cpp b13209 o superior para cargar los pesos. El formato de chat es ChatML y la plantilla esta embebida en los archivos.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Razonamiento basico y respuesta a preguntas de conocimiento general (evaluado en TurkishMMLU e INCLUDE-tr).
- Razonamiento matematico de nivel escolar (GSM8K en turco e ingles).
- Comprension lectora y sentido comun (Belebele-tr, ARC-TR, PIQA-TR).
- Seguimiento de instrucciones (IFEval), con margen de mejora.
- Capacidad multilingue limitada a turco e ingles.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento explicito (thinking mode) ni etiquetas think en la model card.

## Casos de uso

- Asistente conversacional en turco: el modelo puede gestionar dialogos multi-turno en turco con un formato ChatML estandar, adecuado para chatbots de atencion al cliente orientados al mercado turco donde el soporte en ese idioma es escaso.
- Generacion de contenido editorial en turco: redaccion de articulos, resumenes y textos divulgativos, apoyandose en su rendimiento en comprension lectora (Belebele-tr ~75,8%) para tareas de sintesis.
- Tutoria educativa de matematicas: resolucion de problemas de aritmetica de nivel escolar en turco e ingles (GSM8K-TR ~59,6%, GSM8K-EN ~67,5%), util para plataformas de aprendizaje.
- Despliegue en local con llama.cpp: la cuantizacion Q4_K_M (5,53 GB) permite ejecutar el modelo en equipos de consumo con GPU de 8 GB o en CPU, lo que habilita prototipos y demos sin infraestructura cloud.
- Procesamiento de documentos en turco: clasificacion, extraccion y respuesta sobre textos en turco, aprovechando la ventana de contexto configurable (el ejemplo usa 8192 tokens).
- Servidor compatible con OpenAI: mediante `llama-server` con la flag `--jinja`, el modelo expone un endpoint `/v1/chat/completions` que se integra en aplicaciones existentes que ya consumen la API de OpenAI.
- Investigacion sobre cuantizacion: el repositorio sirve como caso de estudio reproducible del impacto de distintas cuantizaciones sobre benchmarks en un idioma de bajos recursos como el turco.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje de acierto, generacion codiciosa, llama.cpp b13209). La media es el promedio de los ocho tests listados.

| Test (preguntas) | BF16 | Q8_0 | Q6_K | Q5_K_M | Q5_K_S | Q4_K_M | Q4_K_S | IQ4_XS |
|---|---|---|---|---|---|---|---|---|
| TurkishMMLU (900) | 41,9 | 43,1 | 42,4 | 41,0 | 41,6 | 40,1 | 39,9 | 43,2 |
| INCLUDE-tr (548) | 56,0 | 56,2 | 56,0 | 56,0 | 55,8 | 55,7 | 55,1 | 56,8 |
| Belebele-tr (900) | 75,8 | 75,8 | 75,3 | 75,9 | 76,3 | 75,0 | 75,4 | 75,9 |
| ARC-TR (1172) | 73,1 | 73,3 | 73,0 | 73,5 | 73,5 | 70,6 | 70,7 | 72,3 |
| PIQA-TR (1838) | 71,9 | 71,9 | 71,5 | 72,6 | 72,0 | 70,2 | 69,6 | 70,4 |
| GSM8K-TR (1319) | 59,6 | 61,2 | 61,3 | 61,3 | 62,0 | 60,4 | 59,9 | 59,6 |
| GSM8K-EN (1319) | 67,5 | 67,2 | 66,9 | 67,4 | 67,6 | 66,4 | 66,7 | 65,5 |
| IFEval (541) | 48,6 | 47,3 | 46,8 | 49,9 | 47,3 | 45,7 | 47,3 | 46,8 |
| **Media** | **61,8** | **62,0** | **61,7** | **62,2** | **62,0** | **60,5** | **60,6** | **61,3** |
| Bucle de repeticion, % (81 prompts, menor es mejor) | 1,2 | 0,0 | 0,0 | 0,0 | 0,0 | 1,2 | 0,0 | 0,0 |

Perplexity y divergencia KL (textos de Wikipedia):

| Archivo | PPL (TR) | PPL (EN) | KLD (TR) | KLD (EN) | Misma primera prediccion (TR) |
|---|---|---|---|---|---|
| BF16 | 15,49 | 11,03 | - | - | - |
| Q8_0 | 15,52 | 11,05 | 0,0018 | 0,0015 | 97,1% |
| Q6_K | 15,67 | 11,11 | 0,0100 | 0,0077 | 93,0% |
| Q5_K_M | 15,69 | 11,12 | 0,0121 | 0,0095 | 92,5% |
| Q5_K_S | 15,69 | 11,12 | 0,0125 | 0,0100 | 92,4% |
| Q4_K_M | 15,77 | 11,20 | 0,0204 | 0,0175 | 90,8% |
| Q4_K_S | 15,78 | 11,21 | 0,0225 | 0,0196 | 90,5% |
| IQ4_XS | 15,80 | 11,19 | 0,0242 | 0,0211 | 90,4% |

Nota del autor: las puntuaciones del modelo base se midieron con vLLM, por lo que no son directamente comparables con estas tablas medidas en llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia segun archivo: Q8_0 ~9,60 GB, Q6_K ~7,42 GB, Q5_K_M ~6,44 GB, Q5_K_S ~6,29 GB, Q4_K_M ~5,53 GB, Q4_K_S ~5,27 GB, IQ4_XS ~5,00 GB. Hay que anadir la memoria del contexto KV cache.
- GPU recomendadas: para Q8_0, GPU de 12-16 GB (RTX 4070 Ti Super, RTX 4080, A100 40 GB con holgura); para Q5_K_M y Q4_K_M, GPU de 8-10 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Cabe en GPU de consumo: si, con cuantizaciones Q4 y Q5 en tarjetas de 8 GB o mas. Las variantes Q8_0 requieren 12 GB o mas.
- Opciones de despliegue: llama.cpp (b13209 o superior), `llama-server` con API compatible con OpenAI, `llama-cli`. No se documenta soporte para vLLM, TGI ni Ollama en la informacion disponible (aunque Ollama suele importar GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados por el autor: `temperature=0.6`, `top_p=0.9`, `repeat_penalty=1.0`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de la misma categoria (9B, enfoque turco) para establecer una comparativa numerica fiable. La comparativa se limita a caracteristicas objetivas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-9B-Talimat-GGUF | 9,03B | no disponible | tr, en | bilge-community-1.0 | GGUF |
| Alternativas de 9B en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible modelos comparables con datos verificables.

## Limitaciones y advertencias

- Puede generar informacion falsa o desactualizada; no conoce la fecha actual ni noticias recientes.
- Puede entrar en bucles de repeticion en respuestas largas, aunque la model card reporta tasas muy bajas (0-1,2% en 81 prompts).
- Puede confundirse en preguntas indirectas sobre su propia identidad: puede afirmar que no tiene relacion con BILGEM, cuando el modelo base si fue desarrollado por TUBITAK BILGEM. Los detalles personales que invente sobre su desarrollador son fabricados.
- Cobertura linguistica limitada a turco e ingles; no se garantiza un rendimiento aceptable en otros idiomas, incluido el castellano.
- Licencia bilge-community-1.0: es una licencia "other" con nombre propio; es imprescindible revisar los archivos LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial. No se detallan en la informacion disponible las restricciones concretas.
- El modelo es un trabajo comunitario independiente, no oficial de TUBITAK ni de TUBITAK BILGEM, y no ha sido probado ni respaldado por esas instituciones.
- Requiere llama.cpp b13209 o superior; versiones anteriores no pueden cargar el tokenizador.
- El rendimiento en IFEval (48,6% en BF16) indica margen de mejora en el seguimiento estricto de instrucciones, relevante para produccion con prompts complejos.
- Los benchmarks estan medidos con generacion codiciosa y una sola pasada; no reflejan el rendimiento con muestreo ni con prompts de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Modelo base (ajuste fino): https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- PR del tokenizador en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34408
