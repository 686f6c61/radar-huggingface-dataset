# kangdawei/PAAT-Mobile-Planner-4B

## Resumen
PAAT-Mobile-Planner-4B es el componente planificador de un agente PAAT ("Plan Apart, Act Together") orientado al dominio móvil, concretamente a un simulador de teléfono de estilo Android llamado MobileGym. Lo publica el usuario kangdawei en Hugging Face, y parte de Qwen/Qwen3.5-4B (revisión 851bf6e8), un modelo multimodal de 4,66 mil millones de parámetros de tipo transformer. El modelo resuelve la tarea de planificación en agentes GUI: en cada paso lee la instrucción, la captura de pantalla actual y la anterior, las acciones ejecutadas y su propio plan previo, y genera un pensamiento breve, una instrucción concreta para el siguiente paso y un plan actualizado.

La relevancia técnica es que demuestra que se puede destilar solo la capacidad de planificación de un profesor grande (Qwen3.8-27B) en un planificador pequeño, manteniendo congelado un ejecutor de 4B, sin entrenar el ejecutor ni el entorno. En MobileGym (256 tareas) mejora la tasa de éxito del 40,1 % del ejecutor solo al 47,9 % con el planificador, dentro de un techo del 56,0 % que marca el planificador de 27B con el mismo ejecutor.

El entrenamiento se hizo con dos rondas de destilación on-policy (OPD) con actualizaciones PPO-clip; la segunda ronda es la mejor (47,9 % frente a 44,7 % y 45,3 % de las rondas 1 y 3).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, base Qwen/Qwen3.5-4B) |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (license_name: tbd, "to be announced with the release") |
| Formato de pesos | safetensors (repositorio de 9,3 GB) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino (finetune) de Qwen/Qwen3.5-4B, un modelo image-text-to-text de la familia Qwen3.5, y se usa bajo el pipeline image-text-to-text de Hugging Face con la librería transformers. No hay innovaciones arquitectónicas propias declaradas: el planificador hereda la arquitectura del modelo base y se especializa en el rol de planificación dentro de un agente de dos roles (planificador y ejecutor congelado). Su entrada combina la tarea, capturas de pantalla actuales y previas, acciones ejecutadas y el plan anterior; su salida es una reflexión breve, una instrucción de un solo paso y un plan.

El entrenamiento consistió en dos rondas de destilación on-policy (OPD) a partir de mobile/planner-4b-sft. En cada ronda el planificador conduce al ejecutor congelado durante unos 10.000 pasos de nuevas tareas y muestrea sus salidas con T = 1,0; Qwen3.8-27B, con acceso a su propio razonamiento y decisión como contexto privilegiado, puntúa los tokens del planificador, y la ventaja por token A = log π_teacher − log π_planner se optimiza con PPO-clip (ε 0,2 / 0,28) durante 80 pasos con batch global 64 y tasa de aprendizaje 3e-7, sin término KL. La ronda 1 alcanzó 44,7 %, la ronda 2 (este checkpoint) 47,9 % y la ronda 3 45,3 %. Los datos de entrenamiento (unas 10.000 filas on-policy por ronda) no se publican; se pueden regenerar ejecutando el pipeline OPD del repositorio desde el planificador SFT.

## Capacidades
- Planificación de agentes GUI de múltiples pasos en entorno móvil simulado.
- Razonamiento multimodal: consumo de capturas de pantalla actuales y previas y generación de texto razonado.
- Generación estructurada de dos campos: Instruction (un paso siguiente con destino nombrado por su etiqueta visible) y Plan.
- Mantenimiento de estado a partir del plan anterior y de las acciones ejecutadas.
- Interacción cooperativa con un ejecutor congelado que convierte cada Instruction en una acción GUI.
- Pipeline image-text-to-text de transformers, con soporte de chat template y processor.

## Casos de uso
- Automatización de tareas en simulador móvil: el modelo propone la secuencia de pasos y el ejecutor la traduce a acciones; es adecuado porque se ha optimizado específicamente sobre las tareas de MobileGym.
- Investigación en agentes de dos roles: permite comparar planificación y ejecución desacopladas y medir cuánto aporta el planificador por separado.
- Destilación de profesores grandes a modelos pequeños: el checkpoint sirve como caso de estudio reproducible del pipeline OPD con PPO-clip descrito en el repositorio.
- Benchmarking de agentes GUI: las 256 tareas de MobileGym y las métricas de éxito lo convierten en una referencia para evaluar planificadores alternativos.
- Prototipado de asistentes móviles con etiquetas visibles: al nombrar controles por su texto visible, encaja en interfaces donde la identificación por etiqueta es suficiente.
- Trazabilidad de decisiones: la salida pensamiento + instrucción + plan facilita auditar cada paso del agente en estudios de depuración.
- Evaluación en máquinas modestas: con 4,66 mil millones de parámetros es viable cargarlo en GPUs de gama alta de consumo para experimentos de solo planificación (el harness oficial usa SGLang).

## Benchmarks y rendimiento

| Sistema | Éxito en MobileGym (%) |
|---|:---:|
| Ejecutor 4B solo | 40,1 |
| Este planificador 4B + ejecutor 4B | 47,9 (+7,8 sobre el ejecutor solo) |
| Planificador 27B + ejecutor 4B (cota superior) | 56,0 |

Leído sobre MobileGym: 256 tareas, media de tres pasadas, máximo de 100 pasos, éxito definido como recompensa ≥ 0,999.

## Requisitos de hardware
- VRAM estimada para inferencia: no se indica en la model card; el repositorio ocupa 9,3 GB en fp16/bf16 (pesos safetensors). Para cuantizaciones menores (GGUF de 8 bits o inferiores) no hay cifras publicadas.
- GPU recomendadas: no disponibles en la información; el harness de PAAT usa SGLang, lo que encaja con GPUs de servidor (A100, H100 o similares).
- GPUs de consumo: no confirmado; con unos 4,66 mil millones de parámetros, una RTX 4090 con 24 GB sería suficiente en bf16, pero no figura en la documentación.
- Opciones de despliegue: SGLang es el recomendado por el autor; también es posible cargarlo con transformers (safetensors, tokenizer, chat template y processor incluidos).
- Latencia y throughput: no disponibles.
- Configuración de decodificación: preset de muestreo oficial del modelo con presence penalty 0,0 para el planificador; ejecutor en greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAAT-Mobile-Planner-4B (este) | 4,66B | no disponible | 47,9 % en MobileGym | other (tbd) | Hugging Face + repositorio |
| Qwen/Qwen3.5-4B (base) | 4,66B | no disponible | no disponible para esta tarea | según Qwen3.5 | Hugging Face |
| mobile/planner-4b-sft | 4B | no disponible | menor que 47,9 % (punto de partida de OPD) | no disponible | no disponible |
| Planificador 27B (profesor) | 27B | no disponible | 56,0 % como cota superior | no disponible | no disponible |

## Limitaciones y advertencias
- Entrenado y evaluado solo sobre los benchmarks y entornos simulados declarados (MobileGym, 256 tareas), por lo que la generalización a dispositivos reales no está demostrada.
- Es un artefacto de investigación: el agente puede ejecutar acciones irreversibles; el autor advierte de no usarlo sin supervisión en cuentas o datos reales.
- Licencia no cerrada (license_name: tbd), lo que impide uso comercial o redistribución sin confirmación expresa del autor.
- No se especifican idiomas soportados, límites de contexto, sesgos conocidos ni riesgos de alucinación en la documentación; la salida puede incluir instrucciones sobre etiquetas inexistentes y conviene validarla con el ejecutor.
- Dependencia de un ejecutor concreto (mobile/executor-4b-sft) y de un formato de observación específico (capturas y etiquetas visibles).
- Los datos de entrenamiento no se publican; reproducir resultados exige regenerarlos ejecutando el pipeline del repositorio.
- El resultado tras la ronda 3 empeora (45,3 %), lo que sugiere variabilidad en el entrenamiento OPD; solo la ronda 2 es el checkpoint recomendado.
- No hay cuantizaciones publicadas; la disponibilidad fuera de safetensors no está garantizada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kangdawei/PAAT-Mobile-Planner-4B
- Repositorio PAAT (código, entornos y resultados): https://github.com/WeiKangda/paat
