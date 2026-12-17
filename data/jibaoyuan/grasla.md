# jibaoyuan/GraSLA

## Resumen

GraSLA (Grasp-hypothesis Spatial-Language-Action) es un modelo ligero de tipo Spatial-Language-Action (SLA) desarrollado por Jibao Yuan y colaboradores, orientado a robótica manipulativa. El modelo toma observaciones visuales y espaciales junto con instrucciones en lenguaje natural y genera acciones de manipulación, utilizando hipótesis de agarre (grasp hypotheses) como priors geométricos para guiar la política. Se publica como checkpoint oficial para el benchmark LIBERO bajo el nombre `grasla_libero.pt`.

El modelo se distribuye en un repositorio de 1,8 GB en formato PyTorch (`.pt`), con licencia Apache 2.0, lo que permite uso comercial y modificación. Su propuesta principal es reducir el coste computacional de los modelos SLA habituales incorporando estructura geométrica explícita en lugar de depender únicamente de un backbone de gran tamaño. El artículo asociado es arXiv:2611.15659 y el código está disponible en GitHub.

La relevancia actual radica en la creciente demanda de políticas robóticas que combinen comprensión del lenguaje con razonamiento espacial en tiempo real, donde los modelos generalistas de visión-lenguaje resultan demasiado pesados para control a bordo. GraSLA apuesta por un diseño ligero con priors geométricos, una línea de trabajo activa en robótica aprendida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spatial-Language-Action (SLA) con hipótesis de agarre como priors geométricos; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch `.pt`) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural; idiomas concretos no especificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), checkpoint `grasla_libero.pt` |

## Arquitectura y entrenamiento

La información disponible describe GraSLA como un modelo Spatial-Language-Action ligero que incorpora hipótesis de agarre como priors geométricos. Esto sugiere una arquitectura que combina un codificador visual-espacial, un codificador de lenguaje y un módulo de predicción de acciones, con un componente explícito que propone y evalúa hipótesis de agarre antes de generar la acción. No se detallan en la model card el número de capas, dimensiones ocultas, mecanismo de atención ni si emplea un transformer estándar o una variante híbrida.

Tampoco se especifican el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El checkpoint publicado corresponde al benchmark LIBERO, un conjunto de tareas de manipulación robótica de largo horizonte, lo que indica que el modelo fue entrenado o ajustado para ese entorno. Para detalles de arquitectura y entrenamiento debe consultarse el artículo arXiv:2611.15659 y el repositorio de código.

## Capacidades

- Generación de acciones de manipulación robótica a partir de observaciones visuales y espaciales.
- Comprensión de instrucciones en lenguaje natural para guiar la política (Spatial-Language-Action).
- Razonamiento espacial asistido por hipótesis de agarre como priors geométricos.
- Ejecución de tareas de manipulación de largo horizonte en el benchmark LIBERO.
- Integración con pipelines de robótica en PyTorch.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en laboratorio con LIBERO: el checkpoint `grasla_libero.pt` está pensado para evaluar y reproducir resultados en las tareas de LIBERO, por lo que su uso directo es la investigación comparativa en ese benchmark.
- Selección de agarre en pinzas paralelas: las hipótesis de agarre como priors geométricos permiten al modelo proponer puntos de agarre antes de planificar la trayectoria, útil en tareas de pick-and-place con objetos de geometría variada.
- Control de brazo robótico guiado por lenguaje: un operador puede dar instrucciones en lenguaje natural ("coge la taza roja y colócala en el plato") y el modelo traduce la instrucción en acciones, adecuado para prototipos de asistencia doméstica.
- Investigación en políticas ligeras: al ser un modelo ligero, sirve como línea base para estudiar el efecto de priors geométricos frente a backbones de visión-lenguaje de mayor tamaño.
- Integración en entornos simulados: el checkpoint puede cargarse en simuladores compatibles con LIBERO para generar datos de demostración o evaluar generalización.
- Desarrollo de pipelines de imitación: el modelo puede usarse como política inicial en aprendizaje por imitación y afinarse con datos propios de una tarea concreta.
- Prototipado de robótica de bajo coste: su tamaño reducido (repo de 1,8 GB) facilita el despliegue en estaciones de trabajo con GPU de gama media, aunque no se publican requisitos exactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el checkpoint es el oficial para LIBERO, sin incluir tasas de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,8 GB, lo que sugiere que el checkpoint en precisión completa o media puede caber en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio es plausible en GPUs con 8-24 GB de VRAM, pero debe verificarse.
- Opciones de despliegue: carga directa en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de GraSLA que permitan una comparación cuantitativa fiable con alternativas como OpenVLA, Octo o π0. La comparación cualitativa se limita a lo declarado en la model card:

| Modelo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|
| GraSLA | SLA ligero con priors de agarre | Apache 2.0 | Checkpoint LIBERO en Hugging Face |
| OpenVLA | VLA basado en modelo de visión-lenguaje | No disponible en esta ficha | No disponible en esta ficha |
| Octo | Política de propósito general | No disponible en esta ficha | No disponible en esta ficha |
| π0 | VLA de flujo | No disponible en esta ficha | No disponible en esta ficha |

Los datos de los modelos alternativos no provienen de la información proporcionada y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado; en robótica se traduce en acciones incorrectas o inseguras, por lo que requiere supervisión en entornos reales.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- El checkpoint está ajustado a LIBERO; su generalización a otros entornos o robots no está documentada.
- No se publican requisitos de hardware, latencias ni métricas de éxito, lo que dificulta evaluar su viabilidad en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso.
- No se documentan medidas de seguridad para despliegue físico; cualquier uso en robot real debe acompañarse de límites de par, paradas de emergencia y validación en simulación.

## Enlaces

- Hugging Face: https://huggingface.co/jibaoyuan/GraSLA
- Artículo: https://arxiv.org/abs/2611.15659
- Página del proyecto: https://minakanmi-yuki.github.io/GraSLA/
- Código: https://github.com/Minakanmi-Yuki/GraSLA
