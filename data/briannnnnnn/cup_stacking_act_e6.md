# Briannnnnnn/cup_stacking_act_e6

## Resumen

`Briannnnnnn/cup_stacking_act_e6` es una politica de robótica basada en ACT (Action Chunking with Transformers) entrenada con LeRobot 0.4.4 para una tarea concreta: recoger una taza azul y colocarla sobre una taza rosa con un brazo Franka en el simulador Isaac Sim. No es un modelo de lenguaje ni un VLA que siga instrucciones textuales: la model card indica explícitamente que ACT no lee la instrucción de lenguaje, sino que mapea observaciones visuales y de estado directamente a comandos de acción.

El modelo combina dos cámaras RGB (frontal y de muñeca, 3x480x640), un vector de estado de 9 dimensiones (7 articulaciones del brazo más 2 de los dedos) y produce 8 dimensiones de acción (7 objetivos de articulación del brazo más el gripper, donde un valor por debajo de 0 cierra la pinza). Se entrenó sobre 462 episodios del dataset `Abner0501/cup_stacking_sm_v2` durante 100.000 pasos, y el autor reporta una tasa de éxito de 98/100 episodios en la evaluación pública (semilla 42, intervalo de Wilson del 95 % entre 93 y 99 %).

Su valor práctico inmediato es doble: por un lado, es una receta reproducible de imitación visual-a-acción con chunking de 100 pasos de acción; por otro, ejemplifica un hallazgo operativo relevante, el ajuste de aumentación con `ColorJitter` (brillo [0,6, 1,2] y contraste [0,8, 1,2]) que cerró la brecha de iluminación de aproximadamente 0,7x entre entrenamiento y evaluación y llevó la tasa de éxito del 78-82 % al 98 %. El repo ocupa 0,2 GB y pesa 51.673.736 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): Transformer con encoder visual ResNet-18 y VAE condicional |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelo de lenguaje); chunk de 100 acciones, todas ejecutadas por política |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa instrucciones de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria de los tags hub: lerobot) |

## Arquitectura y entrenamiento

ACT es una política de imitación que combina un backbone visual ResNet-18 con un encoder-decodificador Transformer, entrenada de forma condicional con una VAE (peso KL de 10). El modelo consume imagen frontal y de muñeca a 3x480x640, un estado de 9 dimensiones y predice un chunk de 100 acciones que se ejecutan completas. La optimización usa AdamW con tasa de aprendizaje 1e-5, batch de 8, 100.000 pasos y semilla 1000, todo con los valores por defecto de ACT salvo la aumentación.

Los datos proceden de `Abner0501/cup_stacking_sm_v2`, un dataset de 462 episodios del simulador Isaac Sim. Se aplicó aumento de imagen con `ColorJitter` de brillo [0,6, 1,2] y contraste [0,8, 1,2] en cada fotograma. El autor documenta que esta aumentación cierra la brecha respecto a escenas de evaluación que son aproximadamente 0,7x más brillantes (según el texto, la evaluación es 0,7x tan luminosa como las imágenes de entrenamiento, lo que obliga a leerlo con cuidado) y subió la tasa de éxito del 78-82 % al 98 %. No se menciona RLHF, DPO ni otro ajuste por preferencias. La configuración completa está en `train_config.json` del propio repo.

## Capacidades

- Generacion de comandos de accion continuos para un brazo Franka: 7 articulaciones del brazo mas gripper binario en 2D (8 dimensiones de salida).
- Percepcion visual multi-camara: encoders sobre camara frontal y camara de muneca con entrada de 3x480x640 por camara.
- Fusión de estado propioceptivo: vector `observation.state` de 9 dimensiones (7 articulaciones del brazo y 2 de los dedos).
- Ejecución de trayectorias encadenadas: chunk de 100 acciones predichas de una vez y consumidas secuencialmente.
- Tarea específica de manipulación: agarrar una taza azul y colocarla sobre una taza rosa en Isaac Sim.
- No soporta tool calling, function calling, planificación de agentes ni razonamiento multi-paso.
- No soporta instrucciones en lenguaje natural: la model card afirma explicitamente que ACT no lee la instrucción de lenguaje.
- No es multilingue ni multimodal en el sentido de VLM; las entradas son imágenes y estado numérico únicamente.
- Despliegue disponible mediante el pipeline `lerobot-act` de LeRobot con `scripts/rollout.py` en modo CUDA y headless.

## Casos de uso

- Investigación en aprendizaje por imitación: usar este checkpoint como línea base reproducible de ACT con hiperparámetros explícitos (AdamW, lr 1e-5, batch 8, 100.000 pasos, semilla 1000) para comparar frente a Diffusion Policy, SmolVLA o GR00T N1.5 entrenados sobre el mismo dataset.
- Benchmark de manipulación en simulación: la evaluación pública con 100 rondas y semilla 42 (98/100 éxitos, intervalo de Wilson 95 % entre 93 y 99 %) sirve como prototipo de protocolo de validación para competiciones o tareas de curso en Isaac Sim.
- Validación de robustez a iluminación: el experimento de `ColorJitter` (brillo [0,6, 1,2], contraste [0,8, 1,2]) documenta un caso concreto en el que la aumentación sube el éxito del 78-82 % al 98 %, útil como referencia para políticas visuales que se despliegan en escenas con luminancia distinta.
- Prueba de concepto de robots de escritorio con dos cámaras: la configuración de cámara frontal y de muñeca a 480x640 con estado de 9 dimensiones y acción de 8 es transferible a montajes físicos de bajo coste con un brazo de 7 grados de libertad.
- Integración en pipelines LeRobot: el checkpoint se descarga e invoca con `hf download` y `scripts/rollout.py --policy_type=lerobot-act`, lo que permite automatizar evaluaciones dentro de una batería de CI o de scripts de experimentación.
- Estudio de coste computacional de políticas de manipulación: con 51.673.736 parámetros y un repo de 0,2 GB, el modelo permite estimar cargas de inferencia y memoria de un Transformer de chunking comparable antes de escalar a policy sizes mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de exito en evaluacion publica | 98/100 episodios | `eval/cup_stacking_eval.py`, semilla 42 |
| Intervalo de Wilson al 95 % | 93-99 % | Sobre los 100 episodios evaluados |
| Tasa de exito sin aumentacion de imagen | 78-82 % | Misma politica, sin `ColorJitter` |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K y similares no aplican a esta política) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. En el repositorio no se indica huella de memoria; el despliegue documentado usa `--device=cuda` en el entorno del simulador.
- GPU recomendadas: no disponible. El autor solo documenta ejecución en CUDA, sin especificar modelo de GPU.
- Cabe en GPU consumer: no disponible; con 51,6 millones de parámetros todos en `safetensors` (0,2 GB de repo) el peso es reducido, pero la política debe convivir en el mismo entorno que Isaac Sim con cámaras habilitadas.
- Opciones de despliegue: LeRobot 0.4.4 con `scripts/rollout.py --policy_type=lerobot-act`, ejecución headless con `--enable_cameras`. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se realizan 100 rondas de evaluación con `--eval_rounds=100` en una sola invocación, sin tiempos por episodio publicados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Briannnnnnn/cup_stacking_act_e6` | ACT (Transformer + ResNet-18, VAE) | 51.673.736 | 462 episodios de `Abner0501/cup_stacking_sm_v2` | no disponible | Repo Hugging Face, 0 descargas, 0 likes |
| `Briannnnnnn/cup_stacking_policy_experiments` | Diffusion Policy, SmolVLA, GR00T N1.5 (mismo dataset y tarea) | no disponible | 462 episodios del mismo dataset | no disponible | Repo Hugging Face del mismo autor |
| Diffusion Policy sobre el mismo dataset | difusión de acciones | no disponible | mismo dataset | no disponible | Via el repo de experimentos del autor |
| SmolVLA sobre el mismo dataset | VLA | no disponible | mismo dataset | no disponible | Via el repo de experimentos del autor |
| GR00T N1.5 sobre el mismo dataset | VLA | no disponible | mismo dataset | no disponible | Via el repo de experimentos del autor |

La comparativa cuantitativa entre estas alternativas no está disponible en la información proporcionada; el autor remite a los resultados de cada política en el repositorio de experimentos y a `report/policy_experiments/README.md`.

## Limitaciones y advertencias

- Alucinación en sentido estricto no aplica (no genera texto), pero sí hay riesgo de fallo de ejecución: el modelo produce comandos motores sin filtro de seguridad ni detección de errores.
- Dominio muy estrecho: entrenado para una única tarea (taza azul sobre taza rosa) con un único brazo y un único simulador (Isaac Sim). No se documenta generalización a otras tareas, objetos o posiciones.
- Sensibilidad a la iluminación: la precisión sin aumentación cae al 78-82 %, y las escenas de evaluación tienen una luminancia distinta (aproximadamente 0,7x). Cambios de luz no cubiertos por el rango de `ColorJitter` (brillo [0,6, 1,2], contraste [0,8, 1,2]) pueden degradar el rendimiento.
- No sigue instrucciones de lenguaje: la model card afirma que ACT no lee la instrucción, por lo que no sirve para variaciones de tarea descritas en texto.
- Licencia no declarada: la ficha indica "no disponible", así que no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Evaluación limitada a simulación: los 98/100 episodios son en Isaac Sim, no en hardware físico; no hay datos de transferencia sim-to-real.
- Cero tracción pública: 0 descargas y 0 likes; el repo es reciente (creado el 2026-12-26) y su mantenimiento no está garantizado.
- Requiere el código del curso y el script `eval/cup_stacking_eval.py` para reproducir resultados; sin ese entorno, la evaluación pública no es replicable directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Briannnnnnn/cup_stacking_act_e6
- Dataset de entrenamiento: https://huggingface.co/datasets/Abner0501/cup_stacking_sm_v2
- Repositorio de experimentos con otras políticas: https://huggingface.co/Briannnnnnn/cup_stacking_policy_experiments
- Código, logs de rollout y registro completo de experimentos: https://github.com/abner0501/physical-final-project
- LeRobot: https://github.com/huggingface/lerobot
