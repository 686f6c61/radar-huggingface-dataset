# focustiki/eigentiki-v7-atlas-blender

## Resumen

Eigentiki-v7-atlas-blender es un adaptador LoRA de tipo PEFT entrenado por el usuario focustiki sobre el modelo vision-language Qwen2.5-VL-7B-Instruct. Su proposito es actuar como agente de vision-lenguaje capaz de generar y manipular escenas 3D ejecutando codigo Python de Blender 4.2.3 LTS en modo headless, incluyendo Geometry Nodes y la exportacion de mallas .glb realizadas. El adaptador se construye sobre la etapa anterior eigentiki-v6-blender-vl y adapta ideas del paper Atlas de World Labs sobre sintesis autoregresiva de vistas.

La innovacion principal es el soporte de un espectro unificado de 0, 1 y 4 vistas de entrada, junto con anclas de escala metricas (scale anchors) a 16 FPS y un esquema de keyframes de grueso a fino entrenado con RL (GRPO). El adaptador congela el encoder visual (exclude_modules sobre modulos visuales) y entrena solo 392 tensores del LLM, lo que reduce el coste de entrenamiento y mantiene intacta la percepcion visual del modelo base.

Es relevante para desarrolladores que necesitan automatizar la creacion de contenido 3D desde lenguaje natural o imagenes, especialmente en pipelines de Blender. No obstante, los benchmarks publicados por el autor muestran un compromiso claro: la etapa 7 mejora la reconstruccion geometrica y la coherencia de escala en tareas Atlas, pero degrada el rendimiento en edicion de escenas BlenderGym y en generacion de codigo general respecto a la etapa 6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language Qwen2.5-VL-7B-Instruct |
| Parametros totales | 7B en el modelo base; adaptador LoRA de 392 tensores LLM (tamano del repo: 0.3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (entrenado en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado en BF16 sobre Qwen2.5-VL-7B-Instruct, con 392 tensores del LLM entrenables y los modulos visuales excluidos del entrenamiento (exclude_modules=r'.*visual.*'). Se construye de forma incremental sobre la etapa 6 (eigentiki-v6-blender-vl) y adapta el enfoque del paper Atlas de World Labs, que plantea sintesis autoregresiva de vistas desde reconstruccion hacia generacion. El objetivo es que el modelo emita codigo Python ejecutable para Blender 4.2.3 LTS headless, con Geometry Nodes y exportacion de mallas .glb.

El entrenamiento combina los datasets focustiki/eigentiki-blender-v7-atlas y focustiki/eigentiki-blender-v6-grpo, e incorpora RL con GRPO. La innovacion tecnica destacada es el espectro unificado de 0, 1 y 4 vistas de entrada, con anclas de escala metricas a 16 FPS y un esquema de keyframes de grueso a fino. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo DPO.

## Capacidades

- Generacion de codigo Python ejecutable para Blender 4.2.3 LTS en modo headless.
- Construccion de escenas 3D con Geometry Nodes y exportacion de mallas .glb.
- Entrada multimodal imagen-texto: acepta 0, 1 o 4 vistas como condicionamiento.
- Estimacion de escala metrica mediante scale anchors a 16 FPS.
- Razonamiento de multiples pasos para tareas de edicion de escena (keyframes de grueso a fino).
- Capacidades heredadas de Qwen2.5-VL-7B-Instruct en comprension de imagen y texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion automatica de escenas 3D desde una descripcion textual: el modelo emite codigo Blender que construye la escena con Geometry Nodes, util para prototipado rapido de entornos.
- Reconstruccion 3D a partir de una o cuatro vistas: con el modo de 4 vistas y anclas de escala, el modelo puede generar mallas .glb con escala metrica coherente para assets de videojuegos o arquitectura.
- Automatizacion de pipelines de Blender en CI/CD: el codigo generado se ejecuta en Blender headless, lo que permite integrar la creacion de assets en flujos automatizados.
- Edicion iterativa de escenas existentes: el esquema de keyframes de grueso a fino permite refinar una escena por pasos, adecuado para herramientas de autoría asistida.
- Generacion de variantes de assets 3D: a partir de una vista de referencia, el modelo produce reconstrucciones con distinta geometria para poblar catalogos.
- Anclaje metrico para realidad aumentada: las scale anchors permiten estimar dimensiones reales de objetos a partir de imagenes, util para colocacion de modelos en AR.
- Evaluacion comparativa de agentes 3D: el adaptador sirve como referencia en suites como AtlasBench o BlenderGym para investigacion en agentes de vision-lenguaje.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (AtlasBench 36, 12 escenas 3D no vistas):

| Modo de entrada | Exito estructural | Error de escala \|log2(s)\| (menor mejor) | Chamfer 3D (menor mejor) | Perdida fotometrica 4 vistas (menor mejor) |
|---|---|---|---|---|
| 0 vistas (solo texto + RICE null S) | 2/12 (16.7%) | 0.9821 | 1.0426 | 0.0238 |
| 1 vista sin scale anchors (ablacion) | 3/12 (25.0%) | 0.9940 | 0.8104 | 0.0243 |
| 1 vista con 16 FPS scale anchors | 3/12 (25.0%) | 1.1357 | 0.7532 | 0.0451 |
| 4 vistas (RICE poses + Ortho Visual Hull + 16 anchors) | 5/12 (41.7%) | 0.8289 | 0.6381 | 0.0239 |

Comparativa entre etapas (seleccion):

| Benchmark | Qwen2.5-VL-7B-Instruct base | eigentiki-v6-blender-vl | eigentiki-v7-atlas-blender |
|---|---|---|---|
| Held Out Stage 6 GeoNodes & Multi Object 32 | 0/32 (0.0%) | 27/32 (84.4%) | 25/32 (78.1%) |
| Held Out BlenderBench 30 | N/A | 30/30 (100.0%) | 22/30 (73.3%) |
| BlenderGym 25 Task Editing (Exec Rate) | 100.0% | 88.0% | 76.0% |
| BlenderGym Photometric Loss (menor mejor) | 0.0153 | 0.0329 | 0.0648 |
| BlenderGym 3D Chamfer Distance (menor mejor) | 0.39534 | 0.3907 | 0.78056 |
| BlenderGym Frozen 4 View VLM Judge (mayor mejor) | 0.4720 | 0.6295 | 0.4665 |
| Held Out Qwen/BlenderWorld Sample (12 tareas) | N/A | 1/12 (8.3%) | 0/12 (0.0%) |
| Strict 25 Repo Python Bug Suite | 0/25 (0.0%) | 2/25 (8.0%) | 1/25 (4.0%) |
| HumanEval pass@1 (164 problemas) | N/A | 114/164 (69.51%) | 113/164 (68.90%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base Qwen2.5-VL-7B-Instruct en BF16 requiere aproximadamente 14-16 GB de VRAM; en cuantizacion de 4 bits, alrededor de 5-7 GB, aunque el adaptador se distribuye en BF16.
- GPU recomendadas: no especificadas por el autor. Para el modelo base en BF16 se recomienda A100 40 GB, H100 o RTX 4090 (24 GB); para cuantizacion 4 bits, RTX 3090 o RTX 4060 Ti 16 GB.
- Cabe en GPU consumer: previsiblemente si, en cuantizacion (no confirmado por el autor).
- Opciones de despliegue: no documentadas en la model card; al ser PEFT, requiere cargar el adaptador sobre Qwen2.5-VL-7B-Instruct con librerias compatibles (transformers + PEFT). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eigentiki-v7-atlas-blender | 7B (LoRA) | no disponible | Agente 3D Blender + Atlas | apache-2.0 | Hugging Face |
| eigentiki-v6-blender-vl | 7B (LoRA) | no disponible | Agente 3D Blender | no disponible | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible | Vision-language general | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada; la comparativa se limita a las etapas del propio autor y al modelo base.

## Limitaciones y advertencias

- Degradacion respecto a la etapa 6 en edicion de escenas BlenderGym (Exec Rate 76.0% frente a 88.0%) y en BlenderBench 30 (73.3% frente a 100.0%).
- Peor rendimiento en el juez VLM de 4 vistas en BlenderGym (0.4665 frente a 0.6295 de la etapa 6) y mayor Chamfer Distance (0.78056 frente a 0.3907).
- El error de escala con 1 vista y anclas empeora ligeramente (1.1357) frente a la ablacion sin anclas (0.9940), lo que sugiere que las anclas no siempre ayudan en ese regimen.
- Muy bajo rendimiento en el sample de Qwen/BlenderWorld (0/12) y en la suite de bugs Python (1/25), lo que limita su uso como agente de codigo general.
- Riesgo de alucinacion en la generacion de codigo Blender y en la estimacion de escala.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el modelo base es multilingue pero no se documenta el alcance del adaptador.
- Licencia apache-2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base Qwen2.5-VL-7B-Instruct.
- Requiere Blender 4.2.3 LTS headless para ejecutar el codigo generado; no se garantiza compatibilidad con otras versiones.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/focustiki/eigentiki-v7-atlas-blender
- Studio Stage 7 Atlas (ZeroGPU): https://huggingface.co/spaces/focustiki/eigentiki-v7-studio
- Studio Stage 6 (ZeroGPU): https://huggingface.co/spaces/focustiki/eigentiki-v6-studio
- Studio Stage 5 Gemma 2 9B (ZeroGPU): https://huggingface.co/spaces/focustiki/eigentiki-v5-studio
- Dataset Stage 7 Atlas Scale Anchor: https://huggingface.co/datasets/focustiki/eigentiki-blender-v7-atlas
- Dataset Stage 6 GRPO: https://huggingface.co/datasets/focustiki/eigentiki-blender-v6-grpo
- Stream de ensenanza visual en vivo: https://tolani007--eigentiki-v4-live-stream-dashboard.us-east.modal.run
- Paper de referencia World Labs Atlas: https://arxiv.org/abs/2612.12474
