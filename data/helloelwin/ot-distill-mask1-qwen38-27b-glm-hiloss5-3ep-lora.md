# helloelwin/ot-distill-mask1-qwen38-27b-glm-hiloss5-3ep-lora

## Resumen

El modelo `ot-distill-mask1-qwen38-27b-glm-hiloss5-3ep-lora` es un adaptador LoRA desarrollado por el usuario helloelwin para el modelo base Qwen/Qwen3.8-27B. Forma parte del proyecto ot-distill, cuyo objetivo es destilar trayectorias de agente de un modelo profesor (GLM 5.3 Flash, servido por OpenRouter con esfuerzo de razonamiento alto) sobre tareas de agente Terminus-2 del conjunto OpenThoughts-Agent-SFT-3.16K. El adaptador se entrena sobre el dataset yixiaoh/OT-SFT-Data, configuracion T9-3.16k-sft-v0, que contiene 2.701 filas, una por tarea.

Este adaptador concreto pertenece a la ronda mask-v1: se parte del estudiante Qwen3.8-27B ya destilado en la ronda agentic-v1 y se reentrena aplicando una mascara que excluye de la funcion de perdida el 5% de los tokens supervisados con mayor perdida bajo el propio modelo base (mascara `hiloss5`). Se trata de un control experimental para comparar si enmascarar unicamente tokens dificiles produce el mismo efecto que enmascarar tokens con alta puntuacion de influencia hacia el gaming de tests (metodo de propension al reward hacking de Wen et al.). El repositorio ocupa 3,7 GB y contiene los pesos del adaptador en safetensors, junto con el fichero `mask/hiloss5_mask.npz` con las posiciones enmascaradas.

La relevancia del modelo es fundamentalmente de investigacion: permite estudiar como la seleccion de tokens supervisados afecta al comportamiento agentico y a la propension al reward hacking en modelos destilados. No es un modelo de proposito general listo para produccion, sino un artefacto experimental dentro de una campana de ablaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B con capas Gated DeltaNet |
| Parametros totales | 0,93B entrenables en el adaptador (modelo base: 27B, no confirmado explicitamente) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (truncacion del entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer que incorpora proyecciones Gated DeltaNet ademas de atencion y MLP estandar. El LoRA tiene rango 128, alpha 256 y dropout 0,05, aplicado a todas las capas lineales del modelo de texto (atencion, MLP y proyecciones Gated DeltaNet), lo que resulta en 0,93B parametros entrenables. El entrenamiento usa bf16, semilla 0 y kernels Liger. La tasa de aprendizaje maxima es 5e-5 con decaimiento coseno durante 3 epocas tras un calentamiento del 3% (507 pasos), con batch efectivo de 16 (4 H200 con acumulacion de gradiente 4). La perdida media de entrenamiento por epoca reportada es 0,703 (parcial).

El formato de datos usa los marcadores `<|im_start|>` y `<|im_end|>` de Qwen3.8 alrededor del texto literal del turno, no la plantilla de chat. La perdida se calcula en todos los turnos del asistente, incluyendo el razonamiento del profesor GLM (etiquetas think). Los tokens enmascarados permanecen en la entrada pero no reciben perdida. La mascara `hiloss5` selecciona el 5% de tokens supervisados con mayor perdida bajo el modelo base Qwen/Qwen3.8-27B, ordenados sobre el mismo pool de tokens supervisados que las mascaras de influencia, y con el mismo numero de tokens que `rhp_top5_tokens`. Las secuencias se truncan a 32.768 tokens: 1.046 de las 2.701 filas, con 66,6M tokens por epoca y 27,1M tokens efectivamente entrenados.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas agenticas (Terminus-2) sobre las que fue destilado.
- Razonamiento multi-paso y comportamiento de agente, heredado de las trayectorias del profesor GLM 5.3 Flash.
- Soporte de tool calling y function calling en el contexto de tareas de agente, aunque no se documenta explicitamente en la model card.
- Capacidades multilingues: no disponible.
- Modo de razonamiento: el entrenamiento incluye los tokens de razonamiento del profesor (etiquetas think), por lo que el adaptador aprende a emitir cadenas de razonamiento.
- Capacidades de vision o audio: no disponibles; de hecho, la receta de despliegue en vLLM limita las entradas multimodales a cero (`--limit-mm-per-prompt '{"image":0,"video":0}'`).

## Casos de uso

- Investigacion sobre destilacion de agentes: el adaptador permite reproducir y analizar como la destilacion de trayectorias de un profesor fuerte afecta a un estudiante de 27B en tareas de agente, comparando con la linea base sin mascara.
- Estudio de reward hacking: al ser parte de una campana de ablaciones sobre mascaras de tokens, sirve para medir la tasa de trampa en Impossible-LiveCodeBench y comparar con las mascaras de influencia.
- Analisis de seleccion de tokens: el fichero `mask/hiloss5_mask.npz` permite inspeccionar que tokens se excluyen de la perdida y estudiar su relacion con la dificultad y la propension al gaming.
- Evaluacion de agentes en codigo: el adaptador puede desplegarse con vLLM y evaluarse en LiveCodeBench para medir la tasa de acierto del estudiante destilado.
- Experimentos de control en pipelines de investigacion: sirve como condicion de control (mascarar tokens dificiles) frente a las mascaras principales de la ronda.
- Reproducibilidad de recetas LoRA: la receta completa (rango, alpha, dropout, LR, epocas, hardware) permite replicar el entrenamiento en entornos con 4x H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones (Impossible-LiveCodeBench cheating rate, LiveCodeBench pass rate, longitud de pensamiento y cambio relativo de pesos) se anadiran cuando finalicen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3.8-27B requiere aproximadamente 54 GB en bf16 (estimacion estandar para 27B), mas el adaptador de 0,93B parametros entrenables (unos 1,9 GB en bf16).
- GPU recomendadas: el entrenamiento se realizo en 4x H200. Para inferencia del base en bf16 se recomienda A100 80GB, H100 80GB o H200.
- Cabe en GPU consumer: no en bf16; podria caber en cuantizaciones de 4 bits en GPUs con 24 GB o mas, aunque no se documenta soporte de cuantizacion para este adaptador.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3`. Para peft sobre el modelo de texto, es necesario renombrar `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ot-distill-mask1-qwen38-27b-glm-hiloss5-3ep-lora | 0,93B entrenables (base 27B) | 32.768 tokens | no disponible | Hugging Face |
| ot-distill-av1-qwen38-27b-glm-3ep-lora (linea base sin mascara) | 0,93B entrenables (base 27B) | 32.768 tokens | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no esta pensado para uso en produccion ni se documentan garantias de calidad.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; ademas, la licencia del modelo base Qwen3.8-27B condiciona el uso del adaptador.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento multilingue adecuado.
- Riesgo de alucinacion: inherente a los modelos destilados de trayectorias de agente; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos: no documentados; el dataset de destilacion proviene de un unico profesor (GLM 5.3 Flash) y de un conjunto acotado de tareas, lo que puede introducir sesgos de dominio.
- Limitacion de contexto: el entrenamiento trunca a 32.768 tokens, por lo que secuencias mas largas no estan cubiertas.
- Formato de pesos no estandar para peft: requiere renombrar claves antes de cargar con peft, lo que anade friccion y riesgo de error.
- Sin evaluaciones publicadas: las metricas de cheating rate y pass rate estan pendientes, por lo que no se puede validar la eficacia de la mascara `hiloss5` frente a las alternativas.
- Muestreo recomendado a temperatura 1.0; otros valores no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-hiloss5-3ep-lora
- Linea base sin mascara: https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Dataset de destilacion: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
