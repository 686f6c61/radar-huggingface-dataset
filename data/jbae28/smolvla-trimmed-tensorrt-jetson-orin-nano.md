# jbae28/smolvla-trimmed-tensorrt-jetson-orin-nano

## Resumen

Este repositorio contiene un conjunto de motores TensorRT precompilados para el modelo SmolVLA (Vision-Language-Action) en su variante "trimmed", orientados a la inferencia en robótica sobre una placa NVIDIA Jetson Orin Nano. Se incluye un motor sin cuantizar de referencia y cinco motores cuantizados a INT8 que cubren distintos subconjuntos de la red (codificador visual, conector, backbone de texto del VLM y experto de acción), lo que permite medir el impacto de la cuantización por componente.

El paquete está pensado para despliegue de extremo a extremo en robótica embebida: los motores se construyeron con TensorRT 10.16.2.10 sobre Jetson Linux R39.2.1.1 y comparten una calibración estática simétrica (max) obtenida de 603 observaciones muestreadas de 201 episodios con semilla 786. Todos los motores se compilan como redes fuertemente tipadas en nivel de optimización 3 con un límite de workspace de 1 GiB y sin guía RTC en el benchmark offline.

La relevancia actual radica en que SmolVLA es una familia de modelos ligeros de visión-lenguaje-acción de LeRobot para control robótico, y este repositorio proporciona artefactos listos para ejecutar en hardware de borde con recursos limitados, algo poco habitual en modelos VLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (Vision-Language-Action) con codificador visual, conector, backbone de texto VLM y experto de accion; exportada a TensorRT como red fuertemente tipada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (calibracion estatica simetrica max) y FP32 sin cuantizar; proyeccion de estado en FP32 en una variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Motores TensorRT binarios (`.trt`); no se distribuyen pesos safetensors en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es SmolVLA, un modelo de visión-lenguaje-acción de la familia LeRobot que combina un codificador visual, un conector multimodal, un backbone de texto de tipo VLM y un experto de acción encargado de producir comandos de control. El checkpoint base es `jbae28/smolvla_merged_all_start_trimmed`, una versión recortada del modelo original. En este repositorio no se distribuyen los pesos en formato estándar, sino seis motores TensorRT compilados a partir de ese checkpoint.

Los motores INT8 emplean calibración estática simétrica con estrategia max sobre 603 observaciones procedentes de 201 episodios (semilla 786). Las cinco variantes INT8 difieren en qué componentes se cuantizan: solo el codificador visual y el conector, solo el backbone de texto, solo el experto de acción, o la combinación completa con proyección de estado en FP32 o en INT8. Todos los motores se construyen como redes fuertemente tipadas en nivel de optimización 3 con un límite de workspace de 1 GiB y conservan las entradas RTC exportadas. No se proporcionan datos sobre el entrenamiento original del modelo (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Control robótico de visión-lenguaje-acción (pipeline `robotics`): el modelo consume observaciones y produce acciones.
- Inferencia acelerada en GPU de borde mediante motores TensorRT con cuantización INT8 selectiva por componente.
- Ejecución en NVIDIA Jetson Orin Nano con TensorRT 10.16.2.10 y Jetson Linux R39.2.1.1.
- Posibilidad de medir el efecto de la cuantización por subred comparando los cinco motores INT8 frente al baseline sin cuantizar.
- Soporte de entradas RTC (real-time control) exportadas en los motores.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Control de robots manipuladores en plataformas embebidas: desplegar el motor INT8 combinado en una Jetson Orin Nano para ejecutar políticas VLA con latencia reducida y sin depender de un servidor externo.
- Evaluación de cuantización por componente: comparar el baseline FP32 con cada motor INT8 parcial para identificar qué subred tolera mejor la cuantización y ajustar la estrategia de despliegue.
- Prototipado de políticas robóticas en laboratorio: usar el motor sin cuantizar como referencia de precisión y los motores INT8 como candidatos para producción.
- Integración en pipelines de LeRobot: cargar los motores desde la librería `lerobot` para sustituir la inferencia PyTorch por TensorRT en tareas de manipulación.
- Robótica de bajo consumo: aprovechar la cuantización INT8 para reducir el consumo energético y el uso de memoria en drones o robots móviles con Jetson Orin Nano.
- Validación de reproducibilidad de calibración: reutilizar la configuración de calibración (603 observaciones, 201 episodios, semilla 786) como plantilla para calibrar otros checkpoints SmolVLA en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un benchmark offline con los motores, pero no incluye cifras de latencia, throughput ni precisión.

## Requisitos de hardware

- GPU objetivo: NVIDIA Jetson Orin Nano (los motores son específicos del entorno de compilación y del GPU objetivo).
- Entorno de ejecución: TensorRT 10.16.2.10 y Jetson Linux R39.2.1.1 (o versiones compatibles).
- Memoria: el repositorio ocupa 3,8 GB; el workspace de compilación se limita a 1 GiB por motor.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: Jetson Orin Nano; no se garantiza compatibilidad con otras GPU sin recompilar los motores.
- Cabe en GPU consumer: no disponible (los motores están compilados para la arquitectura de Jetson Orin Nano).
- Opciones de despliegue: runtime de TensorRT con los motores `.trt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de este modelo ni de alternativas comparables en la información proporcionada, por lo que la comparativa no está disponible.

## Limitaciones y advertencias

- Los motores TensorRT son binarios específicos del entorno de compilación (TensorRT 10.16.2.10, Jetson Linux R39.2.1.1) y del GPU objetivo (Jetson Orin Nano); no son portables a otras versiones de TensorRT ni a otras GPU sin recompilación.
- La cuantización INT8 con calibración estática puede degradar la precisión de la política; no se publican métricas que cuantifiquen esa pérdida.
- No se distribuyen pesos en formato estándar (safetensors/GGUF) en este repositorio, solo motores compilados.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación del modelo subyacente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del checkpoint base `jbae28/smolvla_merged_all_start_trimmed`.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jbae28/smolvla-trimmed-tensorrt-jetson-orin-nano
- Checkpoint base: https://huggingface.co/jbae28/smolvla_merged_all_start_trimmed
