# BennyWang/cup_pyramid-e1-act-base100

## Resumen

`cup_pyramid-e1-act-base100` es una política robótica entrenada con el algoritmo ACT (Action Chunking Transformer) mediante la librería LeRobot de Hugging Face. Lo publica el usuario BennyWang como checkpoint del paso 50.000 de un experimento de manipulación denominado E1, entrenado sobre el conjunto de datos `LouisChang/cup_pyramid_base100`. No es un modelo de lenguaje: es un controlador visomotor que mapea observaciones de cámara a secuencias de acciones de un brazo robótico.

El modelo resuelve una tarea concreta de manipulación (apilar o manipular vasos, a juzgar por el nombre del dataset) y su interés es fundamentalmente práctico: sirve como referencia reproducible de un pipeline de entrenamiento ACT completo, con configuración, semilla y pérdida final documentadas. Con 51,67 millones de parámetros y un repositorio de 0,2 GB, es un modelo pequeño que se puede ejecutar en hardware modesto.

Es relevante ahora porque forma parte del ecosistema LeRobot, que estandariza el entrenamiento, la evaluación y el despliegue de políticas robóticas en formato safetensors, lo que facilita su integración en flujos de robótica de código abierto. La información pública disponible es muy limitada: no hay model card extendida, ni licencia declarada, ni resultados de benchmarks más allá de la pérdida de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política visomotora de imitación |
| Parametros totales | 51.673.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre ventanas de observación de imágenes y estados) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo robótico, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Dataset de entrenamiento | LouisChang/cup_pyramid_base100 (revision 4bfcfa7bdd) |
| Pasos de entrenamiento | 50.000 |
| Batch size | 8 |
| Semilla | 1000 |
| Pérdida final de entrenamiento | 0,059 |
| Aumento de datos de imagen | Activado |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de aprendizaje por imitación diseñada para manipulación robótica. Combina un codificador visual (habitualmente ResNet) que procesa las imágenes de cámara con un transformer que predice trozos de acción (*action chunks*), es decir, secuencias de varias acciones futuras en lugar de una sola. Esta predicción por bloques reduce el error de acumulación y mejora la estabilidad del control. El modelo condiciona la predicción en el estado del robot y en las observaciones visuales, y se entrena con aprendizaje supervisado sobre demostraciones (behavior cloning).

Según la model card, el entrenamiento se realizó durante 50.000 pasos con batch size 8, semilla 1000 y aumento de datos de imagen activado, sobre el dataset `cup_pyramid_base100`. La pérdida final de entrenamiento fue de 0,059. El código de entrenamiento corresponde a la rama `training`, commit `1dcc900`, con el fichero de ejecución `training/runs/e1-act-base100.yaml` y la configuración completa en `train_config.json`. No se documentan el número de tokens (no aplica), la composición detallada del dataset ni si hubo etapas de refinamiento posteriores.

## Capacidades

- Control visomotor para manipulación robótica: genera secuencias de acciones a partir de imágenes y del estado del robot.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones humanas o teleoperadas.
- Predicción por *action chunks*: emite bloques de acciones, lo que aporta suavidad y reduce el error acumulado.
- Integración con el ecosistema LeRobot: compatible con `scripts/rollout.py` y con `--policy_type=lerobot-act`.
- Especialización en una tarea concreta (manipulación de vasos según el nombre del dataset); no es un modelo generalista.
- No dispone de tool calling, razonamiento multi-paso simbólico, capacidades multilingües ni modo de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de imitación: el checkpoint permite replicar el entrenamiento E1 con la configuración documentada (`e1-act-base100.yaml`) y comparar pérdidas y comportamiento con otras variantes.
- Evaluación de políticas ACT en simulación o laboratorio: sirve como línea base para medir el efecto de cambios en el dataset, el aumento de datos o el número de pasos.
- Manipulación de objetos tipo vaso en un banco de pruebas: adecuado para tareas de apilado o colocación donde el modelo fue entrenado específicamente.
- Docencia y formación en robótica de código abierto: ejemplo completo y ligero (0,2 GB) para enseñar el flujo de LeRobot desde la descarga hasta el *rollout*.
- Integración en pipelines de investigación con LeRobot: punto de partida para *fine-tuning* sobre nuevos datasets de manipulación con la misma interfaz de política.
- Pruebas de despliegue en hardware de bajo coste: al tener 51,7 M de parámetros, es viable en GPUs de consumo para inferencia en tiempo real, lo que permite validar el lazo de control antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica documentada es la pérdida final de entrenamiento (0,059), que no es comparable con tasas de éxito en tareas ni con métricas de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: los 51,7 M de parámetros en safetensors ocupan aproximadamente 0,2 GB en precisión de 32 bits; en fp16 rondaría 0,1 GB, más el coste de las activaciones y del codificador visual.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre el caso con holgura.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas, incluidas las de gama de entrada.
- Opciones de despliegue: LeRobot (`scripts/rollout.py` con `--policy_type=lerobot-act`), y en general el stack de PyTorch de LeRobot; no se documentan integraciones con vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependerán del hardware, de la resolución de las cámaras y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cup_pyramid-e1-act-base100 | 51,7 M | ACT (LeRobot) | No aplica | No disponible | Hugging Face |
| Políticas ACT de referencia de LeRobot | Variable (decenas de millones) | ACT | No aplica | Según el repositorio de LeRobot | Hugging Face / GitHub |
| Diffusion Policy | Variable | Política de difusión | No aplica | Según implementación | Repositorios de investigación |
| RT-1 / RT-2 (Google) | Cientos de millones a miles de millones | Transformer visomotor | No aplica | No abierta en general | No disponible públicamente |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada; la comparación se limita a categoría, tamaño y disponibilidad.

## Limitaciones y advertencias

- Especialización estrecha: entrenado sobre un único dataset (`cup_pyramid_base100`); no se espera que generalice a otras tareas, objetos o entornos.
- Sin licencia declarada: no se especifican condiciones de uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Documentación mínima: no hay model card extendida, ni métricas de éxito, ni análisis de fallos; la evaluación real requiere reproducir el *rollout*.
- Riesgo de sobreajuste al entorno de entrenamiento: iluminación, posición de cámara y disposición de objetos deben coincidir con las del dataset para un funcionamiento fiable.
- Sin información sobre sesgos: no se documentan sesgos, pero al ser un modelo de imitación hereda los sesgos y las limitaciones de las demostraciones.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erráticas fuera de la distribución de entrenamiento.
- Fecha de creación futura en los metadatos (2026-12-10), lo que sugiere que el repositorio puede ser experimental o de prueba; verificar su estado antes de usarlo.
- Cero descargas y cero *likes* en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BennyWang/cup_pyramid-e1-act-base100
- Dataset de entrenamiento: https://huggingface.co/datasets/LouisChang/cup_pyramid_base100
- LeRobot (librería): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
