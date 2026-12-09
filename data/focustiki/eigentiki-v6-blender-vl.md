# focustiki/eigentiki-v6-blender-vl

## Resumen

`focustiki/eigentiki-v6-blender-vl` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-VL-7B-Instruct` para actuar como agente vision-language especializado en la generacion y edicion de escenas 3D dentro de Blender 4.2.3 LTS. Lo desarrolla el usuario focustiki y resuelve un problema concreto: convertir instrucciones en lenguaje natural en operaciones ejecutables sobre la API de Blender, incluyendo Geometry Nodes, exportacion `.glb` y validacion geometrica de mallas. No es un modelo base nuevo, sino un ajuste fino PEFT que hereda la arquitectura del VLM de Qwen.

El modelo se entrena con GRPO asincrono multimodal usando renders de cuatro vistas (frontal, lateral, superior y en angulo) a 512x512 en 2x2, lo que permite un bucle de retroalimentacion visual: el agente propone codigo, Blender lo ejecuta, se renderiza y un juez VLM congelado evalua el resultado. Esta innovacion de "visual feedback" es la aportacion principal frente al modelo base, que obtiene 0/32 en las tareas held-out de GeoNodes y objetos multiples mientras el adaptador alcanza 27/32 con tres turnos visuales.

Es relevante para quienes investigan agentes de codigo con verificacion visual y para desarrolladores que quieran automatizar pipelines de modelado 3D procedural. El repositorio pesa 0.3 GB (solo pesos del adaptador) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer vision-language (base Qwen2.5-VL-7B-Instruct) |
| Parametros totales | 7B en el modelo base; adaptador LoRA r=32, alpha=64 (tamano exacto del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer vision-language denso de 7B parametros (Qwen2.5-VL-7B-Instruct) mediante LoRA con rango 32 y alpha 64, excluyendo explicitamente los modulos visuales (`exclude_modules=r'.*visual.*'`), de modo que solo se ajustan las capas del decodificador de lenguaje. El entrenamiento usa AsyncGRPO multimodal con dos GPUs y un entorno headless de Blender 4.2.3 LTS que renderiza cuatro vistas Cycles a 512x512 en una cuadricula 2x2 (FRONT, SIDE, TOP, ANGLED) y exporta `.glb`.

La senal de recompensa combina verificaciones geometricas exactas (comprobacion de alcanzabilidad BFS de partes flotantes respecto al suelo y solapamiento de muros mediante BVH encogido hacia dentro) con un juez VLM congelado que evalua las cuatro vistas segun una rubrica. El dataset de entrenamiento es `focustiki/eigentiki-blender-v6-grpo`. La innovacion destacable es el bucle de retroalimentacion visual multi-turno: el agente puede corregir su propia salida a partir de renders intermedios, lo que explica la mejora de 71.9% (turno 1 ciego) a 84.4% (tres turnos visuales) en tareas held-out.

## Capacidades

- Generacion de codigo Python para la API de Blender 4.2.3 LTS, incluyendo creacion de mallas, materiales y objetos multiples.
- Construccion de Geometry Nodes (`GeometryNodeTree` con `interface.new_socket`).
- Exportacion de escenas a formato `.glb`.
- Razonamiento visual multi-turno: interpreta renders de cuatro vistas para autocorregir geometria.
- Verificacion geometrica implicita: el agente esta entrenado para producir mallas sin partes flotantes y sin solapamientos de muros.
- Edicion 3D guiada por lenguaje natural sobre escenas existentes (evaluado en el dominio BlenderGym).
- Generacion de codigo general (HumanEval pass@1 de 71.34% en 164 problemas), capacidad heredada del modelo base.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Automatizacion de modelado procedural en Blender: el agente recibe una descripcion textual ("una casa con tejado a dos aguas y ventanas en la fachada sur") y genera el script de Geometry Nodes y mallas correspondiente, validado por los checks geometricos internos.
- Generacion de assets 3D para pipelines de videojuegos: exportacion directa a `.glb` permite integrar los resultados en motores como Unity o Unreal sin postprocesado manual.
- Edicion iterativa de escenas con retroalimentacion visual: en un bucle de tres turnos, el modelo renderiza, inspecciona las cuatro vistas y corrige solapamientos o partes flotantes, adecuado para tareas de refinamiento donde el primer intento no basta.
- Docencia y prototipado de Geometry Nodes: el modelo traduce instrucciones a grafos de nodos, util para generar ejemplos didacticos o explorar variaciones de un diseno.
- Generacion de codigo Blender en scripts de CI: los resultados de HumanEval (71.34%) y la capacidad de producir scripts ejecutables lo hacen util para automatizar tareas repetitivas de escena (iluminacion, camaras, materiales).
- Investigacion en agentes con verificacion visual: el par (modelo, juez VLM congelado, checks geometricos) sirve como banco de pruebas reproducible para estudiar recompensas multimodales en RL.
- Creacion de variaciones de un objeto base: dado un `.glb` y una instruccion de cambio ("hazlo mas alto y anade una base"), el agente edita y reexporta, util en catalogos de producto o generacion de variantes.

## Benchmarks y rendimiento

Datos publicados en la model card (Stage 6, tareas held-out):

| Benchmark | Base Qwen2.5-VL-7B-Instruct | Adaptador (turno 1 ciego) | Adaptador (3 turnos visuales) |
|---|---|---|---|
| Stage 6 GeoNodes y 3D multiobjeto (32 tareas) | 0/32 (0.0%) | 23/32 (71.9%) | 27/32 (84.4%) |
| BlenderBench 30 (5 familias 3D) | no disponible | no disponible | 30/30 (100.0%) |
| BlenderGym Exec Rate (mayor mejor) | 100.0% | 88.0% | 88.0% |
| BlenderGym Photometric Loss (menor mejor) | 0.0153 | 0.0329 | 0.0329 |
| BlenderGym Negative Visual Dist (menor mejor) | 0.0409 | 0.1291 | 0.1291 |
| BlenderGym Chamfer Distance (menor mejor) | 0.12282 | 0.41113 | 0.41113 |
| BlenderWorld sample (Exec + 3D valido, 12 tareas) | no disponible | no disponible | 0/12 (0.0%) |
| Suite estricta de 25 bugs Python (solo lectura de tests) | no disponible | no disponible | 0/25 (0.0%) |
| HumanEval pass@1 (164 problemas) | no disponible | no disponible | 117/164 (71.34%) |

Observacion: el adaptador mejora drasticamente en tareas de GeoNodes y 3D multiobjeto, pero empeora en las metricas de BlenderGym (Exec Rate baja de 100% a 88%, y las distancias fotometrica, visual y Chamfer aumentan). El autor no ofrece explicacion de este trade-off.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre un modelo de 7B, la inferencia requiere cargar el modelo base completo. En BF16, aproximadamente 15-16 GB; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones estandar para 7B, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento e inferencia en BF16 con margen; RTX 4090 (24 GB) suficiente para inferencia BF16 del modelo base.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en BF16, y en GPUs de 8-12 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: vLLM o TGI para servir el modelo base y cargar el adaptador LoRA encima; llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF (no documentado por el autor). El bucle de agente requiere ademas Blender 4.2.3 LTS headless para ejecutar y renderizar.
- Latencia y throughput: no disponibles. El coste dominante en produccion no es la inferencia del VLM, sino los renders Cycles de cuatro vistas por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eigentiki-v6-blender-vl | 7B (LoRA) | no disponible | Agente Blender con feedback visual 4 vistas | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible | VLM generalista | apache-2.0 | Ampliamente disponible |
| Modelos especializados en generacion 3D (p. ej. familias tipo BlenderGPT/BlenderLLM) | no disponible | no disponible | Generacion de scripts Blender | variable | no disponible |

La comparativa con alternativas especializadas en Blender no puede completarse con rigor porque la model card no cita modelos comparables y no se dispone de datos verificables de terceros en la informacion proporcionada. El unico punto de referencia solido es el modelo base, frente al cual el adaptador mejora de 0/32 a 27/32 en tareas de GeoNodes y multiobjeto, a costa de degradar las metricas de BlenderGym.

## Limitaciones y advertencias

- El adaptador no supera al modelo base en todas las metricas: en BlenderGym el Exec Rate cae del 100% al 88% y las distancias fotometrica, visual y Chamfer empeoran notablemente. No es una mejora universal.
- Falla por completo en el sample de BlenderWorld (0/12) y en la suite estricta de bugs Python (0/25), lo que indica poca generalizacion fuera del dominio de entrenamiento.
- Dependencia fuerte del entorno: requiere Blender 4.2.3 LTS headless, renders Cycles a 512x512 y el juez VLM congelado para reproducir los resultados. Fuera de ese pipeline el rendimiento puede diferir.
- Riesgo de alucinacion en la API de Blender: puede generar llamadas a funciones inexistentes o con argumentos incorrectos, especialmente en versiones distintas de 4.2.3.
- Idiomas soportados no documentados; el entrenamiento parece centrado en ingles, por lo que el rendimiento en castellano no esta verificado.
- Sesgos: no documentados por el autor.
- Uso comercial: la licencia Apache 2.0 del adaptador lo permite, pero debe verificarse la licencia del modelo base Qwen2.5-VL-7B-Instruct (tambien Apache 2.0 segun la informacion disponible) y de los datos de entrenamiento.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los benchmarks publicados.
- El repositorio solo contiene el adaptador (0.3 GB); es imprescindible descargar el modelo base por separado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/focustiki/eigentiki-v6-blender-vl
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/focustiki/eigentiki-blender-v6-grpo
- Studio interactivo Stage 6 (ZeroGPU): https://huggingface.co/spaces/focustiki/eigentiki-v6-studio
- Studio comparativo Stage 5 con Gemma 2 9B (ZeroGPU): https://huggingface.co/spaces/focustiki/eigentiki-v5-studio
- Stream de ensenanza visual en vivo: https://tolani007--eigentiki-v4-live-stream-dashboard.us-east.modal.run
- Paper, blog o repositorio adicional: no disponible
