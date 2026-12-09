# bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-GGUF es la versión cuantizada en formato GGUF del finetune ThinkingCap sobre el modelo Qwen4-35B-A3B, desarrollada por BottleCap AI. El objetivo del modelo es reducir el coste de inferencia en modelos con razonamiento explícito: según la model card, recorta los tokens de salida un 29% de media manteniendo un 76,7% de precisión media frente al 77,9% del modelo base. Esta versión GGUF permite ejecutar el modelo en local con llama.cpp y runtimes compatibles como Ollama o LM Studio.

El modelo es multimodal (entrada de imagen y texto) y emplea una arquitectura MoE con cabecera MTP para decodificación especulativa. El checkpoint safetensors declara 56.376.690.560 parámetros totales, aunque el nombre comercial hace referencia a 35B-A3B (35B totales, 3B activos). Los GGUFs conservan la cabecera MTP, lo que permite acelerar la generación mediante drafting especulativo en llama.cpp.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas de 4 a 16 bits con métricas de degradación medidas frente al checkpoint BF16 servido por vLLM, algo poco habitual en publicaciones GGUF. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (familia Qwen4), con cabecera MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (segun safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | no disponible (el nombre indica 3B activos, sin desglose oficial en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q6_K, Q8_0, BF16 (mas mmproj f16 para vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en 3 ficheros por cuantizacion) + safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con capacidades multimodales (image-text-to-text). ThinkingCap es un finetune orientado a la eficiencia de tokens de razonamiento: la model card reporta una reduccion media del 29% en tokens de salida con una perdida de precision de 1,2 puntos porcentuales (76,7% frente a 77,9%). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la conservacion de la cabecera MTP (bloque `blk.40`) en los GGUFs, que habilita decodificacion especulativa con `--spec-type draft-mtp` en llama.cpp. Ademas, los cuants de bajo bit (Q4_K_M e IQ4_XS) se construyen con una importance matrix propia derivada de un corpus de calibracion con plantilla de chat, usando los mismos tipos por tensor que los cuants dinamicos de Unsloth para el modelo base. El tower de vision se distribuye por separado en el fichero `mmproj` en f16.

## Capacidades

- Generacion de texto y razonamiento con modo thinking eficiente en tokens (reduccion media del 29% en salida).
- Entrada de imagen (image-text-to-text) mediante el proyector multimodal `mmproj`.
- Razonamiento multimodal medido en benchmarks como RealWorldQA y ERQA.
- Razonamiento cientifico de nivel avanzado (evaluado en GPQA-Diamond).
- Decodificacion especulativa mediante cabecera MTP integrada.
- Compatibilidad con endpoints OpenAI a traves de `llama-server`.
- Soporte de conversacion multi-turno (pipeline conversational).
- Tool calling y soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento multimodal en local: analisis de imagenes junto con preguntas de texto usando `llama-mtmd-cli` con el `mmproj` f16, adecuado para entornos con requisitos de privacidad donde no se quiere enviar imagenes a la nube.
- Despliegue en estaciones de trabajo con GPU consumer: la variante IQ4_XS (32,0 GB, 19,9 GB sin tabla n-gram ni cabecera MTP) permite ejecutar el modelo en GPUs de 24-32 GB de VRAM con llama.cpp.
- Servicio compatible con OpenAI: `llama-server` expone un endpoint que incluye vision, lo que facilita integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI.
- Razonamiento cientifico asistido: el modelo mantiene precision en GPQA-Diamond (78,4% en BF16) con cuantizaciones Q4_K_M y Q6_K, util para tareas de divulgacion o apoyo a investigacion con verificacion humana.
- Reduccion de coste en pipelines de razonamiento: el recorte del 29% en tokens de salida disminuye directamente el coste por consulta en entornos de inferencia con facturacion por token.
- Prototipado rapido con Ollama o LM Studio: la deteccion automatica del `mmproj` en LM Studio habilita el boton de imagen sin configuracion adicional, adecuado para demos y evaluaciones internas.
- Aceleracion mediante decodificacion especulativa: en servidores con `llama-server` y `--spec-type draft-mtp --spec-draft-n-max 3` se puede reducir la latencia de generacion aprovechando la cabecera MTP.

## Benchmarks y rendimiento

Precision de los GGUFs frente al checkpoint BF16 servido por vLLM (razonamiento `low`, mismas prompts y muestreo, intervalos del 95% por bootstrap sobre preguntas):

| Fichero | RealWorldQA (765 preguntas) | GPQA-Diamond (198 preguntas) | ERQA (400 preguntas) |
|---|---|---|---|
| BF16 (referencia) | 81,7% (8 semillas) | 78,4% (8 semillas) | 61,9% (16 semillas) |
| Q4_K_M | +0,2 pp [−0,9, +1,3] (2 semillas) | −0,6 pp [−5,2, +3,8] (1 semilla) | −0,7 pp [−3,6, +2,3] (1 semilla) |
| Q6_K | −0,0 pp [−1,2, +1,2] (2 semillas) | +3,2 pp [0,0, +6,4] (2 semillas) | en ejecucion |
| IQ4_XS | −0,4 pp [−1,6, +0,8] (2 semillas) | −0,8 pp [−4,3, +2,6] (2 semillas) | en ejecucion |
| Q8_0, BF16 | en ejecucion | en ejecucion | en ejecucion |

La model card indica que la evaluacion es interina. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada (pesos, sin tabla n-gram ni cabecera MTP): IQ4_XS 19,9 GB; Q4_K_M 23,1 GB; Q6_K 28,8 GB; Q8_0 37,3 GB; BF16 70,1 GB.
- Tamano total en disco por fichero: IQ4_XS 32,0 GB; Q4_K_M 35,2 GB; Q6_K 51,3 GB; Q8_0 60,0 GB; BF16 112,8 GB (la tabla n-gram ocupa 41,0 GB en BF16, 21,8 GB en Q8_0/Q6_K y 11,5 GB en Q4_K_M/IQ4_XS).
- Vision: anadir 0,9 GB del `mmproj` f16.
- GPUs recomendadas: la model card cita pruebas de entrada de imagen en NVIDIA H200; para IQ4_XS y Q4_K_M son necesarias GPUs de 24-32 GB (RTX 4090, RTX 5090, A6000) o superiores; Q6_K y Q8_0 requieren 32-48 GB (A100 40/80 GB, H100); BF16 requiere 80 GB o multi-GPU.
- Cabe en GPU consumer: IQ4_XS y Q4_K_M en GPUs de 24 GB o mas, con margen limitado por el contexto y la cache KV.
- Despliegue: llama.cpp (probado con `b13005`, commit `0a06981`), Ollama, LM Studio, Jan, `llama-server` con endpoint OpenAI-compatible. No se menciona soporte de vLLM para los GGUFs.
- Latencia y throughput: no disponibles; la model card remite a la tabla de rendimiento esperado del modelo principal para la aceleracion MTP, sin cifras concretas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-GGUF | 56,4B totales (35B-A3B comercial) | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Finetune eficiente en tokens, multimodal, MTP |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | safetensors / GGUF (Unsloth) | no disponible | Modelo base; ThinkingCap reduce tokens de salida un 29% con 1,2 pp menos de precision media |
| unsloth/Qwen4-35B-A3B-GGUF | 35B-A3B | no disponible | GGUF | no disponible | Cuants dinamicos del base; ThinkingCap reutiliza sus tipos por tensor con importance matrix propia |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de los GGUFs es interina: varias filas (ERQA para Q6_K e IQ4_XS, y todas las de Q8_0/BF16) estaban en ejecucion en el momento de publicacion.
- La decodificacion greedy puede entrar en bucles; la model card recomienda mantener la temperatura en el valor sugerido y usar los parametros de muestreo del modelo principal.
- La reduccion de tokens de razonamiento implica una perdida de precision media de 1,2 pp frente al base; en tareas sensibles conviene validar con evaluaciones propias.
- No hay informacion sobre sesgos, riesgos de alucinacion ni idiomas soportados en la informacion disponible.
- La tabla n-gram ocupa un espacio considerable (hasta 41,0 GB en BF16), lo que infla el tamano de descarga y disco respecto al peso efectivo del modelo.
- El soporte de MTP requiere llama.cpp `b13005` o posterior; versiones anteriores no ejecutan el modelo correctamente.
- La entrada de imagen necesita cargar el `mmproj` junto al GGUF de texto; sin el, el modelo solo procesa texto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B, no detalladas en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; se trata de una publicacion reciente sin validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Modelo base (finetune): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuants de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Especificacion GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
- Web de BottleCap AI: https://www.bottlecapai.com/
