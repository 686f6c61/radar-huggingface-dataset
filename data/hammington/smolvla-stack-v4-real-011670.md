# Hammington/smolvla-stack-v4-real-011670

## Resumen

SmolVLA-stack-v4-real-011670 es un policy de robótica basado en SmolVLA, desarrollado por el usuario Hammington sobre el modelo base `lerobot/smolvla_base`. Se trata de un modelo de imitación (imitation learning) entrenado para controlar el brazo derecho de un robot SO-101 y ejecutar la instrucción «stack the red cube on the green cube» (apilar el cubo rojo sobre el cubo verde).

El entrenamiento se realizó en dos fases: 10 épocas sobre 500 episodios simulados del dataset Stack-v4, seguidas de un ajuste fino con demostraciones reales del dataset `Hammington/eai_real_stack`. Este snapshot corresponde a la época 30 del entrenamiento con datos reales, en el paso 11.670, dentro de un plan completo de 40 épocas.

El modelo tiene 450.046.176 parámetros y un tamaño de repositorio de 0,9 GB. Es relevante como ejemplo de transferencia sim-a-real en robótica de manipulación con modelos visión-lenguaje-acción (VLA) compactos, aunque no incluye resultados de evaluación en hardware ni datos de licencia explícitos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción) con backbone SmolVLM2-500M-Video-Instruct |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, un policy de robótica que combina un backbone de visión-lenguaje SmolVLM2-500M-Video-Instruct con un cabezal de predicción de acciones. El procesador guardado mapea las observaciones `observation.images.front` y `observation.images.wrist` a las cámaras 1 y 2, ambas con resolución 640 × 480 RGB. El estado y la acción tienen seis valores cada uno en la convención articular del SO-101, con el gripper en última posición. La salida es un chunk de 50 pasos de acción con objetivos absolutos.

El entrenamiento consta de 10 épocas sobre 500 episodios simulados de Stack-v4 y un ajuste fino posterior sobre demostraciones reales. El snapshot exportado corresponde a la época 30 del entrenamiento real (paso 11.670), aunque la configuración registra un plan total de 40 épocas. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. El export está destinado a inferencia e inicialización de nuevos ajustes finos; se excluyen los estados del optimizador y del generador de números aleatorios.

## Capacidades

- Control robótico de manipulación: genera acciones articulares para el brazo derecho del SO-101 a partir de instrucciones en lenguaje natural y observaciones visuales.
- Procesamiento multimodal de entrada: consume dos flujos de imagen RGB (cámara frontal y de muñeca) de 640 × 480 junto con el estado articular.
- Predicción de chunks de acción: produce secuencias de 50 pasos con objetivos absolutos, lo que permite planificación a corto plazo en tareas de apilamiento.
- Seguimiento de instrucciones: responde a la instrucción «stack the red cube on the green cube».
- Aprendizaje por imitación: entrenado con demostraciones simuladas y reales, con capacidad de transferencia sim-a-real.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, thinking mode, visión general, audio ni multilingüismo fuera del ámbito robótico.

## Casos de uso

- Apilamiento de cubos en laboratorio: el modelo ejecuta la tarea de apilar el cubo rojo sobre el verde en el SO-101, usando las cámaras frontal y de muñeca para localizar los objetos y planificar la trayectoria del brazo derecho.
- Inicialización de nuevos ajustes finos: el snapshot sirve como punto de partida para entrenar políticas en tareas de manipulación relacionadas, aprovechando el conocimiento adquirido en simulación y en datos reales.
- Investigación en transferencia sim-a-real: permite estudiar cómo un policy entrenado primero en 500 episodios simulados y luego en demostraciones reales generaliza al hardware físico.
- Prototipado de pipelines de imitación con LeRobot: el repositorio incluye policy, tokenizador, normalizador y postprocesador de acciones, lo que facilita integrarlo en flujos de entrenamiento e inferencia de la librería LeRobot.
- Evaluación de políticas VLA compactas: con 450 millones de parámetros, es adecuado para experimentos de bajo coste computacional en robótica de manipulación.
- Control de brazo en entornos educativos o de demostración: el SO-101 es un robot de bajo coste, y este policy permite ilustrar el ciclo completo de recogida de datos, entrenamiento y despliegue.
- Benchmarking interno de políticas de apilamiento: sirve como referencia para comparar variantes de entrenamiento (simulación frente a real, número de épocas) en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ningún resultado de evaluación en hardware para este snapshot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors y un repositorio de 0,9 GB, la inferencia en precisión completa requiere del orden de 2 GB de VRAM, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de parámetros cabría en GPUs de consumo con al menos 4 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: la librería indicada es LeRobot. La carga offline requiere configurar `cfg.vlm_model_name` con la ruta absoluta del subdirectorio `smolvlm2_backbone` y `cfg.load_vlm_weights = False` antes de cargar los pesos completos del policy. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hammington/smolvla-stack-v4-real-011670 | 450.046.176 | no disponible | Apilamiento SO-101 | no disponible | Hugging Face (0 descargas, 0 likes) |
| lerobot/smolvla_base | no disponible | no disponible | Policy VLA base | no disponible | Hugging Face (modelo base) |
| SmolVLM2-500M-Video-Instruct | ~500M | no disponible | Visión-lenguaje | no disponible | Hugging Face (backbone) |

La comparativa se limita a los modelos referenciados en la información disponible: el modelo base `lerobot/smolvla_base`, del que deriva este ajuste fino, y el backbone `SmolVLM2-500M-Video-Instruct`, cuyos archivos de procesador y configuración se incluyen en el repositorio. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; el riesgo relevante es la ejecución de acciones incorrectas en el robot, y no se han publicado evaluaciones en hardware que lo cuantifiquen.
- Limitaciones de contexto o idioma: la instrucción está fijada a una única tarea («stack the red cube on the green cube») y el modelo controla solo el brazo derecho del SO-101; no se documenta generalización a otras instrucciones ni a otros brazos.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- Caveats para producción: el snapshot corresponde a la época 30 de un plan de 40 épocas, por lo que no es el modelo final del entrenamiento; no se incluyen estados del optimizador ni del generador aleatorio; no se reclama ningún resultado de evaluación en hardware; el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- Dependencia de la configuración offline: la carga requiere ajustar `cfg.vlm_model_name` y `cfg.load_vlm_weights` correctamente, lo que añade complejidad al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Hammington/smolvla-stack-v4-real-011670
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Backbone: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct/tree/4cde9d208e19519c36917aa170fffc7e381aa0ad
- Dataset simulado: https://huggingface.co/datasets/Hammington/eai_sim_stack_v4_500
- Dataset real: https://huggingface.co/datasets/Hammington/eai_real_stack
