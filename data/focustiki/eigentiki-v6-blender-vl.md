# focustiki/eigentiki-v6-blender-vl

## Resumen

Eigentiki-v6-blender-vl es un adaptador LoRA de tipo PEFT sobre el modelo vision-lenguaje Qwen2.5-VL-7B-Instruct, desarrollado por el usuario focustiki. Su propósito es convertir un VLM generalista en un agente especializado en la manipulación programática de Blender 4.2.3 LTS: generación y edición de escenas 3D, construcción de árboles de Geometry Nodes y exportación de mallas en formato .glb, todo ello guiado por retroalimentación visual multimodal.

El adaptador se entrena mediante AsyncGRPO (una variante asíncrona de Group Relative Policy Optimization) con un juez de rúbrica VLM congelado que evalúa renders de cuatro vistas (FRONT, SIDE, TOP, ANGLED) a 512x512 píxeles generados con Cycles en modo headless. Además, incorpora comprobaciones geométricas exactas: verificación BFS de partes flotantes sobre el suelo y detección de solapamiento de paredes mediante BVH con contracción hacia dentro.

Es relevante porque demuestra que un LoRA de bajo rango (r=32, alpha=64) sobre un VLM de 7B puede especializarse en tareas de agente 3D con refuerzo multimodal, pasando de 0/32 a 27/32 en tareas retenidas de GeoNodes y objetos múltiples, y alcanzando 30/30 en BlenderBench 30. El repositorio pesa 1.0 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje Qwen2.5-VL-7B-Instruct |
| Parametros totales | 7B (modelo base); adaptador LoRA con r=32, alpha=64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar de Qwen2.5-VL) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modulos excluidos del adaptador | `.*visual.*` (la torre visual permanece congelada) |
| Dataset de entrenamiento | focustiki/eigentiki-blender-v6-grpo |
| Version de Blender objetivo | 4.2.3 LTS |
| Resolucion de render | 512x512, 4 vistas (FRONT, SIDE, TOP, ANGLED) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre Qwen2.5-VL-7B-Instruct en precisión BF16, excluyendo explícitamente los módulos visuales (`exclude_modules=r'.*visual.*'`), de modo que la torre de visión del modelo base permanece congelada y solo se ajustan las capas del decoder de lenguaje. El entrenamiento emplea AsyncGRPO, una variante asíncrona de GRPO, ejecutada sobre dos GPUs con renderizado multimodal en Blender headless 4.2.3 LTS.

El bucle de entrenamiento combina tres señales: renders de cuatro vistas a 512x512 con Cycles evaluados por un juez VLM de rúbrica congelado; comprobaciones geométricas exactas sobre la malla exportada (verificación BFS de alcanzabilidad de partes flotantes desde el suelo y detección de solapamiento de paredes mediante BVH con contracción hacia dentro); y la construcción de árboles de Geometry Nodes mediante `GeometryNodeTree` e `interface.new_socket`. El dataset asociado es focustiki/eigentiki-blender-v6-grpo. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación y edición de escenas 3D en Blender 4.2.3 LTS mediante código Python ejecutable.
- Construcción de árboles de Geometry Nodes con `GeometryNodeTree` e `interface.new_socket`.
- Exportación de mallas en formato .glb.
- Razonamiento multimodal guiado por retroalimentación visual de cuatro vistas (FRONT, SIDE, TOP, ANGLED).
- Agente multi-turno con razonamiento multi-paso: el benchmark distingue entre Turn 1 ciego y 3 turnos visuales.
- Verificación geométrica implícita: el modelo aprende a producir mallas sin partes flotantes y sin solapamiento de paredes.
- Capacidades heredadas de Qwen2.5-VL-7B-Instruct: generación de texto, razonamiento, código, matemáticas, visión y tool calling (no verificadas específicamente en esta ficha).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación automática de escenas 3D a partir de descripciones en lenguaje natural: el modelo produce scripts de Blender que construyen objetos múltiples y exportan .glb, adecuado para pipelines de contenido 3D.
- Edición iterativa de escenas con retroalimentación visual: el agente recibe renders de cuatro vistas y corrige la geometría en turnos sucesivos, útil en herramientas de autoría asistida.
- Construcción de Geometry Nodes para artistas técnicos: el modelo genera árboles de nodos con sockets correctos, reduciendo el trabajo manual en tareas repetitivas de modelado procedural.
- Validación geométrica automatizada en producción: las comprobaciones BFS y BVH integradas en el entrenamiento permiten usar el modelo para generar mallas listas para impresión 3D o motores de juego sin partes flotantes.
- Agente de razonamiento multi-paso en entornos simulados: el esquema AsyncGRPO con juez VLM es replicable para otras tareas de agente con recompensa visual.
- Evaluación comparativa de VLMs en tareas 3D: los benchmarks BlenderBench 30 y BlenderGym permiten medir la especialización frente al base Qwen2.5-VL-7B-Instruct.
- Asistencia en docencia de Blender: el estudio interactivo en ZeroGPU permite probar el agente en vivo con retroalimentación visual.

## Benchmarks y rendimiento

| Benchmark | Base Qwen2.5-VL-7B-Instruct | Eigentiki-v6 (Turn 1 ciego) | Eigentiki-v6 (3 turnos visuales) |
|---|---|---|---|
| Stage 6 GeoNodes y objetos múltiples (32 tareas retenidas) | 0/32 (0.0%) | 23/32 (71.9%) | 27/32 (84.4%) |
| BlenderBench 30 (5 familias 3D, retenido) | no disponible | no disponible | 30/30 (100.0%) |
| BlenderGym Exec Rate (mayor mejor) | 100.0% | 88.0% | 88.0% |
| BlenderGym Photometric Loss (menor mejor) | 0.0153 | 0.0329 | 0.0329 |
| BlenderGym Negative Visual Dist (menor mejor) | 0.0409 | 0.1291 | 0.1291 |
| BlenderGym Chamfer Distance (menor mejor) | 0.39534 | 0.39069 | 0.39069 |
| BlenderWorld sample (Exec + 3D válido) | no disponible | no disponible | 1/12 (8.3%) |
| Suite estricta de 25 bugs Python (tests/ solo lectura) | no disponible | no disponible | 2/25 (8.0%) |
| HumanEval pass@1 (164 problemas) | no disponible | no disponible | 114/164 (69.51%) |

## Requisitos de hardware

- El adaptador LoRA pesa 1.0 GB; el modelo base Qwen2.5-VL-7B-Instruct requiere pesos completos en BF16 (aproximadamente 14-16 GB) o cuantización.
- VRAM estimada para inferencia en BF16: aproximadamente 16-18 GB incluyendo overhead; en cuantización de 8 bits, aproximadamente 8-9 GB; en 4 bits, aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento y despliegue a gran escala; RTX 4090 (24 GB) suficiente para inferencia en BF16.
- Cabe en GPU de consumo: RTX 4090 en BF16; RTX 3090 (24 GB) en BF16; GPUs de 8-12 GB solo con cuantización de 4-8 bits.
- El entrenamiento reportado usa dos GPUs con renderizado Blender headless; no se especifica el modelo exacto.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se convierte a GGUF), Ollama; el adaptador PEFT se carga con la librería `peft` sobre el base.
- Latencia y throughput: no disponibles en la información proporcionada.
- El estudio interactivo está desplegado en ZeroGPU (Hugging Face Spaces), lo que indica viabilidad en hardware compartido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización 3D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eigentiki-v6-blender-vl | 7B (LoRA sobre Qwen2.5-VL-7B) | no disponible | Blender 4.2.3, GeoNodes, 4 vistas | apache-2.0 | Hugging Face (46 descargas) |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible en la información | Generalista; 0/32 en Stage 6 | apache-2.0 | Hugging Face |
| Gemma 2 9B (comparado en Stage 5) | 9B | no disponible | Generalista; estudio comparativo en Space eigentiki-v5-studio | licencia Gemma | Hugging Face |

No se dispone de datos de benchmarks de otros modelos 3D-específicos en la información proporcionada para una comparativa más amplia.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen2.5-VL-7B-Instruct como base.
- El rendimiento en BlenderGym empeora respecto al base en Exec Rate (88.0% frente a 100.0%), Photometric Loss (0.0329 frente a 0.0153) y Negative Visual Dist (0.1291 frente a 0.0409); la especialización tiene coste en tareas generales de edición.
- El rendimiento en BlenderWorld es muy bajo (1/12, 8.3%) y en la suite de bugs Python también (2/25, 8.0%), lo que limita su uso como agente general de código.
- HumanEval pass@1 de 69.51% (114/164), inferior a modelos de código dedicados.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está verificado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación en la generación de código de Blender y en la descripción de geometría; las comprobaciones BFS/BVH mitigan pero no eliminan este riesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen2.5-VL-7B-Instruct y de los datos de entrenamiento.
- Dependencia estricta de Blender 4.2.3 LTS y de la API de Geometry Nodes; cambios de versión pueden romper la generación de código.
- El modelo tiene solo 46 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.
- La fecha de creación del repositorio (2026-12-08) es posterior a la fecha actual en muchos entornos; verificar la integridad y procedencia antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/focustiki/eigentiki-v6-blender-vl
- Dataset de entrenamiento: https://huggingface.co/datasets/focustiki/eigentiki-blender-v6-grpo
- Estudio interactivo Stage 6 (ZeroGPU): https://huggingface.co/spaces/focustiki/eigentiki-v6-studio
- Estudio comparativo Stage 5 con Gemma 2 9B: https://huggingface.co/spaces/focustiki/eigentiki-v5-studio
- Stream de enseñanza visual en vivo: https://tolani007--eigentiki-v4-live-stream-dashboard.us-east.modal.run
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
