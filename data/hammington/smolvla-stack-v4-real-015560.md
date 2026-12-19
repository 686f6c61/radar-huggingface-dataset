# Hammington/smolvla-stack-v4-real-015560

## Resumen

SmolVLA para apilamiento con SO-101 (checkpoint `smolvla-stack-v4-real-015560`) es una política de imitación robótica publicada por el usuario Hammington, derivada del modelo base `lerobot/smolvla_base` de LeRobot. Está especializada en una única instrucción en lenguaje natural, "stack the red cube on the green cube", y controla el brazo derecho de un robot SO-101 mediante una política de visión-lenguaje-acción (VLA) de tipo SmolVLA. El entrenamiento combina 10 épocas sobre 500 episodios simulados de Stack-v4 y un ajuste fino posterior con demostraciones reales, siendo este el checkpoint final de la época 40 sobre datos reales (paso 15.560).

El modelo tiene 450.046.176 parámetros según los metadatos del Hub y un tamaño de repositorio de 0,9 GB en formato safetensors, empaquetado con la librería `lerobot`. Incluye en la raíz del repositorio la política preentrenada, el tokenizador, el normalizador y el postprocesador de acciones; el procesador mapea las observaciones `observation.images.front` y `observation.images.wrist` a las cámaras 1 y 2, ambas de 640 × 480 RGB. El estado y la acción tienen seis valores en la convención articular del SO-101 (pinza al final) y el chunk de acción es de 50 pasos con objetivos absolutos.

Su relevancia es acotada pero clara: es un ejemplo reproducible de flujo sim-a-real para manipulación con un brazo de bajo coste, exportado para inferencia e inicialización de nuevos ajustes finos, sin estados de optimizador ni RNG. No se reclama ningún resultado de evaluación en hardware para esta instantánea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA SmolVLA (visión-lenguaje-acción) sobre backbone SmolVLM2-500M-Video-Instruct, con adaptador de política LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (instrucción fija en inglés: "stack the red cube on the green cube") |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio LeRobot con política, tokenizador, normalizador y postprocesador de acciones) |

## Arquitectura y entrenamiento

El modelo sigue el diseño SmolVLA de LeRobot: un backbone de visión-lenguaje SmolVLM2-500M-Video-Instruct que procesa dos flujos de imagen RGB de 640 × 480 (cámara frontal y de muñeca) junto con la instrucción textual, y una cabeza de política que produce chunks de 50 acciones absolutas de 6 dimensiones en la convención articular del SO-101, con la pinza como última componente. El estado observado también tiene 6 valores. El repositorio incluye el procesador que asigna las observaciones de imagen a las cámaras 1 y 2, además del normalizador y el postprocesador de acciones necesarios para la inferencia.

El entrenamiento se realizó en dos fases: 10 épocas sobre 500 episodios simulados del dataset `Hammington/eai_sim_stack_v4_500` (tarea Stack-v4) y un ajuste fino posterior sobre demostraciones reales del dataset `Hammington/eai_real_stack`. El checkpoint publicado corresponde a la época 40 sobre datos reales, paso 15.560. No se documentan detalles sobre número total de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La exportación excluye estados de optimizador y RNG, por lo que está pensada para inferencia e inicialización de nuevos ajustes finos.

## Capacidades

- Control robótico de imitación para una instrucción concreta: "stack the red cube on the green cube" sobre un brazo SO-101 (brazo derecho).
- Entrada multimodal: dos cámaras RGB de 640 × 480 (`observation.images.front` y `observation.images.wrist`) más estado articular de 6 valores.
- Salida de acciones en chunks de 50 pasos con objetivos absolutos en la convención articular del SO-101, pinza incluida.
- Procesamiento de instrucción en lenguaje natural mediante el backbone SmolVLM2-500M-Video-Instruct.
- Carga offline soportada: permite fijar `cfg.vlm_model_name` a la ruta absoluta del subdirectorio `smolvlm2_backbone` y `cfg.load_vlm_weights = False` antes de cargar los pesos completos de la política.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, matemáticas, generación de código ni multilingüismo.

## Casos de uso

- Apilamiento de cubos en laboratorio: el modelo ejecuta directamente la tarea de apilar el cubo rojo sobre el verde en un SO-101, usando las cámaras frontal y de muñeca para localizar ambos objetos y generar los objetivos articulares del chunk de 50 pasos.
- Punto de partida para ajuste fino sim-a-real: al estar exportado sin estados de optimizador ni RNG, sirve para inicializar nuevos entrenamientos sobre demostraciones reales adicionales con LeRobot.
- Recolección de datos asistida: integrado en el adaptador de política de un brazo del proyecto, puede generar trayectorias candidatas para comparar con demostraciones humanas y detectar episodios anómalos.
- Evaluación de pipelines de imitación: permite validar el flujo completo de LeRobot (tokenizador, normalizador, postprocesador de acciones, mapeo de cámaras 1 y 2) antes de escalar a tareas más complejas.
- Docencia e investigación en VLA de bajo coste: con 450 millones de parámetros y un repositorio de 0,9 GB, es viable reproducir el entrenamiento y la inferencia en hardware modesto con un SO-101.
- Pruebas de carga offline en entornos aislados: la configuración documentada (`cfg.vlm_model_name` apuntando a `smolvlm2_backbone` y `cfg.load_vlm_weights = False`) permite desplegar el modelo sin acceso a red en laboratorios o celdas robotizadas.
- Referencia para comparación de checkpoints: al ser el checkpoint final de la época 40 (paso 15.560) sobre datos reales, sirve como línea base frente a checkpoints intermedios de la misma campaña de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ningún resultado de evaluación en hardware para esta instantánea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors y un repositorio de 0,9 GB, la inferencia en precisión nativa (fp32/bf16) requiere del orden de 1,8-2 GB para pesos en fp32 o ~0,9-1 GB en bf16, más el coste de procesar dos imágenes de 640 × 480 en el backbone SmolVLM2.
- GPU recomendadas: no disponible; por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100/H100 para despliegues de laboratorio.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: librería `lerobot` con el adaptador de política de un brazo del proyecto; carga offline mediante `cfg.vlm_model_name` y `cfg.load_vlm_weights = False`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son orientadas a LLM de texto y no aplican a este formato de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hammington/smolvla-stack-v4-real-015560 | 450.046.176 | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas, 0 likes) |
| lerobot/smolvla_base | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Hugging Face (modelo base citado) |
| SmolVLM2-500M-Video-Instruct | ~500M (backbone) | no disponible | no disponible | no disponible | Hugging Face (backbone citado) |

Los dos modelos de la tabla no son alternativas equivalentes: `lerobot/smolvla_base` es el modelo base del que deriva este checkpoint y SmolVLM2-500M-Video-Instruct es el backbone de visión-lenguaje incluido en el repositorio. No se dispone de datos de benchmarks ni de licencias para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Tarea única: la política está entrenada exclusivamente para la instrucción "stack the red cube on the green cube" sobre el brazo derecho de un SO-101; no se documenta generalización a otras instrucciones, objetos o brazos.
- Sin evaluación en hardware: la model card no reclama ningún resultado de evaluación en hardware para esta instantánea, por lo que el rendimiento real es desconocido.
- Licencia no disponible: no se especifica licencia en el repositorio, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: solo se documenta la instrucción en inglés; no hay información sobre soporte multilingüe.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgos ni de alucinación; al ser una política de imitación entrenada con 500 episodios simulados y demostraciones reales limitadas, es esperable una degradación fuera de la distribución de entrenamiento.
- Formato específico de LeRobot: el checkpoint requiere el adaptador de política de un brazo del proyecto y la convención articular del SO-101; no es directamente usable como modelo de texto con herramientas estándar de LLM.
- Exportación parcial: se excluyen estados de optimizador y RNG, por lo que no es posible reanudar el entrenamiento exactamente desde este punto, solo reinicializar nuevos ajustes finos.
- Repositorio de autor individual con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hammington/smolvla-stack-v4-real-015560
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Backbone citado: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct/tree/4cde9d208e19519c36917aa170fffc7e381aa0ad
- Dataset simulado: https://huggingface.co/datasets/Hammington/eai_sim_stack_v4_500
- Dataset real: https://huggingface.co/datasets/Hammington/eai_real_stack
