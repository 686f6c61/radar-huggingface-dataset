# lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-Unbound-GSQ-RCO-GGUF es una revision cuantizada en formato GGUF del modelo Inkling 2 Mini Unbound v3.1 de nokeepai, a su vez derivado de Inkling 2 Mini de Thinking Machines Lab. La publica lavendercomputing como builds experimentales de precision mixta orientados a llama.cpp, con pesos cuantizados mediante las tecnicas GSQ (Gumbel-Softmax Sampling) y RCO (Riemannian Compression Optimisation). El modelo base tiene 26.070.386.816 parametros y arquitectura MoE segun los metadatos del repositorio, con un tamano total de repo de 26,7 GB.

El repositorio ofrece dos variantes: el build principal `u300-Q2Fix-NVFP4-2.75` (8.909.879.072 bytes, 2,73410 bpw medidos sobre el recuento de pesos original), que corrige los tensores `Q2_0` y conserva los pesos expert-down nativos en NVFP4 de las capas 7 a 19, y un seed experimental `u658-gsq40` (8.832.618.880 bytes, unos 2,71 bpw). La relevancia actual radica en que demuestra que se puede comprimir un MoE de 26.000 millones de parametros hasta unos 8,9 GB manteniendo una fidelidad alta frente a los logits del modelo profesor no cuantizado, con una perdida KL de 0,32497 nats y un 83,27 % de acuerdo top-1 en el panel corto de evaluacion.

Es un modelo solo de texto, orientado a generacion conversacional y evaluado unicamente en ingles segun las etiquetas del repositorio. Su utilidad practica depende de que el cargador de llama.cpp soporte el tipo de bucle `inkling2_loop` y los tipos tensoriales GGML empleados (`NVFP4`, `Q2_0`, `Q1_0`, `Q4_1`, `Q5_1`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repositorio; bucle `inkling2_loop` en llama.cpp) |
| Parametros totales | 26.070.386.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precision mixta: `NVFP4`, `Q2_0`, `Q1_0`, `Q4_1`, `Q5_1` y otros; dos builds en el repo (2,73410 bpw y ~2,71 bpw) |
| Idiomas soportados | en (etiqueta del README); el campo de idiomas del Hub figura como no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 26.069 millones de parametros, segun las etiquetas `moe` y el recuento de pesos publicado en los metadatos del Hub. El repositorio no detalla numero de expertos, dimension oculta, numero de capas ni datos de entrenamiento del modelo original. La cuantizacion no reentrena: los builds se obtienen por optimizacion de asignacion de precision (GSQ40-RCO) y, en el caso de `u300-Q2Fix-NVFP4`, por ajuste de escalas de bloque y codigos de los siete tensores `Q2_0` usando los pesos originales de Unbound y una matriz de importancia fijada, preservando los pesos `NVFP4` experimentales y sus escalas por experto en las capas 7 a 19. El optimizador se detuvo en la actualizacion 300.

El seed `u658-gsq40` regenera 226 tensores desde la fuente fijada de Unbound v3.1 y emplea el punto de control de asignacion de la actualizacion 658; el autor advierte que los numeros de actualizacion no son una comparacion cronologica entre ambos builds. Los metodos de compresion estan descritos en dos articulos citados: GSQ (cuantizacion escalar de baja precision con muestreo Gumbel-Softmax) y RCO (compresion con restricciones exactas de presupuesto sobre variedades riemannianas). No se documenta el uso de RLHF, DPO ni datos de ajuste en esta informacion.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Arquitectura MoE con pesos de expertos cuantizados en precision mixta, incluida una parte expert-down nativa en NVFP4.
- Inferencia compatible con llama.cpp y con los endpoints estandar del Hub (`endpoints_compatible`).
- Capacidad de ejecucion en CPU con KV en F32, segun el cribado del autor.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (solo se etiqueta ingles).
- Vision, audio, modo de razonamiento o decodificacion especulativa: no disponible.

## Casos de uso

- Ejecucion local de un MoE de 26.000 millones de parametros en equipos con alrededor de 9-10 GB de VRAM o RAM: el build principal ocupa 8,9 GB, de modo que cabe en una GPU de consumo de 12 GB o en estaciones con CPU y 16 GB de RAM, sin necesidad de GPUs de centro de datos.
- Experimentacion con cuantizacion de baja precision: investigadores que estudien tecnicas GSQ/RCO pueden reproducir los calculos de KLD, perplejidad y acuerdo top-1 frente a los logits del profesor usando el script y los ficheros `evaluation.json` y `u658-gsq40-evaluation.json` incluidos.
- Aplicaciones conversacionales en ingles y entorno controlado: generacion de respuestas en asistentes internos o bots de demostracion, dado el etiquetado `conversational` y la pipeline de la model card.
- Prototipado de pipelines de CI con llama.cpp: el modelo se puede desplegar como servidor compatibles con la API de OpenAI a traves del servidor de llama.cpp en version fijada `dfdfca22`, siempre que el cargador soporte `inkling2_loop` y los tipos tensoriales NVFP4, Q2_0, Q1_0, Q4_1 y Q5_1.
- Comparacion de builds de cuantizacion: el repositorio incluye dos variantes (u300 y u658) con metricas paralelas, utiles como caso de estudio de compromiso entre tamano (8,91 GB frente a 8,83 GB) y fidelidad (KLD 0,32497 frente a 0,21062 en sus respectivos paneles).
- Descarga y verificacion de integridad: el flujo recomendado con `hf download` y `sha256sum --ignore-missing -c SHA256SUMS` permite integrar la verificacion de pesos en un pipeline de aprovisionamiento automatizado.

## Benchmarks y rendimiento

Panel corto de output con ocho prefijos de 128 tokens (1.016 posiciones predichas), comparado frente a los logits del profesor Unbound v3.1:

| Build | KLD (nats) | Perplejidad | Acuerdo top-1 | Medido sobre |
|---|---:|---:|---:|---|
| u300 original | 0,36516 | 17,77 | 82,28 % | 1.016 posiciones |
| u300 con `Q2_0` corregido | 0,31462 | 16,41 | 82,68 % | 1.016 posiciones |
| u300 con `Q2_0` corregido + NVFP4 | 0,32497 | 15,95 | 83,27 % | 1.016 posiciones |

Panel CUDA del seed u658 GSQ40:

| Panel | Build | KLD media | Perplejidad | Acuerdo top-1 |
|---|---|---:|---:|---:|
| Held-out (16.376 posiciones) | u658 GSQ40 | 0,21062 | 5,50 | 87,64 % |
| Held-out (16.376 posiciones) | u300 original | 0,21763 | 6,03 | 87,77 % |
| Bartowski (766 posiciones) | u658 GSQ40 | 0,31963 | 9,68 | 82,25 % |
| Bartowski (766 posiciones) | u300 original | 0,30917 | 11,29 | 81,72 % |

Advertencias del autor: estas puntuaciones miden prediccion del siguiente token sobre texto fijo, no precision en tareas de dominio; comparan u658 con el u300 original, no con el build Q2Fix/NVFP4, y este ultimo aun no ha sido evaluado sobre el corpus completo Bartowski de 148 filas. No hay MMLU, HumanEval, GSM8K ni resultados de tareas aguas abajo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9 y 10 GB para el peso del modelo (8,91 GB o 8,83 GB segun build) mas la KV cache en F32, que depende de la longitud de contexto (no publicada) y del numero de capas/experto activos.
- GPU recomendadas: no disponibles de forma experimental en el repositorio; por tamano, cualquier GPU con mas de 10 GB de memoria dedicada (por ejemplo, una serie RTX xx60 con 12 GB o superior) es coherente con el peso.
- Cabida en consumidora: si, en GPU de consumo con 12 GB o mas; el autor verifico el cargador en CPU con KV F32.
- Opciones de despliegue: llama.cpp en la version fijada `dfdfca22`; el repositorio se etiqueta `endpoints_compatible`. Otras opciones como vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El autor no publica curvas de tokens por segundo, solo metricas de calidad por posicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-GSQ-RCO (u300 Q2Fix) | 26,07 mil millones (MoE) | no disponible | KLD 0,32497 / PPL 15,95 (1.016 posiciones) | Apache 2.0 | GGUF, repo de 26,7 GB |
| Inkling-2-Mini-Unbound-GSQ40 u658 | 26,07 mil millones (MoE) | no disponible | KLD 0,21062 / PPL 5,50 (16.376 posiciones held-out) | Apache 2.0 | GGUF 8,83 GB |
| Inkling 2 Mini Unbound v3.1 (base sin cuantizar) | 26,07 mil millones (MoE) | no disponible | logits de referencia (profesor) | Apache 2.0 | safetensors de nokeepai |
| Inkling 2 Mini original | no disponible | no disponible | no disponible | no disponible | repo de Thinking Machines Lab |

No hay datos publicados que permitan compararlo con alternativas de otros fabricantes en la misma categoria de 26.000 millones de parametros.

## Limitaciones y advertencias

- El autor califica expresamente el build como experimental y aclara que no se ha puntuado sobre el corpus Bartowski completo de 148 filas ni con el panel CUDA completo; los resultados del u300 original no aplican al fichero Q2Fix/NVFP4.
- Los benchmarks publicados miden solo prediccion de siguiente token, no precision en tareas aguas abajo; el rendimiento real en codigo, matematicas o razonamiento es desconocido.
- Solo se etiqueta ingles; el comportamiento multilingue no se ha validado y es probable que degrade fuera de ingles.
- Riesgo de alucinacion: se puede esperar un incremento respecto al modelo sin cuantizar por la perdida KL medida (0,325 nats en el panel corto), pero no hay estudios de alucinacion especificos.
- Requisitos de cargador estrictos: llama.cpp debe soportar `inkling2_loop`, tipos `NVFP4`, `Q2_0`, `Q1_0`, `Q4_1`, `Q5_1` y tensores `.scale` por experto; binarios antiguos o runtimes alternativos fallaran al cargar.
- El repo no incluye vision, audio ni componentes multimodales; el fichero es solo del modelo de texto.
- Licencia Apache 2.0 para los pesos cuantizados, segun los metadatos; se debe revisar la licencia y los terminos del modelo base `nokeepai/Inkling-2-Mini-Unbound` y del remoto original de Thinking Machines Lab antes de un uso comercial en produccion.
- El repositorio no publica parametros activos, longitud de contexto ni configuracion de atencion; cualquier planificacion de servicio debe validar estos puntos contra la configuracion del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF
- Revision v2-u575: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF/tree/v2-u575
- Modelo base en HF: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/6966abffd2f447d3cf32d746a465a0fbdcb0de1e
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Articulo GSQ: https://huggingface.co/papers/2604.18556
- Articulo RCO: https://huggingface.co/papers/2605.00649
- llama.cpp (commit fijado): https://github.com/ggml-org/llama.cpp/tree/dfdfca22bce36f66b4cfa3e6c96f0c4d92dac0fe
