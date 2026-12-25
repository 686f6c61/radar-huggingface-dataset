# Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la colección de cuantizaciones GGUF publicada por Me-Daniel del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo mixto de mezcla de expertos (MoE) de 95 mil millones de parámetros totales y 6,7 mil millones de parámetros activos por token, desarrollado por Mistral junto con NVIDIA. El objetivo del repositorio es hacer viable la ejecución local del modelo en tarjetas gráficas de 24, 32, 40 y 48 GB y en Macs con Apple Silicon de 48 y 64 GB, mediante cuatro ficheros GGUF de 26,8, 30,7, 36,3 y 41,4 GB.

La relevancia del repositorio reside en el trabajo de compresión diferencial: cada fichero está optimizado con una métrica de divergencia KL frente al modelo original, con resultados medidos en prompts retenidos, y se compara explícitamente con las cuantizaciones de Unsloth (UD-IQ2_XXS, UD-IQ3_XXS). La arquitectura combina 8 capas de atención con 32 capas recurrentes de estado fijo, lo que hace que ampliar el contexto de 32K a 128K solo requiera unos 1,1 GiB adicionales de memoria. El repositorio suma 81.616 descargas y está etiquetado como compatible con llama.cpp, Apple Silicon y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (8 capas de atención y 32 capas recurrentes de estado fijo; mezcla de expertos con 6,7B activos) |
| Parametros totales | 95.192.439.439 (95,2 mil millones) |
| Parametros activos | 6,7 mil millones por token |
| Longitud de contexto | 32K y 128K verificados (el salto de 32K a 128K consume aproximadamente 1,1 GiB extra) |
| Tipos de cuantizacion | DMix-IQ2_XXS (26,8 GB), DMix-Q2_K (30,7 GB), DMix-IQ3_XXS (36,3 GB), DMix-Q3_K_S (41,4 GB); mezcla de tipos Q2_K, Q3_K_S, Q4_K, Q8_0 e IQ; pesos del experto down-projection en MXFP4 sin modificar en 5 capas del fichero de 41,4 GB |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp, release b13445 o superior) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parámetros con 6,7B activos por token, publicado por Mistral en colaboración con NVIDIA. La arquitectura es híbrida: 8 capas de atención y 32 capas recurrentes con estado de tamaño fijo. Esta combinación explica que el cache de contexto de Ky solo crezca en las capas de atención, de modo que ampliar la ventana de 32K a 128K solo suma unos 1,1 GiB, una ventaja frente a transformers convencionales donde el cache de KV crece linealmente con el contexto en todas las capas.

Los datos de entrenamiento del modelo base no se detallan en la información disponible (no se indica el número de tokens ni la composición del dataset ni si se aplicó RLHF o DPO). El trabajo específico de este repositorio es de cuantización y compresión diferencial: el autor reconstruye las up-projections de los expertos y mide la divergencia KL media respecto al original en prompts retenidos, lo que permite ofrecer ficheros de menor tamaño con una fidelidad superior a la de las cuantizaciones estándar de referencia de Unsloth al mismo tamaño (0,127 frente a 0,168 en el fichero de 26,8 GB).

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en el Hub) en modo texto; la model card indica "text only for now".
- Razonamiento matemático: 0,950-0,975 de puntuación en GSM8K entre las cuatro cuantizaciones (el original obtiene 0,960).
- Seguimiento de instrucciones: 0,865-0,900 en IFEval (el original obtiene 0,905).
- Contexto largo: ventana de 128K con coste incremental bajo gracias a las capas recurrentes.
- Ejecución en Apple Silicon (Metal) y en GPU NVIDIA mediante llama.cpp.
- Compatible con endpoints (tag "endpoints_compatible") y con la librería gguf.
- Soporte de tool calling, function calling, agentes, visión, audio o modo de pensamiento: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en estaciones de trabajo con RTX 5090 (32 GB): usar el fichero de 26,8 GB o 30,7 GB para asistente de código y chat con 32K o 128K de contexto, dejando entre 2,6 y 5,9 GiB libres en la GPU.
- Servidores con A100 40GB: desplegar el fichero de 36,3 GB (KL 0,059) para tareas de razonamiento matemático y seguimiento de instrucciones con fidelidad casi idéntica al modelo original.
- Infraestructura con RTX 6000 Ada, RTX PRO 6000 o L40S (48 GB): usar el fichero de 41,4 GB (KL 0,046, MXFP4 sin retocar en 5 capas) como sustituto del original de 58 GB en producción.
- Macs de 64 GB o más con Apple Silicon: el fichero de 41,4 GB ocupa unos 38,3-39,4 GiB, apto para desarrollo local con 128K de contexto.
- Macs de 48 GB: el fichero de 30,7 GB ocupa unos 28,3-29,5 GiB, dentro del límite por defecto de GPU (32 o 36 GiB) de un Mac de 48 GB.
- GPU de 24 GB con 32 GB de RAM de sistema: llama.cpp con `--fit` automático mantiene parte de los expertos en RAM del sistema, útil para prototipado con el fichero de 26,8 GB aunque más lento que en GPU completa.
- Atención al cliente o asistentes conversacionales: el modelo está etiquetado como conversacional y soporta turnos múltiples con 32K-128K de contexto, con la ventaja de que el coste de memoria por contexto adicional es bajo.
- Tareas de evaluación comparativa: usar los cuatro ficheros para medir el impacto de la cuantización en GSM8K e IFEval (diferencias de 0,015-0,050 en IFEval según el tamaño).

## Benchmarks y rendimiento

| Metrica | Original | 26,8 GB (IQ2_XXS) | 30,7 GB (Q2_K) | 36,3 GB (IQ3_XXS) | 41,4 GB (Q3_K_S) |
|---|---|---|---|---|---|
| Divergencia KL (mas baja = mejor) | 0 | 0,127 | 0,092 | 0,059 | 0,0460 |
| GSM8K (200 prompts) | 0,960 | 0,950 | 0,965 | 0,960 | 0,975 |
| IFEval (200 prompts) | 0,905 | 0,865 | 0,870 | 0,880 | 0,900 |
| Tamano en disco | 58,0 GB | 26,8 GB | 30,3 GB (antes 30,7) | 35,7 GB (antes 36,3) | 41,1 GB (antes 41,4) |

Nota: la divergencia KL de 26,8 GB es un 24% inferior a la del fichero UD-IQ2_XXS de Unsloth del mismo tamaño (0,168). El UD-IQ3_XXS de Unsloth tiene KL 0,0537 y necesita 0,32 GB más de VRAM que el fichero de 41,4 GB. En GSM8K el autor indica que no encontró diferencias significativas entre ficheros; en IFEval solo el fichero de 26,8 GB presenta una pérdida detectable, mientras que para el de 30,7 GB el intervalo de confianza al 95% es -0,075 a +0,005. El repositorio indica que los resultados comparan estos ficheros con otras ocho cuantizaciones públicas.

## Requisitos de hardware

| Maquina | Fichero | VRAM / memoria GPU, 32K / 128K |
|---|---|---|
| 32 GB NVIDIA (RTX 5090) | 26,8 GB DMix-IQ2_XXS | 25,9 / 27,0 de 31,8 GiB |
| 32 GB NVIDIA dedicada solo al modelo | 30,7 GB DMix-Q2_K | 29,2 / 30,3 de 31,8 GiB |
| 40 GB NVIDIA (A100 40GB) | 36,3 GB DMix-IQ3_XXS | 34,1 / 35,3 de 40 GiB |
| 48 GB NVIDIA (RTX 6000 Ada, RTX PRO 6000, L40S, A6000) | 41,4 GB DMix-Q3_K_S | 39,1 / 40,3 de 48 GiB |
| 24 GB NVIDIA con 32 GB o mas de RAM de sistema | 26,8 GB DMix-IQ2_XXS | no medido |
| Mac de 48 GB | 30,7 GB DMix-Q2_K | unos 28,3 / 29,5 de 32 o 36 GiB |
| Mac de 48 GB con mas memoria para otras apps | 26,8 GB DMix-IQ2_XXS | unos 25,0 / 26,2 de 32 o 36 GiB |
| Mac de 64 GB o mas | 41,4 GB DMix-Q3_K_S | unos 38,3 / 39,4 de 43 GiB o mas |

- Las medidas NVIDIA son de `nvidia-smi` en un RTX PRO 6000 tras cargar el modelo, antes de peticiones, con llama.cpp b13448 (3ea58b12), todas las capas en GPU y cache F16. Los 31,8 GiB de una tarjeta de 32 GB son memoria utilizable declarada, no medida.
- Las medidas Mac son sumas de buffers Metal en un Mac M5 Pro de 48 GB (llama.cpp master, flash attention activado, cache F16, un slot). La versión anterior del fichero de 30,7 GB generaba a unos 22 tokens por segundo; las filas marcadas "sobre" combinan el cache y la memoria de cómputo medidas con los pesos de otros ficheros.
- En GPU de 24 GB, `--fit` de llama.cpp (activado por defecto) mantiene lo que cabe y mueve capas de expertos a RAM del sistema; el autor no mide la penalización de velocidad, pero indica que es más lento que tener el modelo en GPU.
- En Mac de 48 GB, para el fichero de 36,3 GB hay que subir el límite por defecto con `sudo sysctl iogpu.wired_limit_mb=<MB>` (efectivo hasta el siguiente reinicio).
- Despliegue: llama.cpp (release b13445 o superior), `llama-server`; el autor no menciona vLLM, Ollama ni TGI para este repositorio. Latencia y throughput solo se conocen en Mac: ~22 tokens/s con el fichero de 30,7 GB generando.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Divergencia KL / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview GGUF (este repo) | 95B totales, 6,7B activos | 32K / 128K | KL 0,046-0,127 según fichero; GSM8K 0,950-0,975; IFEval 0,865-0,900 | mistral-5-ecosystem-open-weight-license | GGUF en HF, 81.616 descargas |
| UD-IQ2_XXS de Unsloth (mismo tamano 26,8 GB) | 95B totales, 6,7B activos | no disponible | KL 0,168 (24% peor que el fichero de 26,8 GB de este repo) | no disponible | cuantizacion GGUF publica |
| UD-IQ3_XXS de Unsloth (mismo rango, ~41 GB) | 95B totales, 6,7B activos | no disponible | KL 0,0537 y 0,32 GB mas de VRAM que el fichero de 41,4 GB | no disponible | cuantizacion GGUF publica |
| Qwen4-35B-A3B (Me-Daniel GGUF, 20 GB) | 35B totales, 3B activos | no disponible | no disponible | no disponible | GGUF en HF, cabe entero en 24 GB o Mac de 32 GB |
| Modelo original mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 6,7B activos | 128K (referencia de la card) | KL 0 (base); GSM8K 0,960; IFEval 0,905; 58,0 GB | mistral-5-ecosystem-open-weight-license | pesos originales en HF |

El autor no aporta datos de otros modelos comparables fuera de las dos cuantizaciones de Unsloth y el Qwen4-35B-A3B mencionado en la card.

## Limitaciones y advertencias

- Solo texto: la model card indica explícitamente "Text only for now"; no hay soporte de visión, audio ni multimodal.
- El fichero de 26,8 GB pierde calidad medible en IFEval (0,865 frente a 0,905 del original), aunque su pérdida en GSM8K no se detecta.
- El fichero de 30,7 GB está muy cerca de presentar pérdida en IFEval (-0,035, IC 95% -0,075 a +0,005) y solo conviene usarlo si la GPU de 32 GB se dedica exclusivamente al modelo.
- Licencia "mistral-5-ecosystem-open-weight-license": hay que revisar los términos en LICENSE.md antes de uso comercial; no es una licencia permisiva estándar.
- No se dispone de información sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- Riesgo de alucinación estándar en modelos generativos: no se han publicado evaluaciones de fidelidad factual.
- En Mac, el límite por defecto de memoria de GPU (32 o 36 GiB en un equipo de 48 GB) impide cargar el fichero de 36,3 GB sin cambiar `iogpu.wired_limit_mb`.
- El modelo requiere llama.cpp b13445 o superior; versiones anteriores no lo soportan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md dentro del repositorio
- Repositorio relacionado del autor: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Cuantizaciones de referencia de Unsloth: no disponible (el autor no proporciona URL en la información recogida)
- Paper, blog, demo y repositorio de código: no disponible
