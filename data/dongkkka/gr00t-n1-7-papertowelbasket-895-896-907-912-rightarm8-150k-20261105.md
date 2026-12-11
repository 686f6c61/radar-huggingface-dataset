# Dongkkka/GR00T-N1.7-PaperTowelBasket-895-896-907-912-RightArm8-150k-20261105

## Resumen

GR00T-N1.7-PaperTowelBasket-895-896-907-912-RightArm8-150k-20261105 es un ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario Dongkkka en Hugging Face. El modelo está especializado en una tarea de manipulación muy concreta: extraer un rollo de papel de una cesta con el brazo derecho de un robot. No se trata de un modelo de lenguaje general, sino de un modelo de política visomotora (vision-language-action, VLA) que transforma observaciones visuales y una instrucción en comandos de articulaciones.

El modelo hereda la arquitectura del GR00T N1.7-3B de NVIDIA, un transformer multimodal con aproximadamente 3.000 millones de parámetros que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones. El ajuste se ha realizado sobre cuatro tareas concretas (000895, 000896, 000907 y 000912) con tres cámaras (cabeza izquierda, muñeca izquierda y muñeca derecha) y un subconjunto de articulaciones limitado al brazo derecho más la pinza.

Su relevancia es acotada pero representativa: ilustra el flujo de trabajo de especialización de modelos fundacionales de robótica mediante LeRobot y el ecosistema de NVIDIA, con checkpoints reanudables, contratos de inferencia y trazabilidad de reproducibilidad. El entrenamiento seguía en curso en el momento de la publicación (objetivo de 210.000 pasos de optimizador, con el mejor checkpoint de validación en el paso 90.000). No se ha establecido ningún rendimiento en robot real ni preparación para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal visomotora (VLA), base NVIDIA GR00T-N1.7-3B |
| Parametros totales | Aproximadamente 3.000 millones (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento son en inglés, según la model card) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica de tipo vision-language-action. La arquitectura combina percepción visual multicámara con una instrucción en lenguaje natural para producir secuencias de acciones sobre articulaciones del robot. El ajuste fino se ha realizado con el ecosistema LeRobot y el formato de datos de robótica asociado.

El entrenamiento se ejecutó sobre las tareas 000895, 000896, 000907 y 000912, con una instrucción por grabación completa. Se emplean tres cámaras (cam_left_head, cam_left_wrist, cam_right_wrist) y se controlan únicamente las articulaciones del brazo derecho (7 articulaciones) más la pinza; el brazo izquierdo, la cabeza, el elevador y la base permanecen fijos. Los objetivos son posiciones absolutas, con un chunk de salida de 24 pasos a 15 Hz. El proceso alcanzó 150.000 pasos de optimizador y se reanudó con un aumento suave del learning rate (acción 1e-6, visión 1e-7) durante 1.000 pasos, con decaimiento hasta cero en el paso 210.000. Los checkpoints reanudables se publican en los pasos 30k, 60k, 90k, 120k, 150k, 180k y 210k, e incluyen estado del optimizador, planificador, RNG, procesador, normalización, mapeo de embodiment y sumas de verificación. El mejor checkpoint de validación fija fue el paso 90.000.

## Capacidades

- Manipulación robótica de una sola tarea: extracción de un rollo de papel de una cesta con el brazo derecho.
- Percepción visual multicámara (tres vistas: cabeza izquierda, muñeca izquierda y muñeca derecha).
- Generación de trayectorias de articulaciones en posiciones absolutas con chunk de 24 pasos a 15 Hz.
- Condicionamiento por instrucción en lenguaje natural (una instrucción por grabación).
- Control de 7 articulaciones del brazo derecho más la pinza.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingües declaradas ni de modo de razonamiento explícito.
- No incluye visión general, audio ni otras modalidades más allá de la percepción visual para control motor.

## Casos de uso

- Investigación en aprendizaje por imitación: servir como referencia reproducible de ajuste fino de un modelo fundacional de robótica sobre un conjunto reducido de tareas, con checkpoints intermedios y contratos de inferencia documentados.
- Evaluación de políticas visomotoras en simulación: el modelo puede cargarse en pipelines de evaluación con LeRobot para medir la tasa de éxito en la tarea de extracción del rollo de papel antes de transferir a hardware.
- Reproducción de experimentos: los checkpoints reanudables con estado de optimizador, RNG y sumas de verificación permiten replicar el entrenamiento y comparar curvas de aprendizaje en el paso 90.000 frente a otros.
- Estudio de currículos de aprendizaje: la reanudación con aumento y decaimiento suave del learning rate a partir del paso 150.000 ofrece un caso concreto para analizar estrategias de ajuste fino en modelos VLA.
- Base para nuevos ajustes: al estar construido sobre GR00T-N1.7-3B, puede servir como punto de partida para especializaciones en tareas similares de manipulación con un solo brazo.
- Docencia y formación: ejemplo práctico de flujo completo (datos, entrenamiento, validación, publicación de checkpoints) en robótica con modelos fundacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ha establecido rendimiento en robot real ni preparación para despliegue, y que el mejor checkpoint de validación fija es el paso 90.000, sin cifras de éxito asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 119,6 GB, lo que sugiere pesos en precisión completa o múltiples checkpoints; una estimación razonable para un modelo de 3.000 millones de parámetros en fp16 sería de unos 6-8 GB solo para pesos, más memoria para el codificador visual y buffers de inferencia, pero no se confirma en la documentación.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, cabría esperar GPUs de centro de datos (A100, H100) para entrenamiento y GPUs de consumo de gama alta (RTX 4090, 3090) para inferencia, pero no se especifica.
- ¿Cabe en GPU de consumo? No confirmado. Un modelo de 3.000 millones de parámetros en fp16 podría caber en GPUs con 12-16 GB de VRAM, pero el pipeline completo de robótica (tres cámaras, procesador, normalización) puede requerir más memoria.
- Opciones de despliegue: transformers (librería declarada), LeRobot y el ecosistema GR00T de NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para modelos de política robótica.
- Latencia y throughput: no disponibles. El chunk de salida es de 24 pasos a 15 Hz, lo que implica una frecuencia de control de 15 Hz, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-PaperTowelBasket (este modelo) | ~3.000 M | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |
| NVIDIA GR00T-N1.7-3B (base) | ~3.000 M | no disponible | no disponible en esta ficha | NVIDIA Open Model License | Hugging Face (nvidia) |
| Otros ajustes de GR00T N1.7 | ~3.000 M | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (varios autores) |

La comparación con alternativas de la misma categoría (políticas visomotoras especializadas) no está disponible en la información proporcionada. El modelo base es el referente directo y la única comparación documentada.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo ha sido entrenado para una tarea concreta (extraer un rollo de papel de una cesta) y no generaliza a otras tareas de manipulación.
- Entrenamiento incompleto: en el momento de la publicación, el entrenamiento seguía en curso con objetivo de 210.000 pasos; el mejor checkpoint de validación era el 90.000, no el final.
- Sin validación en robot real: la model card declara explícitamente que no se ha establecido rendimiento en robot físico ni preparación para despliegue.
- Datos no publicados: las demostraciones originales no se publican, lo que limita la reproducibilidad completa y la auditoría del conjunto de entrenamiento.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre un conjunto reducido de grabaciones, el modelo puede sobreajustarse a las condiciones de iluminación, posiciones y objetos de esas grabaciones.
- Riesgo de alucinación motora: como política visomotora, puede generar trayectorias no válidas o inseguras fuera de la distribución de entrenamiento; requiere supervisión y límites de seguridad en hardware.
- Restricciones de licencia: la NVIDIA Open Model License impone condiciones para uso comercial y redistribución; es necesario revisar el acuerdo completo antes de cualquier despliegue productivo.
- Limitaciones de idioma: no se declaran idiomas soportados; las instrucciones de entrenamiento están en inglés.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dongkkka/GR00T-N1.7-PaperTowelBasket-895-896-907-912-RightArm8-150k-20261105
- Modelo base NVIDIA GR00T-N1.7-3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- LeRobot (ecosistema de robótica): https://github.com/huggingface/lerobot
- NVIDIA GR00T (repositorio oficial): no disponible en la información proporcionada.
