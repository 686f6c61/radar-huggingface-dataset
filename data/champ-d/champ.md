# CHAMP-D/CHAMP

## Resumen

CHAMP (Coordinated Humanoid Loco-Manipulation with Whole-Body Motion Priors) es un modelo de vision-language-action (VLA) orientado a robots humanoides, desarrollado por el equipo CHAMP-D y publicado en el repositorio de Hugging Face `CHAMP-D/CHAMP`. Su funcion es coordinar la locomocion, el alcance y el agarre de un robot Unitree G1: a partir de una imagen RGB egocentrica, una instruccion textual y el estado medido del robot, predice una secuencia de un segundo de latentes de movimiento de cuerpo completo junto con comandos para las manos.

El modelo sigue un esquema de dos componentes: un backbone VLM congelado basado en Qwen3-VL (4,34 GB) que procesa vision e instruccion, y un "action expert" especifico para cada configuracion de manos (2,39 GB), con variantes para Dex3 y Wuji Hand 2. La release completa ocupa 9,11 GB en formato safetensors y esta pensada para post-entrenamiento con demostraciones propias, no para inferencia directa sin el codigo oficial de entrenamiento.

Su relevancia radica en que aborda la loco-manipulacion de cuerpo completo en humanoides reales (Unitree G1) con un enfoque de priors de movimiento, una tarea donde la mayoria de los VLA se limitan a brazos fijos o manipulacion de escritorio. El modelo se distribuye bajo la libreria `champ` y el pipeline `robotics`, con documentacion y recetas de entrenamiento en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM backbone (Qwen3-VL congelado) + action expert con router, projection experts y action transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16/safetensors; el entrenamiento requiere GPU con soporte BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,11 GB (VLM 4,34 GB + 2,39 GB por action expert) |
| Entrada | imagen RGB egocentrica (480x640x3, uint8; Wuji acepta cache 320x240 Lanczos), instruccion textual, estado del robot |
| Salida | latentes de movimiento de cuerpo completo (64 coordenadas SONIC) + angulos articulares comandados de ambas manos |
| Frecuencia de datos | 30 Hz |
| Checkpoints | VLM en paso 250.000; action experts en paso 100.000 |

## Arquitectura y entrenamiento

CHAMP combina un backbone de vision-lenguaje congelado (Qwen3-VL, con su tokenizer, chat template y procesadores de vision) con un action expert entrenable que incluye un router, varios projection experts y un action transformer. El modelo consume una imagen RGB egocentrica, una instruccion de tarea y el estado medido del robot (43 dimensiones para Dex3, 69 para Wuji Hand 2, ordenadas como cuerpo G1, mano izquierda y mano derecha), y produce una secuencia de 30 pasos (un segundo a 30 Hz) de latentes de movimiento y comandos de mano. Las acciones tienen 78 dimensiones para Dex3 (64 coordenadas SONIC seguidas de los angulos comandados de ambas manos) y 104 para Wuji Hand 2.

El entrenamiento se estructura en dos fases: el VLM se mantiene congelado tras 250.000 pasos, mientras que los action experts se entrenan hasta 100.000 pasos. Las recetas publicas de post-entrenamiento indican 20.000 actualizaciones para Dex3 y 40.000 para Wuji Hand 2, con FlashAttention 2 por defecto en la receta de Wuji y PyTorch SDPA como alternativa. Los checkpoints publicados son puntos de partida para nuevas tareas, con optimizador nuevo y normalizacion especifica de tarea. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Prediccion de movimiento de cuerpo completo en humanoides: locomocion, alcance y agarre coordinados en un unico modelo.
- Control de manos diestras: soporte para Dex3 (43D de estado, 78D de accion) y Wuji Hand 2 (69D de estado, 104D de accion).
- Condicionamiento multimodal: imagen RGB egocentrica, instruccion en lenguaje natural y estado articular medido.
- Generacion de secuencias de accion a 30 Hz con horizonte de un segundo (30 pasos).
- Uso de geometria auxiliar: poses de muneca en marco de camara y movimiento de raiz en los 0,2 segundos previos (27 dimensiones).
- Capacidad de post-entrenamiento con demostraciones propias para adaptar el modelo a nuevas tareas.
- Soporte de reanudacion por configuracion de mano: un mismo VLM compartido y un action expert intercambiable.
- No se documentan capacidades de tool calling, agentes multi-paso, vision generalista ni audio; el modelo esta especializado en control robotico.

## Casos de uso

- Manipulacion de objetos en laboratorio con Unitree G1: el modelo permite entrenar politicas de agarre y alcance a partir de demostraciones teleoperadas, usando la imagen egocentrica y el estado articular para generar comandos de mano coordinados con el movimiento del cuerpo.
- Locomocion con carga o interaccion fisica: al predecir latentes de cuerpo completo (64 coordenadas SONIC) junto con las manos, es adecuado para tareas donde el robot debe caminar mientras sostiene o empuja un objeto.
- Investigacion en VLA para humanoides: sirve como base congelada de Qwen3-VL mas action expert para estudiar tecnicas de post-entrenamiento con pocas demostraciones (Dex3 requiere un minimo de seis episodios para un split 90/10 determinista).
- Prototipado de tareas nuevas con Wuji Hand 2: la receta de Wuji usa todos los episodios suministrados para entrenamiento y ajusta cotas de estado y accion, lo que facilita adaptarse a tareas con pocos datos.
- Benchmarking de priors de movimiento: el modelo permite comparar enfoques de loco-manipulacion sobre el mismo hardware (G1) y el mismo backbone VLM, aislando el efecto del action expert.
- Integracion en pipelines de robotica con Python 3.10 y PyTorch 2.7: el codigo oficial (`champ-prepare`, `champ-train`) permite preparar datos y lanzar post-entrenamiento en una o varias GPU con BF16.
- Recogida de datos a 30 Hz: el formato de episodio (rgb.npy, states.npy, action.npy, geometry.npy) encaja con pipelines de grabacion teleoperada existentes en laboratorios de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 9,11 GB en safetensors y una configuracion de mano requiere unos 6,72 GB de pesos (VLM 4,34 GB + action expert 2,39 GB), por lo que se necesita al menos esa cantidad mas overhead de activaciones y procesadores de vision.
- GPU recomendadas: no se especifican modelos concretos; el requisito documentado es una GPU NVIDIA con soporte BF16.
- Cabe en GPU de consumo: no confirmado; con 6,72 GB de pesos en BF16, una GPU de 12-16 GB podria alojar una configuracion de mano, pero no hay datos oficiales de consumo de VRAM en inferencia.
- Opciones de despliegue: el modelo no se distribuye para inferencia directa con vLLM, llama.cpp u Ollama; el flujo oficial es el codigo de entrenamiento `CHAMP-official` con `champ-prepare` y `champ-train`, usando PyTorch SDPA o FlashAttention 2.
- Latencia y throughput: no disponibles. La salida es una secuencia de 30 pasos a 30 Hz (un segundo de horizonte), pero no se publican tiempos de inferencia.
- Entorno: Linux, Python 3.10, PyTorch 2.7.0, torchvision 0.22.0 (CUDA 12.6) y `huggingface_hub==0.36.0`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas oficiales en la informacion proporcionada. Como referencia estructural, CHAMP se apoya en Qwen3-VL como backbone congelado, pero no se han publicado metricas que permitan compararlo con otros VLA para humanoides.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CHAMP (CHAMP-D) | no disponible | no disponible | no disponible | no disponible | Hugging Face + GitHub |
| Alternativas VLA para humanoides | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse con los autores antes de cualquier despliegue productivo.
- El modelo esta especializado en el robot Unitree G1 y en dos configuraciones de mano (Dex3 y Wuji Hand 2); no es un VLA generico para otros robots sin reentrenamiento.
- Los checkpoints publicados son puntos de partida para post-entrenamiento, no politicas listas para produccion: requieren demostraciones propias, optimizador nuevo y normalizacion especifica de tarea.
- Idioma: solo ingles en las instrucciones; no hay soporte multilingue documentado.
- El VLM backbone esta congelado, lo que limita la adaptacion del modelo a dominios visuales o instrucciones muy alejadas de las usadas en el entrenamiento original.
- Riesgo de alucinacion en la interpretacion de instrucciones y en la generacion de comandos de mano fuera de la distribucion de las demostraciones; no se documentan mecanismos de seguridad ni limites de par o fuerza.
- Requiere el codigo oficial `CHAMP-official` y un formato de episodio estricto (cuatro arrays NumPy alineados a 30 Hz con orden de canales especifico); errores en el formato o en las convenciones de pose invalidan el entrenamiento.
- Para Dex3 se exige un minimo de seis episodios para el split 90/10 determinista; con menos datos el flujo no esta garantizado.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad fisica en robots reales.

## Enlaces

- Hugging Face: https://huggingface.co/CHAMP-D/CHAMP
- Archivos del repositorio: https://huggingface.co/CHAMP-D/CHAMP/tree/main
- Paper: https://arxiv.org/abs/2611.30449
- Proyecto y demos: https://han-li-jun.github.io/CHAMP/
- GitHub: https://github.com/han-li-jun/CHAMP-official
- Guia de post-entrenamiento: https://github.com/han-li-jun/CHAMP-official/blob/main/docs/post-training.md
- Formato de episodios y convenciones de pose: https://github.com/han-li-jun/CHAMP-official/blob/main/docs/post-training.md#demonstrations
- Canales Dex3: https://github.com/han-li-jun/CHAMP-official/blob/main/src/champ/channels/dex3.json
- Canales Wuji Hand 2: https://github.com/han-li-jun/CHAMP-official/blob/main/src/champ/channels/wuji.json
- Guia de instalacion: https://github.com/han-li-jun/CHAMP-official#installation
