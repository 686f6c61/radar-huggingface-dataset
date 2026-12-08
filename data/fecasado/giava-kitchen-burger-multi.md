# fecasado/giava-kitchen-burger-multi

## Resumen

Giava Kitchen Burger Multi es una política de control robótico (no un modelo de lenguaje) publicada por el usuario fecasado en Hugging Face bajo el identificador `fecasado/giava-kitchen-burger-multi`. Está entrenada con el framework LeRobot de Hugging Face y emplea una arquitectura denominada `gaze_flow_matching`, orientada a la manipulación robótica mediante flow matching condicionado por la mirada (gaze). El modelo resuelve una tarea concreta de pick-and-place en entorno de cocina: trasladar una hamburguesa a un plato, según el dataset asociado `fecasado/burger-to-plate-v2-320x240`.

El modelo cuenta con 235.899.950 parámetros totales (aproximadamente 236 M), un tamaño de repositorio de 0,9 GB y pesos en formato safetensors. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Es relevante para la comunidad de robótica de manipulación porque ilustra el uso de flow matching como alternativa a las políticas de difusión o ACT en tareas de imitación visual, y porque su integración con LeRobot facilita la reproducibilidad del entrenamiento y la evaluación.

Dado que la model card es prácticamente una plantilla sin rellenar, gran parte de los detalles técnicos (composición del dataset, hiperparámetros, resultados) no están documentados públicamente. La ficha refleja únicamente lo verificable a partir de los metadatos y la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gaze_flow_matching (política de imitación con flow matching condicionada por mirada, sobre LeRobot) |
| Parametros totales | 235.899.950 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica: no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | fecasado/burger-to-plate-v2-320x240 (resolución 320x240) |
| Tamano del repositorio | 0,9 GB |
| Descargas | 23 |
| Likes | 0 |
| Fecha de creacion | 2026-11-06 |
| Ultima actualizacion | 2026-11-06 |

## Arquitectura y entrenamiento

La arquitectura declarada es `gaze_flow_matching`, una política de imitación que combina flow matching (modelado generativo continuo mediante campos de velocidad) con una señal de mirada (gaze) como condicionamiento adicional. El flow matching se ha consolidado en robótica como sustituto de las políticas de difusión por su menor coste de muestreo y su estabilidad de entrenamiento; el componente de gaze sugiere que el modelo utiliza la dirección de la mirada del operador o de la cámara como variable de contexto para desambiguar la intención de la tarea. El número de parámetros (236 M) es coherente con una red de política visual que procesa observaciones de imagen de 320x240 junto con el estado del robot.

El entrenamiento se realizó con LeRobot sobre el dataset `fecasado/burger-to-plate-v2-320x240`, que presumiblemente contiene episodios de demostración teleoperada de la tarea de trasladar una hamburguesa a un plato en un entorno de cocina. No se documentan en la información disponible el número de episodios, el número de tokens o frames de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en políticas de imitación). Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico de manipulación: genera acciones de robot (típicamente articulaciones o efector final) a partir de observaciones visuales de 320x240 y del estado del robot.
- Imitación visual condicionada por mirada: integra una señal de gaze para resolver ambigüedades espaciales en la tarea.
- Ejecución de la tarea específica de pick-and-place: mover una hamburguesa a un plato en un entorno de cocina.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Compatibilidad con el robot SO-100 follower (según el ejemplo de evaluación de la model card).
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, código, matemáticas, visión general ni capacidades multilingües: es una política robótica, no un modelo de lenguaje.

## Casos de uso

- Automatización de líneas de montaje alimentaria: el modelo puede ejecutar la secuencia de recogida y colocación de un producto (hamburguesa) sobre un soporte (plato) en una celda de cocina robotizada, usando su política entrenada para esa tarea concreta.
- Investigación en imitación visual: sirve como referencia reproducible para comparar flow matching frente a ACT o políticas de difusión en tareas de manipulación con condicionamiento de mirada, gracias a su integración con LeRobot.
- Prototipado rápido de robots de bajo coste: al estar pensado para el SO-100 follower, permite desplegar la política en hardware asequible para validar pipelines de entrenamiento y evaluación.
- Benchmark interno de manipulación: el modelo puede utilizarse como línea base en experimentos de recogida y colocación de objetos en entornos de cocina con cámara cenital o frontal a 320x240.
- Educación y docencia en robótica: el flujo `lerobot-train` / `lerobot-record` documentado permite a estudiantes entrenar y evaluar una política de imitación completa sin infraestructura propietaria.
- Reentrenamiento y ajuste fino para tareas análogas: con la licencia Apache 2.0 y los pesos safetensors, se puede adaptar la política a tareas de pick-and-place similares (por ejemplo, otros alimentos u objetos) mediante fine-tuning sobre nuevos datasets de demostración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 236 M de parámetros en safetensors (≈0,9 GB en FP32), la inferencia en FP16 requeriría del orden de 0,5 GB solo para pesos, más memoria para activaciones y el codificador visual; una GPU con 8 GB es suficiente en la práctica, aunque no está confirmado por el autor.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) debería poder ejecutar la política; para entrenamiento se recomienda al menos una RTX 3090/4090 o superior.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del modelo (0,9 GB de repositorio).
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que es el método documentado por el autor. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no es posible. A continuación se indican alternativas conceptuales de la misma categoría (políticas de imitación en LeRobot) con los datos públicamente conocidos de cada familia, marcando los campos no verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| giava-kitchen-burger-multi | 235,9 M | no aplica | no disponible | Apache 2.0 | Hugging Face (23 descargas) |
| ACT (Action Chunking Transformer) | variable según configuración | no aplica | no disponible en esta ficha | MIT (implementación LeRobot) | LeRobot |
| Políticas de difusión (Diffusion Policy) | variable según configuración | no aplica | no disponible en esta ficha | MIT (implementación LeRobot) | LeRobot |
| VQ-BeT | variable según configuración | no aplica | no disponible en esta ficha | MIT (implementación LeRobot) | LeRobot |

## Limitaciones y advertencias

- La model card es una plantilla sin completar ("Model type not recognized — please update this template"), por lo que no hay documentación oficial de hiperparámetros, dataset ni resultados.
- El modelo está entrenado para una única tarea (hamburguesa a plato) y un único dataset; su generalización a otros objetos, posiciones o entornos no está demostrada.
- No se documentan sesgos, pero al ser una política de imitación hereda los sesgos y la distribución de las demostraciones del dataset, incluyendo posibles variaciones limitadas de iluminación, posición de cámara y disposición de objetos.
- Riesgo de fallo fuera de distribución: cambios en la iluminación, en la cámara o en la posición inicial del objeto pueden degradar el rendimiento sin aviso.
- No es un modelo de lenguaje: no procesa texto, no responde a instrucciones en lenguaje natural y no debe evaluarse con métricas de NLP.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- El número de descargas (23) y de likes (0) indica una adopción muy baja, por lo que no hay evidencia comunitaria de robustez.
- No se especifican requisitos de seguridad física para la operación del robot; en entornos reales debe implementarse parada de emergencia y límites de par.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fecasado/giava-kitchen-burger-multi
- Dataset asociado: https://huggingface.co/datasets/fecasado/burger-to-plate-v2-320x240
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
