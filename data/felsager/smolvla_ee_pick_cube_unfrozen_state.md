# felsager/smolvla_ee_pick_cube_unfrozen_state

## Resumen

`felsager/smolvla_ee_pick_cube_unfrozen_state` es un modelo de vision-language-action (VLA) afinado sobre `lerobot/smolvla_base`, orientado a control robótico de imitación. Lo publica el usuario felsager en Hugging Face y se distribuye con la librería LeRobot, por lo que su uso previsto es la ejecución de políticas de manipulación sobre un brazo UR5e con mano equipada (`ur5e_hand_e`). El objetivo concreto de esta política es recoger cubos de cuatro colores (azul, amarillo, verde y rojo) a partir de instrucciones en lenguaje natural.

El modelo parte de la familia SmolVLA, presentada en el artículo arXiv 2506.01844, que propone VLA compactos capaces de ejecutarse en hardware de consumo. El checkpoint tiene 450.046.176 parámetros de pesos completos y un repositorio de 10,6 GB, y consume tres cámaras de 480x640 (superior, muñeca y una cámara adicional denominada `empty_camera_0`), un vector de estado de 10 dimensiones y devuelve una acción de 10 dimensiones.

Su relevancia es acotada pero útil: es un ejemplo reproducible de flujo completo de imitación en LeRobot (datos de 10.000 episodios y 2.397.060 fotogramas a 30 FPS, entrenamiento de 80.000 pasos) que puede servir como punto de partida o referencia para quien quiera adaptar una política SmolVLA a otro brazo o a otra tarea. No hay resultados de evaluación publicados ni métricas de éxito, y el número de descargas (13) y likes (0) indica que es un artefacto personal de bajo uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), política de imitación sobre modelo base; detalles internos de capas no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponible (las instrucciones de tarea se dan en inglés: "pick up the blue cube.", etc.) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de la política:

| Parametro | Valor |
|---|---|
| Tipo de robot | `ur5e_hand_e` |
| Camaras | `top`, `wrist`, `empty_camera_0` |
| Entrada `observation.state` | STATE, forma `(10,)` |
| Entradas visuales | VISUAL, forma `(3, 480, 640)` por cámara |
| Salida `action` | ACTION, forma `(10,)`, 30 FPS |
| Modelo base | `lerobot/smolvla_base` |
| Libreria | lerobot (0.6.2 en entrenamiento) |

## Arquitectura y entrenamiento

La model card remite a SmolVLA (arXiv 2506.01844), descrito como un modelo compacto y eficiente de visión-lenguaje-acción con rendimiento competitivo a coste computacional reducido y desplegable en hardware de consumo. La ficha del Hub no detalla el número de capas, la dimensión oculta, el codificador visual ni el mecanismo de atención empleados, por lo que esos extremos quedan como no disponibles. El checkpoint es un afinado del modelo base `lerobot/smolvla_base` y está etiquetado como "unfrozen_state", lo que en la nomenclatura del autor sugiere que la parte de estado de la política no quedó congelada durante el ajuste.

El entrenamiento se realizó con LeRobot sobre el dataset `felsager/vla_cubes_big`, compuesto por 10.000 episodios y 2.397.060 fotogramas a 30 FPS, con cuatro tareas de instrucción: recoger el cubo azul, el amarillo, el verde y el rojo. La configuración documentada es de 80.000 pasos, batch size 128, optimizador AdamW, learning rate 0,001 y semilla 0. No se indica el número de épocas, la composición por color, ni si hubo etapas de refuerzo o preferencia (RLHF/DPO); para un modelo de imitación como este, lo esperable es entrenamiento supervisado sobre demostraciones, pero la ficha no lo confirma.

## Capacidades

- Control robótico de manipulación por imitación: genera acciones de 10 dimensiones para un brazo UR5e con mano, a partir de hasta tres flujos de imagen de 480x640 y un vector de estado de 10 dimensiones.
- Condicionamiento por lenguaje natural: acepta instrucciones de tarea del tipo "pick up the X cube.", limitadas a los cuatro colores vistos en el dataset.
- Fusión multimodal: combina observaciones visuales (cámara superior, de muñeca y tercera cámara) con estado propioceptivo en un único espacio de política.
- Operación en bucle cerrado a 30 FPS, coherente con la frecuencia de grabación del dataset.
- Compatibilidad con el ecosistema LeRobot: ejecución con `lerobot-rollout` y reentrenamiento/afinado con `lerobot-train`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, diálogo, generación de texto, visión general fuera del bucle de control ni modo de pensamiento.

## Casos de uso

- Recogida de cubos en laboratorio: la tarea exacta para la que fue entrenada. Se invoca con `--task="pick up the blue cube."` y el modelo emite acciones a 30 FPS alimentándose de las cámaras `top` y `wrist`.
- Validación de una pipeline de imitación extremo a extremo: sirve para comprobar que la instalación de LeRobot, la calibración del UR5e y la configuración de cámaras funcionan antes de invertir en un dataset propio.
- Punto de partida para un ajuste específico: al derivar de `smolvla_base` y estar entrenado sobre un dataset público de 10.000 episodios, se puede reutilizar como inicialización en lugar de partir del modelo base, siempre que la morfología del robot coincida.
- Experimentos de escalado de datos en robótica: permite comparar si 10.000 episodios y 80.000 pasos producen políticas reproducibles frente a datasets más pequeños, dado que la configuración de entrenamiento está documentada (seed 0, AdamW, lr 0,001).
- Banco de pruebas de rendimiento de despliegue: su tamaño (450 millones de parámetros, 10,6 GB en el repositorio) hace razonable medir latencia de inferencia y requisitos de VRAM en GPUs de consumo antes de escalar a modelos mayores.
- Referencia metodológica en investigación: útil para quienes evalúan VLA compactos, comparando la receta de afinado documentada con otras variantes de SmolVLA publicadas en el Hub.
- Docencia y divulgación: el repositorio incluye el comando de despliegue y el de reentrenamiento, lo que facilita demostraciones reproducibles de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La propia model card indica que todavía no se han aportado resultados de evaluación en robot real; la plantilla de tabla de éxito por tarea aparece sin rellenar. Tampoco hay cifras de latencia, throughput ni tasa de éxito en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 450 millones de parámetros y pesos safetensors, la inferencia en float32 rondaría los 1,8 GB de pesos y en bfloat16/fp16 alrededor de 0,9 GB; sumando tres flujos de imagen de 480x640 y el codificador visual, cabe con holgura en GPUs de consumo, aunque la cifra exacta no está publicada.
- El tamaño del repositorio (10,6 GB) es mucho mayor que el de los pesos, presumiblemente por incluir checkpoints de entrenamiento; para inferencia solo hace falta el conjunto de pesos final.
- GPU recomendadas: no se especifican. La familia SmolVLA se presenta como desplegable en hardware de consumo; no hay recomendaciones de A100, H100 ni similares en la información disponibles.
- GPU de consumo: sí cabe previsiblemente en tarjetas de gama media con 8-12 GB, sin confirmación por parte del autor.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=felsager/smolvla_ee_pick_cube_unfrozen_state` y `--strategy.type=base`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ninguno de los cuales aplica a una política de robótica de este tipo.
- Latencia y throughput: no disponibles. La única referencia temporal es la tasa de 30 FPS del dataset y de los comandos de ejemplo (`--duration=60`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `felsager/smolvla_ee_pick_cube_unfrozen_state` | 450.046.176 | No disponible | Sin evaluación publicada | apache-2.0 | Hugging Face, 13 descargas |
| `lerobot/smolvla_base` | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base del anterior) |
| Otras políticas VLA compactas | No disponible | No disponible | No disponible | No disponible | No evaluado en la informacion disponible |

La única comparación con base documental es frente a su modelo base `lerobot/smolvla_base`: este checkpoint añade un afinado para la tarea de recogida de cubos con el robot `ur5e_hand_e` y un dataset de 10.000 episodios, pero carece de métricas de éxito que permitan afirmar mejora sobre el base. No hay datos suficientes para comparar con alternativas de terceros.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay tasa de éxito publicada, ni número de ensayos, ni condiciones de prueba. No es posible afirmar que la política funcione en robot real.
- Dependencia estricta de la morfología: entrenada para `ur5e_hand_e` con nombres de cámara concretos (`top`, `wrist`, `empty_camera_0`). Cambiar de brazo, de montaje o de nombres de observación invalida el uso directo.
- Dominio muy estrecho: solo cuatro instrucciones (cubo azul, amarillo, verde y rojo). El modelo no generaliza a otros objetos, a otras tareas ni a instrucciones más complejas.
- Riesgo de alucinación y fallo de política: sin datos de robustez a cambios de iluminación, posiciones nuevas o distracciones. En robótica esto se traduce en acciones erróneas que pueden dañar objetos o el propio brazo.
- Entrada de una cámara "vacía": el campo `empty_camera_0` aparece como observación VISUAL sin contenido descrito. Es un artefacto del dataset que conviene revisar antes de reutilizar la política, porque puede sesgar la inferencia.
- Idiomas: las instrucciones están en inglés; no se documenta soporte multilingüe. La ficha no declara idiomas soportados.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligaciones de atribución y de inclusión del aviso de licencia. No es restrictiva, pero debe verificarse el cumplimiento de las licencias del modelo base y del dataset asociado.
- Artefacto de bajo uso: 13 descargas y 0 likes; no hay comunidad que haya reportado resultados, correcciones ni incidencias.
- Tamaño del repositorio: 10,6 GB frente a 450 millones de parámetros implica descargar checkpoints intermedios innecesarios para inferencia.
- La búsqueda web asociada no aportó documentación técnica relevante sobre el modelo; los datos proceden únicamente de los metadatos del Hub y de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/felsager/smolvla_ee_pick_cube_unfrozen_state
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/vla_cubes_big
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_big
- Artículo de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
