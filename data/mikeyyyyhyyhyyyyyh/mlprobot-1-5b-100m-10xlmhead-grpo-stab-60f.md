# Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-100m-10xlmhead-grpo-stab-60f

## Resumen
MLPRobot 1.5B (release `mlprobot-1.5b-100m-10xlmhead-grpo-stab-60f`) es una política visuomotora para robótica publicada por el usuario Mikeyyyyhyyhyyyyyh sobre el modelo congelado Qwen/Qwen2.5-1.5B-Instruct. No es un modelo de lenguaje generalista: recibe una instrucción en lenguaje natural, los últimos 60 fotogramas RGB de 64×64 píxeles y el histórico de las últimas 60 acciones (dx, dy, dz, dyaw y pinza) y devuelve una única acción de 5 dimensiones. El problema que aborda es el control continuo de un manipulador en entornos MuJoCo (plegado de tela, y evaluación zero-shot en cocina, clasificación y apilado).

La contribución técnica principal es un ampliador de la cabeza de salida (`lm_head`) por un factor de 10, de `lang_dim` 1024 a 10240 (de 1,58M a 15,76M de parámetros), manteniendo intacto el Qwen2.5 de 1,544B congelado, y un ajuste con GRPO online en MuJoCo con región de confianza y learning rate escalado a 1/√10. El repo pesa 0,3 GB porque contiene solo los pesos entrenables (308 MB en `model.safetensors`); la base Qwen se descarga del Hub al cargar.

Solo se publican métricas de episodios simulados con 24 episodios emparejados por partición (840 episodios en total). La celda destacada es zero-shot cluttered hurdle sorting con 37,5 % de éxito y puntuación 0,625, y plegado de tela no visto con 75,0 % y 0,733. Es relevante ahora para investigadores que exploran políticas visuomotoras apiladas sobre LLM congelados y ajuste por refuerzo corto, pero no hay evidencia de validación en robots reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Transformer tipo Qwen2 congelado (Qwen2.5-1.5B-Instruct) con política visuomotora acoplada: MLP adicional de 100M y `lm_head` ampliado 10× (1024 → 10240) |
| Parametros totales | 1,705B (160,91M de política entrenable; 15,79M afinados en GRPO; 1,544B del Qwen2.5 congelado). El Hub reporta 160.913.809 parámetros en los pesos almacenados |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 60 fotogramas RGB y 60 acciones históricas (ventana fija de política); longitud de contexto textual no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en inglés en los ejemplos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 308 MB); requiere `trust_remote_code=True` por código personalizado |

## Arquitectura y entrenamiento
El sistema conserva Qwen/Qwen2.5-1.5B-Instruct completamente congelado como encoder de la instrucción en lenguaje natural y le añade una cabeza de política visuomotora de 160,91M de parámetros. La modificación clave es una proyección de salida `lm_head` ampliada 10× (de 1.024 a 10.240 dimensiones, de 1,58M a 15,76M parámetros), junto con un MLP de 100M. La entrada reúne la orden textual, 60 imágenes RGB de 64×64 normalizadas en [0, 1] y 60 acciones previas en [-1, 1]; la salida es un vector de 5 valores `[dx, dy, dz, dyaw, grip]`.

El entrenamiento consta de dos fases: 5 épocas de SFT sobre 180 demostraciones de plegado de tela en MuJoCo y, después, 12 iteraciones de GRPO online sobre MuJoCo con learning rate escalado por anchura (1/√10) y región de confianza para estabilizar la KL frente al modelo base. El entrenamiento se hizo exclusivamente con recompensas de plegado de tela: no se usaron datos de cocina, clasificación ni apilado, de modo que las evaluaciones en esas tres tareas son estrictamente zero-shot. La model card documenta que GRPO sin el escalado de learning rate y sin estabilización colapsa el rendimiento (SFT de `10x lm_head`: 81,3 % de éxito medio in-domain; GRPO sin escalar: 45,8 %; GRPO estabilizado: 85,4 %).

## Capacidades
- Generación de una acción robótica continua de 5 dimensiones (translación en x, y, z, guiñada y cierre de pinza) a partir de la instrucción y del historial multimodal de 60 pasos.
- Condicionamiento por lenguaje natural: acepta órdenes en texto y las integra con la observación visual y la historia de acciones.
- Procesamiento de secuencias visuales: ventana de 60 fotogramas RGB de 64×64.
- Política visuomotora zero-shot en tareas no vistas durante el entrenamiento (cocina, clasificación de obstáculos y apilado en MuJoCo).
- No es un modelo generativo de texto: no hay soporte documentado de tool calling, function calling ni razonamiento multi-paso en formato agente.
- Capacidades multilingües: no disponibles.
- No dispone de modo de razonamiento explícito (etiquetas think), visión de alta resolución, audio ni decodificación especulativa.

## Casos de uso
- Plegado de tela en simulación MuJoCo: la política toma la orden en lenguaje natural y los últimos 60 fotogramas para emitir acciones de pinza y desplazamiento; alcanza 95,8 % de éxito con 0,822 de puntuación en episodios vistos y 75,0 % / 0,733 en parafraseos no vistos.
- Investigación en ajuste por refuerzo de VLAs: al mantener Qwen2.5 congelado, sirve como banco de pruebas para estudiar GRPO online con región de confianza sobre una base preentrenada sin reentrenar 1,5B de parámetros.
- Evaluación zero-shot de clasificación de obstáculos: las métricas de 37,5 % de éxito, 0,625 de puntuación y 100 % de distractores intactos la convierten en referencia para medir transferencia fuera de dominio.
- Generación de datos sintéticos para和行为 cloning: rodando la política en MuJoCo se obtienen trayectorias etiquetadas por instrucción y frame que alimentan modelos mayores o sirven para análisis de fallos.
- Estudio de escalado de cabezas de salida: el repo documenta de forma aislada el efecto de ampliar `lm_head` 10× frente a la versión 1×, útil para diseñar arquitecturas de política sobre LLM congelados.
- Benchmark interno de estabilidad de RL: las curvas de KL y recompensa comparan GRPO escalado y sin escalar, por lo que puede emplearse como caso de referencia en revisiones de métodos de RL aplicado a robótica.
- Prototipado de agentes manipuladores de bajo coste computacional: la política entrena 160,91M de parámetros (15,79M en GRPO) sin tocar la base, lo que reduce drásticamente el coste frente a un fine-tuning completo.

## Benchmarks y rendimiento
Datos de la model card: 24 episodios emparejados por partición (840 episodios en total) en MuJoCo.

| Modelo | Cloth Seen (succ / score) | Cloth Unseen | Media in-domain (succ / score / error) | 0-shot Cooking | 0-shot Sorting | 0-shot Stacking | Agregado 3 tareas 0-shot (score / succ / DirCos) |
|---|---|---|---|---|---|---|---|
| Original HF 1× GRPO | 54,2 % / 0,627 | 45,8 % / 0,637 | 50,0 % / 0,632 / 7,65 cm | 12,5 % / 0,241 | 8,3 % / 0,213 | 0,0 % / 0,522 | 0,325 / 6,9 % / +0,37 |
| 1× lm_head SFT | 95,8 % / 0,823 | 58,3 % / 0,669 | 77,1 % / 0,746 / 5,35 cm | 12,5 % / 0,208 | 25,0 % / 0,549 | 12,5 % / 0,590 | 0,449 / 16,7 % / +0,17 |
| 1× lm_head SFT+GRPO | 91,7 % / 0,802 | 66,7 % / 0,686 | 79,2 % / 0,744 / 5,35 cm | 16,7 % / 0,241 | 25,0 % / 0,514 | 8,3 % / 0,560 | 0,438 / 16,7 % / +0,22 |
| 10× lm_head SFT | 100,0 % / 0,810 | 62,5 % / 0,716 | 81,3 % / 0,763 / 5,04 cm | 8,3 % / 0,214 | 20,8 % / 0,614 | 0,0 % / 0,520 | 0,449 / 9,7 % / +0,20 |
| 10× lm_head GRPO sin escalar | 58,3 % / 0,688 | 33,3 % / 0,626 | 45,8 % / 0,657 / 7,25 cm | 0,0 % / 0,192 | 12,5 % / 0,442 | 0,0 % / 0,477 | 0,371 / 4,2 % / +0,02 |
| 10× lm_head GRPO estabilizado (este repo) | 95,8 % / 0,822 | 75,0 % / 0,733 | 85,4 % / 0,778 / 4,63 cm | 8,3 % / 0,196 | 37,5 % / 0,625 | 4,2 % / 0,436 | 0,419 / 16,7 % / +0,18 |
| 10× GRPO + LoRA Qwen2.5 (repo compañero) | 100,0 % / 0,870 | 75,0 % / 0,754 | 87,5 % / 0,812 / 3,98 cm | 12,5 % / 0,242 | 29,2 % / 0,607 | 4,2 % / 0,549 | 0,466 / 15,3 % / +0,34 |

En la pantalla de clasificación zero-shot cluttered hurdle sorting, este checkpoint reporta dirección coseno media de +0,51 con el 100 % de los distractores intactos, y en plegado de tela no visto dirección coseno de +0,70 con 5,20 cm de error. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje natural, lo cual es coherente con que el modelo no realice esas tareas.

## Requisitos de hardware
- VRAM estimada: el checkpoint en disco son 308 MB (solo pesos entrenables), pero hay que cargar además el Qwen2.5-1.5B congelado. En `bfloat16` el conjunto ronda los 3,4-3,6 GB de VRAM en inferencia, más la memoria de los tensores de entrada (1×60×3×64×64 en float32 son ~2,9 MB por muestra).
- GPU recomendadas: cualquier tarjeta con 6 GB o más en bfloat16, como RTX 3060 12 GB, RTX 4070/4080/4090. Para el entrenamiento con GRPO online en MuJoCo y varias réplicas de entorno conviene A100, H100 o GPUs de 24 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas consumer de 8 GB hacia arriba en bfloat16, y con más margen si se cuantiza el backbone (no se documentan recetas de cuantización).
- Opciones de despliegue: se carga con `transformers` (`AutoModel.from_pretrained(..., trust_remote_code=True, dtype=torch.bfloat16)`). No hay soporte documentado para vLLM, TGI, llama.cpp ni Ollama, al ser una política visuomotora con código personalizado y entradas de vídeo y acciones.
- Latencia y throughput: no disponibles en la información proporcionada. Las métricas publicadas corresponden a éxito de tarea en 840 episodios, no a latencia.

## Comparativa con modelos similares
No hay en la información proporcionada otros modelos de terceros directamente comparables. La comparación más cercana son los checkpoints de la misma familia publicados por el mismo autor:

| Checkpoint | Parámetros entrenables | Afinado de Qwen2.5 | Cloth Seen | Cloth Unseen | Agregado 0-shot | Licencia |
|---|---|---|---|---|---|---|
| `mlprobot-1.5b-100m-grpo-60f` | 100M | No | 54,2 % / 0,627 | 45,8 % / 0,637 | 0,325 / 6,9 % | Apache-2.0 |
| `mlprobot-1.5b-100m-10xlmhead-grpo-stab-60f` (este repo) | 160,91M (15,79M en GRPO) | No | 95,8 % / 0,822 | 75,0 % / 0,733 | 0,419 / 16,7 % | Apache-2.0 |
| `mlprobot-1.5b-100m-10xlmhead-grpo-lora-60f` | 160,91M + LoRA | Sí (PEFT LoRA) | 100,0 % / 0,870 | 75,0 % / 0,754 | 0,466 / 15,3 % | no disponible |

## Limitaciones y advertencias
- Evaluación exclusivamente en simulación MuJoCo a resolución 64×64 con 60 fotogramas; no hay validación en robot real ni en sensores distintos de la cámara RGB.
- Es un modelo de política, no un asistente conversacional: no genera texto, no admite tool calling ni cadenas de razonamiento en lenguaje natural, y las métricas de lenguaje natural no aplican.
- Transferencia zero-shot frágil: cocina 8,3 %, clasificación 37,5 % y apilado 4,2 % de éxito; el agregado 0-shot es 16,7 %. No debe desplegarse en tareas fuera de dominio sin evaluación previa.
- Riesgo de alucinación en sentido de política: puede generar acciones plausibles pero incorrectas en configuraciones no vistas, especialmente con objetos nuevos o parafraseos fuera de la distribución de entrenamiento.
- Sesgos conocidos: no disponibles; la model card no documenta análisis de sesgo ni de robustez frente a variaciones de iluminación, textura o cámara.
- No se documentan idiomas soportados formalmente. Los ejemplos de la card usan instrucciones en inglés.
- Licencia Apache-2.0: permite uso comercial, pero el código personalizado requiere `trust_remote_code=True`, con la carga de código arbitrario que ello implica; conviene revisar el código antes de ejecutarlo en producción.
- Requiere red o caché local para descargar el Qwen2.5-1.5B congelado; el repo de 0,3 GB no es autosuficiente.
- Sin recetas de cuantización ni benchmarks de latencia, por lo que las decisiones de despliegue en tiempo real no tienen soporte empírico publicado.
- El número de episodios por partición (24) es reducido, lo que implica intervalos de confianza amplios en las tasas de éxito publicadas.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-100m-10xlmhead-grpo-stab-60f
- Release anterior (1× lm_head, GRPO 60f): https://huggingface.co/Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-100m-grpo-60f
- Release con LoRA en Qwen2.5: https://huggingface.co/Mikeyyyyhyyhyyyyyh/mlprobot-1.5b-100m-10xlmhead-grpo-lora-60f
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Artefactos citados en la model card (relativos al repo): `assets/comparison_5tasks_chart_all.png`, `assets/grpo_stability_all.png`, `assets/10x_grpo_stab_sorting_montage.png`, `assets/10x_grpo_stab_cloth_unseen_montage.png`
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
