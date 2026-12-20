# mistralai/NemoChonk-Flash-422B-A24B-Preview

## Resumen

Mistral 5 Flash Preview es un modelo de lenguaje multimodal de tipo mixto de expertos (MoE) desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. Forma parte de la familia NemoChonk y esta disenado para cargas de trabajo de produccion que requieren un equilibrio entre inteligencia de frontera, velocidad y coste, con especial enfasis en tareas agenticas y de programacion.

El modelo combina 422.100 millones de parametros totales con 24.100 millones de parametros activos por token, lo que reduce el coste computacional frente a modelos densos de tamano comparable. Ofrece una ventana de contexto de 1 millon de tokens, entrada multimodal (texto e imagen) con salida de texto, y tres niveles de esfuerzo de razonamiento (low, high y max) que permiten ajustar latencia frente a precision por peticion.

Su relevancia actual radica en que compite directamente con modelos abiertos de frontera como DeepSeek V4.1 Flash, GLM-5.3 o Amazon Ergo, manteniendo un numero total de parametros inferior y una licencia de pesos abiertos propia (Mistral 5 Ecosystem Open-Weight License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal texto-imagen |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | no disponible (la model card menciona cuantizacion en el fork de vLLM, sin detallar tipos) |
| Idiomas soportados | 43 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (repo de 258,3 GB; el fork de vLLM menciona cuantizacion) |
| Tokenizer | n4-v6, vocabulario de ~262k tokens |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High (por defecto) / Max |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 422,1B de parametros totales y 24,1B activos por token, lo que situa la relacion de activacion en torno al 5,7 %. El modelo procesa entrada multimodal (texto e imagen) y genera texto, con un tokenizer n4-v6 de aproximadamente 262.000 tokens de vocabulario que cubre 43 idiomas, incluidos alfabetos no latinos como arabe, persa, hindi, bengali, tamil, telugu, kannada, malayalam, marathi, gujarati, urdu y oriya.

El preentrenamiento se realizo de forma conjunta con NVIDIA a traves de la Nemotron Coalition. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion operativa mas destacable es el control del esfuerzo de razonamiento por peticion (low, high, max), que permite al desarrollador elegir entre latencia y precision sin cambiar de modelo. El pipeline recomendado de inferencia es un fork de vLLM mantenido por Mistral que incluye las implementaciones del modelo y soporte de cuantizacion.

## Capacidades

- Generacion de texto en 43 idiomas, con cobertura de alfabetos latinos, cirilicos, arabes, CJK, indios y otros.
- Razonamiento de multiples pasos con tres niveles de esfuerzo configurables (low, high, max).
- Programacion y tareas agenticas de codigo, con evaluaciones especificas en Terminal-Bench, SWE-Atlas y FrontierCode.
- Uso de herramientas y llamadas a funciones en flujos multi-paso y tareas de horizonte largo.
- Entrada multimodal: comprension de imagenes combinada con texto (pipeline image-text-to-text).
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Capacidades de seguridad defensiva: deteccion y parcheo de vulnerabilidades, triaje de hallazgos de escaneres y reproduccion de fallos de memoria (segun el Cyber Index de Artificial Analysis).
- Modo conversacional con soporte de mensajes de sistema y ejemplos few-shot para estructurar la salida.

## Casos de uso

- Copiloto de programacion en produccion: el modelo puede integrarse en IDE y pipelines de CI/CD para generar parches, revisar codigo y resolver tareas de SWE-Atlas-QnA con un indice de agente de codigo de 43,1 en el harness Mistral Vibe.
- Agentes autonomos de larga duracion: con 1M tokens de contexto y esfuerzo de razonamiento max, puede mantener sesiones agenticas extendidas que acumulan historial de herramientas, resultados intermedios y estado de la tarea sin truncar.
- Automatizacion de terminal y DevOps: Terminal-Bench 4.1 con 44,4 puntos (47,0 en el harness de agente de codigo) lo hace adecuado para tareas de shell, diagnostico de sistemas y ejecucion de comandos en entornos controlados.
- Analisis de documentos extensos con imagenes: el contexto de 1M tokens y la entrada multimodal permiten procesar informes, contratos o articulos cientificos con figuras y tablas en una sola pasada (GDP.pdf con 27 puntos).
- Seguridad defensiva y revision de codigo: con un Cyber Index total de 65,0 (CWE-Bench 67,5, CyberGym-E2E 82,4), es util para localizar y parchear debilidades en bases de codigo y triar alertas de escaneres.
- Atencion al cliente multilingue: los 43 idiomas soportados y el modo conversacional permiten desplegar un asistente que atiende consultas en lenguas europeas, asiaticas y de Oriente Medio con un unico modelo.
- Razonamiento cientifico y matematico: CritPt v2 Hard con 53,5 puntos y HLE-Diamond con 32,7 lo sitúan como opcion para resolver problemas tecnicos complejos con el nivel de esfuerzo max.

## Benchmarks y rendimiento

Resultados del Artificial Analysis Intelligence Index v5.0.2 (Mistral 5 Flash Preview en modo Max):

| Benchmark | Mistral 5 Flash Preview | DeepSeek V4.1 Flash 1214 | GLM-5.3 | Amazon Ergo |
|---|---|---|---|---|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27,0 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |
| AA-Omniscience v1.1 Accuracy | 36,7 | 38,8 | 32,3 | 34,0 |
| AA-Omniscience v1.1 Non-hallucination | 54,9 | 35,8 | 61,1 | 77,4 |
| HLE-Diamond | 32,7 | 33,1 | 17,9 | 20,5 |

Coding Agent Index v2.1 (media de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0):

| Benchmark | Mistral 5 Flash Preview (Mistral Vibe) | DeepSeek V4.1 Flash 1214 (DeepSeek Harness) | GLM-5.3 (OpenCode) |
|---|---|---|---|
| Coding Agent Index total | 43,1 | 49,0 | 40,1 |
| Terminal-Bench 4.1 | 47,0 | 54,0 | 40,4 |
| SWE-Atlas-QnA-AA | 57,5 | 63,4 | 58,6 |
| FrontierCode 2.0 | 24,7 | 29,5 | 21,3 |

Cyber Index v1 (preliminar, media de CWE-Bench-AA, DeepsecBench-AA y CyberGym-E2E-AA):

| Benchmark | Mistral 5 Flash Preview | DeepSeek V4.1 Flash 1017 | GLM-5.3 |
|---|---|---|---|
| Cyber Index total | 65,0 | 56,8 | 36,4 |
| CWE-Bench-AA | 67,5 | 69,2 | 55,8 |
| DeepsecBench-AA (F2) | 45,2 | 24,9 | 24,3 |
| CyberGym-E2E-AA | 82,4 | 76,3 | 29,0 |

## Requisitos de hardware

- Hardware minimo indicado por el autor: 8xH100, 4xH200, 2xB200 o 2xB300 para inferencia en precision completa.
- El repo de pesos ocupa 258,3 GB, lo que exige al menos esa capacidad de almacenamiento y memoria agregada en configuracion multi-GPU.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en precision completa; la model card no detalla cuantizaciones que reduzcan el peso a ese nivel.
- Despliegue recomendado: fork de vLLM mantenido por Mistral (Mistral5-NemoChonk-Preview), que incluye implementaciones del modelo y cuantizacion.
- Latencia y throughput no estan cuantificados en la informacion disponible; el modo de esfuerzo low se presenta como la opcion mas rapida para tareas simples.
- Muestreo recomendado por el autor: temperature=1.0, top_p=1.0, min_p=0.005.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Preview | 422,1B / 24,1B | 1M tokens | 40,4 | Mistral 5 Ecosystem Open-Weight License | Pesos abiertos en Hugging Face |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | no disponible | 40,6 | no disponible | Pesos abiertos |
| GLM-5.3 | 744B / 40B | no disponible | 31,3 | no disponible | Pesos abiertos |
| Amazon Ergo | 1,1T / 55B | no disponible | 38,0 | no disponible | Pesos abiertos |

Mistral 5 Flash Preview logra un indice de inteligencia practicamente identico al de DeepSeek V4.1 Flash con un 24 % menos de parametros totales, y supera a GLM-5.3 y Amazon Ergo en el agregado. En cambio, DeepSeek V4.1 Flash obtiene mejores resultados en Terminal-Bench 4.1 (53,0 frente a 44,4) y en el Coding Agent Index (49,0 frente a 43,1), mientras que Mistral destaca en CritPt v2 Hard (53,5 frente a 42,0), GDP.pdf y en el Cyber Index (65,0 frente a 56,8).

## Limitaciones y advertencias

- La model card declara explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: en AA-Omniscience v1.1 Non-hallucination obtiene 54,9, por debajo de GLM-5.3 (61,1) y Amazon Ergo (77,4); la precision en ese mismo test es 36,7.
- La licencia es "Mistral 5 Ecosystem Open-Weight License", una licencia propia distinta de Apache 2.0 o MIT; hay que revisar LICENSE.md antes de uso comercial.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni volumen de tokens, lo que limita la evaluacion de riesgos de dominio.
- La cobertura linguistica es amplia (43 idiomas), pero el rendimiento por idioma no esta desglosado; los benchmarks publicados son en ingles.
- El despliegue requiere configuraciones multi-GPU de gama alta (8xH100 o equivalente), lo que excluye inferencia local en hardware de consumo.
- El pipeline recomendado es un fork especifico de vLLM de Mistral; no se documenta soporte en llama.cpp, Ollama u otros motores.
- La informacion sobre cuantizaciones disponibles es incompleta: la model card menciona cuantizacion en el fork de vLLM sin especificar formatos ni precisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
