# Jakgal9/Vega-2.0

## Resumen

Vega 2.0 es una política de imitación basada en ACT (Action Chunking with Transformers) para el control del brazo izquierdo de un robot ALOHA 2 en el simulador MuJoCo, entrenada con la librería LeRobot 0.6.1. El autor es Jakgal9 y corresponde a un proyecto de la asignatura de IA en robótica (UAM, 2026). Resuelve una tarea de clasificación de formas: en cada episodio aparece un bloque aleatorio (círculo, cuadrado o rectángulo) en una posición aleatoria y el robot debe agarrarlo e insertarlo en el orificio correspondiente, con una holgura de 3,5 mm entre pieza y orificio.

El modelo tiene 51.670.663 parámetros y ocupa 0,2 GB en el repositorio. Se entrenó con 250 episodios (80.000 fotogramas a 30 fps) durante 100.000 pasos, con dos cámaras (frontal y de muñeca) a 128×128 y observaciones de estado y acción de 7 dimensiones (6 articulaciones más pinza). Es relevante como ejemplo reproducible de entrenamiento de políticas robóticas con LeRobot en hardware de consumo (una RTX 5060 Laptop de 8 GB), y como referencia de cómo el temporal ensembling mejora la tasa de éxito sin cambiar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con CVAE; ResNet18 (ImageNet) como backbone visual, d_model 512, 8 cabezas, FFN 3200, encoder de 4 capas, decoder de 1 capa, chunk 100, latente CVAE de 32, KL 10 |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de robótica; ventana de observación por paso y chunk de acción de 100) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la ACT por defecto de LeRobot: un encoder visual ResNet18 preentrenado en ImageNet que procesa dos cámaras (frontal y de muñeca) a 128×128, un transformer con d_model 512, 8 cabezas de atención, FFN de 3200, encoder de 4 capas y decoder de 1 capa. El modelo predice chunks de 100 acciones (posiciones objetivo de las articulaciones) y usa una CVAE con latente de 32 dimensiones y peso KL de 10, lo que permite modelar la multimodalidad de las demostraciones. La entrada es `observation.state` (7 valores: 6 articulaciones más pinza) junto con las dos imágenes; las estadísticas de normalización se guardan en los ficheros de preprocesador y postprocesador.

El entrenamiento se realizó con LeRobot 0.6.1 sobre 250 episodios (80.000 fotogramas a 30 fps), 100.000 pasos con batch 16 (aproximadamente 20 épocas), optimizador AdamW con lr 1e-5 (también en el backbone), weight decay 1e-4 y grad clip 10, en una RTX 5060 Laptop de 8 GB. Respecto a la versión anterior (Luna), se pasó de 150 a 250 episodios y de 40.000 a 100.000 pasos. La variante Lens no es un modelo distinto: usa los mismos pesos con temporal ensembling (`temporal_ensemble_coeff = 0.01`, `n_action_steps = 1`).

## Capacidades

- Control robótico de manipulación: genera comandos de posición para 6 articulaciones más pinza en el brazo izquierdo de ALOHA 2.
- Política de imitación entrenada por demostración (imitation learning) para una tarea concreta de inserción de formas con holgura de 3,5 mm.
- Percepción visual fusionada: combina cámara frontal y cámara de muñeca a 128×128.
- Predicción por chunks de 100 acciones, con soporte de temporal ensembling para mejorar la precisión de ejecución.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación académica de políticas de imitación: el modelo sirve como referencia reproducible para comparar configuraciones de ACT en MuJoCo con ALOHA 2, ya que documenta hiperparámetros, datos y resultados por semilla.
- Investigación en inserción de precisión: con una holgura de 3,5 mm, es un banco de pruebas para estudiar el efecto del temporal ensembling (60% a 70% de éxito) y del número de episodios de entrenamiento.
- Desarrollo de pipelines con LeRobot: se carga directamente con `ACTPolicy.from_pretrained("Jakgal9/Vega-2.0")` y se integra en scripts de evaluación o en bucle de simulación MuJoCo.
- Punto de partida para fine-tuning: al ser un checkpoint intermedio de la familia (Luna, Vega 2.0, Vega 2.5, Ikar 2.6, Polaris 3.0/3.5), permite continuar el entrenamiento con más datos o resolución superior.
- Docencia y prototipado en robótica: reproducible en una GPU de consumo de 8 GB, útil para demostrar el ciclo completo de recogida de datos, entrenamiento y evaluación en simulación.
- Estudio de sobreajuste y estabilidad: la familia incluye un ejemplo explícito de sobreajuste (Ikar 2.6), por lo que Vega 2.0 sirve como línea base para analizar curvas de entrenamiento y generalización entre semillas.

## Benchmarks y rendimiento

Tasa de éxito en la tarea de clasificación de formas (bloque insertado en el orificio correcto), 30 episodios por semilla:

| Configuracion | Semilla 1000 | Semilla 2000 | Total |
|---|---|---|---|
| Vega 2.0 (sin ensembling) | 20/30 | 16/30 | 36/60 (60%) |
| Vega 2.0 con temporal ensembling (Lens) | 25/30 | 17/30 | 42/60 (70%) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 0,2 GB y el modelo tiene 51,7 M de parámetros, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo; no se dispone de una medición exacta de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizó en una RTX 5060 Laptop de 8 GB.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja con suficiente memoria para el modelo y el renderizado de MuJoCo.
- Opciones de despliegue: LeRobot 0.6.1 con `ACTPolicy.from_pretrained`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vega 2.0 | 51,7 M | chunk 100 | 60% (70% con ensembling) | no disponible | Hugging Face (lerobot) |
| Luna 1.0 | no disponible | no disponible | no disponible | no disponible | Hugging Face (lerobot) |
| Vega 2.5 | no disponible | no disponible | no disponible | no disponible | Hugging Face (lerobot) |
| Ikar 2.6 | no disponible | no disponible | no disponible (ejemplo de sobreajuste) | no disponible | Hugging Face (lerobot) |
| Polaris 3.0 / 3.5 | no disponible | no disponible | no disponible | no disponible | Hugging Face (lerobot) |

Los modelos de la misma familia son las alternativas naturales; no se dispone de datos de benchmarks ni de especificaciones detalladas de los otros checkpoints en la información proporcionada.

## Limitaciones y advertencias

- Tarea muy acotada: solo resuelve la inserción de un bloque aleatorio en su orificio correspondiente con el brazo izquierdo de ALOHA 2 en MuJoCo; no generaliza a otras tareas ni a robots reales sin validación adicional.
- Tasa de éxito limitada: 60% sin ensembling y 70% con ensembling, insuficiente para aplicaciones de producción sin supervisión.
- Entrenado únicamente en simulación (MuJoCo); el gap sim-to-real no está evaluado.
- Resolución de entrada baja (128×128) y dos cámaras; el rendimiento puede degradarse con cambios de iluminación, texturas o posiciones fuera de la distribución de entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Documentación en polaco y sin model card en castellano; parte de los detalles de entrenamiento y evaluación solo están en la tabla del README.
- Sin datos de sesgos, alucinación o idiomas porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Jakgal9/Vega-2.0
- Luna 1.0: https://huggingface.co/Jakgal9/Luna-1.0
- Vega 2.5: https://huggingface.co/Jakgal9/Vega-2.5
- Ikar 2.6: https://huggingface.co/Jakgal9/Ikar-2.6
- Polaris 3.0: https://huggingface.co/Jakgal9/Polaris-3.0
- Polaris 3.5: https://huggingface.co/Jakgal9/Polaris-3.5
