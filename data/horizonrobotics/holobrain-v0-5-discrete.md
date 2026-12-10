# HorizonRobotics/HoloBrain-v0.5-Discrete

## Resumen

HoloBrain-v0.5-Discrete es una política de acción discreta para manipulación robótica desarrollada por HorizonRobotics, construida sobre el modelo de visión-lenguaje Qwen3.5-2B. El modelo predice tokens de acción cuantizados que posteriormente se decodifican en trayectorias de robot, siguiendo el paradigma de visión-lenguaje-acción (VLA). Forma parte de la familia HoloBrain 0.5, que también incluye una variante continua publicada de forma separada.

El bundle publicado no es solo un checkpoint: incluye el tokenizador de acciones embebido en los pesos, los recursos de Qwen3.5-2B bajo `ckpt/Qwen3.5-2B/`, procesadores de inferencia y configuraciones de pipeline para los simuladores LIBERO y RoboTwin (Aloha y UR5-Wsg), además de las descripciones URDF de los robots. Esto permite ejecutar evaluaciones en simulación sin necesidad de ensamblar manualmente el stack.

Con 2.310.098.629 parámetros y licencia Apache 2.0, el modelo está pensado para investigación y desarrollo en robótica de manipulación. Su relevancia radica en la integración de un VLM de 2B como backbone con una cabeza de acción discreta, lo que facilita el entrenamiento con objetivos tipo lenguaje (predicción de tokens) frente a las políticas continuas de regresión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA sobre backbone VLM Qwen3.5-2B con tokenizador de acciones discreto embebido |
| Parámetros totales | 2.310.098.629 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un backbone de visión-lenguaje Qwen3.5-2B con una política de acción discreta: en lugar de regresar directamente valores continuos de articulaciones, predice tokens de acción cuantizados que un tokenizador de acciones (incluido en los pesos) decodifica a trayectorias de robot. La arquitectura pública se corresponde con `config_holobrain_discrete_common.py`. El bundle incluye además un tokenizador de acciones independiente en `tokenizer/` para entrenar nuevas políticas desde cero, aunque para inferencia no es necesario, ya que los pesos de la política ya lo incorporan.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que no hay decodificador de grounding en la política publicada y que se requiere una build de Transformers con soporte de Qwen3.5 y FlashAttention 2 para la inferencia. Se reporta una validación con coincidencia estricta de claves al cargar la política y el tokenizador con el código público.

## Capacidades

- Predicción de acciones discretas para manipulación robótica: genera tokens de acción cuantizados y los decodifica en trayectorias.
- Percepción multimodal: procesa imágenes, mapas de profundidad, calibración de cámara y estado del robot junto con la instrucción en lenguaje natural.
- Integración con simuladores: pipelines de inferencia listos para LIBERO y RoboTwin (Aloha y UR5-Wsg).
- Soporte de instrucciones en lenguaje natural para condicionar la tarea de manipulación.
- Capacidades heredadas del backbone Qwen3.5-2B (visión-lenguaje), aunque no se detallan en la información disponible.
- No se documenta soporte de tool calling, agentes multi-paso ni modo de razonamiento explícito para esta política.

## Casos de uso

- Evaluación de políticas VLA en LIBERO: el bundle incluye `libero_processor.json` y `libero_inference.config.json`, de modo que se puede lanzar `libero_eval.py` sobre las suites (por ejemplo `libero_goal`) directamente con los pesos publicados.
- Benchmarking en RoboTwin con Aloha: el pipeline `robotwin2_0_processor` permite ejecutar tareas de manipulación bimanual en simulación para comparar políticas.
- Benchmarking en RoboTwin con UR5-Wsg: la configuración específica `robotwin2_0_ur5_wsg_processor` permite evaluar el mismo modelo sobre un brazo UR5 con pinza WSG.
- Entrenamiento de nuevas políticas discretas: el tokenizador de acciones independiente en `tokenizer/` sirve como punto de partida para entrenar políticas desde cero con la receta pública `config_holobrain_discrete_common.py`.
- Investigación en tokenización de acciones: al predecir tokens cuantizados en lugar de valores continuos, el modelo es útil para estudiar objetivos de entrenamiento tipo lenguaje aplicados a control robótico.
- Prototipado de pipelines de manipulación: los procesadores y URDF incluidos permiten montar un entorno de inferencia completo sin depender de recursos externos.
- Comparación discreto vs. continuo: junto con la variante continua HoloBrain_v0.5, permite analizar el impacto de la representación de acción en el rendimiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| LIBERO (media) | 73,45 % | Medido en el stack de evaluación original, 40 tareas y 50 ensayos por tarea |
| LIBERO `libero_goal/task_0` (chequeo local) | 0/4 episodios | Chequeo pequeño de validación, no representativo |
| LIBERO tareas de objeto (chequeo separado) | 5/5 en dos tareas | Chequeo pequeño, no representativo |

La model card advierte explícitamente que las ejecuciones pequeñas de validación no estiman el rendimiento completo del benchmark. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje.

## Requisitos de hardware

- GPU requerida: el modelo exige GPU y una build de Transformers con soporte de Qwen3.5 y FlashAttention 2.
- VRAM estimada: no disponible de forma explícita; con 2,31 mil millones de parámetros en safetensors y un repo de 9,5 GB (que incluye pesos del VLM, tokenizador y recursos auxiliares), se requiere al menos una GPU con memoria suficiente para el backbone completo en precisión nativa.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del backbone (2B) es plausible su ejecución en GPUs de consumo de gama alta, pero no se confirma.
- Despliegue: paquete Python `holobrain` (instalación con `pip install -e '.[holobrain]'`), pipeline `HoloBrainInferencePipeline` con `load_impl="native"`, y scripts `libero_eval.py` y `robotwin_eval.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloBrain-v0.5-Discrete | 2,31 B | no disponible | LIBERO 73,45 % (media) | Apache 2.0 | Hugging Face |
| HoloBrain_v0.5 (continuo) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (backbone) | ~2 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de otros modelos VLA comparables con datos de rendimiento para una comparación cuantitativa.

## Limitaciones y advertencias

- El rendimiento reportado (73,45 % en LIBERO) se midió en el stack de evaluación original; los chequeos locales pequeños no lo reproducen de forma fiable.
- No hay decodificador de grounding en la política publicada.
- Los resultados de validación incluidos (0/4 en una tarea, 5/5 en dos tareas) son insuficientes para estimar el rendimiento global.
- El modelo requiere GPU y una build específica de Transformers con Qwen3.5 y FlashAttention 2; no funciona con stacks genéricos sin esos requisitos.
- El directorio descargado debe mantenerse intacto: `model.config.json` resuelve el VLM en `./ckpt/Qwen3.5-2B` y los procesadores resuelven los URDF en `./urdf/`.
- Los checkouts de los simuladores (LIBERO, RoboTwin) y sus dependencias son externos al bundle.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas.
- Licencia Apache 2.0 tanto para la política y el código HoloBrain como para el modelo Qwen incluido, lo que permite uso comercial con las obligaciones habituales de atribución.
- Las estadísticas de descargas del Hub pueden no reflejar descargas directas de solo `model.safetensors`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonRobotics/HoloBrain-v0.5-Discrete
- Variante continua: https://huggingface.co/HorizonRobotics/HoloBrain_v0.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Guía de release del proyecto: https://horizonrobotics.github.io/holobrain-0.5-homepage/
