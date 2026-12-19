# Choiszt/Context-for-VLA-Planner-9B

## Resumen

Context-for-VLA-Planner-9B es un modelo de planificación para robótica desarrollado por Choiszt (Shuai Liu y colaboradores) como parte del trabajo "What Should a Planner Tell an Action Model?". Se trata de un fine-tuning supervisado de Qwen/Qwen3.5-9B que actúa como "planner": recibe la instrucción de la tarea y una mosaic de las vistas de cámara del robot, y genera una descripción estructurada en texto de lo que el robot ha visto y lo que debe hacer a continuación. Un modelo de visión-lenguaje-acción (VLA) separado, como π₀.₅ o GR00T, lee ese texto para predecir las acciones motoras.

El modelo tiene 9.409.813.744 parámetros y un tamaño de repositorio de 18,8 GB en formato safetensors. Su relevancia radica en que propone una interfaz textual estructurada como puente entre el razonamiento del planner y la política de acción, con campos como subgoal, progress, memory o displacement que se adaptan a distintos entornos de manipulación simulada (LIBERO, RoboMME, RoboCasa365). El modelo no tiene acceso a estado numérico del simulador ni a acciones; toda su información proviene de imágenes y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tuning de Qwen/Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache License 2.0 (heredada de Qwen3.5-9B; la model card indica que la licencia original se incluye en LICENSE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ha fine-tuneado durante una época sobre 34.338 puntos de llamada balanceados entre los entornos LIBERO, RoboMME y RoboCasa365. Cada punto se escribió en dos formatos (texto estructurado y variante de código). Los objetivos eran textos auditados generados por reglas. Se congeló el codificador de visión y se actualizaron el resto de parámetros con un batch efectivo de 32, learning rate máximo de 1e-5, 5% de warmup y decaimiento coseno. Se seleccionó el checkpoint con menor pérdida de validación.

La entrada del planner consiste en la instrucción de la tarea y una mosaic de las vistas de cámara (vista frontal arriba, vista de muñeca abajo). En llamadas posteriores se incluye también la mosaic anterior y el texto generado previamente por el planner. La salida es una frase de tarea seguida de campos relevantes: RoboMME tiene nueve campos posibles, RoboCasa365 ocho, y LIBERO usa scene, progress y holding. El paper emplea decodificación greedy y genera unos 400 tokens por bloque. El planner se ejecuta cada dos chunks de acción en LIBERO, cada seis en RoboCasa365 y cada diez pasos de control en RoboMME.

Una innovación destacable es el mecanismo de contexto autoregresivo entre llamadas: durante entrenamiento el texto previo provenía de la referencia, pero en despliegue el planner lee su propia salida anterior, por lo que un error puede propagarse a llamadas posteriores.

## Capacidades

- Generación de texto estructurado con campos específicos de tarea (subgoal, next, motion, displacement, progress, memory, status, layout, robot).
- Razonamiento visual sobre mosaics de cámaras (vista frontal y vista de muñeca).
- Planificación multi-paso con contexto autoregresivo entre llamadas (mantiene memoria textual de la llamada anterior).
- Soporte de dos formatos de salida: texto estructurado y variante de código (mediante el sufijo "Please output code format.").
- Condicionamiento por instrucción de tarea en lenguaje natural.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).
- No soporta tool calling ni function calling según la información disponible.
- No dispone de modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Planificación de manipulación robótica simulada: el modelo genera descripciones estructuradas que una política VLA (π₀.₅ o GR00T) consume para predecir acciones motoras. Es adecuado porque su salida está específicamente entrenada para los formatos que esas políticas esperan.
- Evaluación de entornos LIBERO, RoboMME y RoboCasa365: se usa como planner en pipelines de benchmark de manipulación simulada, con la ventaja de que los campos de salida se adaptan a cada entorno.
- Investigación en condicionamiento de contexto para VLA: permite estudiar cómo distintos formatos de texto (estructurado vs. código) afectan al rendimiento de la política de acción.
- Generación de memoria textual de tareas: el campo memory permite mantener un resumen del estado de la tarea entre llamadas, útil en episodios largos donde el robot debe recordar objetos manipulados.
- Análisis de propagación de errores en planners autoregresivos: al leer su propia salida anterior, sirve para estudiar cómo se acumulan errores en planificación de múltiples pasos.
- Prototipado de interfaces texto-acción en robótica: investigadores pueden sustituir planners basados en reglas por este modelo para comparar calidad de contexto generado.
- Generación de subgoals y progreso en tareas de manipulación: los campos subgoal y progress (con 76% y 92% de coincidencia exacta con la referencia en RoboMME) permiten monitorizar el avance de una tarea.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Closed loop RoboMME (π₀.₅ + planner 9B) | 52,0% |
| Closed loop RoboMME (GR00T + planner 9B) | 25,1% |
| Baseline instruction-only 9B (π₀.₅) | 17,1% |
| Baseline instruction-only 9B (GR00T) | 9,7% |
| Políticas con ground-truth full context + planner 9B en test (π₀.₅) | 15,4% |
| Políticas con ground-truth full context + planner 9B en test (GR00T) | 1,4% |
| Offline replay: subgoal exact match (RoboMME, 1.175 llamadas) | 76% |
| Offline replay: progress exact match | 92% |
| Offline replay: memory exact match | 43% |
| Offline replay: displacement exact match (898 llamadas puntuadas) | 28% |
| Offline replay: object status exact match (980 llamadas) | 5% |
| Memory accuracy en 7 tareas RoboMME (excluyendo las 2 con video de reset) | 69% |

Los resultados de closed loop se obtuvieron en siete tareas RoboMME con 350 episodios emparejados por fila. Los resultados de offline replay son coincidencias exactas a nivel de campo con la redacción y valores de referencia, y no miden directamente el éxito de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 9.409.813.744 parámetros, en fp16 se requerirían aproximadamente 18,8 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU consumer: no disponible en la información proporcionada; por tamaño de pesos, una RTX 4090 (24 GB) podría alojar los pesos en fp16 pero con margen ajustado, y en cuantizaciones menores sería viable, aunque no se confirma en la información.
- Opciones de despliegue: transformers (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El paper indica decodificación greedy y unos 400 tokens por bloque, con frecuencia de llamada de cada 2 chunks (LIBERO), cada 6 (RoboCasa365) o cada 10 pasos de control (RoboMME).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Context-for-VLA-Planner-9B | 9.409.813.744 | no disponible | 52,0% (π₀.₅) y 25,1% (GR00T) en RoboMME closed loop | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen3.5-9B (base) | no disponible en la información | no disponible | no disponible | Apache 2.0 | Hugging Face |
| π₀.₅ (política VLA) | no disponible | no disponible | 52,0% con este planner | no disponible | no disponible |
| GR00T (política VLA) | no disponible | no disponible | 25,1% con este planner | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa detallada con planners alternativos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo genera descripciones de lo que el robot ha visto y debe hacer; en offline replay, displacement solo coincide con la referencia en 28% de las llamadas y object status en 5%, lo que indica baja fiabilidad en esos campos.
- Propagación de errores: durante despliegue el planner lee su propia salida anterior, por lo que un error puede arrastrarse a llamadas posteriores.
- Limitación de memoria: en nueve tareas RoboMME la referencia de memoria describe un video de reset que el planner nunca ve; excluyendo esas dos tareas, la precisión de memoria es del 69%.
- Limitación de idioma: solo inglés (en).
- Restricciones de licencia: la model card atribuye la licencia Apache 2.0 de Qwen3.5-9B y declara que el checkpoint contiene los cambios del fine-tuning supervisado. No se indican restricciones adicionales para uso comercial, pero el campo de licencia del Hub figura como "no disponible".
- Caveat para producción: los experimentos evalúan manipulación simulada y no establecen fiabilidad en un robot físico.
- El modelo no tiene acceso a estado numérico del simulador ni a acciones; toda su información proviene de imágenes y texto.
- El formato de salida debe coincidir con el que vio la política downstream durante entrenamiento.
- Las métricas de offline replay miden coincidencia con la redacción y valores de referencia, no éxito de tarea.

## Enlaces

- Hugging Face: https://huggingface.co/Choiszt/Context-for-VLA-Planner-9B
- Project overview (Space): https://huggingface.co/spaces/Choiszt/Context-for-VLA
- Paper: https://arxiv.org/abs/2612.23105
- Dataset de resultados: https://huggingface.co/datasets/Choiszt/Context-for-VLA-Results
- VLA training runs (W&B): https://wandb.ai/choiszt/context-for-vla-paper
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
