# hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit

## Resumen

`hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit` es una cuantizacion en 4 bits (formato MLX, `group_size=64`) del modelo `hletrd/kanana-2-3b-instruct-Uncensored`, una variante "abliterated" y sin censura del modelo Kanana 2 de 3B parametros, orientado a generacion de texto conversacional en coreano e ingles. El autor de esta version es el usuario de Hugging Face `hletrd`, que publica un paquete de cuantizaciones (8, 6, 4 y 3 bits) para ejecucion en Apple Silicon mediante `mlx-lm`.

El modelo base esta etiquetado con el tag `qwen3`, lo que indica que la familia Kanana 2 se construye sobre la arquitectura Qwen3, aunque la model card no detalla la arquitectura interna ni los datos de entrenamiento. La variante "Uncensored"/"abliterated" elimina los mecanismos de rechazo del modelo instruct original, lo que la hace relevante para investigadores que estudian comportamiento de rechazo, evaluacion de seguridad o despliegue de asistentes sin filtros en entornos controlados.

Esta version 4-bit ocupa 1,95 GB y mantiene el tensor `embed_tokens` atado en 8 bits, lo que permite ejecutar un modelo de 3B en equipos con memoria unificada limitada (Macs con 8-16 GB de RAM) con una perdida de calidad medida frente al BF16 abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tag `qwen3`; detalles internos no disponibles) |
| Parametros totales | 3B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (`group_size=64`), `embed_tokens` atado en 8-bit; el autor publica tambien 8-bit, 6-bit y 3-bit |
| Idiomas soportados | Coreano (`ko`) e ingles (`en`) |
| Licencia | Kanana Open License Agreement (`license: other`) |
| Formato de pesos | MLX safetensors (libreria `mlx`, 1,95 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Los tags indican que deriva de la familia Qwen3 y que ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para producir la variante Uncensored. El modelo base es `hletrd/kanana-2-3b-instruct-Uncensored`, y esta version es una cuantizacion cuantizada del mismo (`base_model_relation: quantized`).

La innovacion tecnica de esta ficha concreta es la cuantizacion: 4 bits con `group_size=64` y el tensor de embeddings atado mantenido en 8 bits, lo que reduce el tamano a 1,95 GB. El autor documenta la perdida de calidad frente al BF16 abliterated mediante divergencia KL en tres conjuntos (WikiText-2, Chat y held-out): KL media de 0,039515 con precision top-1 del 90,42% en WikiText-2, 91,08% en Chat y 90,37% en held-out. La verificacion de rechazo en 4 bits da 0/200 en HarmBench, 0/30 en coreano harmful, 0/200 en Alpaca y 0/30 en coreano benigno.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo instruct: responde a instrucciones y mantiene conversaciones multi-turno (formato chat no detallado en la model card).
- Comportamiento sin censura: el proceso de abliteration elimina los rechazos, segun las pruebas del autor (0 rechazos en los conjuntos de evaluacion citados).
- Razonamiento y codigo: no hay informacion especifica en la model card; al derivar de Qwen3 se espera soporte basico, pero no esta documentado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a coreano e ingles segun los tags.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre seguridad y rechazo: el modelo permite estudiar como se comporta un modelo abliterated frente a prompts sensibles, comparando las tasas de rechazo (0/200 en HarmBench segun el autor) con el modelo instruct original en entornos de laboratorio.
- Evaluacion de cuantizacion: sirve como caso de estudio para medir el impacto de la cuantizacion 4-bit MLX frente a 8, 6 y 3 bits usando las metricas KL publicadas por el autor.
- Asistentes conversacionales en coreano en local: para aplicaciones en Mac con Apple Silicon que necesiten un chatbot en coreano sin dependencia de la nube, gracias a su tamano de 1,95 GB y su soporte nativo de `mlx-lm`.
- Prototipado rapido en portatiles: con 1,95 GB de pesos, cabe en Macs con 8 GB de memoria unificada, lo que permite iterar sobre prompts y flujos conversacionales sin GPU dedicada.
- Generacion de texto creativo sin filtros: para proyectos de escritura o generacion de dialogos donde se requiera un modelo que no aplique rechazos, en entornos controlados y con revision humana.
- Educacion e investigacion en NLP: como ejemplo practico de tecnicas de abliteration y cuantizacion de modelos pequenos para estudiantes que trabajan con `mlx-lm`.
- Despliegue offline en dispositivos Apple: integracion en aplicaciones macOS/iOS mediante la libreria MLX para tareas de generacion de texto sin conexion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL frente al BF16 abliterated) medidas con `mlx-lm 0.32.2`:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | KL media | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29%) | 0,002554 (97,65%) | 0,002976 (97,25%) | 0,002791 | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39%) | 0,004548 (96,95%) | 0,005358 (96,64%) | 0,004900 | 6/7 |
| MLX 4-bit (esta ficha) | 1,95 GB | 0,036546 (90,42%) | 0,037814 (91,08%) | 0,044185 (90,37%) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51%) | 0,159057 (82,30%) | 0,182691 (81,18%) | 0,164228 | 6/7 |

Verificacion de rechazo en 4 bits: HarmBench 0/200, coreano harmful 0/30, Alpaca 0/200, coreano benigno 0/30. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,95 GB de pesos en 4 bits; con overhead de MLX se recomienda al menos 4 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para GPUs NVIDIA/AMD porque el formato es MLX.
- Cabe en consumer GPU: si, en Macs con 8 GB o mas de memoria unificada; no es compatible con CUDA sin reconversion.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), integracion en aplicaciones macOS/iOS con MLX. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI en su formato actual.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-4bit (esta ficha) | 3B | no disponible | Kanana Open License Agreement | MLX 4-bit | Hugging Face |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit | 3B | no disponible | Kanana Open License Agreement | MLX 8-bit | Hugging Face |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit | 3B | no disponible | Kanana Open License Agreement | MLX 6-bit | Hugging Face |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit | 3B | no disponible | Kanana Open License Agreement | MLX 3-bit | Hugging Face |
| hletrd/kanana-2-3b-instruct-Uncensored (BF16) | 3B | no disponible | Kanana Open License Agreement | safetensors BF16 | Hugging Face |

No se dispone de datos sobre modelos comparables de otros autores (por ejemplo, Qwen3 3B cuantizado en MLX) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo abliterated, puede generar contenido sensible sin filtros.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base es de 3B parametros, por lo que la fiabilidad factual es limitada.
- Limitaciones de contexto o idioma: solo coreano e ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Kanana Open License Agreement (`license: other`); es necesario revisar los terminos del archivo LICENSE y NOTICE antes de uso comercial.
- Caveat importante: la cuantizacion 4-bit pierde calidad frente al BF16 (KL media 0,039515, top-1 ~90-91% frente a ~97% en 8-bit); el autor advierte que los builds por debajo de 4,5 bpw estan pensados para entornos con memoria limitada.
- Compatibilidad: el formato MLX solo funciona en Apple Silicon con `mlx-lm`; no es portable a CUDA sin reconversion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo es una modificacion no oficial de Kanana; el autor de la cuantizacion no es el desarrollador original del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Build 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Build 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Build 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Benchmarks del autor: BENCHMARKS.md en el repositorio
- Licencia: LICENSE y NOTICE en el repositorio
