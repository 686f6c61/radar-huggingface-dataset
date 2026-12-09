# HorizonRobotics/HoloBrain_v0.5

## Resumen

HoloBrain-0.5 Continuous es un modelo vision-lenguaje-accion (VLA) desarrollado por Horizon Robotics para manipulación robótica entre distintos embodimentos. Se construye sobre el modelo de lenguaje multimodal Qwen3.5-2B como columna vertebral y añade un decodificador de acciones basado en difusión que genera trayectorias continuas de control, incorporando la geometría de la cámara y del robot como parte de la entrada. El resultado es una política que, dada una observación visual y una instrucción en lenguaje natural, produce comandos motores continuos para brazos manipuladores.

El modelo resuelve el problema de transferir un mismo policy entre plataformas robóticas distintas (LIBERO, RoboTwin con Aloha y RoboTwin con UR5-Wsg) sin reentrenar desde cero, gracias a procesadores e inferencia específicos por embodimento. Con 1.136 millones de parámetros en los pesos publicados y un repo de 2,4 GB, es un modelo compacto que prioriza el despliegue en entornos de simulación y laboratorio antes que la escala masiva.

Es relevante ahora porque el ecosistema VLA está pasando de prototipos de investigación a políticas reutilizables con licencia permisiva (Apache 2.0) y código abierto, y porque separa explícitamente la política continua de la discreta, facilitando evaluaciones controladas en simuladores estándar como LIBERO y RoboTwin. La fecha de creación del repo (octubre de 2026) lo sitúa como una iteración temprana (v0.5) dentro de la línea HoloBrain.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre Qwen3.5-2B con decodificador de acciones por difusión |
| Parametros totales | 1.136.325.225 (pesos publicados en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y codigo); Qwen3.5-2B bajo su propia licencia |
| Formato de pesos | safetensors (model.safetensors) + model.config.json |

## Arquitectura y entrenamiento

HoloBrain-0.5 emplea una arquitectura híbrida: un backbone vision-lenguaje (Qwen3.5-2B, que aporta percepción visual y comprensión de instrucciones) acoplado a un decodificador de acciones de tipo difusión que emite acciones continuas. La política incorpora explícitamente la geometría del robot y de la cámara, lo que permite condicionar la generación de trayectorias a la cinemática y a la configuración sensorial de cada plataforma. El repo incluye descripciones URDF de los robots de RoboTwin, lo que confirma que el modelo consume información estructural del cuerpo robótico.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card indica que los pesos publicados son la política continua y que existe una política discreta publicada por separado, lo que sugiere un entrenamiento con dos cabezas o variantes de salida. La configuración publicada usa nombres de clase del código de entrenamiento original, y el paquete público de HoloBrain incluye soporte de migración para esos nombres.

## Capacidades

- Generación de acciones continuas de manipulación robótica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Percepción visual y comprensión de instrucciones heredadas del backbone Qwen3.5-2B.
- Transferencia entre embodimentos: soporta LIBERO, RoboTwin con Aloha y RoboTwin con UR5-Wsg mediante procesadores e inferencia específicos.
- Condicionamiento geométrico: integra la geometría de cámara y robot (URDF) en la política.
- Decodificación de acciones por difusión para trayectorias continuas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y multi-step reasoning: no disponibles en la información proporcionada (el modelo es una política robótica, no un asistente general).

## Casos de uso

- Manipulación en simulación con LIBERO: evaluar la política en suites de tareas como `libero_goal` usando `libero_eval.py`, lo que permite comparar el rendimiento con otras políticas VLA en un benchmark estandarizado.
- Manipulación bimanual con RoboTwin Aloha: desplegar el procesador `robotwin2_0_processor` para tareas de limpieza y ensamblaje en simulación con el embodimento Aloha.
- Manipulación con brazo UR5 y pinza WSG: usar `robotwin2_0_ur5_wsg_processor` y los URDF incluidos para adaptar la política a una configuración industrial de brazo único.
- Investigación en transferencia entre embodimentos: comparar el mismo policy en tres plataformas distintas para estudiar la generalización de representaciones VLA.
- Generación de datos sintéticos de trayectorias: emplear la política como generador de demostraciones continuas en simulador para entrenar políticas downstream.
- Prototipado de control visual en laboratorio: integrar el modelo en un pipeline de percepción-control donde la instrucción en lenguaje natural dirija tareas de pick-and-place.
- Benchmarking de decodificadores por difusión: comparar la política continua con la política discreta publicada por separado para analizar el impacto del tipo de decodificador en la precisión de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.136 millones de parámetros en safetensors (2,4 GB de repo) se estima que los pesos en FP16 ocupan aproximadamente 2,3 GB, a lo que hay que sumar el backbone Qwen3.5-2B descargado por separado y los buffers de inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; el entorno requiere CUDA y PyTorch compatibles.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos, aunque no se confirma en la documentación.
- Opciones de despliegue: paquete `holobrain` instalable con `pip install -e '.[holobrain]'`; scripts `libero_eval.py` y `robotwin_eval.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloBrain-0.5 Continuous | 1.136 M | no disponible | VLA manipulacion | Apache 2.0 | Hugging Face + GitHub |
| HoloBrain-v0.5-Discrete | no disponible | no disponible | VLA manipulacion (acciones discretas) | Apache 2.0 (segun repo) | Hugging Face |
| Qwen3.5-2B (backbone) | ~2 B | no disponible | Vision-lenguaje general | licencia propia de Qwen | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye el directorio preentrenado de Qwen3.5-2B; es necesario descargarlo por separado y mantenerlo junto a los ficheros de política.
- La model card advierte que la configuración publicada usa nombres de clase del código de entrenamiento original, lo que puede requerir la capa de migración del paquete público.
- No se especifican idiomas soportados, contexto, cuantizaciones ni datos de sesgo o alucinación; la evaluación rigurosa queda pendiente.
- El modelo está orientado a simulación (LIBERO, RoboTwin); no hay evidencia publicada de despliegue en robots reales.
- La licencia Apache 2.0 cubre código y pesos de HoloBrain, pero Qwen3.5-2B se rige por su propia licencia, que debe consultarse para uso comercial.
- El recuento de descargas del Hub puede no reflejar descargas directas de `model.safetensors`, según advierte la propia model card.
- Es una versión temprana (v0.5) con pocas descargas y likes, lo que sugiere un ecosistema y validación comunitaria aún limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonRobotics/HoloBrain_v0.5
- Página del proyecto: https://horizonrobotics.github.io/holobrain-0.5-homepage/
- Informe técnico (arXiv): https://arxiv.org/abs/2611.34449
- Código fuente HoloBrain: https://github.com/HorizonRobotics/HoloBrain
- Guía HoloBrain-0.5: https://github.com/HorizonRobotics/HoloBrain/blob/main/projects/v0.5/README.md
- Política discreta: https://huggingface.co/HorizonRobotics/HoloBrain-v0.5-Discrete
- Backbone Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
