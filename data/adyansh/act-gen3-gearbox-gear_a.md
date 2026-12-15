# Adyansh/act-gen3-gearbox-gear_a

## Resumen

`act-gen3-gearbox-gear_a` es una política de robótica basada en ACT (Action Chunking Transformer) publicada por Adyansh dentro de la librería LeRobot de Hugging Face. El modelo está entrenado para una única tarea de manipulación: colocar la pieza "gear A" sobre un eje dentro de una secuencia de ensamblaje de una caja de cambios, sobre un brazo Kinova Gen3 con pinza Robotiq 2F-85. La política recibe como estado las siete posiciones articulares del brazo más el estado de la pinza (sin esfuerzos articulares) y produce acciones de control para completar la inserción.

El entrenamiento se realizó durante 40.000 pasos sobre el dataset `Adyansh/gen3-gearbox-gear_a-isaaclab`, generado íntegramente en simulación con Isaac Sim. Se trata, por tanto, de un modelo de simulación a simulación: no ha sido validado en un brazo físico. Su relevancia es la de un ejemplo reproducible de pipeline de imitación para manipulación de precisión dentro del ecosistema LeRobot, no la de un modelo de propósito general.

El checkpoint ocupa 0,2 GB y contiene 51.601.032 parámetros. No se han publicado resultados de benchmarks, curvas de éxito ni comparativas con otras políticas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación de LeRobot |
| Parametros totales | 51.601.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una política de imitación que combina un codificador de observaciones con un transformer que predice bloques de acciones ("chunks") en lugar de una sola acción por paso, lo que reduce el error de acumulación típico de las políticas de imitación paso a paso. En este caso, la observación de estado se limita a las siete posiciones articulares del Kinova Gen3 y al estado de la pinza Robotiq 2F-85; los esfuerzos articulares se excluyeron explícitamente del entrenamiento.

El modelo se entrenó durante 40.000 pasos sobre el dataset `Adyansh/gen3-gearbox-gear_a-isaaclab`, generado en Isaac Sim. La tarea cubre el tramo de la secuencia de ensamblaje en el que la pieza ya está sujeta entre los dedos de la pinza, ligeramente desalineada respecto a su encaje, y termina cuando la pinza la suelta. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de refuerzo; el entrenamiento es de imitación supervisada.

## Capacidades

- Control de manipulación de precisión: inserción de una pieza ("gear A") sobre un eje en un entorno simulado.
- Política de imitación entrenada para una única tarea; no es un modelo de propósito general.
- Entrada de estado: siete posiciones articulares del brazo Kinova Gen3 más el estado de la pinza Robotiq 2F-85.
- Salida: acciones de control en bloques (action chunking), propias de ACT.
- Integración con LeRobot mediante `ACTPolicy.from_pretrained("Adyansh/act-gen3-gearbox-gear_a")`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües.
- No dispone de visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en imitación robótica: sirve como referencia reproducible de una política ACT entrenada en Isaac Sim para una tarea de ensamblaje, útil para comparar hiperparámetros, tamaños de chunk o estrategias de aumento de datos.
- Prototipado de pipelines LeRobot: permite validar de extremo a extremo la carga de un checkpoint (`ACTPolicy.from_pretrained`), la interfaz de observaciones y el bucle de evaluación en simulación antes de invertir en datos propios.
- Benchmark interno de manipulación de precisión: la tarea de insertar una pieza desalineada sobre un eje es un caso representativo de tolerancias ajustadas, útil como prueba de estrés para políticas de control.
- Generación de datos sintéticos en Isaac Sim: el modelo puede emplearse como política de referencia para producir trayectorias adicionales o para evaluar la calidad de un dataset antes de entrenar políticas propias.
- Docencia y formación: ejemplo compacto (51,6 M de parámetros, 0,2 GB) para explicar action chunking, observaciones de estado y evaluación en simulación sin requerir hardware robótico.
- Base para fine-tuning en tareas análogas: al estar bajo BSD-3-Clause y en formato LeRobot, puede adaptarse a otras tareas de ensamblaje con datos propios en simulación o, tras validación, en un brazo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 M de parámetros en safetensors y un repositorio de 0,2 GB, el checkpoint es pequeño y cabe holgadamente en cualquier GPU consumer, aunque no se especifica el pico de memoria en ejecución.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con soporte para PyTorch es suficiente, pero no hay datos publicados de latencia por GPU.
- Cabe en GPU consumer: sí, por tamaño del checkpoint (0,2 GB), sin cifras oficiales de consumo.
- Opciones de despliegue: LeRobot (`ACTPolicy.from_pretrained`), con Isaac Sim como entorno de ejecución para la tarea entrenada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otras políticas en la información disponible. Como referencia de categoría, ACT es una arquitectura de imitación ampliamente usada en LeRobot, pero no se dispone de datos de rendimiento de este checkpoint frente a otras políticas (por ejemplo, Diffusion Policy) para esta tarea concreta.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-gen3-gearbox-gear_a | 51.601.032 | no disponible | no disponible | BSD-3-Clause | Hugging Face (LeRobot) |
| Otras políticas ACT en LeRobot | no disponible | no disponible | no disponible | variable | Hugging Face |
| Diffusion Policy (referencia de categoría) | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Entrenado y ejecutado únicamente en simulación (Isaac Sim); no ha sido probado en un brazo Kinova Gen3 físico, por lo que la transferencia sim-a-real no está demostrada.
- Política de tarea única ("Put gear A onto the shaft"); no generaliza a otras piezas, tareas ni configuraciones de brazo.
- El estado excluye los esfuerzos articulares, lo que puede limitar la detección de contacto o de atascos en un entorno real.
- Riesgo de sobreajuste al entorno simulado: cambios en fricción, iluminación, calibración o dinámica del robot real pueden degradar el rendimiento.
- No se han publicado métricas de tasa de éxito, número de episodios de evaluación ni curvas de entrenamiento.
- Sin capacidades de lenguaje, visión, tool calling ni agentes; no debe emplearse fuera de su dominio de control.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso, pero el modelo no incluye garantías; para producción en robot real se recomienda validación exhaustiva previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de uso o validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adyansh/act-gen3-gearbox-gear_a
- Dataset de entrenamiento: https://huggingface.co/datasets/Adyansh/gen3-gearbox-gear_a-isaaclab
- Repositorio del stack deft: https://github.com/Adyansh04/deft
- Librería LeRobot: https://github.com/huggingface/lerobot
