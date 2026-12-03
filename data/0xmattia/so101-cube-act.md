# 0xMattia/so101-cube-act

## Resumen

SO-101 cube-act es una política de control robótico basada en Action Chunking with Transformers (ACT), desarrollada por el usuario 0xMattia y publicada en Hugging Face bajo la librería LeRobot. El modelo resuelve una tarea concreta de manipulación: coger un cubo azul y depositarlo en un cuenco fijo, sobre un brazo robótico SO-101. Con 51,6 millones de parámetros, es un modelo compacto orientado a imitación de bajo nivel, no a razonamiento general ni a generación de texto.

La relevancia de este checkpoint es acotada pero clara para quien trabaja con robótica de imitación: sirve como referencia reproducible de un pipeline ACT completo entrenado con LeRobot 0.7.0, con pesos, configuración y procesadores de observación y acción incluidos. El modelo consume seis posiciones articulares y dos imágenes RGB de 320×240 píxeles a 20 Hz, y predice 64 acciones por chunk ejecutando ocho antes de replanificar.

No dispone de datos de descargas ni de likes, y su licencia no está declarada. Está pensado para validarse offline antes de conectarlo a hardware real y es específico de la configuración de entrenamiento (posición de cámaras, geometría del espacio de trabajo y calibración del brazo), por lo que no es transferible sin recalibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.631.750 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (entrada multimodal: imágenes RGB + posiciones articulares) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo implementa ACT, un transformer diseñado para imitación robótica que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y estabiliza el control. La política recibe como entrada seis posiciones articulares y dos imágenes RGB de 320×240 píxeles (cámaras `workspace` y `wrist`) a 20 Hz, y produce 64 acciones por inferencia; el checkpoint guardado ejecuta ocho acciones antes de replanificar.

El entrenamiento se realizó con LeRobot 0.7.0 durante 100.000 pasos sobre 58 demostraciones, con dos demostraciones adicionales reservadas para validación. El paquete incluye los pesos, la configuración y los procesadores de observación y acción con estadísticas de normalización. No se especifican en la información disponible detalles sobre aumentos de datos, función de pérdida exacta ni composición del dataset más allá del número de demostraciones. La política está configurada por defecto en CPU por portabilidad.

## Capacidades

- Control robótico de manipulación: agarre de un cubo azul y depósito en un cuenco fijo sobre un brazo SO-101.
- Imitación de políticas a partir de demostraciones (imitation learning) con predicción de chunks de acción.
- Entrada multimodal: seis posiciones articulares más dos flujos de imagen RGB a 320×240 y 20 Hz.
- Predicción de 64 acciones por chunk con ejecución de ocho acciones antes de replanificar.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües ni generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Recogida y depósito de piezas en línea de montaje: el modelo ejecuta la secuencia cubo-cuenco de forma autónoma a 20 Hz, adecuado para tareas repetitivas de pick-and-place con objetos y recipientes fijos.
- Referencia reproducible para investigación en imitación: al incluir pesos, configuración y procesadores con estadísticas de normalización, permite replicar el pipeline ACT con LeRobot 0.7.0 y comparar variantes de entrenamiento.
- Base para fine-tuning con nuevas demostraciones: partiendo de los 51,6 M de parámetros y del checkpoint entrenado, se puede adaptar a objetos o posiciones distintas recogiendo demostraciones adicionales y reentrenando.
- Validación de pipelines de despliegue en CPU: al estar configurado por defecto en CPU, sirve para probar la integración completa (observaciones, normalización, inferencia, ejecución de acciones) sin GPU dedicada.
- Docencia y prototipado de robótica de imitación: modelo pequeño (0,2 GB) y tarea acotada que permiten montar un laboratorio de aprendizaje por imitación con hardware SO-101 asequible.
- Pruebas de robustez ante variaciones de calibración: útil para estudiar cómo degrada una política ACT cuando cambian posición de cámaras o geometría del espacio de trabajo, dado que el autor advierte explícitamente de esa dependencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros y pesos safetensors, la huella es del orden de cientos de MB en FP32, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponibles; la política está configurada por defecto en CPU por portabilidad.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, aunque no se especifica en la información disponible.
- Opciones de despliegue: LeRobot 0.7.0 (librería declarada); no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; se conoce la frecuencia de operación de 20 Hz y la ejecución de ocho acciones antes de replanificar, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 cube-act (0xMattia) | 51,6 M | 6 posiciones + 2 imágenes 320×240 a 20 Hz | Pick-and-place cubo-cuenco con ACT | no disponible | Hugging Face, LeRobot |
| Políticas ACT genéricas de LeRobot | variable | variable | Tareas de imitación diversas | según checkpoint | Hugging Face |
| Políticas Diffusion Policy | variable | variable | Imitación robótica | según checkpoint | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a categoría, tamaño y disponibilidad.

## Limitaciones y advertencias

- Específico de la configuración de entrenamiento: no debe enviarse a un brazo con calibración distinta ni esperarse que funcione con otras posiciones de cámara o geometría del espacio de trabajo.
- Requiere validación offline antes de conectar hardware real, tal como advierte el autor.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor.
- Sin datos de benchmarks ni métricas de éxito publicadas, por lo que el rendimiento real no está cuantificado.
- Entrenado con solo 58 demostraciones y dos de validación: riesgo de sobreajuste a la tarea y baja generalización a objetos, colores o posiciones no vistos.
- Sin capacidades de lenguaje, tool calling ni razonamiento; no es adecuado para tareas fuera del control motor.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a este tipo de modelo; no obstante, la política puede fallar de forma silenciosa ante cambios de iluminación o del objeto.
- Repo con cero descargas y cero likes: sin validación comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/0xMattia/so101-cube-act
- Paper de ACT: https://arxiv.org/abs/2304.13705
