# AjaySupra12/SmolLM2-1.7B-Instruct-GGUF

## Resumen

SmolLM2-1.7B-Instruct-GGUF es una coleccion de conversiones al formato GGUF del modelo SmolLM2-1.7B-Instruct, desarrollado originalmente por HuggingFaceTB (Hugging Face) y convertido por el usuario AjaySupra12. El repositorio no contiene entrenamiento adicional ni modificaciones de pesos: se trata de una cuantizacion directa de los pesos safetensors originales mediante `llama-quantize`, pensada para ejecutar el modelo en GPUs pequenas y portatiles con CPU.

El modelo base SmolLM2-1.7B-Instruct es un transformer causal de 1.711 millones de parametros, ajustado para instrucciones y conversacion, con una ventana de contexto de 8.192 tokens (dato del modelo base, no recogido en la model card de este repositorio). Su relevancia practica reside en que ofrece capacidades de generacion de texto y dialogo en un tamano que cabe en menos de 2 GiB de VRAM con cuantizacion Q4_K_M o Q8_0, lo que facilita el despliegue local en entornos sin aceleradores de gama alta.

Este repositorio concreto ofrece tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) bajo licencia Apache 2.0, la misma que el modelo upstream. La informacion disponible sobre rendimiento, benchmark o evaluacion es muy limitada: no hay resultados de benchmarks publicados en la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (SmolLM2, segun modelo base) |
| Parametros totales | 1.711.376.384 (~1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (modelo base SmolLM2-1.7B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (0,98 GiB), Q5_K_M (1,14 GiB), Q8_0 (1,70 GiB) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Repositorio total | 25,1 GB (incluye artefactos de conversion) |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B-Instruct |

## Arquitectura y entrenamiento

El modelo base SmolLM2-1.7B-Instruct es un transformer causal de 1.711.376.384 parametros desarrollado por Hugging Face. La model card de este repositorio GGUF no aporta informacion sobre tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o SFT. Tampoco detalla innovaciones tecnicas especificas mas alla de la arquitectura del modelo base.

La unica informacion tecnica adicional que si aparece en la model card de este repositorio es el metodo de generacion de los pesos: conversion directa de safetensors a F16 y posterior cuantizacion con `llama-quantize`, sin fine-tuning ni edicion de pesos. Se incluyen hashes sha256 para verificar la integridad de los ficheros Q4_K_M, Q5_K_M y Q8_0.

## Capacidades

- Generacion de texto y conversacion multi-turno (la model card indica pipeline `text-generation` y el tag `conversational`).
- Ajuste para instrucciones y dialogos, propio del modelo Instruct del que deriva.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecucion local en llama.cpp mediante `llama-cli` y `llama-server`, con soporte de modo conversacional (`-cnv`) y longitud de contexto configurable (`-c 4096` en el ejemplo de la model card).
- Especificaciones de capacidades como razonamiento, codigo, matematicas, tool calling, uso de agentes, vision o audio no estan documentadas en la model card disponible.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede ejecutarse en portatiles con CPU o GPU integrada usando la cuantizacion Q4_K_M (~1 GiB), permitiendo dialogos privados sin dependencia de APIs externas.
- Prototipado rapido con llama.cpp: gracias a `llama-server`, se puede levantar un endpoint HTTP local con la instruccion `llama-server -m SmolLM2-1.7B-Instruct-Q4_K_M.gguf -c 4096 --port 8080` para pruebas de integracion tipo OpenAI.
- Generacion de texto en entornos con recursos muy limitados: la cuantizacion Q4_K_M reduce el pie a menos de 1 GiB, lo que permite desplegarlo en dispositivos edge junto con el proceso de llama.cpp.
- Evaluacion comparativa de cuantizaciones: al incluir Q4_K_M, Q5_K_M y Q8_0, el repositorio permite medir el equilibrio entre calidad y memoria en la misma maquina, útil para decidir que cuantizacion usar en produccion.
- Chat offline embebido en aplicaciones de escritorio o CLI: con `llama-cli -cnv` se puede integrar en herramientas de linea de comandos para consultas interactivas sin red.
- Base para tareas de resumen o redaccion corta en locales: al estar ajustado a instrucciones, puede emplearse en pipelines batch pequenos donde no se requiera alta precision pero si baja latencia y coste cero por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye datos de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GiB para Q4_K_M, 1,2 GiB para Q5_K_M y 1,8 GiB para Q8_0 (sin contar overhead de KV cache ni contexto adicional).
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 2 GiB o mas, incluidas RTX 2060, RTX 3050, GTX 1650, o incluso en soluciones integradas como Intel Iris Xe segun el propio autor.
- Ejecucion posible en CPU: si, el autor menciona uso en portatiles con GPU integrada y `llama.cpp` soporta ejecucion CPU.
- GPUs de datacenter: no es necesario; no se documentan pruebas en A100, H100 o similares.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), y cualquier runtime compatible con GGUF (llama.cpp, Ollama y otros derivados). No se documenta vLLM ni TGI en el repositorio.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-GGUF (este) | ~1,7 B | 8.192 tokens (modelo base) | GGUF | Apache 2.0 | Hugging Face, llama.cpp |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | ~1,7 B | 8.192 tokens | safetensors | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (referencia) | ~1,5 B | 32.768 tokens (referencia) | safetensors / GGUF | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct (referencia) | ~1,2 B | 128.000 tokens (referencia) | safetensors / GGUF | Llama 3.2 Community License | Hugging Face |

Nota: los datos de Qwen2.5 y Llama 3.2 en esta tabla son referencias generales de conocimiento publico; la model card de este repositorio no los menciona ni los compara.

## Limitaciones y advertencias

- No hay datos de rendimiento ni benchmarks publicados en el repositorio, por lo que no es posible verificar la calidad de las cuantizaciones mas alla del hash sha256.
- El modelo base SmolLM2-1.7B-Instruct, al estar ajustado para instrucciones, puede presentar sesgos heredados de los datos de entrenamiento originales, no documentados en esta model card.
- Riesgo de alucinacion y errores facticos propio de un modelo de ~1,7 B; no se documenta ninguna mitigacion especifica.
- El repositorio no declara idiomas soportados; no se recomienda asumir buen rendimiento en castellano sin evaluacion previa.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y la model card del modelo base HuggingFaceTB/SmolLM2-1.7B-Instruct por si hay condiciones adicionales.
- El repositorio es pequeno en actividad (0 descargas, 0 likes en el momento de la consulta) y no proviene del autor original del modelo, por lo que se recomienda verificar los hashes antes de desplegar.
- No se documenta configuracion de context window en las cuantizaciones; el ejemplo de `llama-server` usa `-c 4096`, pero el modelo base soporta hasta 8.192 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AjaySupra12/SmolLM2-1.7B-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Repositorio llama.cpp (no enlazado en la model card, referencia habitual): no disponible en la informacion proporcionada.
