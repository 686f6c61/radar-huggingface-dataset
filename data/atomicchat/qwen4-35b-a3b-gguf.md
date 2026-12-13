# AtomicChat/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen, distribuido aqui en formato GGUF por AtomicChat bajo licencia Apache 2.0. El modelo procesa entradas de imagen y texto (pipeline image-text-to-text) y combina una arquitectura MoE con innovaciones como prediccion multi-token (MTP) y una tabla n-gram de consulta en disco. Segun los pesos en safetensors del modelo base, el total de parametros asciende a 56.376.690.560, aunque la nomenclatura comercial lo presenta como "35B-A3B" (aproximadamente 35B totales con 3B activos por token).

La relevancia de esta ficha radica en que AtomicChat publica cuantizaciones dinamicas del modelo original, optimizadas para ejecucion local en llama.cpp y en su propia aplicacion Atomic Chat, con builds que incluyen la tabla n-gram y la actualizacion de pesos MTP de diciembre de 2026. El repositorio ocupa 752,8 GB e incluye multiples variantes de cuantizacion, desde opciones de 2 bits que caben en 8 GB de RAM hasta formatos de mayor calidad.

El modelo esta pensado para desarrolladores que necesitan un modelo multimodal con capacidad de razonamiento, generacion de codigo (incluida geometria 3D en Python) y conversacion multi-turno, ejecutable en hardware de consumo mediante cuantizacion agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF dinamico (AD-IQ2_XS, AD-IQ2-Quality-v3, AD-4bit para MLX, entre otras variantes del repo) |
| Idiomas soportados | no disponible (la model card menciona ventanas de texto multilingue en la evaluacion KL) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors (modelo base), MLX 4-bit (repo separado) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con aproximadamente 56.376 millones de parametros totales y unos 3B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. Incorpora una tabla n-gram de consulta que llama.cpp puede leer desde disco segun necesidad, y utiliza la actualizacion de pesos de prediccion multi-token (MTP) publicada por Qwen el 7 de diciembre de 2026. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Las cuantizaciones de AtomicChat son dinamicas y se evaluan con KL divergence frente a la referencia BF16 sobre 87 ventanas de texto multilingue de 4.096 tokens. Por ejemplo, la variante AD-IQ2_XS ocupa 24,23 GB en disco y se ejecuto bajo un limite de 8 GB de RAM en CPU Linux, lo que demuestra la viabilidad de desplegar un MoE multimodal en hardware muy limitado mediante lectura de la tabla n-gram desde SSD.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text), con entrada visual.
- Generacion de codigo, incluida geometria 3D en Python (la model card muestra un ejemplo de escena de tranvia en Shanghai de los anos 30 renderizada a partir de primitivas).
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: la evaluacion KL usa ventanas de texto multilingue, pero no se detalla la lista de idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo geometrico y escenas 3D: el modelo puede escribir funciones Python completas que construyen escenas a partir de primitivas (cajas, cilindros, conos, esferas), como demuestra el ejemplo del tranvia; adecuado para pipelines de generacion procedural y herramientas de autoria 3D.
- Asistente multimodal local: al aceptar imagen y texto, puede describir, analizar o razonar sobre capturas y diagramas en un entorno de escritorio sin conexion, gracias a las cuantizaciones de 2 bits que caben en 8-16 GB de RAM.
- Despliegue en hardware de consumo: con la variante AD-IQ2_XS (24,23 GB en disco) ejecutable bajo 8 GB de RAM en CPU, sirve para prototipado y demos en portatiles sin GPU dedicada.
- Atencion al cliente automatizada: su naturaleza conversacional y su ventana de contexto (no especificada) permiten gestionar dialogos multi-turno; conviene validar la longitud real de contexto antes de produccion.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD para tareas de sintesis de codigo y generacion de scripts, aunque el soporte de tool calling no esta confirmado.
- Educacion y prototipado de agentes visuales: util para experimentar con razonamiento sobre imagenes y texto en entornos de investigacion con recursos limitados.
- Ejecucion en Apple Silicon: mediante el release MLX 4-bit separado, adecuado para flujos de trabajo en macOS con mlx-vlm.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion (KL divergence) sobre 87 ventanas de texto multilingue de 4.096 tokens, no benchmarks de tareas estandar.

| Metrica | Valor |
|---|---|
| Ventanas de evaluacion | 87 ventanas de 4.096 tokens |
| Referencia | BF16 |
| Mean KL (AD-IQ2-Quality-v3) | no disponible en el extracto |
| 99th-percentile KL | no disponible en el extracto |
| Same top-1 | no disponible en el extracto |
| MMLU / HumanEval / GSM8K | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la variante AD-IQ2_XS ocupa 24,23 GB en disco y se ejecuto bajo un limite de 8 GB de RAM en CPU Linux, leyendo la tabla n-gram desde SSD.
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano del modelo (56B totales, 3B activos) se beneficiaria de GPU con suficiente VRAM para el conjunto de expertos, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente en configuraciones de 24 GB o mas con cuantizacion de 2-4 bits, aunque no esta confirmado en la informacion.
- Opciones de despliegue: llama.cpp, Atomic Chat (aplicacion propia), mlx-vlm en Apple Silicon mediante el release MLX 4-bit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. La model card menciona repos hermanos de la misma familia (Qwen4-35B-A3B Uncensored, MLX 4-bit) y una coleccion Qwen4, pero no ofrece comparativas con alternativas de otros desarrolladores.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 56,4B totales / ~3B activos | no disponible | apache-2.0 | GGUF, safetensors, MLX |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de fiabilidad.
- Limitaciones de contexto e idioma: la longitud de contexto no esta especificada y la lista de idiomas soportados no se detalla; la evaluacion multilingue se limita a ventanas de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B y de las dependencias (llama.cpp, tabla n-gram).
- Caveats de produccion: las cuantizaciones de 2 bits introducen perdida de calidad (medida por KL); el rendimiento depende de la lectura de la tabla n-gram desde SSD, lo que puede afectar la latencia; el soporte de tool calling y agentes no esta confirmado.
- El repositorio ocupa 752,8 GB, por lo que la descarga completa requiere almacenamiento considerable; se recomienda descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- Release MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-MLX-AD-4bit
- GGUFs Uncensored: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Coleccion Qwen4: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- API (AIMLAPI): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
