# HorizonRobotics/HWM-0-RoboTwin

## Resumen

HWM-0 (RoboTwin) es una política de visión-lenguaje-acción (VLA) desarrollada por Horizon Robotics que controla un robot bimanual AgileX ALOHA en el entorno de simulación RoboTwin 2.0. El modelo recibe la instrucción de tarea, las vistas de cámara de cabeza y muñeca, y el estado del robot, y predice el movimiento de los brazos y la apertura de las pinzas. Se distribuye como checkpoint completo con 5.034.884.640 parámetros de pesos y un repositorio de 27,4 GB en formato safetensors, bajo licencia Apache 2.0.

La relevancia del modelo radica en su enfoque de modelado del mundo unificado: aprende de vídeos humanos, demostraciones de robot e interacciones simuladas, y combina un codificador de visión-lenguaje con un modelo de predicción de vídeo cuyas características alimentan un modelo de acción que genera secuencias de movimientos. El checkpoint está orientado a la evaluación en el benchmark RoboTwin 2.0, que ofrece 50 tareas en entornos limpios y aleatorizados. No se dispone de información sobre longitud de contexto, idiomas soportados ni tipos de cuantización en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de visión-lenguaje-acción (VLA) con codificador de visión-lenguaje y modelo de predicción de vídeo; detalles internos no disponibles |
| Parametros totales | 5.034.884.640 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería hwm, pipeline robotics) |

## Arquitectura y entrenamiento

HWM-0 es una política robótica que combina un codificador de visión-lenguaje, encargado de interpretar la instrucción de tarea y las vistas de cámara, con un modelo de predicción de vídeo cuyas características se utilizan para generar secuencias de acciones del robot. La salida de la política incluye el movimiento de los brazos y la apertura de las pinzas del robot bimanual AgileX ALOHA. El entrenamiento se realiza a partir de tres fuentes: vídeos humanos, demostraciones de robot e interacciones simuladas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. El informe técnico asociado (arXiv:2612.24933) se titula "HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling".

## Capacidades

- Generación de acciones robóticas: predice movimiento de brazos y apertura de pinzas para un robot bimanual AgileX ALOHA.
- Interpretación de instrucciones en lenguaje natural combinada con vistas de cámara (cabeza y muñeca) y estado del robot.
- Control en entornos de simulación RoboTwin 2.0, con 50 tareas evaluables en condiciones limpias y aleatorizadas.
- Aprendizaje a partir de vídeos humanos, demostraciones de robot e interacciones simuladas.
- Modelado del mundo mediante predicción de vídeo como componente interno de la política.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, razonamiento textual general ni soporte multilingüe explícito.

## Casos de uso

- Evaluación comparativa en RoboTwin 2.0: el checkpoint está diseñado para ejecutarse con los scripts de evaluación del repositorio HWM mediante el parámetro `--model`, permitiendo medir el rendimiento en las 50 tareas del benchmark en entornos limpios y aleatorizados.
- Investigación en políticas VLA: sirve como referencia reproducible para estudiar la integración de un modelo de predicción de vídeo con un modelo de acción en tareas de manipulación bimanual.
- Control de robot bimanual en simulación: el modelo genera secuencias de movimiento de brazos y apertura de pinzas a partir de instrucciones y observaciones visuales, adecuado para experimentos de manipulación con el robot AgileX ALOHA.
- Aprendizaje desde vídeos humanos: el enfoque de entrenamiento con vídeos humanos, demostraciones e interacciones simuladas es aplicable a líneas de investigación sobre transferencia de habilidades desde observación humana a control robótico.
- Desarrollo de pipelines de evaluación de world models: el modelo puede integrarse en flujos que comparan predicción de vídeo y generación de acciones sobre las mismas tareas del benchmark.
- Reproducción de resultados del informe técnico: el checkpoint y los scripts asociados permiten replicar los experimentos descritos en arXiv:2612.24933 para validación independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 27,4 GB y los pesos suman 5.034.884.640 parámetros; no se especifican requisitos de memoria ni cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint se usa con los scripts de evaluación de HWM (`--model`) y la librería `hwm`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El checkpoint está orientado específicamente al robot AgileX ALOHA y al benchmark RoboTwin 2.0; su uso fuera de ese entorno no está documentado.
- La licencia Apache 2.0 cubre los pesos, pero no concede derechos sobre `robot/aloha.urdf` ni sobre los assets de RoboTwin, cuyos términos deben revisarse por separado antes de redistribuir.
- Al redistribuir pesos o derivados deben incluirse la licencia, marcar los archivos modificados y conservar los avisos de copyright y atribución, incluidos los de NOTICE.md.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma, ni sobre comportamiento en producción fuera de simulación.
- El uso del checkpoint requiere descargar el directorio completo HWM0Pipeline y verificar la integridad con SHA256SUMS.
- Para el formato de evaluación anterior debe utilizarse el checkpoint original en un directorio separado.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-RoboTwin
- Informe técnico: https://arxiv.org/abs/2612.24933
- Proyecto: https://horizonrobotics.github.io/HWM/
- Código: https://github.com/HorizonRobotics/HWM
- Scripts de evaluación: https://github.com/HorizonRobotics/HWM/tree/main/examples/benchmarks
- Colección de modelos: https://huggingface.co/collections/HorizonRobotics/hwm
- RoboTwin 2.0: https://github.com/RoboTwin-Platform/RoboTwin
- Dataset RoboTwin 2.0: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
- Checkpoint original: https://huggingface.co/HorizonRobotics/HWM-0-RoboTwin/tree/9cab45cf593be656d129d3e31d0872ec252aa5d4
