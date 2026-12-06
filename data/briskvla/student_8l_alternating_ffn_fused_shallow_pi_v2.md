# briskVLA/student_8L_alternating_ffn_fused_shallow_pi_v2

## Resumen

BriskVLA student_8L_alternating_ffn_fused_shallow_pi_v2 es un checkpoint de destilación del modelo de robótica SmolVLA, concretamente una versión reducida en profundidad del "action expert" de lerobot/smolvla_libero. Lo desarrolla el usuario briskVLA (autor vinculado a Carnegie Mellon University, según la URL del run de W&B) y está pensado para ejecutar políticas visuomotoras en el benchmark LIBERO con un coste computacional menor que el modelo profesor. El modelo tiene 436.313.056 parámetros totales según los pesos en safetensors y ocupa 0,9 GB en el repositorio.

Se trata de un modelo de tipo vision-language-action (VLA) orientado a robótica, no a generación de texto libre. Su función es producir acciones motoras (chunks de velocidad) a partir de observaciones visuales e instrucciones, y su relevancia radica en que demuestra una técnica de compresión por destilación de profundidad: se conservan solo 8 capas del expert original (índices [0, 3, 4, 7, 8, 11, 12, 15]), se fusionan las FFN y se mantiene un layout alternado. El resultado es un "role-student" que puede seguir destilándose (por ejemplo, de 8L a 4L) para despliegues aún más ligeros.

La información pública disponible es escasa: no hay licencia declarada, no se especifican idiomas ni resultados de benchmarks en la model card, y el repositorio no registra descargas ni likes en el momento de la consulta. Aun así, la model card aporta datos concretos de entrenamiento (pasos, batch, pesos de pérdida, métricas de validación) que permiten caracterizar técnicamente el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) con action expert reducido en profundidad; layout alternado y FFN fusionadas |
| Parametros totales | 436.313.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Rol | student |
| Modelo profesor | lerobot/smolvla_libero (commit a24f1f380461) |
| Capas del expert | 8L, índices [0, 3, 4, 7, 8, 11, 12, 15] |
| Ancho de FFN del expert | 4096 |
| Parametros del expert | 84,51 M |
| Pasos de entrenamiento / batch | 5000 pasos, batch 8 |
| Pesos de perdida | velocity=1.0, hidden=0.1, output=0.0, gt=1.0 |
| Mapa de capas ocultas | same_depth |
| Mejor val chunk_mse_teacher | 0,1572 (paso 4500) |
| Val chunk_mse_gt en el mejor paso | 0,2055 |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un checkpoint "student" obtenido por destilación del action expert de SmolVLA. La arquitectura base es la de SmolVLA (un VLA de la familia LeRobot que combina un backbone visión-lenguaje con un experto de acciones), pero aquí el experto se ha reducido a 8 capas seleccionadas del profesor mediante el índice [0, 3, 4, 7, 8, 11, 12, 15], con un layout canónico "alternating" y FFN fusionadas de ancho 4096. El experto resultante tiene 84,51 M de parámetros, mientras que el total del checkpoint asciende a 436.313.056 parámetros, lo que incluye el resto de componentes del pipeline VLA.

El entrenamiento de destilación se realizó durante 5000 pasos con batch de 8, usando una combinación de pérdidas con pesos velocity=1.0, hidden=0.1, output=0.0 y gt=1.0, y un mapa de capas ocultas "same_depth". La mejor métrica de validación fue chunk_mse_teacher = 0,1572 en el paso 4500, con chunk_mse_gt = 0,2055 en ese mismo punto. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF/DPO (no aplica en este tipo de modelo robótico). La innovación técnica destacable es precisamente el esquema de compresión: reducción de profundidad por selección de capas, fusión de FFN y posibilidad de seguir destilando (por ejemplo, de 8L a 4L con group=2 y keep alternate).

## Capacidades

- Generación de acciones motoras (chunks de velocidad) para control robótico a partir de observaciones visuales e instrucciones.
- Ejecución de políticas visuomotoras en el benchmark LIBERO, con evaluación a K=10 y K=1 según los scripts de la model card.
- Destilación adicional: puede usarse como fuente para construir students más pequeños (por ejemplo, 8L a 4L) mediante build_student.py.
- Medición de latencia de inferencia mediante el script latency.py incluido en las instrucciones.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo; el modelo está especializado en robótica.
- No se documenta soporte de visión general más allá del uso propio del pipeline VLA para la política.

## Casos de uso

- Evaluación de políticas en LIBERO: el modelo puede ejecutarse con los scripts run_eval.sh para medir tasas de éxito en tareas del benchmark, lo que permite comparar la versión student con el profesor y cuantificar la pérdida de rendimiento por la reducción de profundidad.
- Investigación en destilación de modelos VLA: sirve como punto de partida para experimentos de compresión adicional (8L a 4L) usando build_student.py, útil para estudiar el equilibrio entre tamaño y precisión en políticas robóticas.
- Despliegue en entornos con recursos limitados: al tener un experto de solo 84,51 M de parámetros, es adecuado para prototipos en hardware de borde donde el SmolVLA completo no cabría, siempre que se valide la pérdida de precisión.
- Medición de latencia en pipelines de robótica: con latency.py se puede caracterizar el coste de inferencia del student y decidir si cumple los requisitos de tiempo real de una aplicación concreta.
- Reproducción de experimentos: la model card enlaza el run de W&B (d544be60) y los comandos exactos, lo que facilita replicar el entrenamiento y la evaluación en un entorno LeRobot.
- Base para fine-tuning específico de tarea: al ser un checkpoint student, puede ajustarse con datos propios de un entorno concreto para adaptar la política a un robot o tarea distinta de LIBERO.
- Comparación de layouts y fusiones: al estar etiquetado como "alternating" y "ffn_fused", permite contrastar experimentalmente estas decisiones de diseño frente a otras variantes del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de validación del entrenamiento de destilación:

| Metrica | Valor |
|---|---|
| Best val chunk_mse_teacher | 0,1572 (paso 4500) |
| Val chunk_mse_gt en el mejor paso | 0,2055 |
| Pasos de entrenamiento | 5000 |
| Batch | 8 |

No se proporcionan tasas de éxito en LIBERO ni comparaciones numéricas con el profesor en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 436.313.056 parámetros y pesos en safetensors (0,9 GB en el repo), la inferencia en precisión completa requeriría del orden de 1,7 GB solo para pesos, más memoria para activaciones y el resto del pipeline VLA.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs de consumo como RTX 3090 o RTX 4090, aunque no se confirma oficialmente.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño de pesos, pero no hay confirmación en la model card.
- Opciones de despliegue: LeRobot (librería declarada), con scripts propios del proyecto briskVLA (run_eval.sh, latency.py, distill_student.py, build_student.py). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card incluye un script para medirla, pero no publica resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| briskVLA/student_8L_alternating_ffn_fused_shallow_pi_v2 | 436.313.056 (experto 84,51 M) | no disponible | val chunk_mse_teacher 0,1572 | no disponible | Hugging Face |
| lerobot/smolvla_libero (profesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes student de briskVLA (p. ej. 4L) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciadas en scripts) |

La comparación cuantitativa con el profesor no está disponible en la información proporcionada; solo se conoce la métrica de validación del student frente a las salidas del profesor.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin garantías legales hasta que el autor la especifique.
- Es un modelo especializado en robótica y en el benchmark LIBERO; no es adecuado para generación de texto, código ni tareas generales de lenguaje.
- No se documentan idiomas soportados; las instrucciones en lenguaje natural que acepte dependerán del pipeline SmolVLA subyacente, no confirmado aquí.
- Riesgo de alucinación y de acciones incorrectas: al ser una política visuomotora, los errores se traducen en movimientos erróneos del robot, con implicaciones de seguridad en entornos físicos.
- La reducción de profundidad (8 capas) y la fusión de FFN pueden degradar el rendimiento frente al profesor; la model card no publica tasas de éxito en LIBERO que lo cuantifiquen.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación externa.
- No hay información sobre sesgos, robustez ni comportamiento fuera de distribución.
- Para producción, es imprescindible validar la política en el entorno real y medir latencia con el script proporcionado antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/briskVLA/student_8L_alternating_ffn_fused_shallow_pi_v2
- Modelo profesor: https://huggingface.co/lerobot/smolvla_libero
- Run de entrenamiento en W&B: https://wandb.ai/djonnala-carnegie-mellon-university/briskVLA/runs/d544be60
- Librería LeRobot: https://github.com/huggingface/lerobot
