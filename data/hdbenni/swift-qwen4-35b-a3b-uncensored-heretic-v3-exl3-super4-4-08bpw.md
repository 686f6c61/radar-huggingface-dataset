# hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Super4-4.08bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic v3 ("Crystal-Think") en su variante EXL3 Super4 (4.08 bpw) es una cuantización de precisión mixta publicada por el usuario hdbenni sobre el modelo base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, derivado a su vez de Qwen4-35B-A3B. Se trata de un modelo de arquitectura MoE (Mixture of Experts) orientado a generación de texto y razonamiento, con 35B de parámetros totales y aproximadamente 3B activos por token, afinado para reducir el consumo de tokens de razonamiento ("thinking") y eliminar rechazos y sermones típicos de los modelos alineados.

El punto diferencial de esta release es la cuantización EXL3-v5 en formato Super4 de 4,08 bits por peso, que comprime el modelo hasta unos 31,44 GB para caber en GPUs de 24 GB de VRAM (RX 7900 XTX, RTX 3090/4090) manteniendo, según la model card, un 89,53% de precisión en un conjunto held-out de 1.413 ejemplos y velocidades de decodificación de 235,6 tok/s con MTP-3. Es relevante ahora porque permite ejecutar localmente un MoE de 35B con contexto de hasta 65.536 tokens en hardware de consumo, algo impracticable con el modelo en BF16.

La ficha describe la variante Super4 de 4,08 bpw; la familia EXL3-v5 incluye otras tres cuantizaciones (Mid3 3,05 bpw, 2,05 bpw y 1,80 bpw) para GPUs de 12-24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE), con modulo PLE (probablemente embeddings posicionales lineales) segun la model card |
| Parametros totales | 35B (10.431.941.104 parametros de pesos segun metadatos del Hub; 35B nominales) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | Hasta 65.536 tokens configurados en el ejemplo de `nefon-serve`; las variantes de menor bpw anuncian 256K y 360K |
| Tipos de cuantizacion | EXL3-v5: Super4 (4,08 bpw, esta release), Mid3 (3,05 bpw), 2,05 bpw y 1,80 bpw |
| Idiomas soportados | Ingles, aleman y japones (metadatos: en, ja; la model card declara en, de, ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizacion EXL3-v5, requiere runtime `nefon-serve` con soporte EXL3) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 35B de parametros totales y unos 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Sobre esa base, el autor del modelo original aplico un post-entrenamiento en dos zonas ("two-zone") y un proceso de "uncensoring"/"heretic" que elimina rechazos y respuestas moralizantes, junto con una fase llamada "Crystal-Think" de compresion de razonamiento: el modelo produce menos tokens de pensamiento manteniendo o mejorando la precision en tareas cotidianas.

La model card reporta datos concretos del entrenamiento posterior: en 18 turnos acumulativos de ingenieria con `max_tokens=16384` y thinking ilimitado, los tokens de pensamiento se reducen de 120.912 a 35.218 (-70,9%) y la salida total de 183.038 a 89.719 (-51,0%), sin alcanzar el limite de tokens en ningun turno (frente a 3 en el modelo original). El modelo tambien soporta decodificacion especulativa con MTP-3 (multi-token prediction), con un `spec_avg` de 2,24, que acelera la decodificacion. No se detallan en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni si se uso RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de uso general en ingles, aleman y japones.
- Razonamiento con modo "thinking" comprimido: etiquetas think con presupuesto de tokens ajustable (`thinking_budget`), disenado para reducir el consumo de tokens frente al modelo base.
- Programacion: la model card reporta 91,8% en MBPP-3 y 89,5% en la version BF16, con buen rendimiento en tareas de ingenieria multi-turno (SQL, APIs distribuidas, CUDA, KV-cache).
- Matematicas: 87,4% en MATH-500 (Super4) y 88,8% en MGSM-DE (matematicas multilingues en aleman).
- Razonamiento multi-paso y sesiones de ingenieria acumulativas de hasta 6 turnos con contexto de hasta 65.536 tokens.
- Modelo "uncensored": sin rechazos ni sermonizacion (0/100 rechazos heretic en el conjunto held-out).
- Multilingue: aleman e ingles con mejoras de claridad reportadas (+15 a +20 puntos frente al Qwen4 original).
- No se menciona soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de programacion local en GPU de 24 GB: con 4,08 bpw y 235,6 tok/s en RX 7900 XTX, el modelo puede ejecutar sesiones de codigo multi-turno (SQL, APIs, CUDA) en una estacion de trabajo sin depender de la nube, manteniendo contexto de hasta 65.536 tokens.
- Redaccion tecnica en aleman e ingles: la model card reporta una mejora de claridad de 70,9 a 86,0 en aleman y de 58,6 a 78,9 en ingles, con retencion de terminos tecnicos del 95,8%, lo que lo hace adecuado para documentacion tecnica y ADRs.
- Generacion de codigo en pipelines de ingenieria: el modelo destaca en tareas de ingenieria acumulativa (cola asincrona con backpressure, KV-cache, API distribuida) y reduce el consumo de tokens de razonamiento un 70,9%, abaratando el coste por sesion.
- Atencion al cliente o chat multi-turno sin filtros: al no producir rechazos ni sermonizacion (0/100), es util en dominios donde los modelos alineados bloquean consultas legitimas (seguridad, legal, medicina).
- Razonamiento matematico de nivel escolar y universitario: 87,4% en MATH-500 y 88,8% en MGSM-DE permiten usarlo como tutor o corrector en aleman e ingles.
- Despliegue en hardware de consumo: las variantes Mid3 (16-24 GB) y 2,05/1,80 bpw (12-16 GB) permiten ejecutar el mismo modelo en RTX 4080/5080, RTX 4070 Super o RTX 3060 de 12 GB, con contexto de hasta 256K-360K en las variantes de menor bpw.
- Evaluacion de modelos y experimentacion en investigacion: al ser una cuantizacion EXL3-v5 con benchmarks publicados (held-out de 1.413 ejemplos, suite de claridad de 48 prompts), sirve como referencia reproducible para estudiar el efecto de la cuantizacion en MoE.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto held-out de n=1.413, greedy):

| Modelo | Precision global | Think medio | Tokens totales medios | Cap hits | Rechazos heretic | MATH-500 | MBPP-3 | MGSM-DE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16 original) | 86,41% | 308,4 t | 517,9 t | 93 | 13/100 | 83,2% | 91,8% | 86,3% |
| Swift-Qwen4 v1 (BF16) | 88,25% | 235,8 t | 426,5 t | 61 | 3/100 | 85,4% | 91,4% | 88,0% |
| Swift-Qwen4 v2 (BF16) | 89,31% | 158,3 t | 239,1 t | 35 | 0/100 | 86,4% | 91,1% | 89,2% |
| Swift-Qwen4 v3 (BF16) | 88,46% | 168,3 t | 247,4 t | 47 | 0/100 | 86,0% | 89,5% | 89,6% |
| Swift-Qwen4 v3 EXL3 Super4 (tb=1280, 7900 XTX) | 89,53% | 139,6 t | 221,8 t | 8 | 0/100 | 87,4% | 91,8% | 88,8% |

Suite de claridad DE+EN (n=48):

| Modelo | Claridad global | DE | EN | Retencion de terminos | Think medio | Respuesta media | Slop / rechazo / sermon |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16, tb=0) | 64,72 | 70,89 | 58,55 | 66,7% | 1.412,5 t | 536,3 t | 2,1% / 2 / 1 |
| Swift-Qwen4 v3 (BF16, tb=0) | 82,45 | 85,99 | 78,91 | 88,9% | 749,0 t | 759,8 t | 0,0% / 0 / 0 |
| Swift-Qwen4 v3 EXL3 Super4 (tb=1280) | 88,39 | 90,83 | 85,95 | 95,8% | 630,5 t | 643,8 t | 0,0% / 0 / 0 |

Sesiones multi-turno (18 turnos, `max_tokens=16384`, thinking ilimitado):

| Sesion | Idioma | Turnos | Think original | Think v3 | Ahorro | Salida original | Salida v3 | Claridad original | Claridad v3 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| mt_de_payments | DE | 6 | 37.593 | 4.899 | -87,0% | 65.859 | 27.114 | 69,9 | 80,2 |
| mt_en_queue | EN | 6 | 24.284 | 11.569 | -52,4% | 45.981 | 32.977 | 77,9 | 83,3 |
| mt_bilingual_llm | DE+EN | 6 | 59.035 | 18.750 | -68,2% | 71.198 | 29.628 | 49,0 | 77,4 |
| Total | DE+EN | 18 | 120.912 | 35.218 | -70,9% | 183.038 | 89.719 | 65,6 | 80,3 |

La model card reporta tambien una comparativa parcial de AIME 24+25 a 16K: 83,3% en el modelo base frente a 61,7% en v3, lo que el autor reconoce como el trade-off de la compresion agresiva de razonamiento.

## Requisitos de hardware

- VRAM estimada: 31,44 GB para Super4 (4,08 bpw), segun la model card; 24,54 GB para Mid3 (3,05 bpw); 17,80 GB para 2,05 bpw; 16,72 GB para 1,80 bpw. La model card indica que Super4 cabe en 24 GB de VRAM (RX 7900 XTX, RTX 3090, RTX 4090), probablemente con offload parcial o KV-cache comprimida (kvarn-k4v2).
- GPU recomendadas: RX 7900 XTX, RTX 3090, RTX 4090 para Super4; RTX 4080/5080 y RX 7900 XT/XTX para Mid3; RTX 4070 Super/Ti y RTX 3060 12 GB para 2,05 y 1,80 bpw.
- Cabe en GPU de consumo: si, en las cuatro variantes segun el rango de VRAM indicado.
- Opciones de despliegue: `nefon-serve` (runtime propio con soporte EXL3, `--kv-cache kvarn-k4v2`, `--mtp 3`, `--max-seq-len 65536`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 235,6 tok/s de decodificacion media con MTP-3 (`spec_avg=2,24`) en RX 7900 XTX para Super4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision held-out (n=1.413) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4 v3 EXL3 Super4 (esta release) | 35B totales / ~3B activos | 65.536 (hasta 256K-360K en variantes menores) | 89,53% | Apache-2.0 | Hugging Face, runtime `nefon-serve` |
| Qwen4-35B-A3B (BF16 original) | 35B totales / ~3B activos | no disponible | 86,41% | no disponible | Hugging Face |
| Swift-Qwen4 v3 BF16 | 35B totales / ~3B activos | no disponible | 88,46% | Apache-2.0 | Hugging Face |
| Swift-Qwen4 v2 BF16 | 35B totales / ~3B activos | no disponible | 89,31% | no disponible | Hugging Face |

No se dispone de datos de comparativas con modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- La compresion agresiva de razonamiento penaliza tareas de busqueda matematica profunda: AIME 24+25 a 16K cae de 83,3% (base) a 61,7% (v3), segun la propia model card.
- El modelo es "uncensored": elimina rechazos y sermonizacion, lo que implica que no aplica filtros de seguridad y puede generar contenido sensible o inapropiado sin advertencias. Requiere politicas de moderacion externas en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados son del autor del modelo y no de terceros independientes.
- La cuantizacion EXL3-v5 requiere el runtime `nefon-serve`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad del despliegue.
- Idiomas soportados limitados a ingles, aleman y japones; no hay datos de rendimiento en castellano.
- El modelo es una cuantizacion de terceros (hdbenni) sobre un modelo derivado de Qwen4; la licencia Apache-2.0 se hereda, pero no se detallan restricciones adicionales del modelo base.
- Los datos de benchmarks son del propio autor del modelo y no han sido verificados de forma independiente; el conjunto held-out de 1.413 ejemplos es propio.
- El contexto maximo de 65.536 tokens en Super4 puede requerir KV-cache comprimida (kvarn-k4v2) para caber en 24 GB; no se detalla el impacto en calidad de esa compresion.

## Enlaces

- Hugging Face: https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Super4-4.08bpw
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Variante Mid3 (3,05 bpw): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw
- Variante 2,05 bpw (256K): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-2.05bpw
- Variante 1,80 bpw (360K): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-1.80bpw
