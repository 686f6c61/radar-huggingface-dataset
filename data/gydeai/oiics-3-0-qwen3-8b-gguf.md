# Gydeai/oiics-3.0-qwen3-8b-GGUF

## Resumen

Workplace Injury Coder (OIICS 3.0) es un ajuste fino de Qwen3-8B desarrollado por Gyde (DAI LABS) orientado a la codificacion automatica de partes de accidente laboral segun el estandar OIICS 3.0 de la OSHA. El modelo recibe una narracion breve de un accidente de trabajo y devuelve en JSON estricto los cuatro codigos primarios del sistema OIICS: naturaleza de la lesion, parte del cuerpo afectada, evento y fuente.

Esta ficha corresponde a la version GGUF del adaptador LoRA original (`Gydeai/oiics-3.0-qwen3-8b-lora`), fusionado sobre Qwen3-8B y cuantizado para su uso con llama.cpp, Ollama y LM Studio. El modelo base tiene 8.190.735.360 parametros (aproximadamente 8,2 mil millones) y la model card indica que el adaptador original supero a Claude Opus 5.5 en los cuatro campos sobre 1.000 informes OSHA de 2025; las cuantizaciones Q8_0, Q6_K y Q5_K_M mantienen la precision del adaptador dentro de 0,2 puntos de media.

El modelo esta pensado para asistir a codificadores humanos de partes de accidente, no para decidir reclamaciones, prestaciones o responsabilidades. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen3-8B, una arquitectura transformer decoder-only de aproximadamente 8,2 mil millones de parametros. El adaptador LoRA se ha fusionado en los pesos del modelo base y posteriormente se ha cuantizado a formato GGUF para su despliegue en herramientas locales. La plantilla de chat incorpora el modo "thinking-off" de Qwen3 de forma integrada, de modo que el modelo responde directamente sin emitir etiquetas think.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el adaptador se evaluo sobre 1.000 informes OSHA de 2025 y que se realizo una comprobacion adicional de 500 informes para comparar cada cuantizacion GGUF con el adaptador original. Se recomienda el fichero Q5_K_M, que obtiene 78,1% de precision media sobre los cuatro campos (un +0,1 respecto al adaptador).

## Capacidades

- Generacion de JSON estricto con los cuatro codigos OIICS 3.0 primarios: `nature`, `part_of_body`, `event` y `source`.
- Codificacion de narrativas breves de accidentes laborales en ingles.
- Salida determinista con temperatura 0, adecuada para pipelines de clasificacion.
- Soporte de logprobs para calcular puntuaciones de confianza por campo, lo que permite autoaceptar codigos con alta confianza y derivar el resto a revision humana.
- Compatible con endpoints estilo OpenAI (llama-server, Ollama, LM Studio).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Codificacion automatica de partes de accidente en departamentos de seguridad laboral: el modelo transforma narrativas de accidentes en los cuatro codigos OIICS 3.0 en JSON, lo que reduce el tiempo de codificacion manual y estandariza el registro.
- Triaje con revision humana asistida: solicitando logprobs al servidor y aplicando los umbrales de confianza del script `code_injury.py`, se autoaceptan los codigos de alta confianza y se envian a un codificador humano los de baja confianza.
- Analisis agregado de siniestralidad: al producir codigos estructurados y consistentes, los informes pueden agregarse por naturaleza, parte del cuerpo, evento o fuente para detectar patrones en una plantilla o sector.
- Cumplimiento normativo y reporting OSHA: el modelo ayuda a mantener la clasificacion OIICS 3.0 exigida en los registros de accidentes laborales, reduciendo la variabilidad entre codificadores.
- Integracion en flujos internos de gestion de incidentes: al ser un GGUF ejecutable con llama-server y compatible con la API de OpenAI, puede conectarse a un formulario o sistema de ticketing que envie la narrativa y reciba el JSON.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp u Ollama, las narrativas de accidentes (datos potencialmente sensibles) no salen de la infraestructura de la organizacion.
- Procesamiento por lotes de informes historicos: la cuantizacion Q5_K_M (5,9 GB) permite procesar grandes volumenes de informes en una GPU consumer o en CPU, manteniendo la precision del adaptador dentro de 0,2 puntos.

## Benchmarks y rendimiento

La model card proporciona la precision media sobre los cuatro campos OIICS evaluada en 500 informes de prueba frente al adaptador original:

| Fichero | Tamano | Precision media | Diferencia vs adaptador |
|---|---:|---:|---:|
| `oiics-3.0-qwen3-8b-Q8_0.gguf` | 8,7 GB | 77,9% | -0,2 |
| `oiics-3.0-qwen3-8b-Q6_K.gguf` | 6,7 GB | 78,0% | -0,1 |
| `oiics-3.0-qwen3-8b-Q5_K_M.gguf` (recomendado) | 5,9 GB | 78,1% | +0,1 |
| `oiics-3.0-qwen3-8b-Q4_K_M.gguf` | 5,0 GB | 76,9% | -1,1 |

La model card senala que Q4_K_M pierde 2,2 puntos en el campo `source` y solo deberia usarse si la memoria es limitada. El adaptador original supero a Claude Opus 5.5 en los cuatro campos sobre 1.000 informes OSHA de 2025, pero los ficheros GGUF no se compararon directamente contra Claude. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,9 GB para Q5_K_M (recomendado), 5,0 GB para Q4_K_M, 6,7 GB para Q6_K y 8,7 GB para Q8_0, mas el overhead de contexto y del servidor llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q5_K_M; RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, A100 o H100 son suficientes. Con Q4_K_M puede caber en GPUs de 6 GB.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con Q5_K_M; en 6 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio y cualquier runtime compatible con GGUF y API estilo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos publicados para comparar este modelo con alternativas de la misma categoria (codificacion OIICS 3.0) en parametros, contexto, rendimiento o licencia. La unica comparacion mencionada en la model card es frente a Claude Opus 5.5 sobre 1.000 informes OSHA de 2025, donde el adaptador original supero a Claude en los cuatro campos; no se ofrecen cifras detalladas ni comparacion de los ficheros GGUF frente a Claude.

| Modelo | Parametros | Contexto | Rendimiento OIICS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oiics-3.0-qwen3-8b-GGUF | 8,2 B | No disponible | 77,9-78,1% medio (Q8_0-Q5_K_M) | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta entrenado y declarado unicamente para ingles; las narrativas en otros idiomas pueden degradar la precision.
- Riesgo de alucinacion: al generar codigos JSON, puede producir codigos OIICS validos pero incorrectos para la narrativa; se recomienda revision humana o umbrales de confianza.
- Las puntuaciones de confianza de los ficheros GGUF difieren del adaptador original entre 0,004 y 0,056 de media segun fichero y campo (Q4_K_M es el que mas difiere); la model card advierte de que no se comprobo la precision en los umbrales para cada fichero, por lo que deben validarse sobre datos propios antes de auto-codificar.
- Q4_K_M pierde 2,2 puntos en el campo `source`; usarlo solo con restricciones de memoria.
- El modelo asiste a codificadores humanos; no decide reclamaciones, prestaciones ni responsabilidades.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B y el adaptador deben cumplir sus respectivas condiciones; no se detallan restricciones adicionales en la informacion disponible.
- No se documenta longitud de contexto maxima; narrativas muy largas podrian truncarse segun la configuracion del servidor.
- El servidor debe devolver logprobs para obtener puntuaciones de confianza; sin esa opcion no es posible el flujo de autoaceptacion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Gydeai/oiics-3.0-qwen3-8b-GGUF
- Adaptador LoRA original (model card principal): https://huggingface.co/Gydeai/oiics-3.0-qwen3-8b-lora
- Script `code_injury.py`: https://huggingface.co/Gydeai/oiics-3.0-qwen3-8b-lora/blob/main/code_injury.py
