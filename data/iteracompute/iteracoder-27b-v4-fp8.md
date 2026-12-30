# IteraCompute/IteraCoder-27B-v4-FP8

## Resumen

IteraCoder-27B-v4-FP8 es la version cuantizada en FP8 con bloques de 128x128 del modelo IteraCoder-27B-v4, publicado por IteraCompute el 27 de diciembre de 2026. Se trata de un modelo multimodal de generacion de texto y razonamiento sobre imagenes y texto, orientado especificamente a programacion y uso de herramientas (tool calling), derivado a su vez del modelo base Qwen/Qwen3.8-27B. Con 27.781.427.952 parametros, el repositorio ocupa 31,3 GB en formato safetensors y se distribuye bajo licencia Apache-2.0.

La relevancia de esta version cuantizada radica en que reduce el peso en disco un 43,8 % respecto a BF16 (29,10 GiB) manteniendo, segun el autor, una calidad de reconstruccion de 31,55 dB de SQNR, y recorta un 61,4 % los tokens consumidos dentro de las etiquetas think, lo que se traduce en una velocidad anunciada de 1,95x. El modelo esta preparado para servirse con vLLM y SGLang y declara compatibilidad con motores de inferencia de codigo abierto.

El pipeline declarado en el Hub es image-text-to-text, de modo que el modelo no solo genera codigo, sino que puede procesar entradas con imagenes, algo relevante para tareas de UI a codigo o lectura de diagramas, aunque la model card no detalla en profundidad estas capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers con atencion por ventana de contexto estandar; la etiqueta del Hub indica `qwen3_5`, derivada del modelo base Qwen/Qwen3.8-27B (detalle interno de capas no disponible) |
| Parametros totales | 27.781.427.952 (27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con bloques de 128x128 (esta version); BF16 para el modelo base no cuantizado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repositorio 31,3 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion FP8 blockwise de IteraCoder-27B-v4, que a su vez parte de Qwen/Qwen3.8-27B. La cuantizacion aplica bloques de 128x128 con una perdida de calidad medida de 31,55 dB de SQNR y una reduccion del 43,8 % respecto a BF16 (29,10 GiB frente a los 31,3 GB del repositorio). Segun la informacion proporcionada, el pipeline de ajuste del modelo original es de tres etapas: SFT + ORPO + KL-RLVR, lo que combina aprendizaje supervisado, optimizacion por preferencias sin recompensa explicita y refuerzo con interpolacion KL. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni detalles sobre el uso de datos multimodales.

La innovacion tecnica destacada por el autor es el control del presupuesto de razonamiento: el modelo consume un promedio de 134,5 tokens dentro de las etiquetas think bajo un limite estricto de 768 tokens de salida, frente a los 348,5 del modelo base Qwen3.8-27B y a los 392,5 de Qwen3.5-27B, con una tasa de cierre de las etiquetas think del 94,4 %. El autor presenta ademas un diagnostico interno de 36 tareas con decodificacion determinista greedy en NF4, ejecutado sobre NVIDIA L4 y Tesla T4.

## Capacidades

- Generacion de codigo en Python y tareas de ingenieria de software (el diagnostico interno incluye 12 tareas de Python SWE).
- Razonamiento matematico y algoritmico (12 tareas de algo-math en el diagnostico interno).
- Uso de herramientas (tool calling) con 91,7 % de acierto en las 12 tareas de tool-use del diagnostico interno.
- Modo de razonamiento explicito mediante etiquetas think, con control de presupuesto y promedio de 134,5 tokens de pensar.
- Conversaciones multi-turno: el tag conversational indica soporte de dialogo, aunque no se detalla la ventana de contexto util.
- Capacidades multimodales image-text-to-text en la etiqueta del pipeline, sin detalle en la model card sobre tareas concretas (OCR, UI a codigo, descripcion de imagenes, etc.).
- Despliegue orientado a agentes: la model card menciona agentes y skills de terceros (repositorios IteraBot y agent-skills-mcp).

## Casos de uso

- Asistente de programacion en el IDE: el modelo completa y revisa codigo con un presupuesto de razonamiento acotado (134,5 tokens avg), lo que permite respuestas rapidas sin truncar, un requisito tipico de autocompletado asistido.
- Servicio de tool calling para agentes: el 91,7 % en el benchmark interno de tool-use permite integrarlo como capa de seleccion de funciones en un agente multi-paso que decide que API invocar.
- Atencion tecnica automatizada con capturas: al tener pipeline image-text-to-text, puede interpretar pantallazos de errores o de consola y responder con pasos de depuracion.
- Automatizacion de tareas de data science: las 12 tareas de Python SWE y 12 de algoritmo-math del diagnostico interno apuntan a un modelo util para generar scripts de analisis, transformacion o test sobre datos.
- Despliegue self-hosted con vLLM o SGLang: la cuantizacion FP8 blockwise y los 31,3 GB permiten servirlo en una sola GPU con `--gpu-memory-utilization 0.90` como indica la propia model card.
- Integracion en pipelines de CI/CD: un modelo de 27,8 B con cuantizacion FP8 y latencia anunciada de 1,95x frente a BF16 sirve para revision de diffs y generacion de tests en ventanas de presupuesto fijo (<=768 tokens).
- Generacion de informes tecnicos con imagenes de diagramas: el soporte image-text-to-text permite describir o resumir arquitecturas visuales en documentacion tecnica.

## Benchmarks y rendimiento

Diagnostico interno del autor, `IteraCoder-36-Deterministic-Eval-v1`: 36 tareas, decodificacion greedy, 4-bit NF4, presupuesto de salida <=768 tokens, NVIDIA L4 / Tesla T4, plantilla de chat propia de cada modelo.

| Modelo | Parametros | Licencia | Pass@1 <=768t | Tool-Use (12) | Python SWE (12) | Algo Math (12) | Cierre de etiquetas think | Media de tokens think |
|---|---|---|---|---|---|---|---|---|
| IteraCoder-27B-v4 | 27B | Apache-2.0 | 91,67 % | 91,7 % | 91,7 % | 91,7 % | 94,4 % | 134,5t |
| Qwen2.5-Coder-32B | 32B | Apache-2.0 | 88,89 % | 100,0 % | 83,3 % | 83,3 % | 100,0 % | 0,0t |
| Mistral-Small-24B | 24B | Apache-2.0 | 86,11 % | 100,0 % | 83,3 % | 75,0 % | 100,0 % | 0,0t |
| Mistral-Small-3.1-24B | 24B | Apache-2.0 | 83,33 % | 100,0 % | 75,0 % | 75,0 % | 100,0 % | 0,0t |
| Qwen3.5-27B | 27B | Apache-2.0 | 66,67 % | 100,0 % | 50,0 % | 50,0 % | 77,8 % | 392,5t |
| Qwen3.8-27B (Base) | 27B | Apache-2.0 | 63,89 % | 91,7 % | 16,7 % | 83,3 % | 77,8 % | 348,5t |
| DeepSeek-R1-Distill-32B | 32B | MIT | 47,22 % | 100,0 % | 0,0 % | 41,7 % | 55,6 % | 566,1t |
| Qwen3-32B | 32B | Apache-2.0 | 44,44 % | 100,0 % | 8,3 % | 25,0 % | 44,4 % | 547,3t |

Nota del autor: esta tabla mide fiabilidad de completado bajo un presupuesto estricto de 768 tokens y disciplina de cierre de etiquetas think, no los maximos de razonamiento sin restricciones. No se han publicado resultados de EvalPlus, BFCL v3 ni LiveCodeBench en la informacion disponible; la model card remite a su seccion de benchmarks de terceros sin incluir los numeros.

## Requisitos de hardware

- VRAM para inferencia: con pesos FP8 ocupa aproximadamente 29,10 GiB (31,3 GB en disco), por lo que se recomienda una GPU con al menos 40 GB para dejar margen a la cache KV; con `--gpu-memory-utilization 0.90` en vLLM encaja en una A100 40 GB o H100.
- GPU recomendadas: A100 40/80 GB, H100/H200, L40S de 48 GB; en GPUs consumer de 24 GB no caben los pesos FP8 completos.
- Opcion consumer: la model card de IteraCompute menciona una version GGUF del IteraCoder-9B-v3 que cabe en 8 GB (5,43 GiB); para esta version de 27B FP8 no se indica conversión GGUF ni version para 24 GB.
- Despliegue: `vllm serve IteraCompute/IteraCoder-27B-v4-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`; tambien compatible con SGLang, segun los tags. No se menciona soporte con llama.cpp ni Ollama.
- Latencia y throughput: el autor anuncia 1,95x de mejora frente a BF16, sin detallar tokens por segundo ni latencia absoluta. El diagnostico de los peers se ejecuto en NVIDIA L4 y Tesla T4 con cuantizacion 4-bit NF4.
- El transformador requiere cargar pesos FP8 y ejecutar la capa de atencion en bfloat16 segun el comando de vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark interno <=768t | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-27B-v4-FP8 | 27,8 B | no disponible | 91,67 % Pass@1 | Apache-2.0 | Hugging Face (76 descargas) |
| Qwen2.5-Coder-32B | 32 B | 131.072 tokens (no verificable en esta informacion) | 88,89 % | Apache-2.0 | Hugging Face |
| Mistral-Small-24B | 24 B | 128k tokens (no verificable en esta informacion) | 86,11 % | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27 B | no disponible | 63,89 % | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-32B | 32 B | no disponible | 47,22 % | MIT | Hugging Face |

Nota: las longitudes de contexto de los modelos comparados no figuran en la informacion proporcionada; la tabla las cita solo como referencia general y deben verificarse en sus respectivas fichas antes de tomar decisiones de despliegue.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3.8-27B hereda los sesgos y distribucion de datos del modelo base.
- Riesgo de alucinacion: no se reportan datos de calibracion o evaluacion de fidelidad; el diagnostico interno mide aciertos en tareas de codigo, no alucinaciones.
- La comparativa principal es interna y del propio autor (36 tareas, NF4, presupuesto de 768 tokens); no hay un benchmark publico independiente reproducido en la informacion disponible, por lo que los 91,67 % no equivalen a resultados de EvalPlus o LiveCodeBench.
- La model card aparece truncada en el texto proporcionado; no se detallan context window, idiomas, ni la composicion del pipeline SFT + ORPO + KL-RLVR.
- El rendimiento con presupuesto <=768t no refleja el razonamiento largo sin restriccion: el modelo puede ser inferior a las variantes sin thinking controlado en tareas abiertas.
- Aunque la licencia es Apache-2.0, el modelo base Qwen3.8-27B y el modelo intermedio IteraCoder-27B-v4 declaran tambien Apache-2.0 en esta ficha; conviene revisar los terminos exactos de cada eslabon antes de uso comercial.
- La cuantizacion FP8 introduce perdida frente a BF16 (31,55 dB SQNR); para aplicaciones que exijan maxima precision conviene validar con el modelo base.
- Solo se reportan 76 descargas; la guia y estandares de la version cuantizada aun son recientes (publicada el 27 de diciembre de 2026).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v4-FP8
- Modelo base no cuantizado: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Modelo original upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Catalogo de modelos IteraCompute: https://iteracompute.com/models/
- Plataforma API de IteraCompute: https://iteracompute.com/
- Documentacion de API: https://iteracompute.com/docs.html
- Enrutado automatico: https://iteracompute.com/auto/
- Precios: https://iteracompute.com/pricing/
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Repositorio de releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantizacion qwen4-35b-a3b-quant: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pipeline iteracoder-4b-adaptive: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Skills y MCP de agentes: https://github.com/IteraCompute/agent-skills-mcp
- IteraCoder-9B-v3 (9B): https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- IteraCoder-4B-v4 (4B): https://huggingface.co/IteraCompute/IteraCoder-4B-v4
