# Briannnnnnn/cup_stacking_act_e6

## Resumen

`cup_stacking_act_e6` es una política de robótica basada en ACT (Action Chunking Transformer) entrenada con LeRobot 0.4.4 para una tarea concreta de manipulación: coger una taza azul y colocarla encima de una taza rosa con un brazo Franka en el simulador Isaac Sim. La publica el usuario Briannnnnnn como resultado de un proyecto académico y expone 51.673.736 parámetros en formato safetensors (0,2 GB de repositorio).

La relevancia del checkpoint es empírica: en la evaluación pública del autor logra 98 de 100 episodios correctos (intervalo de Wilson al 95 %: 93-99 %, semilla 42), frente al 78-82 % obtenido por la misma política sin aumentación de datos. El salto de rendimiento se atribuye a `ColorJitter` (brillo [0,6, 1,2] y contraste [0,8, 1,2] en cada fotograma), que compensa que las escenas de evaluación son unas 0,7 veces más brillantes que las de entrenamiento.

El modelo no es un modelo de lenguaje: consume dos cámaras (frontal y de muñeca) y el estado del robot, y predice 8 componentes de acción. No procesa instrucciones de lenguaje. Su uso está restringido al entorno de simulación del curso para el que se entrenó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con codificador visual ResNet-18 y VAE auxiliar (peso KL 10) |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de imitacion; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot) |

Entradas y salidas declaradas en la model card:

| Clave | Forma | Contenido |
|---|---|---|
| `observation.images.front` | 3 x 480 x 640 | camara frontal |
| `observation.images.wrist` | 3 x 480 x 640 | camara de muñeca |
| `observation.state` | 9 | 7 articulaciones del brazo + 2 de los dedos |
| `action` | 8 | 7 objetivos articulares + pinza (por debajo de 0 cierra) |

## Arquitectura y entrenamiento

ACT es un transformer de chunking de acciones: observa el estado y las imágenes y emite un bloque de 100 acciones que se ejecutan completas antes de la siguiente inferencia. El codificador visual es una ResNet-18 y se añade un VAE con dos codificadores (observación y acción) y peso KL de 10, entrenado con las configuraciones por defecto de LeRobot. Los datos son 462 episodios del dataset `Abner0501/cup_stacking_sm_v2`, recogidos en el simulador Isaac Sim.

El entrenamiento se realizó durante 100.000 pasos con batch 8, semilla 1000, optimizador AdamW y tasa de aprendizaje 1e-5. La única desviación documentada respecto a los valores por defecto es la aumentación de imagen: `ColorJitter` con brillo [0,6, 1,2] y contraste [0,8, 1,2] aplicado a cada fotograma, pensada para cerrar la brecha de iluminación con las escenas de evaluación. Los ajustes completos están en `train_config.json` del repositorio.

## Capacidades

- Política de imitación multimodal para una tarea única: recoger la taza azul y situarla sobre la taza rosa.
- Fusión de dos vistas: cámara frontal y cámara de muñeca, ambas a 480x640 RGB.
- Control continuo de un brazo Franka de 7 articulaciones más pinza, con salida de 8 dimensiones.
- Ejecución en bloque de 100 acciones por inferencia, sin replanificación intermedia.
- No dispone de tool calling ni function calling.
- No dispone de capacidad de agente ni de razonamiento multi-paso explícito.
- No soporta instrucciones en lenguaje: la model card indica explícitamente que ACT no lee la instrucción de lenguaje.
- Sin capacidades de visión general, audio, matemáticas, generación de texto ni código.

## Casos de uso

- Validación de pipelines de imitación en simulación: sirve como referencia reproducible (98/100 con semilla 42) para comprobar que un stack de LeRobot 0.4.4, Isaac Sim y `rollout.py` funciona de extremo a extremo antes de entrenar políticas propias.
- Comparación de familias de políticas: el mismo autor publica un repositorio hermano con ACT, Diffusion Policy, SmolVLA y GR00T N1.5 entrenados sobre los mismos datos, por lo que este checkpoint es la línea base ACT para medir coste de entrenamiento frente a rendimiento en la tarea de apilado de tazas.
- Calibración de aumentación de datos en robótica: el experimento documenta un aumento de éxito del 78-82 % al 98 % con `ColorJitter`, lo que permite reproducir esa receta en tareas donde la iluminación de simulación y despliegue difiere.
- Evaluación de robustez ante cambios de iluminación: al estar entrenado con brillo y contraste aleatorizados, puede usarse como sujeto de pruebas para cuantificar cuánto degrada el rendimiento una reducción de luminosidad (las escenas de evaluación ya son 0,7x más brillantes).
- Base para fine-tuning en tareas de pick-and-place con Franka: la arquitectura consume estado de 9 dimensiones y dos cámaras, por lo que se puede reinicializar el cabezal de acción para una tarea similar, aunque requiere recolectar un dataset nuevo.
- Simulación a escala para pruebas de integración: al ser un checkpoint de 0,2 GB, se puede cargar en bucles de rollouts de 100 episodios en entornos con GPU y modo headless, útil para validar scripts de evaluación y registro de logs.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Tasa de exito (evaluacion publica) | 98/100 episodios | `eval/cup_stacking_eval.py`, semilla 42, intervalo de Wilson al 95 %: 93-99 % |
| Tasa de exito sin aumentacion | 78-82 % | Misma politica sin `ColorJitter` |
| Ganancia por aumentacion | +16 a +20 puntos porcentuales | Aproximada, calculada a partir de los dos rangos anteriores |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de modelos de lenguaje o visión; el modelo no es de esa categoria. La unica metrica disponible es la tasa de exito en la tarea de simulacion descrita.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 51,7 millones de parámetros en safetensors (0,2 GB de repositorio) y activaciones de dos imágenes de 3x480x640 con ResNet-18, el requisito real esperado se sitúa en unos pocos GB, pero no hay medición publicada.
- GPU recomendadas: no disponible. El comando de la model card usa `--device=cuda` sin especificar tarjeta; el flujo completo incluye renderizado en Isaac Sim, que suele requerir aceleración gráfica.
- Encaje en GPU de consumo: no confirmado. No hay datos de que funcione en una RTX 4090 u otra tarjeta concreta.
- Opciones de despliegue: LeRobot 0.4.4 con `scripts/rollout.py` y `--policy_type=lerobot-act` dentro del entorno `scripts/sim_env.sh` del repositorio del curso; las exportaciones a GGUF, llama.cpp, Ollama, vLLM o TGI no aplican a esta politica ni estan documentadas.
- Latencia y throughput: no disponibles. No se publican tiempos por episodio ni acciones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Briannnnnnn/cup_stacking_act_e6` (este) | 51.673.736 | Sin texto; 2 imagenes 480x640 + estado de 9 | 98/100 episodios (semilla 42) | no disponible | Hugging Face, 46 descargas |
| Diffusion Policy (mismo autor, `Briannnnnnn/cup_stacking_policy_experiments`) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| SmolVLA (mismo autor, `Briannnnnnn/cup_stacking_policy_experiments`) | no disponible | no disponible (modelo vision-lenguaje-accion) | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| GR00T N1.5 (mismo autor, `Briannnnnnn/cup_stacking_policy_experiments`) | no disponible | no disponible (modelo vision-lenguaje-accion) | no disponible en la informacion proporcionada | no disponible | Hugging Face |

Los tres modelos comparables se entrenaron sobre los mismos datos segun la model card, pero no se han publicado sus tasas de exito en la informacion disponible, por lo que no se puede establecer la comparacion cuantitativa.

## Limitaciones y advertencias

- Tarea unica y fija: el checkpoint solo resuelve una variante concreta de apilado de tazas (azul sobre rosa) con un brazo Franka en el simulador del curso; no generaliza a otras instrucciones ni objetos sin reentrenamiento.
- No acepta lenguaje: no se puede guiar la tarea con una instruccion textual; la model card lo advierte de forma explicita.
- Licencia no disponible: no se puede determinar si esta permitido el uso comercial sin contactar al autor; ante la ausencia de licencia, conviene tratar los derechos como reservados por defecto.
- Rendimiento medido en simulacion: el 98 % proviene de Isaac Sim con la semilla 42; no hay validacion en un brazo fisico ni en escenas reales, y la brecha sim-a-real no esta cuantificada.
- Sensibilidad a la iluminacion: el propio exito del `ColorJitter` sugiere que la politica es sensible a cambios de brillo; el rango de aumentacion cubre solo brillo y contraste, no cambios de camara, textura u oclusiones.
- Horizonte abierto sin replanificacion: ejecuta bloques de 100 acciones completos, de modo que un fallo a mitad del bloque no se corrige hasta la siguiente inferencia.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de acciones fuera de distribucion cuando el estado observado se aleja del dataset de 462 episodios.
- Sesgos: sesgo hacia las trayectorias, posiciones iniciales y objetos presentes en `Abner0501/cup_stacking_sm_v2`; el autor no documenta analisis de sesgos.
- Despliegue en produccion: el repositorio es material de un proyecto final de curso con 46 descargas y 0 likes; no hay soporte, versionado de releases ni pruebas mas alla de los 100 episodios publicados.
- Uso de idioma: la ficha del Hub no declara idiomas soportados, coherente con que el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Briannnnnnn/cup_stacking_act_e6
- Dataset de entrenamiento: https://huggingface.co/datasets/Abner0501/cup_stacking_sm_v2
- Repositorio de experimentos con las cuatro politicas: https://huggingface.co/Briannnnnnn/cup_stacking_policy_experiments
- Codigo, logs de rollout y registro completo de experimentos: https://github.com/abner0501/physical-final-project (registro en `report/policy_experiments/README.md`)
- LeRobot (libreria de entrenamiento, version 0.4.4): https://github.com/huggingface/lerobot
