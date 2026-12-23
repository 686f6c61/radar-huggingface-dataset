# Idontknowmaxime/act_so101_brick_50demos

## Resumen

ACT-50 es una política de imitación basada en la arquitectura ACT (Action Chunking with Transformers, arXiv:2304.13705) entrenada para controlar un brazo robótico SO-101 en la tarea de coger un ladrillo de juguete y depositarlo en un cuenco. El modelo lo publica el usuario Idontknowmaxime en Hugging Face, dentro del ecosistema LeRobot, y se distribuye con licencia Apache 2.0. No es un modelo de lenguaje: es un modelo de robótica que consume dos imágenes RGB de cámara (vista superior y vista lateral, 480 × 640) y el estado articular de 6 grados de libertad, y produce un plan de 100 acciones futuras a 30 Hz.

El entrenamiento se realizó con 50 demostraciones teleoperadas (27.127 fotogramas a 30 fps) y una sola ejecución en una GPU H100 alquilada durante 92 minutos. En la evaluación real sobre 20 posiciones no vistas, el modelo logró 15 aciertos de 20 (75 %, intervalo de Wilson del 95 %: 53-89 %), con un tiempo mediano de éxito de 32,2 s. Su relevancia radica en que demuestra un flujo completo y reproducible de imitación robótica de bajo coste (menos de 10 dólares de cómputo) sobre hardware accesible, aunque con una generalización muy limitada fuera de su configuración exacta.

El propio autor advierte de que ACT-50 es la primera de dos políticas y recomienda usar ACT-70 (19/20 aciertos) si solo se quiere la mejor. La diferencia entre ambas no es estadísticamente significativa con 20 ensayos cada una (prueba exacta de McNemar, p = 0,22).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con backbone visual ResNet-18 preentrenado en ImageNet |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de dos imágenes 480 × 640 y estado de 6 articulaciones; horizonte de predicción de 100 acciones (3,3 s a 30 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada ni salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT-50 implementa la arquitectura ACT descrita en arXiv:2304.13705: un transformer que, a partir de las observaciones visuales de dos cámaras y del estado articular, predice un chunk de 100 acciones futuras para los 6 grados de libertad del brazo SO-101 (shoulder pan, shoulder lift, elbow flex, wrist flex, wrist roll en grados, y gripper de 0 a 100). El backbone visual es una ResNet-18 con pesos de ImageNet. El modelo predice acciones a 30 Hz, lo que equivale a un horizonte de 3,3 segundos por plan.

El entrenamiento usó 50 demostraciones teleoperadas (27.127 fotogramas a 30 fps) en las que el ladrillo mantiene siempre la misma orientación y solo cambia su posición. Se ejecutaron 30.000 pasos con tamaño de lote 64, tasa de aprendizaje 3e-5 y aumento de datos únicamente de color, en una H100 alquilada durante 92 minutos (coste aproximado de 9 dólares). La configuración completa está en `train_config.json` del repositorio y los datos de entrenamiento no son públicos. No se menciona uso de RLHF, DPO ni decodificación especulativa; es un modelo de imitación supervisada puro.

## Capacidades

- Control robótico de manipulación: coger un ladrillo de juguete y dejarlo en un cuenco con un brazo SO-101.
- Entrada multimodal de percepción: dos cámaras RGB (superior y lateral, 480 × 640, valores normalizados de 0 a 1) más el estado de 6 articulaciones.
- Predicción de chunks de acciones: 100 objetivos futuros para los 6 grados de libertad a 30 Hz.
- Ejecución en bucle cerrado con replanificación: en las pruebas del autor se replanificaba cada 50 acciones y se mezclaba cada nuevo plan con el anterior.
- Inferencia en CUDA, MPS o CPU mediante la librería LeRobot 0.7.1.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües, ni visión generalista, ni modo de pensamiento: es una política de control, no un modelo generativo de texto.

## Casos de uso

- Automatización de una celda de pick-and-place de laboratorio: el modelo puede ejecutar la secuencia de coger un objeto y soltarlo en un contenedor fijo a partir de dos cámaras y la lectura de articulaciones, siempre que el objeto, la iluminación y la calibración coincidan con las del entrenamiento.
- Prototipado rápido de políticas de imitación: sirve como referencia reproducible para validar un pipeline LeRobot completo (grabación de demostraciones, entrenamiento ACT, evaluación real) con un coste de cómputo inferior a 10 dólares.
- Base para comparativas de datos de entrenamiento: al existir ACT-70 con 20 demostraciones adicionales, ACT-50 permite estudiar el efecto del número y la diversidad de demostraciones en la tasa de éxito (75 % frente a 95 %).
- Investigación en recuperación de fallos: los 5 fallos de ACT-50 se deben a que el agarre inicial falla y el ladrillo gira; el modelo es un caso de estudio útil para diseñar estrategias de recuperación o aumento de datos con objetos girados.
- Docencia y formación en robótica de imitación: el repositorio incluye código de inferencia mínimo con `ACTPolicy` y `make_pre_post_processors`, adecuado para explicar cómo se integra una política ACT en LeRobot.
- Evaluación de infraestructura de inferencia robótica: con 51,7 millones de parámetros y un repositorio de 0,2 GB, es un modelo ligero para medir latencia de planificación en CUDA, MPS o CPU antes de escalar a políticas mayores.
- Banco de pruebas de salvaguardas de control: el autor señala que las protecciones de rango articular, velocidad, parada por retraso y sobrecalentamiento no están en el repositorio, por lo que ACT-50 puede usarse para probar capas de seguridad externas antes de desplegar políticas más capaces.

## Benchmarks y rendimiento

| Metrica | ACT-50 | ACT-70 |
|---|---:|---:|
| Éxito | 15/20 (75 %) | 19/20 (95 %) |
| Intervalo del 95 % (Wilson) | 53-89 % | 76-99 % |
| Éxito en el primer agarre | 15/20 | 17/20 |
| Recuperación tras agarre fallido | 0/5 | 2/3 |
| Tiempo mediano de éxito | 32,2 s | 28,3 s |

Condiciones de la evaluación: 20 posiciones fijadas de antemano y ausentes de las demostraciones, con reglas de puntuación predefinidas; un ensayo se considera exitoso si el ladrillo está en el cuenco en menos de 60 s sin ayuda. Un ensayo de ACT-50, detenido por una lectura falsa de temperatura antes de cualquier contacto, se repitió. La diferencia entre ACT-50 y ACT-70 no es significativa con 20 ensayos por política (prueba exacta de McNemar, p = 0,22). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors (repositorio de 0,2 GB), la huella en memoria es pequeña y cabe holgadamente en GPU de consumo, aunque el dato exacto no se publica.
- GPU recomendadas: el autor probó entrenamiento en una H100; para inferencia el código soporta `cuda`, `mps` y `cpu`, por lo que no se exige una GPU de datacenter.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM; no se especifica el mínimo.
- Opciones de despliegue: librería LeRobot 0.7.1 con `ACTPolicy.from_pretrained` y `make_pre_post_processors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible; el autor indica que en sus pruebas el brazo se movía a la mitad de la velocidad de las demostraciones y que el controlador limitaba rango y velocidad articular.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT-50 (este) | 51.668.614 | 100 acciones a 30 Hz (3,3 s) | 15/20 (75 %) en 20 posiciones fijas | Apache 2.0 | Hugging Face, LeRobot |
| ACT-70 (Idontknowmaxime) | no disponible | 100 acciones a 30 Hz (3,3 s) | 19/20 (95 %) en las mismas 20 posiciones | Apache 2.0 | Hugging Face, LeRobot |
| Otras políticas ACT para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable en la información disponible es ACT-70 del mismo autor, que añade 20 demostraciones de ladrillos girados y mejora la recuperación tras agarre fallido (2/3 frente a 0/5). No se han identificado en la información proporcionada otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Generalización muy limitada: el modelo aprendió un ladrillo, una posición de cuenco, una iluminación, y las posiciones y calibración de las cámaras de un brazo concreto; probablemente no funcione en otra configuración tal cual.
- Las posiciones de prueba caen dentro del área cubierta por las demostraciones (aproximadamente 10 × 9 cm) y el ladrillo siempre partió en la orientación habitual.
- Sesgos de datos: no hay demostraciones de ladrillos girados, lo que explica que los 5 fallos de ACT-50 empezaran con un agarre fallido que giraba el ladrillo y que la recuperación fuera 0/5.
- Riesgo de fallo silencioso: el modelo no detecta errores ni estados anómalos; el autor recomienda añadir protecciones propias (límites de rango y velocidad articular, parada por retraso o sobrecalentamiento) y permanecer junto al interruptor de corriente.
- Caveats metodológicos: una sola ejecución de entrenamiento y una sola serie de ensayos por política; el operador puntuó los ensayos y conocía qué política se estaba ejecutando; ACT-70 mezcla ladrillos girados y 20 demostraciones extra, sin separar ambos efectos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento.
- Los datos de entrenamiento no son públicos, lo que impide reproducir el entrenamiento exacto.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling, agentes ni multilingüismo, y no debe evaluarse con benchmarks de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/Idontknowmaxime/act_so101_brick_50demos
- Política ACT-70 del mismo autor: https://huggingface.co/Idontknowmaxime/act_so101_brick_70demos
- Paper de ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Librería LeRobot: no disponible en la información proporcionada
