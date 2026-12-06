# mzxuan/x-vla-robopro-100k

## Resumen

X-VLA RoboPRO 100k es un checkpoint de política vision-lenguaje-acción (VLA) publicado por el usuario mzxuan junto con el benchmark RoboPRO, un conjunto de evaluación para manipulación robótica bimanual centrado en la robustez frente a perturbaciones visuales, lingüísticas y de objetos en escenas interiores desordenadas. El modelo no es un LLM conversacional, sino una política que recibe observaciones de cámara e instrucciones en lenguaje natural y emite acciones del efector final en formato `ee6d`.

La arquitectura sigue el paradigma XVLA, con un backbone visual de estilo Florence-2 que codifica las imágenes y un decodificador de acciones que produce comandos motores de 6 grados de libertad más apertura de pinza. El checkpoint tiene 879.738.545 parámetros (unos 880 millones) y un tamaño de repositorio de 3,5 GB en safetensors, lo que lo sitúa en la gama media de políticas VLA.

Su relevancia actual radica en que acompaña a un benchmark que evalúa algo poco cubierto por otros conjuntos: la degradación del rendimiento de una política cuando cambian las condiciones visuales o la formulación de la instrucción. Está pensado para ser evaluado con el harness oficial de RoboPRO y no para uso conversacional general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XVLA (visión-lenguaje-acción) con backbone visual estilo Florence-2 |
| Parámetros totales | 879.738.545 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modo de acción | `ee6d` (efector final, 6D) |
| Pipeline (HF) | robotics |
| Tarea (HF) | feature-extraction |
| Tamaño del repositorio | 3,5 GB |
| Requiere código personalizado | sí (`custom_code`) |

## Arquitectura y entrenamiento

El modelo es una política XVLA que combina un backbone visual de inspiración Florence-2 con un cabezal de acciones que genera comandos del efector final en representación `ee6d`. La entrada son observaciones de cámara (imágenes) junto con la instrucción en lenguaje natural; la salida es una acción motora de 6 dimensiones más la componente de agarre. El checkpoint se distribuye con código personalizado (`custom_code`), por lo que requiere cargar la implementación específica del autor y no funciona con un `AutoModel` estándar de transformers.

El nombre "100k" sugiere un entrenamiento sobre 100.000 muestras o pasos, aunque la model card no detalla el número exacto de tokens, la composición del dataset ni si hubo etapas de RLHF o ajuste fino con preferencias. El benchmark asociado, RoboPRO, consta de 80 tareas bimanuales en cuatro entornos amueblados, con 16.000 demostraciones y 5.600 instrucciones de lenguaje, lo que da una idea del tipo de datos de manipulación sobre los que se mueve este tipo de políticas. No se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de acciones robóticas de efector final (`ee6d`) condicionadas a imágenes de cámara e instrucciones en lenguaje natural.
- Manipulación bimanual en escenas interiores con obstáculos y desorden.
- Seguimiento de instrucciones en lenguaje natural para tareas de manipulación.
- Robustez evaluada frente a perturbaciones visuales, lingüísticas y de objetos (objetivo del benchmark RoboPRO).
- Extracción de características visuales y multimodales (tarea declarada en Hugging Face: feature-extraction).
- No soporta tool calling, function calling ni razonamiento multi-paso conversacional; no es un modelo de propósito general.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de robustez de políticas VLA: usar el checkpoint como línea base en el harness de RoboPRO para medir cómo cae el éxito al introducir perturbaciones visuales o reformulaciones de la instrucción.
- Investigación en manipulación bimanual: reproducir experimentos sobre las 80 tareas del benchmark y comparar variantes de política con las mismas condiciones.
- Estudio de sensibilidad al lenguaje: alimentar la misma escena con distintas paráfrasis de la instrucción y analizar la varianza en las acciones generadas.
- Desarrollo de pipelines de evaluación: integrar el modelo en el repositorio de RoboPRO para automatizar la recolección de demostraciones y la puntuación de políticas.
- Prototipado en simulación: probar la política en los cuatro entornos amueblados del benchmark antes de transferir a un robot real.
- Análisis de degradación por oclusión: evaluar el comportamiento cuando objetos obstaculizan la escena, aprovechando el diseño obstacle-aware del benchmark.
- Comparación de backbones visuales: al estar basado en un backbone estilo Florence-2, sirve para estudiar el impacto del codificador visual en tareas de acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas por tarea ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 880 millones de parámetros, en fp16 requiere aproximadamente 1,8 GB solo para pesos; en fp32 unos 3,5 GB. El backbone visual y los buffers de imagen añaden consumo adicional.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; una RTX 3090, RTX 4090, A100 o H100 son opciones holgadas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, etc.), siempre que el código personalizado y las dependencias lo permitan.
- Opciones de despliegue: al requerir `custom_code`, no es directamente compatible con vLLM, llama.cpp u Ollama; el despliegue previsto es mediante el harness de RoboPRO y la librería transformers con el código del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| X-VLA RoboPRO 100k | 879,7 M | no disponible | MIT | Hugging Face |
| Políticas VLA comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre políticas XVLA alternativas con las que comparar parámetros, contexto o rendimiento en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo especializado en robótica: no es un LLM de propósito general y no debe usarse para generación de texto, código o conversación.
- Requiere código personalizado (`custom_code`); la carga con transformers estándar puede fallar sin la implementación del autor.
- No se documentan sesgos conocidos, pero al entrenarse con demostraciones de manipulación puede heredar sesgos de los entornos y objetos del dataset.
- Riesgo de alucinación de acciones: en escenas fuera de distribución puede generar comandos motores inválidos o inseguros.
- Limitaciones de idioma y contexto no documentadas; las instrucciones del benchmark están en un idioma no especificado.
- Aunque la licencia es MIT y permite uso comercial, la evaluación de seguridad en un robot real corre por cuenta del usuario.
- Solo 11 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, poca validación comunitaria.
- No se especifican los datos exactos de entrenamiento ni el número de tokens, lo que dificulta reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/mzxuan/x-vla-robopro-100k
- Paper RoboPRO: https://huggingface.co/papers/2611.26971
- Página del proyecto: https://robopro-bench.github.io/RoboPRO/
- Código: https://github.com/robopro-bench/RoboPRO
