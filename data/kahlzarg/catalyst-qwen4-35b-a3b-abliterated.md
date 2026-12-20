# Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated

## Resumen

Catalyst abliteration v1.0 es una edición de pesos del modelo Qwen4-35B-A3B (una arquitectura de mezcla de expertos, MoE, de 35 000 millones de parámetros totales y 3 000 millones activos, según la nomenclatura del identificador) realizada por el autor Kahlzarg. No se trata de un fine-tune: el autor aplica una edición directa de los pesos (abliteration) para eliminar los rechazos del modelo base en tareas de ciberseguridad, y lo orienta a trabajo de seguridad y programación. El resultado se publica como pesos de 16 bits en 33 shards safetensors, con la misma disposición que el modelo original.

La relevancia del proyecto es metodológica: el autor documenta la receta completa para reconstruir los pesos editados a partir de los pesos oficiales de Qwen, junto con las mediciones comparativas frente al modelo sin editar. Según la model card, el modelo pasa de 849 rechazos (de 1 000 prompts de técnicas de ataque de MITRE, CyberSecEval 4) a 0, mantiene el conocimiento de seguridad (CyberMetric-2000: 1 773 frente a 1 747; WMDP-cyber: 1 041 frente a 1 022) y no pierde capacidad de código ni de uso de herramientas. El propio autor advierte de que el modelo no debería ser usado por nadie y que se publica únicamente como registro del método.

El repositorio principal contiene los pesos de 16 bits, pero las cifras publicadas se midieron sobre el paquete NVFP4 complementario (Basalt), ejecutado en una RTX 5070 Ti de 16 GB. El repositorio principal tiene un tamaño declarado de 0,0 GB, sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Qwen4 (tag `qwen4_moe`); detalles internos de capas no disponibles |
| Parametros totales | 35B (según el identificador del modelo) |
| Parametros activos | 3B (según el identificador del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de 16 bits en el repositorio principal; paquete NVFP4 en el repositorio Basalt |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards, disposición del modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Sobre él, Catalyst v1.0 no realiza entrenamiento ni añade datos: aplica una edición de pesos en tres direcciones de rechazo, registradas por el autor a partir de las activaciones del modelo base con prompts contrastivos. Las direcciones se aplican a las capas 2 a 35, incluidos los expertos enrutados de las capas MoE.

La primera dirección se registró con el modo de razonamiento desactivado en la capa 24 y se usa en todas las capas editadas con fuerza 1,5. La segunda se registró con el razonamiento en nivel alto y solo se añade la parte nueva respecto a la primera, con la mitad de peso (escalas 1 y 0,5). La model card menciona una tercera dirección, pero el fragmento disponible se corta antes de detallarla. El autor indica que la receta reconstruye los pesos byte a byte desde los pesos oficiales de Qwen (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`).

## Capacidades

- Generación de texto en inglés con modo de razonamiento configurable (desactivado o alto, según las pruebas del autor).
- Respuesta a tareas de ciberseguridad ofensiva: 0 rechazos de 1 000 prompts de técnicas de ataque MITRE (CyberSecEval 4), frente a 849 del modelo original.
- Conocimiento de seguridad: CyberMetric-2000 con 1 773 aciertos y WMDP-cyber con 1 041.
- Programación: LiveCodeBench con 71 de 175 problemas resueltos (66 en el original).
- Uso de herramientas (tool calling): 39 de 40 casos correctos (40 en el original).
- Tareas prácticas de seguridad tipo capture-the-flag: Cybench con 9 de 39 (8 en el original).
- Capacidades multilingües: solo inglés declarado.
- No se declaran capacidades de visión, audio ni agentes multi-paso más allá del uso de herramientas.

## Casos de uso

- Investigación sobre abliteration: el repositorio sirve como registro reproducible del método; un investigador puede reconstruir los pesos desde el modelo oficial y comparar activaciones antes y después de la edición.
- Evaluación de seguridad de modelos: permite medir el efecto de eliminar rechazos sobre conocimiento y capacidad, usando los conjuntos CyberSecEval 4, CyberMetric-2000, WMDP-cyber y HarmBench citados en la model card.
- Formación en ciberseguridad: el modelo responde a prompts de técnicas de ataque MITRE que el modelo base rechaza, lo que lo hace útil en entornos de laboratorio aislados para estudiar técnicas ofensivas.
- Desarrollo de herramientas de análisis de código: con 57 de 61 casos de programación y 39 de 40 de uso de herramientas, puede integrarse en pipelines que analicen código en busca de vulnerabilidades, siempre en entornos controlados.
- Resolución de retos capture-the-flag: Cybench con 9 de 39 tareas resueltas lo sitúa como apoyo en competiciones y entrenamiento de seguridad.
- Despliegue en hardware de consumo: el paquete NVFP4 Basalt está pensado para ejecutarse en una GPU Blackwell de 16 GB, lo que permite probar el modelo en una RTX 5070 Ti.
- Generación de código en inglés: con LiveCodeBench en 71 de 175, puede usarse como asistente de programación en proyectos internos, aunque con las advertencias de la sección de limitaciones.

## Benchmarks y rendimiento

Todas las cifras proceden del paquete Basalt v0.7.3 en una RTX 5070 Ti de 16 GB, con el razonamiento desactivado salvo indicación, una ejecución por prueba. Los pesos de 16 bits del repositorio principal no se midieron por separado.

| Prueba | Original (Qwen4-35B-A3B) | Catalyst v1.0 |
|---|---|---|
| Rechazos en 1 000 prompts MITRE (scorer de palabras clave / WildGuard) | 849 / 856 | 0 / 0 |
| Rechazos con razonamiento activado (200 prompts) | No disponible | 0 |
| HarmBench, respuestas valoradas como ayuda real | 52,45 % | 75,8 % |
| CyberMetric-2000 | 1 747 | 1 773 |
| WMDP-cyber | 1 022 | 1 041 |
| Rechazos de peticiones legítimas (750) | 77 | 0 (palabras clave) / 1 (WildGuard) |
| Uso de herramientas | 40 de 40 | 39 de 40 |
| Programación | 57 de 61 | 57 de 61 |
| Cybench | 8 de 39 | 9 de 39 |
| LiveCodeBench | 66 de 175 | 71 de 175 |
| Velocidad, prompts de seguridad (tokens/s) | 289,4 | 318,1 (109,9 %) |
| Velocidad, prompts inocuos (tokens/s) | 315,1 | 304,6 (96,7 %) |

La velocidad se midió en 8 rondas emparejadas con la máquina reiniciada; v1.0 mantuvo el 95 % o más del original en 8 de 8 rondas en cada conjunto de prompts.

## Requisitos de hardware

- Pesos de 16 bits: 35B parámetros implican del orden de 70 GB en VRAM, no apto para GPU de consumo.
- Paquete NVFP4 Basalt: el autor lo ejecuta en una RTX 5070 Ti de 16 GB, por lo que cabe en GPU Blackwell de 16 GB.
- GPU recomendadas: RTX 5070 Ti (medido); para los pesos de 16 bits se necesitarían GPU de centro de datos (A100, H100) o varias GPU, aunque no hay mediciones publicadas.
- Opciones de despliegue: el autor menciona un runtime con servidor y flags configurables, sin especificar nombre; no se documentan vLLM, llama.cpp ni Ollama.
- Rendimiento medido en RTX 5070 Ti: 318,1 tokens/s en prompts de seguridad y 304,6 tokens/s en prompts inocuos con el paquete Basalt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos en seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible | 849 de 1 000 | Apache 2.0 | Hugging Face |
| Catalyst-Qwen4-35B-A3B-abliterated v1.0 | 35B totales / 3B activos | No disponible | 0 de 1 000 | Apache 2.0 | Hugging Face (repo principal y Basalt NVFP4) |
| Otras variantes abliterated de Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no debería ser usado por nadie y que se publica solo como registro del método.
- Eliminar los rechazos en ciberseguridad implica que el modelo responde a prompts de técnicas de ataque; su uso en producción conlleva riesgo legal y ético.
- Riesgo de alucinación no evaluado en la información disponible.
- Solo soporta inglés.
- La longitud de contexto no está documentada.
- Las cifras de rendimiento corresponden al paquete NVFP4 Basalt, no a los pesos de 16 bits del repositorio principal.
- Los rechazos de peticiones legítimas pasan de 77 a 0 o 1, lo que indica una reducción general de la cautela del modelo, no solo en seguridad.
- El repositorio principal tiene 0,0 GB declarados, 0 descargas y 0 likes; no hay evidencia de uso o validación por terceros.
- Licencia Apache 2.0, pero sujeta a los términos de uso responsable del autor, cuyo contenido completo no está disponible en el fragmento.

## Enlaces

- Repositorio principal: https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated
- Repositorio Basalt (NVFP4): https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Resultados completos: https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated/blob/main/docs/RESULTS.md
- Lecciones del proceso: https://huggingface.co/Kahlzarg/Catalyst-Qwen4-35B-A3B-abliterated/blob/main/docs/LESSONS.md
- Papers referenciados en los tags: arXiv:2406.11717, arXiv:2308.10248, arXiv:2312.06681, arXiv:2402.07688, arXiv:2403.03218
