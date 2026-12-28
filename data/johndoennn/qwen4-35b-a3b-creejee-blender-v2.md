# JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v2

## Resumen

Qwen4-35B-A3B CreeJee + Blender v2 es un ajuste fino (LoRA fusionado) del modelo base Qwen4-35B-A3B, desarrollado por el usuario JohnDOeNNN y publicado en Hugging Face bajo licencia Apache 2.0. El modelo esta especializado en la generacion de codigo para Blender mediante la API `bpy` (Python), combinando esa capacitacion con datos de matematicas, razonamiento y comportamiento agentico. La nomenclatura "35B-A3B" indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque estos datos proceden del nombre del modelo y no de la model card.

El modelo se encuentra en estado de entrenamiento activo ("training in progress"): los checkpoints y artefactos se estan respaldando en el repositorio y la model card actual es un marcador de posicion que sera sustituido por la version final. La version v2 retrena la misma receta LoRA de v1 anadiendo 5.000 soluciones verificadas del conjunto de entrenamiento de GSM8K (con 100 reservadas para evaluacion) para corregir la regresion en GSM8K observada en v1, donde el modelo base obtenia un 98% y el modelo fusionado bajaba al 90%.

Es relevante ahora porque representa un caso de ajuste fino vertical sobre un modelo MoE de gran tamano orientado a un dominio tecnico concreto (automatizacion 3D en Blender), incluyendo un reparto de tokens de entrenamiento muy especifico: Blender 73,3%, matematicas 14,5%, agentico 4,5%, chat 4,1% y razonamiento 3,6%. No obstante, el repositorio tiene 0 descargas y 0 likes, y el tamano del repo es de 0,9 GB, lo que sugiere que aun no contiene los pesos completos del modelo de 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del nombre "35B-A3B"; no confirmada en la model card) |
| Parametros totales | 35B (segun el nombre del modelo; no disponible en la model card) |
| Parametros activos | 3B (segun el nombre "A3B"; no disponible en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (mencionado en tags y model card); cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (segun tags); LoRA fusionado |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen4-35B-A3B, que por su denominacion adopta un diseno de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos. Sobre ese modelo se aplica una receta de ajuste fino LoRA que posteriormente se fusiona en los pesos (tag `lora-merged`). La model card no detalla la arquitectura interna ni el numero de tokens totales del modelo base.

El entrenamiento de v2 reutiliza la mezcla de datos de v1 y anade 5.000 soluciones verificadas del split de entrenamiento de GSM8K, formateadas con el prompt exacto de evaluacion y con 100 ejemplos reservados para evaluacion. El objetivo explicito es corregir la regresion de GSM8K de v1 (base 98% frente a fusionado 90%). Los pesos de tokens entrenados en v2 son: Blender 73,3%, matematicas 14,5%, agentico 4,5%, chat 4,1% y razonamiento 3,6%. El autor menciona analisis con Claude y resultados de experimentos en la carpeta `docs/` del repositorio, no disponibles en la informacion proporcionada. No se indica si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo Python para Blender usando la API `bpy`, dominio principal del ajuste (73,3% del entrenamiento).
- Razonamiento matematico y resolucion de problemas tipo GSM8K (14,5% de los datos de entrenamiento).
- Comportamiento agentico y uso de herramientas (4,5% de los datos).
- Conversacion general de chat (4,1% de los datos).
- Razonamiento estructurado (3,6% de los datos).
- Capacidad heredada del modelo base Qwen4-35B-A3B no documentada en la model card (no disponible).
- Soporte multilingue: no disponible.

## Casos de uso

- Automatizacion de scripts de Blender: generar scripts `bpy` que creen escenas, objetos, materiales, iluminacion o animaciones a partir de instrucciones en lenguaje natural, aprovechando que el 73,3% del entrenamiento se centra en este dominio.
- Asistentes integrados en flujos de trabajo 3D: ayudar a artistas tecnicos a depurar errores en scripts de Blender o adaptar operadores bpy a versiones concretas de la aplicacion.
- Generacion de geometria procedural: producir scripts que construyan mallas, modificadores o nodos de geometria de forma parametrica para pipelines de produccion.
- Automatizacion de procesamiento por lotes: crear scripts que recorran escenas, apliquen transformaciones y exporten assets en formatos como FBX, OBJ o glTF mediante `bpy`.
- Agentes con razonamiento multi-paso: el 4,5% de datos agenticos y el 3,6% de razonamiento permiten encadenar herramientas y pasos para resolver tareas de automatizacion complejas.
- Tutoria y resolucion de problemas matematicos: el refuerzo con GSM8K permite usar el modelo en tareas aritmeticas y de razonamiento numerico, aunque su rendimiento final en v2 aun no se ha publicado.
- Prototipado de pipelines con function calling: al estar basado en una arquitectura MoE con 3B parametros activos (segun la denominacion), puede desplegarse con costes de inferencia contenidos en tareas de orquestacion de herramientas.

## Benchmarks y rendimiento

El unico dato publicado en la model card es el resultado de GSM8K de v1:

| Modelo | GSM8K |
|---|---|
| Qwen4-35B-A3B (base) | 98% |
| v1 (LoRA fusionado) | 90% |
| v2 (LoRA fusionado) | no disponible (entrenamiento en curso) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia general segun los 35B de parametros implicados en el nombre, una inferencia en FP16 requeriria del orden de 70 GB, y en cuantizaciones GGUF de 4 bits del orden de 20 GB; estos valores son estimaciones basadas en el tamano nominal y no en mediciones del autor.
- GPU recomendadas (estimacion): A100 o H100 de 80 GB para FP16; GPUs consumer de 24 GB como RTX 3090 o RTX 4090 para cuantizaciones GGUF de 4 bits, si el modelo final cabe en esa huella.
- Cabida en GPU consumer: probable solo con cuantizacion GGUF y segun el tamano real de los pesos, que aun no esta confirmado.
- Opciones de despliegue: llama.cpp u Ollama para GGUF; vLLM o TGI para safetensors, no confirmadas por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa cuantitativa. El modelo base es Qwen4-35B-A3B, de Qwen, bajo licencia Apache 2.0; frente a la variante base, este ajuste cambia el foco hacia codigo de Blender y refuerzo matematico, con una regresion documentada en v1 que v2 pretende corregir. Alternativas de ajustes verticales para Blender `bpy` o MoE de tamano equivalente: no disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B-A3B (segun nombre) | no disponible | no disponible | Modelo base de referencia |
| Qwen4-35B-A3B CreeJee + Blender v1 | 35B-A3B (segun nombre) | no disponible | Apache 2.0 | GSM8K 90% frente a 98% del base |
| Qwen4-35B-A3B CreeJee + Blender v2 | 35B-A3B (segun nombre) | no disponible | Apache 2.0 | Entrenamiento en curso |

## Limitaciones y advertencias

- Estado incompleto: el autor declara "training in progress"; los pesos finales, la evaluacion y la model card definitiva aun no estan publicados.
- Repositorio de 0,9 GB, muy por debajo del tamano esperado para un modelo de 35B, lo que indica que los pesos completos no estan presentes.
- Regresion documentada en v1: el ajuste LoRA redujo GSM8K del 98% al 90%; v2 intenta corregirla pero no hay resultados publicados que lo confirmen.
- Sesgo de dominio: el 73,3% de los datos de entrenamiento es Blender, por lo que el rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinacion en APIs de Blender: la generacion de scripts `bpy` puede producir funciones, parametros u operadores inexistentes o incompatibles con versiones concretas de Blender.
- Idiomas y longitud de contexto no documentados; no se puede asumir soporte multilingue ni ventana concreta.
- Sin descargas ni valoraciones: no hay evidencia de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B, no incluida en la informacion proporcionada.
- Los parametros (35B totales, 3B activos) proceden del nombre del modelo y no de documentacion tecnica verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v1
- Version v1: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v1
- Repositorio v2: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v2
