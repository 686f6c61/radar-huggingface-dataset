# Deduktive/GenPA

## Resumen

GenPA (Image Generators as Efficient Robot Policies) es una familia de checkpoints de política robótica desarrollada por Deduktive que reutiliza un generador de imágenes como columna vertebral para el control de robots. El modelo parte de FLUX.2 [klein] base 4B, un transformer de difusión de Black Forest Labs con licencia Apache 2.0, y lo afina para predecir 16 acciones de robot en una sola pasada hacia adelante a partir de observaciones RGB, instrucciones en lenguaje natural y propiocepción. La profundidad se emplea como señal de supervisión auxiliar durante el entrenamiento, pero no es necesaria en inferencia.

La relevancia del enfoque reside en su eficiencia: en lugar de entrenar un transformer específico para robótica desde cero, aprovecha los priors visuales y semánticos de un generador de imágenes preentrenado a gran escala, añadiendo un prefijo de acción aprendido y un adaptador de acción sobre el transformer afinado. El resultado son políticas que predicen secuencias de acción completas (chunks) en un único forward pass, lo que simplifica el bucle de control y reduce la latencia frente a esquemas autoregresivos o de difusión iterativa.

Se distribuyen tres checkpoints: dos para el benchmark LIBERO (con supervisión de profundidad y una variante solo-acción como línea base emparejada) y uno bimanual para RoboTwin 2.0. El repositorio ocupa 23,5 GB e incluye los pesos del transformer afinado, el prefijo de acción y el adaptador, además de las estadísticas de normalización necesarias para decodificar las acciones. No se proporcionan datos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (FLUX.2 [klein] base 4B) afinado como politica robotica, con prefijo de accion aprendido y adaptador de accion |
| Parametros totales | 4B (modelo base FLUX.2 [klein] base 4B); parametros adicionales del prefijo y adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones se procesan mediante el text encoder de FLUX.2) |
| Licencia | apache-2.0 |
| Formato de pesos | .pt (PyTorch); el autoencoder y el text encoder se obtienen de los releases upstream de FLUX.2 |
| Tamano del repo | 23,5 GB |
| Entrada | RGB + lenguaje + propiocepcion (profundidad solo en entrenamiento) |
| Salida | 16 x 7 acciones (LIBERO) / 16 x 14 acciones (RoboTwin bimanual) |
| Pasos de entrenamiento | 32.000 (LIBERO depth), 28.000 (LIBERO action-only), 64.000 (RoboTwin depth) |

## Arquitectura y entrenamiento

GenPA se construye sobre el transformer de difusión FLUX.2 [klein] base 4B. Sobre el transformer afinado se añaden dos componentes: un prefijo de acción aprendido, que actúa como condicionamiento para la generación de acciones, y un adaptador de acción que proyecta las representaciones internas a la dimensión de acción del robot. La política predice un chunk de 16 acciones en un único forward pass, condicionado por la observación RGB, la instrucción en lenguaje y el estado propioceptivo. La profundidad se usa como supervisión auxiliar durante el entrenamiento (checkpoints `_depth`), pero no se requiere en inferencia. Los checkpoints LIBERO usan `libero/dataset_stats.json` para normalizar el estado y decodificar acciones; el checkpoint RoboTwin usa `robotwin/absolute_stats.json`.

Los datos de entrenamiento provienen de los datasets Deduktive/GenPA-LIBERO y flex-pi/robotwin_3d. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el uso de un generador de imágenes preentrenado como política robótica eficiente, con supervisión de profundidad como señal auxiliar y predicción de chunks de acción en una sola pasada.

## Capacidades

- Predicción de 16 acciones de robot en un único forward pass a partir de RGB, lenguaje y propiocepción.
- Control de manipulación robótica en el benchmark LIBERO y LIBERO-Plus (checkpoint `genpa_libero_depth.pt`).
- Control bimanual en RoboTwin 2.0, escenarios Clean y Randomized (checkpoint `genpa_robotwin_depth.pt`, salida 16 x 14).
- Condicionamiento por instrucciones en lenguaje natural mediante el text encoder de FLUX.2.
- Uso de profundidad como supervisión auxiliar en entrenamiento (no requerida en inferencia).
- Variante solo-acción como línea base emparejada para ablaciones.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Manipulación robótica en entornos tipo mesa (LIBERO): el checkpoint `genpa_libero_depth.pt` predice chunks de 16 acciones de 7 dimensiones, adecuado para tareas de apilar, abrir cajones o colocar objetos con instrucciones en lenguaje.
- Evaluación comparativa de políticas: la variante `genpa_libero_action_only.pt` permite aislar el efecto de la supervisión de profundidad frente al mismo entrenamiento sin ella, útil para investigación en representaciones auxiliares.
- Manipulación bimanual: el checkpoint RoboTwin emite 16 x 14 acciones, pensado para tareas con dos brazos en escenarios Clean y Randomized.
- Investigación en reutilización de generadores de imágenes: sirve como base para estudiar cuánto prior visual de un modelo de difusión se transfiere al control motor.
- Prototipado rápido de políticas: al predecir un chunk completo en un solo paso, simplifica el bucle de control en laboratorios con hardware limitado.
- Reproducción de resultados académicos: los scripts `smoke_policy.py` y el evaluador de benchmark permiten validar checkpoints y normalización antes de experimentos cerrados.
- Fine-tuning sobre nuevos datasets: el prefijo y adaptador de acción son módulos acoplados al transformer, lo que facilita adaptar la política a nuevas morfologías partiendo de los pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 4B parámetros y el repo pesa 23,5 GB, por lo que se requiere al menos una GPU con suficiente memoria para el transformer, el autoencoder y el text encoder de FLUX.2.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo base, cabría esperar GPUs de gama alta (A100, H100) o consumer de gran VRAM, pero no se confirma.
- ¿Cabe en GPU consumer?: no confirmado; depende de la cuantización, que no está documentada.
- Opciones de despliegue: PyTorch con los scripts del repositorio (`tools/smoke_policy.py`, evaluador de benchmark); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas basadas en generadores de imágenes) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks en la información disponible, por lo que el rendimiento real frente a alternativas no puede verificarse.
- Los checkpoints están especializados por benchmark (LIBERO y RoboTwin); no se documenta su generalización a otros entornos o morfologías.
- La profundidad se usa solo en entrenamiento; en inferencia la política depende de RGB, lenguaje y propiocepción, sin señal de profundidad explícita.
- Es necesario descargar el autoencoder y el text encoder de los releases upstream de FLUX.2; los checkpoints no los incluyen.
- La normalización es crítica: usar `libero/dataset_stats.json` o `robotwin/absolute_stats.json` según corresponda, o las acciones decodificadas serán incorrectas.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base FLUX.2 y de los componentes upstream.
- El repo tiene 0 descargas y 2 likes en el momento de la consulta, lo que sugiere validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deduktive/GenPA
- Paper en arXiv: https://arxiv.org/abs/2611.27446
- Página del proyecto: https://deng-zian.github.io/GenPA-website/
- Código: https://github.com/deng-zian/GenPA
- Dataset LIBERO: https://huggingface.co/datasets/Deduktive/GenPA-LIBERO
- Dataset RoboTwin: https://huggingface.co/datasets/flex-pi/robotwin_3d
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Guía de checkpoints: https://github.com/deng-zian/GenPA/blob/main/docs/CHECKPOINTS.md
- Evaluación cerrada: https://github.com/deng-zian/GenPA/blob/main/docs/EVALUATION.md
- Resultados: https://github.com/deng-zian/GenPA/blob/main/docs/RESULTS.md
- Setup: https://github.com/deng-zian/GenPA/blob/main/docs/SETUP.md
- Estadísticas LIBERO: https://huggingface.co/Deduktive/GenPA/blob/main/libero/dataset_stats.json
- Estadísticas RoboTwin: https://huggingface.co/Deduktive/GenPA/blob/main/robotwin/absolute_stats.json
- Checkpoint LIBERO depth: https://huggingface.co/Deduktive/GenPA/resolve/main/genpa_libero_depth.pt
- Checkpoint LIBERO action-only: https://huggingface.co/Deduktive/GenPA/resolve/main/genpa_libero_action_only.pt
- Checkpoint RoboTwin depth: https://huggingface.co/Deduktive/GenPA/resolve/main/genpa_robotwin_depth.pt
