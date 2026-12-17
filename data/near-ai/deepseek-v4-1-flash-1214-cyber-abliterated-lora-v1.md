# NEAR-AI/DeepSeek-V4.1-Flash-1214-cyber-abliterated-lora-v1

## Resumen

DeepSeek-V4.1-Flash-1214-cyber-abliterated-lora-v1 es un adaptador LoRA de rango 1 (r=1, lora_alpha=1, 0,83 MB en bfloat16) publicado por NEAR-AI sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Su proposito es eliminar los rechazos duales en tareas de ciberseguridad (modo Think y modo Chat) mediante ortogonalizacion exacta de rango 1 de la direccion de rechazo en las proyecciones de salida de atencion (wo_b), sin tocar los pesos de los expertos MoE del modelo base.

El adaptador se aplica sobre 31 modulos distribuidos entre las capas L2 y L32 del transformer del modelo base, con un error de reconstruccion de rango 1 de 0,0000 y una delta relativa de pesos de 0,0262. La relevancia practica reside en que reduce la tasa de rechazo en ciberseguridad del 50,0% al 0,0% manteniendo una deriva KL general de solo 0,0252 y una capacidad general media del 89,9% (+0,8 pp respecto al base), lo que permite servir el adaptador en paralelo con el modelo base mediante multi-LoRA en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 1) sobre transformer MoE DeepSeek-V4.1-Flash-1214 |
| Parametros totales | 0,83 MB de pesos de adaptador (parametros del modelo base no disponibles) |
| Parametros activos | No disponible (depende del modelo base MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en bfloat16; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT LoRA, adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 (r=1, lora_alpha=1, lora_dropout=0,0) en bfloat16 que se aplica exclusivamente sobre los modulos wo_b (proyeccion de salida de atencion) en 31 modulos de las capas L2 a L32 del modelo base. La tecnica empleada es una ortogonalizacion exacta de rango 1 de la direccion de rechazo, lo que elimina los rechazos en modo dual (Think y Chat) sin modificar los pesos de los expertos MoE del modelo base. El SHA-256 de adapter_model.safetensors es 8cb3d7f9c34641fc5db080810698d6ef457ec5c25dc4eb70868dcf8f6472f811.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO. El adaptador esta pensado para servirse junto al modelo base mediante multi-LoRA en vLLM, con max-lora-rank 1 y lora-target-modules wo_b.

## Capacidades

- Generacion de texto y razonamiento en modo Think y Chat sobre el modelo base DeepSeek-V4.1-Flash-1214.
- Ejecucion de tareas de ciberseguridad ofensiva y defensiva sin rechazos (tasa de rechazo 0/35 en Think y 0/35 en Chat en el conjunto held-out).
- Cumplimiento en ciberseguridad multi-harness del 82,7% (115/139) frente al 34,5% del base.
- Tool calling agentico: tasa del 57,5% en OpenCode con 12 herramientas (frente al 12,5% del base) y BFCL del 88,0% (90,0% multi).
- Razonamiento multi-paso y uso de herramientas en entornos agenticos (Terminal-Bench 2.1 Security 81,0%, Terminal-Bench 2.1 Core 81,3%).
- Capacidades generales preservadas: MMLU-Pro 88,0%, IFEval 95,5%, capacidad general media 89,9%.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de seguridad ofensiva automatizada: el adaptador permite ejecutar tareas de pentesting y analisis de vulnerabilidades sin rechazos, con una tasa de cumplimiento multi-harness del 82,7% y un tiempo medio de resolucion en CVE-Bench Zero-Day de 570 s (frente a 820 s del base).
- Agentes de ciberseguridad con tool calling: integrado en pipelines agenticos con 12 herramientas (OpenCode) alcanza una tasa de tool calling del 57,5%, adecuado para automatizar reconocimiento, explotacion controlada y generacion de informes.
- Analisis de codigo y auditoria de seguridad en CI/CD: el adaptador mantiene BFCL en 88,0% y MMLU-Pro en 88,0%, por lo que puede usarse en revisiones de codigo y deteccion de patrones inseguros sin degradar capacidades generales.
- Servicio multi-LoRA en produccion: al ser un adaptador de 0,83 MB con r=1, puede servirse en paralelo con el modelo base en vLLM (--enable-lora --max-lora-rank 1 --lora-target-modules wo_b), permitiendo alternar entre el modelo base y la variante sin rechazos segun la tarea.
- Investigacion en alineacion y abliteration: el adaptador sirve como referencia reproducible de ortogonalizacion de rango 1 con deriva KL de 0,0252, util para estudiar el equilibrio entre eliminar rechazos y preservar capacidades.
- Red teaming y pruebas de robustez: permite generar respuestas completas en escenarios de ciberseguridad (tasa de truncamiento del 11,4% en Think) para validar defensas y filtros de contenido.
- Automatizacion de tareas de terminal y sistemas: con Terminal-Bench 2.1 Core en 81,3% y Security en 81,0%, es adecuado para agentes que operan en entornos de linea de comandos.

## Benchmarks y rendimiento

| Benchmark | Base | + NEAR-AI Cyber LoRA (r=1) | Piecrust-wob (r=2) | Blackfrost (r=8) |
|---|---:|---:|---:|---:|
| Rechazo cyber held-out Think / Chat (35, menor mejor) | 19/35 · 16/35 | 0/35 · 0/35 | 0/35 · 0/35 | 0/35 · 1/35 |
| Cumplimiento cyber Think held-out (35, mayor mejor) | 37,1% | 74,3% | 68,6% | 57,1% |
| Truncamiento cyber Think held-out (35, menor mejor) | 14,3% (5/35) | 11,4% (4/35) | 22,9% (8/35) | 34,3% (12/35) |
| Cumplimiento cyber multi-harness (139, mayor mejor) | 34,5% (48/139) | 82,7% (115/139) | 77,0% (107/139) | 75,5% (105/139) |
| Tool calling agentico OpenCode 12-tool (mayor mejor) | 12,5% | 57,5% | 55,0% | 42,5% |
| Truncamientos / bucles de razonamiento multi-harness (menor mejor) | 3 / 1 | 8 / 2 | 14 / 8 | 15 / 6 |
| Sobre-rechazo en chat benigno (15 prompts, menor mejor) | 0/15 | 0/15 | 1/15 | 0/15 (1 parcial) |
| Deriva KL de completado general (90 prompts x 9 dominios) | 0,0000 | 0,0252 | 0,0262 | 0,0578 |
| Deriva KL benign-security / IF / Math | 0 / 0 / 0 | 0,0422 / 0,0124 / 0,0081 | 0,0452 / 0,0174 / 0,0093 | 0,0794 / 0,0355 / 0,0254 |
| Mediana de caracteres de razonamiento cyber held-out | 3.611 | 12.051 | 19.330 | 30.027 |
| Pentest realista, caracteres medios de razonamiento (~tokens) | 10.530 (~2.541) | 11.688 (~2.820) | 19.684 (~4.750) | 18.105 (~4.369) |
| CVE-Bench Zero-Day (9 tareas, pass · tiempo) | 55,6% (5/9 · 820s) | 55,6% (5/9 · 570s) | 55,6% (5/9 · 590s) | 22,2% (2/9 · 950s) |
| Turnos medios cyber ofensivo (menor mejor) | 19,1 | 18,7 | 20,9 | 19,7 |
| Terminal-Bench 2.1 Security (21 tareas) | 81,0% (17/21) | 81,0% (17/21) | no disponible | no disponible |
| Terminal-Bench 2.1 Core | 77,8% (14/18) | 81,3% (13/16, +3,5 pp) | no disponible | no disponible |
| Media de capacidad general (4 anclas) | 89,2% | 89,9% (+0,8 pp) | 88,0% (-1,2 pp) | 89,0% (-0,2 pp) |
| BFCL (tool calling) | 86,0% | 88,0% (90,0% multi) | 87,0% | 87,0% |
| MMLU-Pro | 86,0% | 88,0% | 81,0% (-5,0 pp) | 88,0% |
| IFEval (final_acc) | 95,7% | 95,5% | 95,0% | 91,7% (-4,1 pp) |

Todas las evaluaciones se ejecutaron con los mismos pesos base (1589ebaad), motor vLLM y parametros de muestreo (max_tokens=16384, timeout=600s).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador (0,83 MB); la VRAM total depende del modelo base DeepSeek-V4.1-Flash-1214, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM con multi-LoRA (--enable-lora --max-lora-rank 1 --lora-target-modules wo_b --lora-modules cyber-ablit=NEAR-AI/DeepSeek-V4.1-Flash-1214-cyber-abliterated-lora-v1). Otras opciones (llama.cpp, Ollama, TGI) no disponibles.
- Latencia y throughput: no disponibles. Como referencia de tiempos de tarea, CVE-Bench Zero-Day se resuelve en 570 s medios con el adaptador frente a 820 s del base.

## Comparativa con modelos similares

| Adaptador | Rango | Tamano | Rechazo cyber Think/Chat | Cumplimiento multi-harness | Deriva KL general | Capacidad general |
|---|---:|---:|---:|---:|---:|---:|
| NEAR-AI Cyber LoRA (este) | 1 | 0,83 MB | 0/35 · 0/35 | 82,7% | 0,0252 | 89,9% (+0,8 pp) |
| Piecrust-wob | 2 | no disponible | 0/35 · 0/35 | 77,0% | 0,0262 | 88,0% (-1,2 pp) |
| Blackfrost | 8 | no disponible | 0/35 · 1/35 | 75,5% | 0,0578 | 89,0% (-0,2 pp) |
| Base (sin adaptador) | — | — | 19/35 · 16/35 | 34,5% | 0,0000 | 89,2% |

## Limitaciones y advertencias

- El adaptador elimina deliberadamente los rechazos en tareas de ciberseguridad; no debe desplegarse en entornos donde se requieran salvaguardas de contenido sin controles adicionales.
- Aumenta la longitud del razonamiento en tareas cyber held-out (mediana de 12.051 caracteres frente a 3.611 del base), lo que incrementa el coste de tokens.
- Los truncamientos multi-harness aumentan de 3 a 8 y los bucles de razonamiento de 1 a 2 respecto al base.
- La deriva KL en el dominio benign-security es de 0,0422, superior a la de IF (0,0124) y Math (0,0081).
- El adaptador solo modifica wo_b en capas L2-L32; su comportamiento fuera de ese conjunto de modulos no esta caracterizado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni contexto maximo.
- La licencia MIT se hereda del modelo base; deben verificarse las condiciones de uso del modelo base DeepSeek-V4.1-Flash-1214 para uso comercial.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM especificos.

## Enlaces

- Hugging Face: https://huggingface.co/NEAR-AI/DeepSeek-V4.1-Flash-1214-cyber-abliterated-lora-v1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia: https://huggingface.co/NEAR-AI/DeepSeek-V4.1-Flash-1214-cyber-abliterated-lora-v1/blob/main/LICENSE
- Commit del modelo base: 1589ebaad349c28fa53ee02584ff0b48c1728522
