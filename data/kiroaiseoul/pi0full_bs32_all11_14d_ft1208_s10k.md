# kiroaiseoul/pi0full_bs32_all11_14D_ft1208_s10k

## Resumen

pi0full_bs32_all11_14D_ft1208_s10k es un checkpoint de ajuste fino completo del modelo pi0 (Physical Intelligence), una política visomotora para control robótico entrenada con la librería LeRobot de Hugging Face. El modelo parte de un ajuste fino previo del mismo autor y se ha reentrenado con una mezcla de datos que incorpora episodios de recuperación de errores, con el objetivo de mejorar la robustez ante fallos en tareas de manipulación.

El checkpoint corresponde al paso 10.000 de un entrenamiento con batch 32 en precisión bf16 sobre una única GPU NVIDIA H100 de 80 GB. El conjunto de datos empleado, all11_new_recovery_mix_14D_1208, contiene 3.325 episodios y 1.197.257 fotogramas, con un 17 % de fotogramas dedicados a recuperación de errores, lo que indica un enfoque explícito en la tolerancia a fallos durante la ejecución.

Con 3.501.372.176 parámetros y un tamaño de repositorio de 7 GB en formato safetensors, se trata de un modelo de robótica de gran tamaño que requiere hardware de datacenter para inferencia. Su relevancia radica en que documenta una receta concreta de mezcla de datos y ajuste fino para políticas pi0 orientadas a manipulación con recuperación, un área de interés creciente en robótica de aprendizaje por imitación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0 (política visomotora basada en transformer, según la familia pi0 de Physical Intelligence) |
| Parametros totales | 3.501.372.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (modelo de robótica, no orientado a lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia pi0, una política visomotora que combina un backbone de visión y lenguaje con un cabezal de acciones para generar comandos de control robótico a partir de observaciones e instrucciones. El autor no detalla la arquitectura interna en la model card; la información disponible se limita a la librería de entrenamiento (LeRobot), el pipeline de robótica y el tamaño del checkpoint.

El entrenamiento consistió en un ajuste fino completo (no LoRA) con batch 32, precisión bf16, tasa de aprendizaje 2.5e-5 y semilla 1000, durante 10.000 pasos sobre una H100 de 80 GB. Se inició como warm start desde el checkpoint pi0full_bs32_all11_14D_ft1101_s10k (paso 10.000, revisión 1f56b0f). El dataset all11_new_recovery_mix_14D_1208 usa 3.325 de 5.877 episodios (1.197.257 fotogramas) e incorpora 56 nuevos episodios de recuperación replicados ×12 (17 % de los fotogramas), episodios antiguos de recuperación ×3, tareas task07_open_refrigerator_new y task11_place_beaker_on_the_shelf_1028 ×4, datos antiguos de la etapa 7 al 1/3 y demos antiguas de las etapas 2 y 4 al 7,5 % de los fotogramas. Las estadísticas de normalización coinciden con all11_recovery_merged_14D_2094data.

## Capacidades

- Control robótico visomotor: genera acciones a partir de observaciones visuales e instrucciones de tarea, dentro del pipeline de robótica de LeRobot.
- Manipulación con recuperación de errores: el entrenamiento incluye un 17 % de fotogramas de episodios de recuperación, orientado a corregir fallos durante la ejecución.
- Ejecución de tareas de manipulación específicas: apertura de nevera (task07_open_refrigerator_new) y colocación de vaso en estante (task11_place_beaker_on_the_shelf_1028), entre otras del conjunto all11.
- Ajuste fino completo sobre pi0: hereda las capacidades del modelo base pi0 y del checkpoint intermedio ft1101.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de lenguaje; el modelo es una política de control.
- Capacidades multilingües: no disponible; no es un modelo de lenguaje.
- Capacidades especiales: no disponible.

## Casos de uso

- Manipulación robótica en laboratorio: usar el checkpoint como política de control en un brazo robótico para ejecutar tareas del conjunto all11, aprovechando el ajuste fino sobre episodios concretos y las estadísticas de normalización documentadas.
- Recuperación de errores en producción: desplegar el modelo en escenarios donde el robot debe corregir agarres fallidos o trayectorias desviadas, gracias al 17 % de fotogramas de recuperación incluidos en el entrenamiento.
- Investigación en aprendizaje por imitación: servir como punto de partida (warm start) para nuevos ajustes finos, ya que el autor documenta la cadena de checkpoints y la mezcla de datos empleada.
- Evaluación de recetas de mezcla de datos: comparar este checkpoint con ft1101 para medir el efecto de añadir episodios de recuperación y réplicas de tareas específicas.
- Automatización de tareas de cocina o almacén: aplicar el modelo a la apertura de neveras y colocación de objetos en estantes, tareas explícitamente representadas en el dataset.
- Reproducibilidad de experimentos: replicar el entrenamiento con los hiperparámetros publicados (batch 32, lr 2.5e-5, semilla 1000, 10k pasos) en una H100 para validar resultados.
- Base para políticas multi-tarea: extender el modelo a nuevas tareas manteniendo las estadísticas de normalización de all11_recovery_merged_14D_2094data.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.501.372.176 parámetros en bf16, los pesos ocupan aproximadamente 7 GB, por lo que se necesita margen adicional para activaciones y observaciones visuales.
- GPU recomendadas: el autor entrenó en 1× NVIDIA H100 80GB HBM3; para inferencia se recomienda al menos una GPU de datacenter (A100 40/80 GB, H100) para operar con holgura.
- ¿Cabe en GPU de consumo? No disponible con certeza; los pesos en bf16 (unos 7 GB) podrían caber en GPUs de consumo con 16 GB o más, pero las activaciones y el pipeline de robótica pueden requerir más memoria.
- Opciones de despliegue: librería LeRobot (formato nativo del checkpoint); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pi0full_bs32_all11_14D_ft1208_s10k | 3.501.372.176 | no disponible | no disponible | Hugging Face (kiroaiseoul) |
| pi0full_bs32_all11_14D_ft1101_s10k (checkpoint padre) | no disponible | no disponible | no disponible | Hugging Face (kiroaiseoul) |
| pi0 base (Physical Intelligence) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo de robótica entrenado con un dataset concreto, su comportamiento está sesgado hacia las tareas y entornos de all11_new_recovery_mix_14D_1208.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero el modelo puede generar acciones incorrectas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no disponible; no es un modelo de lenguaje y no se documentan capacidades multilingües.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de un despliegue en producción.
- Caveats para producción: el checkpoint tiene 0 descargas y 0 likes, sin validación externa; el autor no publica métricas de éxito en tareas ni evaluaciones de seguridad; el entrenamiento se realizó en una sola GPU, lo que limita la escala de validación; la fecha de creación (2026-12-08) y las referencias a revisiones concretas deben verificarse antes de confiar en la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/kiroaiseoul/pi0full_bs32_all11_14D_ft1208_s10k
- Checkpoint padre: https://huggingface.co/kiroaiseoul/pi0full_bs32_all11_14D_ft1101_s10k
- Dataset: https://huggingface.co/datasets/kiroaiseoul/all11_new_recovery_mix_14D_1208
- Librería LeRobot: https://github.com/huggingface/lerobot
- Physical Intelligence (pi0): no disponible en la informacion proporcionada.
