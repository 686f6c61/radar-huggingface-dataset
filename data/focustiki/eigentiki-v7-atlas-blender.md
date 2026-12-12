# focustiki/eigentiki-v7-atlas-blender

## Resumen

`focustiki/eigentiki-v7-atlas-blender` es un adaptador LoRA de tipo PEFT sobre el modelo vision-lenguaje `Qwen/Qwen2.5-VL-7B-Instruct`, desarrollado por el usuario focustiki. El modelo está especializado en la generación y edición de escenas 3D ejecutables mediante Python headless de Blender 4.2.3 LTS, Geometry Nodes y mallas `.glb`, actuando como un agente vision-lenguaje que traduce instrucciones multimodales (texto e imágenes) en código de Blender ejecutable.

La relevancia del modelo reside en su enfoque hacia la síntesis de vistas y la reconstrucción 3D con anclajes de escala métrica, inspirado en el paper Atlas de World Labs. Incorpora un espectro unificado de 0, 1 y 4 vistas de entrada, lo que permite generar escenas 3D tanto desde texto puro como desde una o varias imágenes de referencia, con estimación de escala métrica explícita.

El adaptador se entrenó mediante GRPO (Group Relative Policy Optimization) sobre una etapa previa (v6) y contiene 392 tensores LoRA aplicados únicamente al LLM, excluyendo el codificador visual. El repositorio ocupa 1.9 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje Qwen2.5-VL-7B-Instruct |
| Parametros totales | 7B (modelo base); adaptador LoRA de 392 tensores (tamaño del repo 1.9 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizaciones habituales de Qwen2.5-VL) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen2.5-VL-7B-Instruct` en precisión BF16, aplicando LoRA exclusivamente a las capas del LLM (`exclude_modules=r'.*visual.*'`), con 392 tensores entrenables. Se parte de la etapa anterior `focustiki/eigentiki-v6-blender-vl` y se afina con GRPO sobre el dataset `focustiki/eigentiki-blender-v7-atlas`, complementado con `focustiki/eigentiki-blender-v6-grpo`.

La innovación principal es la adaptación del enfoque Atlas (síntesis autorregresiva de vistas desde reconstrucción a generación) a un agente que genera código Python de Blender ejecutable. El modelo incorpora anclajes de escala métrica (16 FPS metric scale anchors) y un espectro unificado de 0, 1 y 4 vistas de entrada, con poses RICE y hull visual ortográfico para el caso de 4 vistas. El entrenamiento emplea una estrategia de keyframes de grueso a fino y recompensas basadas en métricas geométricas (Chamfer distance, pérdida fotométrica, error de escala).

## Capacidades

- Generación de código Python ejecutable para Blender 4.2.3 LTS en modo headless.
- Creación de escenas 3D mediante Geometry Nodes y exportación a mallas `.glb`.
- Síntesis de vistas 3D desde texto puro (0 vistas de entrada).
- Reconstrucción y generación 3D desde una o cuatro imágenes de referencia.
- Estimación de escala métrica mediante anclajes explícitos.
- Edición iterativa de escenas 3D en tareas multi-turno.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`).
- Razonamiento agéntico multi-paso orientado a la ejecución de código.
- Capacidades generales heredadas del base Qwen2.5-VL (comprensión visual, generación de texto y código).

## Casos de uso

- Generación automatizada de assets 3D: el modelo traduce descripciones textuales en scripts de Blender que construyen mallas y geometría procedural, útil para pipelines de contenido en videojuegos o visualización arquitectónica.
- Reconstrucción 3D desde fotografías: con una o cuatro imágenes de entrada, genera escenas `.glb` con escala métrica estimada, aplicable a digitalización de objetos o entornos.
- Edición iterativa de escenas: en tareas de edición multi-turno (evaluadas en BlenderGym), permite modificar escenas existentes mediante instrucciones en lenguaje natural manteniendo coherencia geométrica.
- Automatización de Geometry Nodes: genera grafos de nodos procedurales para efectos y modelado paramétrico, reduciendo el trabajo manual en estudios de diseño.
- Prototipado rápido de escenas 3D: investigadores pueden usar el modelo para explorar variaciones de una escena a partir de texto o referencias visuales antes de un modelado detallado.
- Docencia y demostración de Blender: el modelo puede generar scripts didácticos ejecutables que ilustran técnicas de modelado y nodos, como se muestra en el stream de enseñanza visual del autor.

## Benchmarks y rendimiento

Resultados verificados en AtlasBench 36 (12 escenas 3D no vistas):

| Modo de entrada | Éxito estructural | Error de escala \|log2(s)\| | Chamfer distance | Pérdida fotométrica 4 vistas |
|---|---|---|---|---|
| 0 vistas (texto + RICE null S) | 9/12 (75,0%) | 1,3438 | 1,1281 | 0,0630 |
| 1 vista sin scale anchors (ablación) | 2/12 (16,7%) | 1,9542 | 1,1629 | 0,1018 |
| 1 vista con 16 scale anchors | 9/12 (75,0%) | 0,7311 | 0,7419 | 0,0381 |
| 4 vistas (RICE + hull ortográfico + 16 anchors) | 6/12 (50,0%) | 0,6524 | 0,7336 | 0,0300 |

Comparativa multi-benchmark (etapas 3 a 6):

| Suite | Base Qwen2.5-VL-7B | eigentiki-v6 | eigentiki-v7 |
|---|---|---|---|
| Held out Stage 6 GeoNodes (32) | 0/32 (0,0%) | 27/32 (84,4%) | 30/32 (93,8%) |
| Held out BlenderBench 30 | N/A | 30/30 (100%) | 30/30 (100%) |
| BlenderGym 25 tareas (exec rate) | 100,0% | 88,0% | 100,0% |
| BlenderGym pérdida fotométrica | 0,0153 | 0,0329 | 0,0010 |
| BlenderGym N-Visual | 0,0409 | 0,1501 | 0,0022 |
| BlenderGym Chamfer distance | 0,39534 | 0,3907 | 0,07395 |
| BlenderGym VLM judge (4 vistas) | 0,4645 | 0,6295 | 0,7960 |
| Held out BlenderWorld (12) | N/A | 1/12 (8,3%) | 0/12 (0,0%) |
| Suite 25 bugs Python (tests/ solo lectura) | 0/25 (0,0%) | 2/25 (8,0%) | 0/25 (0,0%) |
| HumanEval pass@1 (164) | N/A | 114/164 (69,51%) | 106/164 (64,63%) |

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA requiere cargar el base Qwen2.5-VL-7B; en BF16 se estiman unos 16-18 GB de VRAM, y en cuantización de 4 bits aproximadamente 6-8 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en BF16 sin cuantizar con contexto amplio; RTX 4090 (24 GB) suficiente para BF16.
- GPU de consumo: cabe en RTX 4090 y, con cuantización, en GPUs de 8-12 GB como RTX 3080/4070; el autor demuestra el modelo en Spaces de ZeroGPU (H200).
- Despliegue: compatible con frameworks que soporten PEFT sobre Qwen2.5-VL (transformers + PEFT); para servir en producción puede combinarse con vLLM o TGI si soportan adaptadores, o con llama.cpp/Ollama mediante conversión a GGUF del modelo fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| eigentiki-v7-atlas-blender | 7B (LoRA) | no disponible | Agente Blender 3D, síntesis de vistas | Apache 2.0 |
| Qwen2.5-VL-7B-Instruct (base) | 7B | 128K (según ficha del base) | Vision-lenguaje general | Apache 2.0 |
| eigentiki-v6-blender-vl | 7B (LoRA) | no disponible | Agente Blender (etapa previa, 4 vistas) | Apache 2.0 |

No se dispone de datos de otros modelos especializados en agentes Blender 3D comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en tareas de depuración de código Python genérico (0/25 en la suite de bugs), lo que indica especialización estrecha y posible regresión frente a la etapa v6 en HumanEval (64,63% frente a 69,51%).
- Resultado nulo en el conjunto held out BlenderWorld (0/12), lo que sugiere poca generalización a tareas fuera de la distribución de entrenamiento.
- El éxito estructural en el modo de 4 vistas (50%) es inferior al de 0 y 1 vista (75%), pese a mejores métricas geométricas.
- Riesgo de alucinación en la generación de código de Blender y en la estimación de escala métrica; los errores de escala pueden propagarse a la geometría final.
- Idiomas soportados no documentados; el entrenamiento parece centrado en inglés técnico.
- Sesgos no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL tiene sus propios términos que deben respetarse.
- Requiere Blender 4.2.3 LTS para ejecutar el código generado; versiones distintas pueden romper la compatibilidad.
- Validación limitada: pocas descargas (70) y ningún like, sin revisión independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/focustiki/eigentiki-v7-atlas-blender
- Dataset Stage 7 Atlas: https://huggingface.co/datasets/focustiki/eigentiki-blender-v7-atlas
- Dataset Stage 6 GRPO: https://huggingface.co/datasets/focustiki/eigentiki-blender-v6-grpo
- Space Stage 7 Atlas Studio (ZeroGPU): https://huggingface.co/spaces/focustiki/eigentiki-v7-studio
- Space Stage 6 4 View Studio (ZeroGPU): https://huggingface.co/spaces/focustiki/eigentiki-v6-studio
- Space Stage 5 Gemma 2 9B Comparison Studio: https://huggingface.co/spaces/focustiki/eigentiki-v5-studio
- Stream de enseñanza visual: https://tolani007--eigentiki-v4-live-stream-dashboard.us-east.modal.run
- Paper de referencia (World Labs Atlas): https://arxiv.org/abs/2612.12474
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
