# nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Nagi-GGUF es una cuantizacion GGUF en formato IQ3_XXS (3.196 BPW, 10,3772 GiB) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario nagisanzeninz dentro del estudio abierto SHq-OPKL sobre cuantizacion con imatrix. El modelo base es un transformer denso de aproximadamente 27,85 mil millones de parametros, orientado a generacion de texto, razonamiento y ajuste estricto a esquemas JSON.

La aportacion principal de esta release no es el modelo en si, sino el metodo de calibracion: en lugar de usar texto web off-policy (FineWeb) para construir la matriz de importancia de llama-imatrix, emplea un 50/50 de self-rollouts on-policy generados por el propio modelo BF16 en dominios de entrenamiento disjuntos. El resultado, a tamano de fichero identico byte a byte, es una mejora de +0,80 puntos porcentuales en MATH-500 (74,80% a 75,60%) y un 100% de cumplimiento estricto de esquema JSON (200/200), con una tasa de bucle 16-gram x5 del 0,43%.

Es relevante ahora porque demuestra que la calibracion on-policy de imatrix mejora el rendimiento de cuantizaciones agresivas de 3 bits sin cambiar el formato GGUF ni el tamano del fichero, y porque el resultado cabe en una GPU consumer de 12 GB gracias a la cache KV compacta de Glimmer (GQA con 2 cabezas KV).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B; GQA con 2 cabezas KV) |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue usa -c 8192 |
| Tipos de cuantizacion | IQ3_XXS (3.196 BPW); desglose interno: IQ3_XXS 7,897 GiB, IQ3_S 1,105 GiB, Q5_K 0,861 GiB, IQ2_S 0,449 GiB, Q4_K 0,046 GiB, F32 0,005 GiB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), 10,3772 GiB / 11.142.406.176 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27,85B parametros con atencion GQA de solo 2 cabezas KV, lo que reduce de forma notable el tamano de la cache KV y permite servir el modelo en 12 GB de VRAM incluso con contexto de 8192 tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles.

La innovacion tecnica de esta release es la calibracion de llama-imatrix: se generaron 96 self-rollouts del modelo BF16 (27.247 tokens) exclusivamente desde fuentes de train disjuntas (openai/gsm8k:train, MATH-lighteval:train, mbpp:train, yahma/alpaca-cleaned), con verificacion programatica de 0 solapamientos normalizados frente a GSM8K-test (1.319), MATH-500-test (500) y 200 plantillas de Strict JSON. Esa matriz se mezclo 50/50 con la calibracion estandar y se aplico con un presupuesto identico (--chunks 64 -c 512) al control FineWeb. El estudio reporta que la mejora escala de forma consistente en modelos densos de 1,7B, 8B y 30B, y analiza la frontera entre modelos densos y MoE dispersos de 128 expertos.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Razonamiento con esfuerzo ajustable mediante el parametro reasoning_effort (valores low, medium, high, xhigh) en la plantilla de chat.
- Razonamiento matematico: 75,60% en MATH-500 y 97,04% en GSM8K con la cuantizacion IQ3_XXS y reasoning_effort=low.
- Generacion de codigo y resolucion de problemas de programacion (el conjunto de calibracion incluye mbpp:train).
- Cumplimiento estricto de esquemas JSON: 100,0% (200/200) en la evaluacion Strict JSON.
- Capacidad de seguir instrucciones en formato conversacional.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no se especifican.
- Capacidades de vision o audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Razonamiento matematico en produccion: el modelo resuelve problemas de MATH-500 y GSM8K con un 75,60% y un 97,04% respectivamente en cuantizacion de 3 bits, lo que permite desplegar un asistente de resolucion de problemas matematicos en una unica GPU de 12 GB sin sacrificar precision frente a cuantizaciones de mayor tamano.
- Generacion de JSON estructurado para APIs: con un 100% de cumplimiento estricto de esquema en 200 pruebas, es adecuado para pipelines que requieren salidas JSON validas (extraccion de entidades, rellenado de formularios, respuestas de API) sin post-procesado correctivo.
- Asistente conversacional local: el formato chat con reasoning_effort configurable permite ajustar el coste de razonamiento segun la tarea, desde respuestas rapidas (low) hasta cadenas de razonamiento extensas (xhigh) en un servidor llama-server.
- Generacion de codigo asistida: el modelo se entreno y calibro con datos de programacion (mbpp) y puede integrarse en editores o pipelines de revision de codigo, ejecutandose en hardware consumer.
- Prototipado e investigacion en cuantizacion: al ser parte del estudio SHq-OPKL con codigo, pruebas formales en Lean 4 y recibos JSON publicos, sirve como referencia reproducible para investigar el efecto de la calibracion on-policy en modelos de 30B.
- Despliegue en edge o estaciones de trabajo con 12 GB de VRAM: gracias a la cache KV reducida (2 cabezas KV), el modelo cabe en RTX 3060 12 GB, RTX 4070/4070 Ti o Apple Silicon de 16 GB de memoria unificada, habilitando inferencia local de un modelo de 30B.
- Evaluacion comparativa de cuantizaciones: el fichero identico byte a byte al control FineWeb permite comparar metodologias de calibracion sin confundir el efecto del tamano con el de la calibracion.

## Benchmarks y rendimiento

| Variante | Tamano exacto | BPW | MATH-500 (500) | Strict JSON (200) | Bucle 16-gram x5 |
|---|---:|---:|---:|---:|---:|
| Control FineWeb imatrix (64x512) | 11.142.406.176 B (10,3772 GiB) | 3,196 | 74,80% (374/500) | 100,0% (200/200) | 0,00% (JSON) |
| Nagi 50/50 On-Policy (este modelo) | 11.142.406.176 B (10,3772 GiB) | 3,196 | 75,60% (378/500, +0,80 pp) | 100,0% (200/200) | 0,43% (700) |

Comprobacion adicional de GSM8K completo (1.319/1.319) con IQ3_XXS y reasoning_effort=low: 97,04% (1.280/1.319).

Escalado denso reportado en el estudio (mismo tamano de fichero, IQ3_XXS):
- Qwen3-1.7B (0,85 GB): +3,70 pp en media de matematicas (44,76% a 48,46%), 100,0% JSON.
- Qwen3-1.7B IQ3_XS (0,92 GB): +2,87 pp (54,02% a 56,89%).
- Qwen3-8B-Nagi-GGUF (3,21 GB): +2,55 pp (72,12% a 74,67%), 100,0% JSON.
- Muse-Glimmer-1.5-30B-Nagi-GGUF (10,38 GiB): +0,80 pp en MATH-500 (74,80% a 75,60%), 100,0% Strict JSON.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 10,3772 GiB; con cache KV de 2 cabezas KV y contexto de 8192 tokens, cabe en 12 GB de VRAM con margen.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 / 4070 Ti 12 GB; tambien funciona en GPUs de mayor VRAM (A100, H100) aunque no son necesarias.
- Apple Silicon: viable en equipos con 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), con -ngl 99, -c 8192, -fa on y --jinja; el tag endpoints_compatible indica compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Strict JSON | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-Nagi-GGUF (este) | 27,85B denso | No disponible (ejemplo: 8192) | 75,60% | 100,0% | Apache-2.0 | GGUF IQ3_XXS (10,38 GiB) |
| Control FineWeb imatrix del mismo base | 27,85B denso | No disponible | 74,80% | 100,0% | Apache-2.0 | GGUF IQ3_XXS (10,38 GiB) |
| Qwen3-8B-Nagi-GGUF | 8B denso | No disponible | 74,67% (media matematicas) | 100,0% | No disponible en la informacion | GGUF IQ3_XXS (3,21 GB) |
| Qwen3-1.7B IQ3_XXS | 1,7B denso | No disponible | 48,46% (media matematicas) | 100,0% | No disponible en la informacion | GGUF IQ3_XXS (0,85 GB) |

La comparativa con modelos de otros autores (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada; los unicos datos comparativos son los del propio estudio SHq-OPKL.

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS a 3,196 BPW introduce perdida de precision frente al BF16 original (51,90 GiB); aunque el modelo mantiene un buen rendimiento en MATH-500 y JSON, tareas mas sensibles pueden degradarse.
- La tasa de bucle 16-gram x5 es del 0,43% en las 700 pruebas combinadas, frente al 0,00% del control en JSON; existe un riesgo pequeno de repeticiones en generaciones largas.
- Los datos de sesgo, alucinacion, idiomas soportados y contexto maximo no estan documentados en la informacion disponible.
- La licencia Apache-2.0 del modelo base y de esta release permite uso comercial, pero no se detallan restricciones adicionales del autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad ni soporte garantizado.
- El uso de reasoning_effort bajo en las evaluaciones puede no representar el rendimiento en modos de razonamiento mas alto.
- El modelo es solo de texto; no soporta vision ni audio.
- El despliegue requiere llama.cpp reciente con soporte de --jinja y chat-template-kwargs para el ajuste de reasoning_effort.

## Enlaces

- Hugging Face: https://huggingface.co/nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF BF16 upstream: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Repositorio del estudio: https://github.com/nagisanzenin/shq-opkl
- Nota sobre denso vs MoE: https://github.com/nagisanzenin/shq-opkl/blob/main/docs/DENSE_VS_MOE_IMATRIX.md
- DOI del estudio: https://doi.org/10.5281/zenodo.25540637
- Discusion en llama.cpp: https://github.com/ggml-org/llama.cpp/discussions/35575
- Release companera Qwen3-8B: https://huggingface.co/nagisanzeninz/Qwen3-8B-Nagi-GGUF
