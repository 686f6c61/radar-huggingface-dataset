# Fichtl00/Unifolm-VLA_mix

## Resumen
UnifoLM-VLA_mix es un modelo de vision-lenguaje-accion (VLA) obtenido mediante ajuste fino completo de UnifoLM-VLA, cuyo backbone VLM es UnifoLM-VLM-Base (basado en Qwen2.5-VL), desarrollado por Unitree Robotics y ajustado por el usuario Fichtl00. Resuelve el problema de control robotico de extremo a extremo para la tarea de apilado de bloques con el robot humanoide Unitree G1 equipado con manos Dex3, traduciendo observaciones visuales y lenguaje en acciones de espacio articular.

La particularidad de esta variante es que se entrena con una mezcla de demostraciones reales y sinteticas generadas en simulacion (Isaac Lab) con una ponderacion de muestreo 3:1 (aproximadamente 75 % real y 25 % sintetico por epoca). El modelo produce acciones de 28 dimensiones (14 articulaciones de brazo y 14 de mano Dex3 por lado, sin cintura) con un horizonte de accion de 16 pasos.

Es relevante porque demuestra que la aumentacion con datos sinteticos en espacio articular, alineados con el formato del dataset real, permite entrenar politicas VLA de cuerpo completo en hardware de simulacion sin sacrificar la correspondencia con el espacio de estados y acciones del robot fisico. El repositorio ocupa 284,5 GB e incluye checkpoints intermedios cada 2000 pasos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en VLM Qwen2.5-VL (UnifoLM-VLM-Base) con cabeza de difusion para acciones (action DiT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | no disponible (repo de 284,5 GB con checkpoints; no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento
El modelo parte de UnifoLM-VLM-Base, un VLM basado en Qwen2.5-VL, y se ajusta de forma completa sin congelar el backbone. La salida de acciones se modela mediante una cabeza de difusion (action DiT) que genera trayectorias de 28 dimensiones en espacio articular con un horizonte de 16 pasos. El ajuste fino se realizo con DeepSpeed ZeRO Stage 2 en bf16, batch global de 24 (6 por dispositivo en 4 GPU), 30 000 pasos y tasa de aprendizaje 4e-5, ejecutado en el cluster KISSKI HPC con 4 GPU A100 de 80 GB.

Los datos de entrenamiento combinan el dataset real unitreerobotics/G1_Dex3_BlockStacking_Dataset con el dataset sintetico Fichtl00/Cube_Stacking_synth_jointspace generado en Isaac Lab, con un muestreo relativo 3:1. El dataset sintetico replica el layout de 28 dimensiones del real (14 articulaciones de brazo y 14 de mano Dex3 por lado, sin cintura). La perdida final en el paso 30 000 fue action_dit_loss = 0,0076 y mse_score = 0,0010. Se publican checkpoints intermedios cada 2000 pasos (steps_2000 a steps_30000) ademas de final_model/.

## Capacidades
- Control robotico de extremo a extremo para apilado de bloques con Unitree G1 y manos Dex3.
- Percepcion visual y comprension de instrucciones en lenguaje mediante el backbone VLM Qwen2.5-VL.
- Generacion de acciones en espacio articular de 28 dimensiones con horizonte de 16 pasos.
- Aprendizaje de politicas a partir de demostraciones reales y sinteticas combinadas.
- Capacidad de ajuste fino completo del backbone VLM (no congelado).
- No se documenta soporte de tool calling, agentes multi-paso ni capacidades de audio.
- Capacidades multilingues: no disponible.

## Casos de uso
- Investigacion en VLA para manipulacion bimanual: el modelo sirve como referencia para estudiar el efecto de mezclar datos reales y sinteticos en el rendimiento de politicas de apilado de bloques con el robot G1.
- Generacion de datos sinteticos en simulacion: el pipeline Isaac Lab + dataset en espacio articular permite escalar demostraciones sin coste de hardware fisico, util para laboratorios con acceso limitado al robot.
- Comparacion controlada real vs. mixto: al existir el modelo hermano Fichtl00/Unifolm-VLA_real, se puede evaluar de forma aislada la contribucion de los datos sinteticos.
- Seleccion de checkpoints: los checkpoints cada 2000 pasos permiten analizar la curva de convergencia y elegir el punto optimo para despliegue en el robot.
- Prototipado de politicas de manipulacion diestra: el espacio de 28 dimensiones con manos Dex3 es reutilizable para otras tareas de manipulacion con la misma morfologia.
- Reproduccion de experimentos en HPC: la configuracion documentada (ZeRO Stage 2, bf16, batch 24, 30 000 pasos) facilita replicar el entrenamiento en clusters con 4 A100 de 80 GB.
- Base para transferencia a tareas relacionadas: el backbone VLM ajustado puede servir de inicializacion para otras tareas de apilado o manipulacion con el mismo robot.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Solo se reportan metricas de entrenamiento: action_dit_loss = 0,0076 y mse_score = 0,0010 en el paso 30 000.

## Requisitos de hardware
- Entrenamiento: 4 GPU A100 de 80 GB con DeepSpeed ZeRO Stage 2 en bf16 (documentado en la model card).
- Inferencia: VRAM estimada no disponible; el tamano del backbone Qwen2.5-VL no se especifica en la informacion proporcionada.
- GPU recomendadas: no disponible; por el coste de entrenamiento se infiere que el modelo completo requiere GPU de datacenter (A100/H100), pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fichtl00/Unifolm-VLA_mix | no disponible | no disponible | loss 0,0076 / mse 0,0010 (entrenamiento) | cc-by-nc-sa-4.0 | Hugging Face (41 descargas) |
| Fichtl00/Unifolm-VLA_real | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo hermano, solo datos reales) |
| unitreerobotics/UnifoLM-VLM-Base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias
- Licencia cc-by-nc-sa-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- El modelo esta especializado en una unica tarea (apilado de bloques con G1 y manos Dex3); no es un modelo generalista.
- No se documentan evaluaciones en el robot fisico ni tasas de exito, por lo que el rendimiento real en despliegue es desconocido.
- El backbone VLM no se congela durante el ajuste fino, lo que incrementa el coste de entrenamiento y el riesgo de olvido de capacidades generales del VLM.
- Los datos sinteticos provienen de simulacion (Isaac Lab); puede existir una brecha de dominio (sim-to-real) no cuantificada.
- El repositorio ocupa 284,5 GB, lo que dificulta su descarga y almacenamiento en entornos locales.
- No se especifican idiomas soportados, contexto, cuantizaciones ni formato de pesos, lo que limita la planificacion de despliegue.
- Riesgo de alucinacion del backbone VLM no evaluado en la informacion disponible.
- Sesgos conocidos: no disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Fichtl00/Unifolm-VLA_mix
- Modelo hermano (solo datos reales): https://huggingface.co/Fichtl00/Unifolm-VLA_real
- Modelo base VLM: https://huggingface.co/unitreerobotics/UnifoLM-VLM-Base
- Repositorio UnifoLM-VLA: https://github.com/unitreerobotics/UnifoLM-VLA
- Dataset real: https://huggingface.co/datasets/unitreerobotics/G1_Dex3_BlockStacking_Dataset
- Dataset sintetico: https://huggingface.co/datasets/Fichtl00/Cube_Stacking_synth_jointspace
