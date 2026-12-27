# bharatgenai/MandyaliParam-2

## Resumen
MandyaliParam-2 es un modelo de traduccion automatica desarrollado por bharatgenai, obtenido por preentrenamiento continuado (CPT) y ajuste supervisado (SFT) de bharatgenai/Param2-17B-A2.4B-Thinking. Su tarea especifica es la traduccion bidireccional entre hindi y mandyali, una lengua minoritaria india, usando instrucciones en ingles. El modelo se distribuye como un Mixture-of-Experts (MoE) con arquitectura de tipo transformer y codigo personalizado, bajo licencia Apache-2.0.

El problema que resuelve es la escasez de modelos de traduccion de calidad hacia y desde lenguas de bajos recursos como el mandyali, donde los modelos generalistas multilenguaje suelen recurrir a copiar la entrada o degradar drasticamente la salida. Segun la evaluacion del autor sobre 1.000 pares de frases, MandyaliParam-2 supera a modelos generalistas como Llama-3.2-3B, Qwen3-4B, DeepSeek-R1-Distill-Qwen-14B y translategemma-12b-it en ese par de idiomas.

La relevancia actual radica en que demuestra que un MoE de 17B parametros totales con unos 2,4B activos puede especializarse en una lengua rara mediante CPT mas SFT con unos 400k registros de preentrenamiento continuado y aproximadamente 10k pares paralelos, alcanzando resultados competitivos en corpus BLEU y chrF en un escenario de investigacion o despliegue de traduccion especializada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, codigo personalizado (`custom_code`, requiere `trust_remote_code=True`) |
| Parametros totales | 17B (segun la nomenclatura del modelo base Param2-17B-A2.4B-Thinking) |
| Parametros activos | 2,4B (segun la nomenclatura del modelo base) |
| Longitud de contexto | La model card indica que entrada mas salida debe caber en 4.096 tokens; los resultados de evaluacion se miden con contexto de 4k (el modelo base se evalua tambien a 32k) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Hindi (`hi`) y mandyali; instrucciones de entrenamiento en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
MandyaliParam-2 parte de bharatgenai/Param2-17B-A2.4B-Thinking, un modelo MoE de aproximadamente 17B parametros totales y 2,4B activos por token. Se aplica un entrenamiento continuado en dos fases: primero, preentrenamiento continuado (CPT) con actualizacion completa de parametros sobre 400k frases, de las que 100k son en mandyali; despues, ajuste supervisado (SFT) sobre un conjunto paralelo hindi-mandyali de aproximadamente 10k pares, entrenando conjuntamente ambas direcciones con instrucciones en ingles.

La evaluacion se realiza con decodificacion greedy y `use_cache=True` sobre un conjunto de prueba de 1.000 pares de frases, usando corpus BLEU y chrF medidos con sacreBLEU. Se comparan variantes CPT+SFT, solo SFT y zero-shot para aislar la contribucion de cada fase. El modelo mantiene la arquitectura y los parametros del peso del modelo base sin datos adicionales sobre composicion exacta del dataset, presencia de RLHF/DPO o innovaciones en decodificacion.

## Capacidades
- Traduccion bidireccional hindi-mandyali (mandyali a hindi y hindi a mandyali) mediante indicaciones en ingles.
- Generacion de texto condicionada a un chat template con mensajes de sistema y usuario predefinidos.
- Salida estructurada a traves de un parser propio (`parse_model_output`) que extrae el campo `final_answer`.
- Decodificacion greedy y uso de cache (`use_cache=True`) soportados en la generacion.
- Hereda las capacidades generales del modelo base Param2-17B-A2.4B-Thinking, si bien la model card solo valida y documenta la traduccion hindi-mandyali.
- Soporte multi-turno basico a traves del chat template; no se documenta tool calling, vision, audio ni modo de razonamiento explicito en esta ficha.
- Capacidad multilingue limitada: entrenado y evaluado solo en el par hindi-mandyali con instrucciones en ingles.

## Casos de uso
- Traduccion de contenidos administrativos y gubernamentales del hindi al mandyali: el modelo traduce frases completas manteniendo precision terminologica dentro de los 4.096 tokens de ventana, util para digitalizar comunicados en regiones donde se habla mandyali.
- Traduccion de mandyali a hindi para accesibilidad: permite convertir textos orales o escritos en mandyali a hindi para su tratamiento con sistemas NLP en hindi (buscadores, asistentes, analitica).
- Datos de entrenamiento y aumentacion: usar el modelo para generar pares hindi-mandyali paralelos de forma controlada y ampliar corpus de lenguas de bajos recursos.
- Subtitulado y transcripcion de material audiovisual: traduccion de frases cortas en flujos de post-edicion donde cada segmento cabe ampliamente en el limite de contexto.
- Atencion al ciudadano en contextos locales: asistencia en ventanilla o mensajeria donde el ciudadano escribe en mandyali y el operador necesita la version en hindi, con instrucciones fijas que el modelo ya conoce.
- Investigacion linguistica y documentacion de lenguas minoritarias: generacion de traducciones de referencia para comparar variantes dialectales, validando manualmente la salida extraida por el parser.
- Despliegue en entornos con recursos moderados: al ser un MoE con 2,4B parametros activos, la inferencia en bfloat16 con `device_map="auto"` puede ejecutarse en una unica GPU con suficiente VRAM, manteniendo throughput razonable para traduccion por lotes.

## Benchmarks y rendimiento
Los resultados publicados por el autor corresponden a un conjunto de prueba de 1.000 pares, decodificacion greedy y corpus BLEU/chrF de sacreBLEU. Se incluyen metricas auxiliares de "Pred. BLEU w.r.t I/P" (cuanto se parece la prediccion a la entrada) e "Exact Copy of I/P %", cuyo valor alto indica atajo de copia.

### Mandyali a hindi

| Modelo | BLEU (↑) | chrF (↑) | BLEU vs I/P (↓) | Copia exacta % (↓) |
|---|---:|---:|---:|---:|
| Param-2-17B-MoE-A2.4B (CPT+SFT) | 69,53 | 80,77 | 17,44 | 2,6 |
| Param-1-5B (CPT+SFT) | 65,60 | 77,95 | 17,08 | 2,7 |
| Param-1-5B (solo SFT) | 63,81 | 78,1 | 16,53 | 2,5 |
| translategemma-12b-it (zero-shot) | 33,05 | 60,07 | 9,68 | 2,2 |
| Qwen3-4B (zero-shot) | 27,55 | 56,4 | 32,14 | 6,1 |
| Llama-3.2-3B-Instruct (zero-shot) | 25,07 | 55,34 | 36,74 | 5,9 |
| DeepSeek-R1-Distill-Qwen-14B (zero-shot) | 21,8 | 54,67 | 50,18 | 7,7 |
| Param-2-17B-MoE-A2.4B (zero-shot, 4k) | 25,88 | 52,89 | 19,19 | 5,5 |
| Param-2-17B-MoE-A2.4B (zero-shot, 32k) | 0,48 | 13,56 | 0,24 | 0,5 |

### Hindi a mandyali

| Modelo | BLEU (↑) | chrF (↑) | BLEU vs I/P (↓) | Copia exacta % (↓) |
|---|---:|---:|---:|---:|
| Param-2-17B-MoE-A2.4B (CPT+SFT) | 53,54 | 74,28 | 18,89 | 2,3 |
| Param-1-5B (CPT+SFT) | 51,35 | 73,03 | 19,56 | 2,1 |
| Param-1-5B (solo SFT) | 51,15 | 73,28 | 19,64 | 2,2 |
| DeepSeek-R1-Distill-Qwen-14B (zero-shot) | 15,18 | 51,65 | 90,16 | 65,4 |
| Qwen3-4B (zero-shot) | 13,78 | 47,93 | 72,9 | 32,6 |
| Llama-3.2-3B-Instruct (zero-shot) | 9,91 | 36,37 | 60,05 | 29,4 |
| translategemma-12b-it (zero-shot) | 8,3 | 44,23 | 46,67 | 5 |
| Param-2-17B-MoE-A2.4B (zero-shot, 4k) | 7,82 | 34,52 | 39,82 | 15,2 |

En ambos sentidos, la variante con CPT+SFT es la mejor; los modelos generalistas muestran atajos de copia de la entrada (porcentajes altos en BLEU vs I/P y en copia exacta) y degradacion severa en escenarios zero-shot con contexto largo.

## Requisitos de hardware
- VRAM estimada: no disponible de forma verificada en la informacion proporcionada. El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Tamano del repositorio: 34,3 GB, lo que da una cota practica del espacio en disco para descargar los pesos en su formato original.
- El codigo de ejemplo usa `dtype=torch.bfloat16` y `device_map="auto"`, lo que permite repartir el modelo entre varias GPU o entre GPU y CPU cuando una sola no tiene memoria suficiente.
- GPU recomendadas: no disponible en la informacion proporcionada. Para el modelo base de 17B totales con 2,4B activos, se espera que las GPU de datacenter (A100, H100) sean adecuadas en bfloat16, pero ese dato no esta confirmado por la model card.
- Cabe en GPU de consumo: no confirmado. Dado el tamano del repositorio de 34,3 GB y el uso de bfloat16 en el ejemplo, no se puede garantizar que quepa en una GPU de consumo de 24 GB sin cuantizacion; la cuantizacion no esta documentada.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no estan documentadas en la model card. La unica via validada es `transformers` 4.56.2 con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Se requiere tener el archivo `parsers.py` del repositorio cargado en `sys.path` para usar el parser de salida.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Preentrenamiento en el idioma | BLEU mandyali→hindi | BLEU hindi→mandyali | Licencia | Disponibilidad |
|---|---|---|---|---|---:|---:|---|---|
| MandyaliParam-2 | MoE transformer | 17B totales / 2,4B activos | CPT+SFT especifico | 69,53 | 53,54 | Apache-2.0 | Hugging Face (372 descargas, 1 like a fecha de datos) |
| Param-1-5B | Transformer denso | 5B aprox. (segun nombre) | CPT+SFT | 65,60 | 51,35 | No disponible | No disponible en la informacion |
| translategemma-12b-it | Transformer denso | 12B (segun nombre) | Solo zero-shot | 33,05 | 8,3 | No disponible | Referenciado en la evaluacion |
| Qwen3-4B | Transformer denso | 4B | Solo zero-shot | 27,55 | 13,78 | No disponible | Referenciado en la evaluacion |
| Llama-3.2-3B-Instruct | Transformer denso | 3B | Solo zero-shot | 25,07 | 9,91 | No disponible | Referenciado en la evaluacion |
| DeepSeek-R1-Distill-Qwen-14B | Transformer denso | 14B | Solo zero-shot | 21,8 | 15,18 | No disponible | Referenciado en la evaluacion |

La comparativa se limita a los datos de evaluacion publicados por el autor para el par hindi-mandyali. No hay datos de otros benchmarks (MMLU, HumanEval, GSM8K) porque el modelo esta especializado exclusivamente en traduccion.

## Limitaciones y advertencias
- Entrenado y evaluado unicamente en hindi-mandyali; no es fiable para otros pares de idiomas.
- La entrada mas la salida deben caber en 4.096 tokens; textos mas largos necesitan segmentacion previa.
- Los resultados de evaluacion a contextos de 32k muestran degradacion severa en el modelo base sin ajuste, por lo que no debe asumirse buen rendimiento con prompts largos.
- La evaluacion usa decodificacion greedy y `use_cache=True`; otros modos de decodificacion (sampling, beam search) no estan evaluados y pueden alterar los resultados.
- Riesgo de atajos de copia: aunque el autor reporta porcentajes bajos de copia exacta (2,6% y 2,3%), en entradas fuera de dominio conviene monitorizar el parecido entre entrada y salida.
- Las instrucciones de sistema y usuario deben usarse exactamente como se muestran en el ejemplo; el modelo fue entrenado con esas plantillas y otras formulaciones pueden degradar la calidad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio: revisar el codigo antes de desplegar en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada; en lenguas minoritarias conviene auditarlos con hablantes nativos.
- Riesgo de alucinacion en segmentos ambiguos o fuera de dominio: no cuantificado por el autor.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre posibles reclamaciones de datos de entrenamiento recae en el usuario.
- Descargas bajas (372) y solo 1 like a la fecha de los datos: modelo reciente (creado el 2026-12-23) con poca validacion comunitaria independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bharatgenai/MandyaliParam-2
- Modelo base: https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking
- Repositorio con codigo de parser: incluido en el repositorio de Hugging Face del propio modelo (`parsers.py`)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
