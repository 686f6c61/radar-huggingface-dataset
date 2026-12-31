# HorizonRobotics/HWM-0-RoboTwin

## Resumen

HWM-0 · RoboTwin es un checkpoint de política robótica (vision-language-action) desarrollado por Horizon Robotics que controla un robot bimanual AgileX ALOHA en el entorno de simulación RoboTwin 2.0. El modelo recibe la instrucción de la tarea, las vistas de cámara de cabeza y muñeca y el estado del robot, y predice movimiento de brazos y aperturas de pinza. La arquitectura combina un codificador visión-lenguaje con un modelo de predicción de vídeo cuyas características alimentan al modelo de acciones, que genera secuencias de acciones del robot.

El modelo se entrena con vídeos humanos, demostraciones de robot e interacciones simuladas, cubriendo las 50 tareas que el benchmark RoboTwin 2.0 ofrece en entornos limpios y aleatorizados. El repositorio contiene aproximadamente 5.034 millones de parámetros en formato safetensors dentro de un directorio de pipeline HWM0Pipeline de 27,4 GB.

Su relevancia actual radica en que ejemplifica el enfoque de world models unificados aplicados a manipulación robótica bimanual, publicado junto a un informe técnico (arXiv:2612.24933) y con pesos liberados bajo licencia Apache 2.0, lo que permite reproducir evaluaciones sobre un benchmark estandarizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo unificado para robótica: codificador visión-lenguaje + modelo de predicción de vídeo + modelo de acciones (detalles internos no disponibles) |
| Parametros totales | 5.034.884.640 (~5,03 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (directorio de pipeline HWM0Pipeline) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de world model unificado: un codificador visión-lenguaje interpreta la instrucción y las vistas de cámara; un modelo de predicción de vídeo genera características futuras del entorno; y un modelo de acciones consume esas características para producir una secuencia de acciones de brazo y apertura de pinza. La salida controla un robot bimanual AgileX ALOHA en RoboTwin 2.0, usando como entradas la instrucción de la tarea, las vistas de cabeza y muñeca y el estado del robot.

El entrenamiento combina tres fuentes de datos: vídeos humanos, demostraciones de robot e interacciones simuladas. El benchmark RoboTwin 2.0 evalúa las mismas 50 tareas en entornos limpios y aleatorizados. No se dispone en la información proporcionada del número de tokens o de episodios de entrenamiento, de la composición exacta del dataset ni de si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de secuencias de acciones de robot para control bimanual (movimiento de brazos y apertura de pinzas).
- Interpretación de instrucciones en lenguaje natural combinadas con observaciones visuales (vistas de cabeza y muñeca).
- Condicionamiento por estado del robot (state-conditioned policy).
- Predicción de vídeo futuro como representación intermedia para planificar acciones.
- Evaluación estandarizada en 50 tareas de RoboTwin 2.0 en entornos limpios y aleatorizados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o modo de razonamiento especial: visión como entrada; audio no disponible; modo de razonamiento no disponible.

## Casos de uso

- Evaluación de referencia en manipulación bimanual: usar el checkpoint con los scripts de evaluación oficiales de HWM sobre RoboTwin 2.0 para medir tasas de éxito en las 50 tareas, comparando entornos limpios y aleatorizados.
- Investigación en world models para robótica: analizar cómo las características del modelo de predicción de vídeo se traducen en acciones de robot, sirviendo de base para ablaciones sobre la contribución del módulo de vídeo.
- Desarrollo de políticas condicionadas por lenguaje: utilizar el codificador visión-lenguaje para experimentar con nuevas instrucciones en tareas del benchmark y estudiar la generalización a variantes de tarea.
- Reproducción de resultados científicos: descargar el checkpoint por revisión (`v1.0`), verificar integridad con `SHA256SUMS` y reproducir los resultados del informe técnico arXiv:2612.24933.
- Prototipado de transferencia sim-to-real: emplear la política entrenada en simulación como punto de partida para experimentos de adaptación a un robot físico AgileX ALOHA, sabiendo que la validación en el benchmark es simulada.
- Docencia y formación en IA robótica: usar el modelo y el pipeline como ejemplo práctico de un sistema VLA con world model, con entradas y salidas explícitas (instrucción, cámaras, estado del robot y acciones).
- Integración en pipelines de evaluación continua: incorporar el checkpoint en un flujo automatizado que ejecute las 50 tareas y registre métricas tras cambios en el entorno de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el modelo se evalúa en las 50 tareas de RoboTwin 2.0 en entornos limpios y aleatorizados, sin incluir cifras de tasa de éxito ni comparaciones numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un modelo de ~5,03 mil millones de parámetros en precisión completa (fp16/bf16) requiere del orden de 10 GB solo para pesos, más memoria para el modelo de vídeo y el de acciones; la model card no publica cifras.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el tamaño del repo (27,4 GB) incluye el pipeline completo y artefactos auxiliares, no solo los pesos.
- Opciones de despliegue: pipeline HWM0Pipeline mediante los scripts de evaluación de HWM (`--model`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0 · RoboTwin | ~5,03 mil millones | no disponible | no disponible | Apache 2.0 | Hugging Face (HorizonRobotics/HWM-0-RoboTwin) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (VLA o world models para RoboTwin) con datos verificables, por lo que la comparativa no puede completarse.

## Limitaciones y advertencias

- El checkpoint está entrenado y evaluado específicamente para el robot AgileX ALOHA y el benchmark RoboTwin 2.0; su comportamiento fuera de ese entorno no está documentado.
- No se publican métricas de rendimiento en la información disponible, lo que impide estimar su tasa de éxito real.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: aplicable principalmente a la interpretación de instrucciones y a la predicción de vídeo; no se documenta su magnitud.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Licencia: los pesos se liberan bajo Apache 2.0, pero la licencia de los pesos no otorga derechos sobre `robot/aloha.urdf` ni sobre los assets de RoboTwin; deben revisarse por separado antes de redistribuirlos.
- Al redistribuir pesos o derivados es obligatorio incluir la licencia, marcar ficheros modificados y conservar avisos de copyright y atribución, incluidos los de `NOTICE.md`.
- El formato de despliegue es un pipeline propio (`HWM0Pipeline`) con librería `hwm`; no hay información sobre compatibilidad con servidores de inferencia estándar.
- El checkpoint original (revisión `9cab45cf593be656d129d3e31d0872ec252aa5d4`) corresponde a un diseño de evaluación anterior; mezclar revisiones en el mismo directorio puede provocar errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-RoboTwin
- Revisión original del checkpoint: https://huggingface.co/HorizonRobotics/HWM-0-RoboTwin/tree/9cab45cf593be656d129d3e31d0872ec252aa5d4
- Informe técnico: https://arxiv.org/abs/2612.24933
- Página del proyecto: https://horizonrobotics.github.io/HWM/
- Código: https://github.com/HorizonRobotics/HWM
- Scripts de evaluación: https://github.com/HorizonRobotics/HWM/tree/main/examples/benchmarks
- Colección de modelos HWM: https://huggingface.co/collections/HorizonRobotics/hwm
- RoboTwin 2.0 (código): https://github.com/RoboTwin-Platform/RoboTwin
- RoboTwin 2.0 (assets): https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
