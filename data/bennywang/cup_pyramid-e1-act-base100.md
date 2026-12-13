# BennyWang/cup_pyramid-e1-act-base100

## Resumen

`cup_pyramid-e1-act-base100` es una política de robótica entrenada con el algoritmo ACT (Action Chunking Transformer) sobre el conjunto de datos `LouisChang/cup_pyramid_base100`. No es un modelo de lenguaje: es un controlador visomotor que mapea observaciones de cámara (y presumiblemente estado del robot) a secuencias de acciones discretas o continuas para ejecutar una tarea de manipulación concreta, en este caso la construcción de una pirámide de vasos. Lo publica el usuario BennyWang dentro del ecosistema LeRobot de Hugging Face.

El modelo tiene 51.673.736 parámetros (unos 51,7 millones) y se distribuye en formato safetensors con un tamaño de repositorio de 0,2 GB. Se entrenó durante 50.000 pasos con un tamaño de lote de 8 y semilla 1000, con aumento de imagen activado, alcanzando una pérdida final de entrenamiento de 0,059. La revisión publicada se etiqueta como `50k`.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline de entrenamiento ACT con LeRobot para una tarea de pick-and-place estructurada, y como punto de partida para quien quiera replicar el flujo (descarga del checkpoint, rollout con `scripts/rollout.py` y política `lerobot-act`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política visomotora para robótica |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la configuración de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Dataset de entrenamiento | LouisChang/cup_pyramid_base100 (revision 4bfcfa7bdd) |
| Pasos de entrenamiento | 50.000 |
| Batch size | 8 |
| Semilla | 1000 |
| Perdida final de entrenamiento | 0,059 |
| Tamano del repositorio | 0,2 GB |
| Descargas | 22 |
| Likes | 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de imitación diseñada para manipulación robótica que predice bloques de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de horizonte largo. Combina un codificador visual con un transformer que genera una secuencia de acciones condicionada por la observación, habitualmente con un decodificador autorregresivo sobre los tokens de acción. El modelo card no detalla la configuración interna (número de capas, dimensión oculta, número de cámaras de entrada ni dimensión de la acción), por lo que esos datos quedan como no disponibles.

El entrenamiento se realizó sobre el dataset `LouisChang/cup_pyramid_base100`, con 50.000 pasos, batch size 8, semilla 1000 y aumento de imagen activado. El código de entrenamiento está en la rama `training`, commit `1dcc900`, con el fichero de ejecución `training/runs/cup_pyramid-e1-act-base100.yaml` y la configuración completa en `train_config.json`. La pérdida final de 0,059 corresponde a la pérdida de imitación del objetivo de entrenamiento; no se reportan métricas de éxito en rollout ni evaluaciones en entorno real.

## Capacidades

- Control visomotor para una tarea de manipulación concreta: construcción de una pirámide de vasos a partir de observaciones de cámara.
- Predicción de secuencias de acciones (action chunking), lo que permite ejecutar movimientos compuestos sin replanificación paso a paso.
- Política de imitación entrenada por comportamiento clonado sobre demostraciones, sin refuerzo ni recompensa explícita.
- Integración nativa con LeRobot: carga mediante `lerobot-act` y ejecución con `scripts/rollout.py`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües; no es un modelo de lenguaje.
- No dispone de modo de razonamiento (etiquetas think), visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de imitación: descargar la revisión `50k` y ejecutar el rollout con el script oficial para verificar el comportamiento del checkpoint frente al dataset de referencia.
- Línea base para comparación de algoritmos: usar este ACT entrenado como referencia al evaluar variantes (por ejemplo, Diffusion Policy o VQ-BeT) sobre el mismo dataset `cup_pyramid_base100`.
- Aprendizaje de pipelines LeRobot: sirve como ejemplo completo de configuración de entrenamiento (`train_config.json`, YAML de ejecución) para quien monta su primer flujo de entrenamiento con LeRobot.
- Prototipado de tareas de pick-and-place estructuradas: la tarea de pirámide de vasos es un banco de pruebas habitual para validar percepción, agarre y colocación precisa en un entorno controlado.
- Fine-tuning sobre datos propios: el checkpoint puede servir de inicialización para reentrenar con demostraciones adicionales de tareas similares, reduciendo pasos de entrenamiento.
- Docencia y demostraciones de robótica de imitación: permite mostrar de extremo a extremo el ciclo datos-dataset-entrenamiento-rollout sin infraestructura de lenguaje ni servidores de inferencia complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo card solo reporta la pérdida final de entrenamiento (0,059) y los hiperparámetros; no hay tasas de éxito en simulación ni en robot real, ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,7 millones de parámetros en precisión FP32, los pesos ocupan aproximadamente 0,2 GB; en FP16, unos 0,1 GB. La VRAM total dependerá del codificador visual y del tamaño del lote de observaciones, no disponible en la información.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por tamaño de modelo (RTX 3060, RTX 4060, RTX 4090); para entrenamiento conviene al menos una RTX 3090/4090 o una A100/H100 si se escala el batch.
- Cabe en GPU consumer: sí, con margen amplio; el cuello de botella será el pipeline de datos y el aumento de imagen, no la memoria de pesos.
- Opciones de despliegue: LeRobot con `scripts/rollout.py` y `--policy_type=lerobot-act`; el formato safetensors permite carga directa con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cup_pyramid-e1-act-base100 | 51,7 M | no aplica | Pirámide de vasos (ACT) | no disponible | Hugging Face (LeRobot) |
| ACT original (referencia) | no disponible | no aplica | Manipulación general | no disponible | Repositorio de investigación |
| Diffusion Policy | no disponible | no aplica | Manipulación general | no disponible | Repositorio de investigación |
| Otras políticas LeRobot | no disponible | no aplica | Tareas diversas | variable | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada; la comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea (pirámide de vasos) y un único dataset; no generaliza a otras tareas sin reentrenamiento.
- Licencia no disponible: no se puede asumir uso comercial; conviene contactar con el autor antes de integrarlo en producción.
- Sin métricas de éxito publicadas: la pérdida de entrenamiento de 0,059 no garantiza un comportamiento robusto en el robot real; hay que evaluar el rollout.
- Riesgo de sobreajuste al entorno de demostración: cambios de iluminación, fondo, cámara o posición inicial pueden degradar el rendimiento.
- Sin información sobre sesgos, idiomas ni alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de fallo silencioso en la política (acciones incorrectas sin señal de error).
- Sin datos de cuantización ni de despliegue en hardware embebido: no se documenta si el checkpoint funciona en tiempo real en un controlador de robot de bajos recursos.
- Repositorio con muy poca tracción (22 descargas, 0 likes): no hay validación comunitaria ni issues conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BennyWang/cup_pyramid-e1-act-base100
- Dataset de entrenamiento: https://huggingface.co/datasets/LouisChang/cup_pyramid_base100
- LeRobot (librería): https://github.com/huggingface/lerobot
- Descarga de la revisión 50k: `hf download BennyWang/cup_pyramid-e1-act-base100 --revision 50k --local-dir checkpoints/cup_pyramid-e1-act-base100-50k`
- Código de entrenamiento: rama `training`, commit `1dcc900` (no se proporciona URL directa)
