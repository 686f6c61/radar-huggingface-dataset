# needmorevramog/Qwen3.8-27B-FITQ-4.00bpw

## Resumen

Qwen3.8-27B-FITQ-4.00bpw es una cuantizacion del checkpoint original Qwen/Qwen3.8-27B, publicada por el usuario needmorevramog. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint en BF16 a formato FITQ 1.0 con un objetivo de 4,00 bits por peso, empleando la receta de maxima calidad sobre ocho tarjetas RTX 5060 Ti. El archivo resultante ocupa 15,445 GB, lo que reduce de forma sustancial el espacio necesario frente al checkpoint original en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27 mil millones de parametros con una huella de memoria cercana a los 4 bits por peso, manteniendo una fidelidad alta respecto al modelo original segun la evaluacion held-out publicada. El autor reporta una concordancia top-1 del 95,47 por ciento y una divergencia KL media de 0,017642 nats por token frente a BF16, con un incremento de perplejidad del 1,14 por ciento.

No se dispone de informacion sobre la arquitectura interna, el contexto nativo ni los idiomas soportados del modelo base en la documentacion proporcionada; esta ficha se limita a los datos publicados por el autor de la cuantizacion y a lo que puede inferirse de ellos. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B, sin detalle en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 a 4,00 bits por peso (receta max-quality) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (.fitq), requiere runtime FITQ compatible con Qwen3.8-27B |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base Qwen3.8-27B: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni se detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. El unico dato tecnico concreto es que el checkpoint original en BF16 fue convertido a FITQ 1.0 con un objetivo de 4,00 bits por peso.

El proceso de cuantizacion empleo la receta de maxima calidad del conversor FITQ sobre ocho RTX 5060 Ti. La calibracion se realizo con 256 secuencias de 2.048 tokens. El autor publica una evaluacion held-out sobre 33.890 posiciones de token de asistente en 32 conversaciones, comparando las predicciones de FITQ A8 con el checkpoint BF16 original. Los resultados indican una concordancia top-1 del 95,47 por ciento, que la prediccion top de BF16 aparece en el top-5 de FITQ en el 99,96 por ciento de los casos, una divergencia KL media de 0,017642 nats por token y un incremento de perplejidad del 1,14 por ciento (de 1,4370 a 1,4533). Los cambios de alta confianza (probabilidad BF16 mayor o igual al 90 por ciento) afectaron a 16 de 17.147 posiciones, un 0,0933 por ciento.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es text-generation y el modelo esta etiquetado como conversational, por lo que se espera uso en dialogos multi-turno.
- Razonamiento y codigo: no se documentan capacidades especificas en la informacion proporcionada; deben asumirse las del modelo base Qwen3.8-27B, sin confirmacion explicita.
- Tool calling y function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas no esta informado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Fidelidad de cuantizacion: mantiene la prediccion top-1 de BF16 en el 95,47 por ciento de las posiciones evaluadas, lo que sugiere un comportamiento cercano al original en generacion.

## Casos de uso

- Despliegue en hardware de gama media: con 15,445 GB de pesos, el modelo puede cargarse en GPUs consumer con 16 GB o mas de VRAM, lo que permite ejecutar un modelo de 27B en equipos de escritorio con una sola RTX 4090 o similar, algo inviable con el checkpoint BF16.
- Experimentacion e investigacion local: investigadores que necesiten reproducir resultados de Qwen3.8-27B sin acceso a clusteres pueden usar esta cuantizacion, dado que la divergencia KL media es de 0,017642 nats por token.
- Prototipado de asistentes conversacionales: el pipeline text-generation y la etiqueta conversational lo hacen adecuado para construir demos de chat multi-turno en local antes de escalar a infraestructura mayor.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica metricas detalladas (top-1, top-5, KLD, perplejidad, flips de alta confianza) que permiten comparar FITQ con otros esquemas como GPTQ, AWQ o GGUF en terminos de fidelidad.
- Fine-tuning ligero o adaptadores: al ser una cuantizacion de 4 bits, puede servir como base para LoRA o adaptadores de bajo rango en entornos con VRAM limitada, siempre que el runtime FITQ lo soporte.
- Servicio de inferencia de bajo coste: en escenarios donde el coste por token importa, un modelo de 27B a 4 bits reduce el footprint de memoria y permite mayor paralelismo por GPU en servidores con A100 o H100.
- Validacion de pipelines de despliegue: util para probar integraciones con runtimes FITQ, verificacion de checksums SHA256 y gestion de configuracion y tokenizer junto a los pesos.

## Benchmarks y rendimiento

La informacion proporcionada incluye unicamente la evaluacion held-out de fidelidad frente a BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica frente a BF16 | Resultado |
|---|---:|
| Concordancia top-1 | 95,47% |
| Prediccion top de BF16 en el top-5 de FITQ | 99,96% |
| KLD media | 0,017642 nats/token |
| Perplejidad BF16 → FITQ | 1,4370 → 1,4533 (+1,14%) |
| Flips de alta confianza (prob. BF16 ≥ 90%) | 16 de 17.147 (0,0933%) |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 15,445 GB; con overhead de runtime, KV cache y buffers, se recomienda al menos 18-20 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090, A100 (40/80 GB), H100. El autor realizo la conversion sobre ocho RTX 5060 Ti, lo que indica que el proceso de cuantizacion cabe en GPUs consumer de 16 GB.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 5060 Ti de 16 GB, 5070 Ti), aunque con margen ajustado en las de 16 GB.
- Opciones de despliegue: requiere un runtime FITQ 1.0 que soporte Qwen3.8-27B. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentacion; el formato .fitq no es compatible con esos frameworks salvo que exista soporte explicito no documentado aqui.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas que permitan una comparativa rigurosa con otras cuantizaciones o modelos. La siguiente tabla recoge solo lo que puede contrastarse con la informacion disponible.

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-FITQ-4.00bpw | 27B | FITQ 1.0, 4,00 bpw, 15,445 GB | Apache 2.0 | Hugging Face, runtime FITQ |
| Qwen/Qwen3.8-27B (original) | 27B | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.8-27B (GGUF, GPTQ, AWQ) | 27B | no disponible | no disponible | no disponible |

No se conocen en la informacion proporcionada alternativas comparables con datos verificables de rendimiento, contexto o latencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; deben heredarse los del modelo base Qwen3.8-27B, sin confirmacion.
- Riesgo de alucinacion: no evaluado en la documentacion; la cuantizacion introduce una divergencia KL media de 0,017642 nats por token que puede amplificar ligeramente errores en generaciones largas.
- Limitaciones de contexto e idioma: no disponibles; el campo de idiomas no esta informado y no se especifica la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica que la conversion se distribuye bajo la licencia upstream del modelo original; conviene verificar los terminos de Qwen3.8-27B.
- Compatibilidad de runtime: el formato .fitq requiere un runtime FITQ 1.0 especifico; no funciona con llama.cpp, Ollama, vLLM ni TGI de forma directa segun la documentacion.
- Verificacion de integridad: es necesario ejecutar `sha256sum -c Qwen3.8-27B-FITQ-4.00bpw.fitq.sha256` en la carpeta de descarga y mantener los archivos de configuracion y tokenizer junto a los pesos.
- Madurez del artefacto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-09), por lo que no hay evidencia de uso en produccion.
- Perdida de fidelidad en el 4,53 por ciento de posiciones top-1: aunque el top-5 recupera el 99,96 por ciento, en tareas sensibles a la eleccion exacta del token puede haber diferencias frente a BF16.

## Enlaces

- Hugging Face: https://huggingface.co/needmorevramog/Qwen3.8-27B-FITQ-4.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Conversor y formato FITQ: https://github.com/Morrowmake/fitq
