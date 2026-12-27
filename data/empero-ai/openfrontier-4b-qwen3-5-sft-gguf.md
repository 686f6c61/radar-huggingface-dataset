# empero-ai/OpenFrontier-4B-Qwen3.5-SFT-GGUF

## Resumen

OpenFrontier-4B-Qwen3.5-SFT-GGUF es la version cuantizada en formato GGUF de OpenFrontier-4B-Qwen3.5-SFT, un modelo de 4.205.751.296 parametros derivado de Qwen3.5-4B tras un ajuste supervisado (SFT) sobre el dataset OpenFrontier-10K. Lo publica Empero (empero-ai) como release de investigacion para estudiar que efecto tiene un dataset viral sobre un modelo ya medido. El checkpoint de partida es huihui-ai/Huihui-Qwen3.5-4B-abliterated, es decir, un Qwen3.5-4B con los rechazos eliminados (abliterated).

La relevancia de esta ficha es practica: el repositorio ofrece cuatro cuantizaciones (Q2_K, Q4_K_M, Q8_0 y BF16) con perplexity medida y un conjunto de cuatro preguntas de control, lo que permite elegir el fichero segun el presupuesto de memoria. Los propios autores advierten de que el SFT empeora las matematicas respecto al modelo fuente: 333 de 500 problemas de MATH-500 frente a 449 del original. Es un artefacto experimental, no un modelo para produccion.

La licencia es Empero Research License v1.0, solo para investigacion no comercial, y el modelo no ha recibido entrenamiento de seguridad adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B), segun el modelo base; no se detalla en la informacion disponible |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso de llama-server emplea `-c 16384` |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (con importance matrix), Q2_K (con importance matrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | empero-research-license-1.0 (solo investigacion no comercial; uso comercial requiere licencia aparte) |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat embebida |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, en su variante abliterated de huihui-ai, y se somete a un ajuste supervisado (SFT) sobre el dataset OpenFrontier-10K (aimar00/OpenFrontier-10K). No se ha aplicado RLHF ni DPO posterior, ni entrenamiento de seguridad adicional; los autores lo declaran explicitamente como release de investigacion. La arquitectura interna, la composicion del dataset y el numero de tokens de entrenamiento no se detallan en la informacion disponible: la model card remite a la ficha del checkpoint principal para los resultados y detalles de entrenamiento.

El proceso de cuantizacion se realizo con llama.cpp (commit `358311e5` en las pruebas). Q4_K_M y Q2_K se generaron con importance matrix construida a partir de texto de Wikipedia y ejemplos del dataset. Cada fichero incluye la plantilla de chat embebida y todas las respuestas comienzan con un bloque de etiquetas think, por lo que hay que reservar espacio en el contexto y eliminar ese tramo antes de mostrarlo al usuario final.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat integrada.
- Modo de razonamiento explicito: cada respuesta abre con un bloque de etiquetas think que debe recortarse antes de mostrar la salida.
- Razonamiento y resolucion de problemas en formato conversacional, aunque con una caida medida en matematicas respecto al modelo fuente.
- Uso desde llama.cpp y runtimes compatibles (Ollama, LM Studio se mencionan como compatibles con el mismo muestreo, aunque solo se probo llama.cpp).
- Comportamiento abliterated: los rechazos del modelo base fueron eliminados antes del SFT, sin capa de seguridad posterior.
- Capacidad de vision: los ficheros solo contienen el modelo de texto; la entrada de imagen require el proyector mmproj-model-f16.gguf del repositorio fuente huihui-ai/Huihui-Qwen3.5-4B-abliterated, combinacion no probada por los autores.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub).
- Tool calling / function calling y soporte de agentes: no documentados en la informacion disponible.

## Casos de uso

- Investigacion sobre datasets de ajuste: reproduccion del experimento de OpenFrontier-10K ejecutando el Q4_K_M en una maquina de desarrollo para medir el efecto del SFT frente al modelo fuente con los mismos prompts.
- Evaluacion de degradacion por cuantizacion: comparar Q2_K, Q4_K_M, Q8_0 y BF16 con la misma bateria de preguntas y la perplexity de referencia publicada (13.50, 11.03, 10.87 y 10.86) para calibrar el presupuesto de memoria.
- Estudios de seguridad y alineacion: al ser un modelo abliterated sin entrenamiento de seguridad, sirve como objeto de analisis de tasas de rechazo y comportamiento ante prompts sensibles en condiciones controladas de laboratorio.
- Pruebas de pipelines de inferencia local: validar integraciones con llama-server, Ollama o LM Studio usando el ejemplo oficial (`--jinja -c 16384 --temp 0.6 --top-p 0.95 --top-k 50`) antes de sustituir el modelo por uno de produccion.
- Analisis de razonamiento en contexto: observar la calidad y longitud de los bloques de razonamiento (etiquetas think) generados en tareas de logica o comprension lectora en un modelo de 4B, con presupuesto de VRAM reducido.
- Base para experimentos de continuacion de entrenamiento: al estar publicada la relacion con OpenFrontier-10K y el checkpoint fuente, es util como punto de partida para quien quiera repetir el SFT con otro dataset o con entrenamiento de seguridad adicional, respetando la licencia de investigacion.

## Benchmarks y rendimiento

Resultados publicados por los autores sobre el checkpoint bf16 (no sobre los GGUF) en MATH-500, 500 problemas, con los mejores ajustes probados:

| Metrica | Modelo fuente | OpenFrontier-4B-Qwen3.5-SFT |
|---|---:|---:|
| Problemas correctos (MATH-500, n=500) | 449 | 333 (p < 0,001) |

Perplexity de los ficheros GGUF sobre una muestra corta de Wikipedia, solo comparable con la fila BF16:

| Fichero | Cuantizacion | Tamano | Perplexity | Preguntas correctas | Notas |
|---|---|---:|---:|---:|---|
| OpenFrontier-4B-Qwen3.5-SFT-Q2_K.gguf | Q2_K | 1.974 GB | 13,50 | 4 de 4 | Claramente peor; solo para memoria muy ajustada |
| OpenFrontier-4B-Qwen3.5-SFT-Q4_K_M.gguf | Q4_K_M | 2.741 GB | 11,03 | 4 de 4 | Recomendado para la mayoria |
| OpenFrontier-4B-Qwen3.5-SFT-Q8_0.gguf | Q8_0 | 4.482 GB | 10,87 | 4 de 4 | Practicamente igual a BF16 en su comprobacion |
| OpenFrontier-4B-Qwen3.5-SFT-BF16.gguf | BF16 | 8.424 GB | 10,86 | 4 de 4 | Referencia de precision completa |

Los tamanos estan en GB decimales. La prueba de cuatro preguntas con un intento cada una no constituye un benchmark. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. Como dato adicional de sensibilidad al muestreo, los autores indican que con los ajustes recomendados por Qwen para el modelo original el checkpoint SFT cae de 333 a 239 problemas correctos de 500.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB para Q2_K (1.974 GB de pesos), unos 3 GB para Q4_K_M (2.741 GB), unos 5 GB para Q8_0 (4.482 GB) y unos 9 GB para BF16 (8.424 GB), mas la cache KV segun contexto. El ejemplo oficial usa `-c 16384`, que anade memoria conforme al contexto.
- GPU recomendadas: inferencia de 4B cuantizado en Q4_K_M funciona en GPU de consumo; no se publican recomendaciones concretas de modelo de GPU (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabida en GPU de consumo: si; Q2_K y Q4_K_M caben en GPUs con 4-8 GB de VRAM; Q8_0 requiere del orden de 8 GB o mas; BF16 en CPU o en GPU de 12 GB o superior. No se especifican modelos exactos.
- Opciones de despliegue: llama.cpp (unico runtime probado, con `llama-server`, `--jinja` y plantilla de chat embebida); Ollama y LM Studio se mencionan como compatibles sin pruebas realizadas. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrontier-4B-Qwen3.5-SFT-GGUF | 4.205.751.296 | No disponible (ejemplo con 16384) | MATH-500: 333/500 en bf16 | Empero Research License v1.0 (no comercial) | GGUF en Hugging Face |
| Qwen3.5-4B (original) | Familia de 4B | No disponible en esta ficha | 449/500 en MATH-500 segun los autores | No disponible en la informacion proporcionada | Hugging Face (Qwen/Qwen3.5-4B) |
| Huihui-Qwen3.5-4B-abliterated | Familia de 4B | No disponible en esta ficha | Modelo fuente del SFT; sin datos de benchmarks aqui | Apache-2.0 | Hugging Face (huihui-ai) |
| OpenFrontier-4B-Qwen3.5-SFT (bf16) | 4.205.751.296 | No disponible | Fuente de los 333/500 | Empero Research License v1.0 | Hugging Face (empero-ai) |

## Limitaciones y advertencias

- Es un release de investigacion: los autores piden no desplegarlo sin evaluacion y salvaguardas propias.
- El modelo fuente fue abliterated (rechazos eliminados) y no se ha anadido entrenamiento de seguridad, por lo que el riesgo de contenido sensible o inapropiado es alto.
- Matematicas degradadas de forma significativa: 333/500 en MATH-500 frente a 449 del modelo fuente, con p < 0,001. Para tareas matematicas recomiendan el modelo original.
- Licencia Empero Research License v1.0: solo investigacion no comercial; el uso comercial exige licencia separada de Empero. El modelo fuente mantiene sus propios terminos Apache-2.0.
- Solo ingles documentado como idioma soportado; no hay datos de calidad en castellano ni en otros idiomas.
- Sensibilidad al muestreo: con los ajustes recomendados por Qwen el resultado cae de 333 a 239 de 500; hay que usar exactamente `--temp 0.6 --top-p 0.95 --top-k 50`.
- Todas las respuestas incluyen un bloque de etiquetas think que consume contexto y debe eliminarse para el usuario final.
- La cuantizacion Q2_K empeora notablemente la perplexity (13,50 frente a 10,86 en BF16); solo usar en escenarios de memoria critica.
- La entrada de imagen no esta soportada por estos ficheros: requiere el proyector mmproj-model-f16.gguf del repositorio fuente y la combinacion no ha sido probada.
- Solo se ha probado llama.cpp (commit `358311e5`); el comportamiento en otros runtimes es supuesto.
- Riesgo de alucinacion: no se han publicado metricas especificas de factualidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no existe evidencia externa de uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-SFT-GGUF
- Checkpoint principal: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-SFT
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo fuente abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Autores: https://empero.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Avisos de atribucion y cambios: NOTICE (en el repositorio de Hugging Face)
