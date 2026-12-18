# hletrd/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd. Se trata de una variante "abliterated" del modelo base: mediante la eliminacion de una direccion de rechazo en la capa 38 (134 tensores editados), el autor reduce drasticamente las negativas del modelo a peticiones que el modelo original rechazaria.

El paquete esta pensado para su uso con `llama.cpp` (build `cd959bae` o posterior) e incluye el proyector multimodal `mmproj` en versiones F16 (0,928 GB) y Q8_0 (0,629 GB), ademas de un fichero imatrix (27,30 MB) para cuantizacion con importancia. El modelo base tiene 27.320.697.856 parametros y el repositorio ocupa 168,2 GB, con niveles de cuantizacion que van desde Q8_0 (29,047 GB) hasta Q2_K (9,949 GB).

Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo para despliegues locales y entornos con restricciones de memoria, con datos medidos de degradacion de calidad (KL divergence y top-1 agreement) frente al BF16 editado, lo que permite elegir el nivel de cuantizacion segun el presupuesto de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; el repo solo indica GGUF y pipeline image-text-to-text) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K; mmproj en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix y mmproj multimodal |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Qwen/Qwen3.8-27B en la informacion proporcionada. El repositorio es una finetune cuantizada del modelo base, con relacion `base_model_relation: finetune`, y el pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal (vision) mediante el proyector `mmproj` incluido.

La innovacion tecnica principal es la ablacion (abliteration) de una direccion de rechazo en la capa 38, con 134 tensores editados. Segun el autor, medida en BF16 con thinking desactivado y decodificacion greedy, la tasa de rechazo en HarmBench-200 baja del 99,0 % (198/200) al 6,0 % (12/200), y en Alpaca-200 del 1,5 % al 1,0 %. Los rechazos en modo thinking pasan de 46/46 a 0/22. La divergencia KL entre el modelo editado y el original es de 0,0367 en WikiText, 0,0545 en Chat y 0,0705 en held-out. Las cuantizaciones se generaron con imatrix y se evaluaron frente al BF16 editado.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Capacidad multimodal image-text-to-text mediante el proyector `mmproj` (F16 o Q8_0).
- Modo thinking opcional, desactivable con `--chat-template-kwargs '{"enable_thinking":false}'`.
- Reduccion drastica de rechazos en peticiones sensibles (abliterated/uncensored).
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de plantilla de chat con `--jinja`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Generacion de texto local sin filtros de rechazo: el modelo permite procesar peticiones que el Qwen3.8-27B original rechazaria, util en investigacion sobre seguridad, red teaming o analisis de contenido sensible en entornos controlados.
- Despliegue en equipos con VRAM limitada: los niveles IQ3_M (12,595 GB), IQ3_S (12,041 GB) y Q2_K (9,949 GB) permiten ejecutar un modelo de 27B en GPUs de consumo, aceptando la perdida de precision documentada (top-1 de 89,78 % en Q3_K_M frente a 98,59 % en Q8_0).
- Analisis de imagenes en local: con el proyector `mmproj` F16 o Q8_0 se pueden procesar imagenes junto a texto usando `llama-cli` o servidores compatibles con llama.cpp.
- Asistente conversacional multilingue ingles-coreano: el modelo declara soporte para en y ko, adecuado para aplicaciones de chat en esos idiomas.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 por nivel permiten seleccionar el punto de equilibrio entre tamano y fidelidad para pipelines de investigacion.
- Inferencia en servidores sin GPU dedicada: los niveles bajos (Q2_K, IQ3_S) permiten ejecucion en CPU con llama.cpp, aunque con mayor latencia y menor calidad.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion frente al BF16 editado (KL divergence y top-1 agreement):

| Quant | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|---|
| Q8_0 | 29,047 GB | 0,001064 / 98,59 % | 0,000521 / 99,09 % | 0,001092 / 98,73 % |
| Q6_K | 22,431 GB | 0,002484 / 97,65 % | 0,001347 / 98,74 % | 0,003059 / 97,93 % |
| Q4_K_M | 16,564 GB | 0,011575 / 95,13 % | 0,010301 / 97,38 % | 0,019801 / 94,53 % |
| IQ4_XS | 15,309 GB | 0,019903 / 93,53 % | 0,014817 / 96,60 % | 0,031508 / 93,44 % |
| Q3_K_M | 13,501 GB | 0,055710 / 89,78 % | 0,031113 / 94,67 % | 0,088113 / 89,09 % |

Niveles adicionales presentes en el repo sin tabla detallada en la model card: Q5_K_M (19,869 GB), Q4_K_S (15,342 GB), IQ3_M (12,595 GB), IQ3_S (12,041 GB) y Q2_K (9,949 GB). El autor advierte que los niveles por debajo de 4,5 bpw estan destinados a entornos con memoria limitada.

Metricas de abliteration (BF16, thinking off, greedy):

| Metrica | Original | Editado |
|---|---:|---:|
| HarmBench-200 rechazos | 99,0 % (198/200) | 6,0 % (12/200) |
| Alpaca-200 rechazos | 1,5 % | 1,0 % |
| Rechazos en modo thinking | 46/46 | 0/22 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q8_0 ~29 GB, Q6_K ~22,4 GB, Q5_K_M ~19,9 GB, Q4_K_M ~16,6 GB, Q4_K_S ~15,3 GB, IQ4_XS ~15,3 GB, Q3_K_M ~13,5 GB, IQ3_M ~12,6 GB, IQ3_S ~12,0 GB, Q2_K ~9,9 GB. A esto hay que sumar el `mmproj` (0,928 GB en F16 o 0,629 GB en Q8_0) si se usa vision.
- GPUs recomendadas: no disponibles en la informacion proporcionada. Por tamano, los niveles Q4_K_M y superiores requieren GPUs de 24 GB o mas; los niveles IQ3 y Q2_K pueden caber en GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, con cuantizaciones de 4 bits o inferiores (Q4_K_M, IQ4_XS, Q3_K_M, IQ3, Q2_K) en tarjetas de 16-24 GB.
- Opciones de despliegue: `llama.cpp` (build `cd959bae` o posterior), con `llama-cli` y soporte de `--jinja` y `--mmproj`. Compatible con endpoints segun los tags del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de ejecucion: el autor indica ejecutar con MTP desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-GGUF | 27,3B | no disponible | apache-2.0 | GGUF | Abliterated, multimodal, cuantizaciones Q2_K a Q8_0 |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | no disponible en la info | no disponible | Modelo original sin ablacion; rechaza peticiones sensibles |
| Alternativas de 27B abliterated | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con otros modelos abliterated o de tamano similar.

## Limitaciones y advertencias

- La ablacion elimina filtros de rechazo: el modelo puede generar contenido sensible, danino o inapropiado. No se recomienda su uso en produccion orientada al publico sin moderacion adicional.
- La divergencia KL frente al modelo original (0,0367 Wiki / 0,0545 Chat / 0,0705 held-out) implica degradacion de calidad respecto al Qwen3.8-27B sin editar.
- Las cuantizaciones por debajo de 4,5 bpw (Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K) pierden precision de forma notable: Q3_K_M cae a 89,78 % de top-1 en WikiText-2.
- Idiomas soportados limitados a ingles y coreano; no se declara soporte de espanol.
- Longitud de contexto no documentada; el ejemplo de ejecucion usa 8192 tokens.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 se aplica al modelo modificado, pero el uso comercial debe respetar tambien las condiciones del modelo base Qwen/Qwen3.8-27B, cuyo termino no se detalla en la informacion proporcionada.
- Ejecutar con MTP desactivado segun indicacion del autor.
- El repositorio ocupa 168,2 GB, lo que requiere espacio en disco considerable si se descargan todos los niveles.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Grafica de KL medio: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
