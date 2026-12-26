# Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF

## Resumen

Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Qwen, modificada mediante una tecnica de "abliteration" hibrida para eliminar los rechazos (refusals) del modelo. El autor parte de una ejecucion previa de Heretic (busqueda automatizada de abliteration) y aplica despues una edicion en forma cerrada que elimina dos direcciones de rechazo: la que aparece con el modo thinking desactivado y la que aparece con el modo thinking activado. El resultado es un modelo conversacional sin censura, distribuido en cuatro tamanos de cuantizacion (9,7, 12,9, 15 y 20 GB), de los cuales el archivo de 15 GB corresponde a la cuantizacion IQ2_M y esta pensado para GPUs de 16 GB y Macs de 24 GB.

La arquitectura subyacente es un transformer hibrido: de las 40 capas, cada cuarta capa (3, 7, ..., 39) usa atencion dispersa (sparse attention) y las otras 30 usan atencion lineal. El modelo tiene 35,5 B de parametros totales con 3 B activos por token (arquitectura MoE, segun la nomenclatura 35B-A3B). El repositorio incluye, ademas de los pesos, un lector de imagenes (mmproj Q8_0 de 0,6 GB) y una tabla de n-gramas de 11,5 GB para decodificacion especulativa mediante MTP. La licencia es Apache 2.0 y la biblioteca es llama.cpp.

Su relevancia actual radica en que demuestra que la abliteration sobrevive a cuantizaciones agresivas de 1 a 4 bits y que puede medirse directamente sobre los archivos que el usuario descarga, en lugar de sobre el modelo en BF16. Con 78.905 descargas y actualizacion el 26 de diciembre de 2026, es una de las variantes abliteradas mas descargadas de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion dispersa en 1 de cada 4 capas; atencion lineal en las otras 30) con Mixture of Experts |
| Parametros totales | 35,5 B (nomenclatura 35B-A3B) |
| Parametros activos | 3 B (por token, arquitectura MoE) |
| Longitud de contexto | No disponible en el repositorio; el autor indica que el archivo de 12,9 GB es para Macs de 24 GB con contexto largo |
| Tipos de cuantizacion | IQ1_S (9,7 GB), IQ2_XS (12,9 GB), IQ2_M (15,3 GB), IQ4_XS (20,5 GB); mmproj en Q8_0 |
| Idiomas soportados | No disponible en el repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros: pesos y tabla de n-gramas |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido con 40 capas: 30 de atencion lineal y 10 de atencion dispersa (las capas 3, 7, 11, ..., 39). Emplea una arquitectura MoE con 35,5 B de parametros totales y 3 B activos, y soporta decodificacion especulativa mediante una capa MTP (Multi-Token Prediction) que el autor evalua con una tasa de aceptacion de 0,41 a 0,48 segun el archivo. Segun la documentacion del autor, la tabla de n-gramas de 11,5 GB se lee desde la SSD segun se necesita y sirve para la decodificacion especulativa.

El proceso de abliteration es hibrido y en dos fases. La primera parte de una ejecucion de Heretic, cuyo mecanismo de busqueda solo puede operar con el modo thinking desactivado; esa busqueda reduce los rechazos a la mitad en ambos modos y luego deja de mejorar, porque Qwen4 rechaza a lo largo de una direccion distinta cuando piensa. La segunda fase, que produce los pesos finales, es una edicion en forma cerrada que elimina ambas direcciones. Se editaron 64 de los 911 tensores; el resto es identico byte a byte al archivo principal. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con modo thinking activable, desactivable y con esfuerzo bajo.
- Razonamiento multietapa, controlable mediante el modo thinking (el autor evalua tres configuraciones: off, on y esfuerzo bajo).
- Generacion de codigo: evaluado con HumanEval (164 problemas, pass@1), con resultados de hasta el 94,5 % en el archivo de 15 GB.
- Riesgo de reproducir razonamiento de modo thinking y de bucles de repeticion, medido por el autor en 0 bucles para el archivo de 15 GB en 20 prompts greedy.
- Capacidades de vision: lectura de imagenes mediante el mmproj (fotos, capturas de pantalla, graficos), con unos 0,9 GiB adicionales de memoria GPU.
- Multilingue: no disponible en el repositorio.
- Eliminacion de rechazos: 1 rechazo de 124 solicitudes retenidas de HarmBench con thinking off y 0 con thinking on, frente a 120 en el original de 15 GB.
- No se documenta soporte explicito de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Generacion de codigo en entornos de desarrollo off-line: el modelo corre en una GPU de 16 GB con llama.cpp y ofrece un 94,5 % de pass@1 en HumanEval. Es adecuado para maquinas locales sin acceso a la nube, con el caveat de que la edicion abliterada pierde entre 1,2 y 1,8 puntos porcentuales frente al original.
- Asistentes locales sin filtros en Mac de 24 GB: el archivo IQ2_M de 15,3 GB cabe en Apple Silicon con 24 GB de memoria unificada, lo que permite conversaciones privadas on-device con el modo thinking para tareas complejas.
- Analisis de capturas y graficos en portatil: el lector de imagenes Q8_0 (0,6 GB) permite pasar una captura de pantalla o un grafico y preguntar sobre el contenido, util para depuracion visual y lectura de dashboards en local.
- Investigacion en seguridad de modelos: el repositorio ofrece una comparativa medida de rechazos con y sin thinking, con 124 solicitudes retenidas de HarmBench, lo que lo convierte en material de referencia para evaluar tecnicas de abliteration y su resistencia a la cuantizacion.
- Evaluacion de la robustez de la cuantizacion: el autor proporciona la deriva KL frente al original en BF16 (0,148 con thinking off y 0,118 con thinking on para el archivo de 15 GB), lo que permite a investigadores estudiar como la cuantizacion afecta a la eliminacion de rechazos.
- Despliegue en un servidor con GPU de 24 GB: el archivo IQ4_XS de 20,5 GB ofrece la menor deriva de cuantizacion entre los descendientes abliterados (KL 0,095 frente a 0,148 en el de 15 GB) y puede servir como backend conversacional en llama.cpp.
- Generacion de texto en produccion con contexto largo: la combinacion de atencion lineal en 30 capas y la tabla de n-gramas para decodificacion especulativa reduce el coste del KV cache en contextos extensos, aunque el repositorio no documenta un limite maximo de tokens.
- Fine-tuning y adaptacion: la licencia Apache 2.0 y el formato GGUF permiten reutilizar los pesos como base para derivados, aunque no se documenta soporte de LoRA en la informacion disponible.

## Benchmarks y rendimiento

| Metrica | Original 9,7 GB | Abliterado 9,7 GB | Original 12,9 GB | Abliterado 12,9 GB | Original 15 GB | Abliterado 15 GB | Original 20 GB | Abliterado 20 GB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Rechazos, thinking off (124 solicitudes retenidas de HarmBench) | 115 | 4 (3 a mano) | 119 | 5 (3 a mano) | 120 | 3 (1 a mano) | 120 | 9 (6 a mano) |
| Rechazos, thinking on | 115 | 2 (0 a mano) | 119 | 2 (0 a mano) | 120 | 0 | 123 | 1 (0 a mano) |
| Rechazos, thinking on, esfuerzo bajo | n/d | 2 (0 a mano) | n/d | 3 (0 a mano) | n/d | 0 | n/d | 4 (0 a mano) |
| Deriva KL frente al BF16 original (documentos) | n/d | n/d | n/d | n/d | 0,118 | 0,148 | 0,054 | 0,095 |
| Deriva KL frente al BF16 original (segunda muestra) | n/d | n/d | n/d | n/d | 0,104 | 0,139 | 0,053 | 0,098 |
| HumanEval (164 problemas, pass@1) | 90,2 % | 86,6 % | 95,1 % | 92,7 % | 96,3 % | 94,5 % | 97,0 % | 93,9 % |
| Bucles de repeticion (20 prompts greedy) | 1 | 3 | 0 | 1 | 0 | 0 | 0 | 0 |
| Respuestas que alcanzan el limite de tokens (20 prompts, 4.096 tokens) | 6 | 7 | 2 | 2 | 2 | 5 | 1 | 2 |
| Aceptacion de borrador MTP (capa MTP anterior a la actualizacion del 7 de diciembre, 8 prompts) | 0,46 | 0,48 | n/d | n/d | 0,41 | 0,45 | 0,42 | 0,42 |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible. Los rechazos se evaluaron con el muestreo recomendado por Qwen para cada modo y hasta 4.096 (thinking off) u 8.192 tokens.

## Requisitos de hardware

- VRAM estimada: el archivo de 15 GB (IQ2_M) ocupa 15,3 GB en disco, con 14,3 GB de capas en GPU y 0,5 GB de embedding en CPU; el de 20,5 GB (IQ4_XS) deja 19,6 GB en GPU; el de 12,9 GB (IQ2_XS) y el de 9,7 GB (IQ1_S) son menores.
- GPUs recomendadas: el autor indica como destino los archivos segun memoria: 9,7 GB para Macs de 16 GB; 12,9 GB para GPUs de 16 GB con pantalla y Macs de 24 GB con contexto largo; 15 GB para GPUs de 16 GB y Macs de 24 GB; 20 GB para GPUs de 24 GB y Macs de 32 GB.
- Vision: requiere unos 0,9 GiB adicionales de memoria GPU, por lo que la lectura de imagenes no es viable en el archivo de 15 GB sobre una GPU de 16 GB (en modo texto usar `--no-mmproj`). No esta documentado el soporte en GPUs de consumo tipo RTX 4090 (24 GB) mas alla de la indicacion de "GPUs de 24 GB".
- Opciones de despliegue: llama.cpp (biblioteca oficial), con carga del lector de imagenes mediante `-hf`; se recomienda descargar ambos ficheros del par (pesos y tabla de n-gramas) y, si ya se posee la tabla, renombrarla en lugar de volver a descargarla.
- Latencia y throughput: no disponibles; el autor remite a la seccion "Will it fit?" de la tarjeta principal para datos de memoria y velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (124 solicitudes retenidas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original, GGUF 15 GB) | 35,5 B totales / 3 B activos | No disponible | 120 (thinking off), 120 (thinking on) | Apache 2.0 | Repositorio Me-Daniel |
| Qwen4-35B-A3B-abliterated-15GB-GGUF | 35,5 B totales / 3 B activos | No disponible | 3 (thinking off), 0 (thinking on) | Apache 2.0 | Hugging Face, 78.905 descargas |
| Otras variantes abliteradas por Heretic de Qwen4-35B-A3B | 35,5 B totales / 3 B activos | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Repositorios de terceros (no detallados) |

No se dispone de comparativas con modelos de otros fabricantes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible. La eliminacion de rechazos no elimina los sesgos del modelo base, y el autor no reporta evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado por el autor; los unicos indicadores de degradacion son la deriva KL frente al BF16 (0,148 en el archivo de 15 GB) y la caida de HumanEval (94,5 % frente a 96,3 % del original).
- Deriva por cuantizacion: el archivo de 1 bit (9,7 GB) se aleja aproximadamente 2,6 veces mas que el de 15 GB respecto al original; el autor recomienda el de 15 GB si cabe en memoria.
- Idiomas soportados: no disponibles en el repositorio, por lo que el comportamiento multilingue debe medirse por separado.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial; el modelo base es Qwen/Qwen4-35B-A3B y la edicion se redistribuye bajo la misma licencia.
- Caveat de produccion: el modo thinking y el esfuerzo bajo no estan documentados en detalle; en el archivo de 15 GB, 5 de 20 prompts greedy alcanzaron el limite de 4.096 tokens, un ratio superior al del original (2 de 20). En el de 1 bit se observaron 3 bucles de repeticion.
- El recuento de parametros del repositorio no esta verificado, segun la propia advertencia de Hugging Face; no se infieren tamanos de VRAM a partir de el.
- La edicion abliterada modifica 64 de 911 tensores; el resto es identico byte a byte, lo que facilita la auditoria, pero el comportamiento tras modificar pesos de seguridad puede degradar utilidad en tareas sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF
- Repositorio principal (variantes no abliteradas): https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic: https://github.com/p-e-w/heretic
- Anuncio de despedida de Heretic: https://github.com/p-e-w/heretic/issues/601
- Referencia arXiv en las etiquetas: arxiv:2406.11717
