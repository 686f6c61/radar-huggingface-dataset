# Maxrio/SenseNova-Loop-9B-exl3

## Resumen

SenseNova-Loop-9B EXL3 es una cuantización en formato EXL3 del modelo multimodal SenseNova-Loop-9B, desarrollada por el usuario Maxrio para su uso con ExLlamaV3. El modelo base, creado por SenseNova, es un transformer con arquitectura "looped" (con capas recurrentes) de 9.000 millones de parámetros que acepta entrada de imagen y texto y genera texto, con una ventana de contexto nativa de 512.000 tokens. Esta versión cuantizada conserva la torre de visión en BF16 y añade una cabeza MTP (multi-token prediction) en 4 bits para decodificación especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de contexto ultralargo en GPUs de consumo: la rama de 4.0 bpw ocupa 7,6 GB y cabe en una GPU de 12 GB con 136.000 tokens de contexto. El autor publica recetas de configuración para TabbyAPI con distintos presupuestos de VRAM, además de mediciones de latencia, throughput y divergencia KL frente al modelo sin cuantizar.

La licencia es Apache 2.0 y los idiomas soportados son inglés y chino. La integración con ExLlamaV3 requiere un fork pendiente de revisión upstream (PR #609), por lo que las versiones estándar de ExLlamaV3 y TabbyAPI todavía no cargan el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes ("looped transformer") y torre de visión; cabeza MTP para decodificación especulativa |
| Parametros totales | 9.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512.000 tokens nativo; 136k–512k segun rama y VRAM disponible |
| Tipos de cuantizacion | EXL3 en 4.0, 5.0, 6.0 y 8.0 bits por peso; torre de visión en BF16; cabeza MTP en 4 bits; caché KV en Q8 |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3); ramas separadas por nivel de cuantización |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura de transformer con capas recurrentes (looped transformer), en la que un bloque de capas se reutiliza varias veces, lo que aumenta la profundidad efectiva sin incrementar linealmente el número de parámetros. Incorpora una torre de visión para entrada image-text-to-text y una cabeza MTP (multi-token prediction) que permite decodificación especulativa con salida idéntica a la generación estándar.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card proporcionada corresponde únicamente a la cuantización. La innovación destacable de esta versión es la preservación de la torre de visión en BF16 y de la cabeza MTP en 4 bits, que según el autor permite una generación aproximadamente 2,4 veces más rápida con la misma salida. Las mediciones de divergencia KL sobre 152.145 tokens evaluados (código, chat, alemán, contexto largo, matemáticas, razonamiento y tool calls) sitúan la rama de 8.0 bpw como indistinguible de BF16 (KL 0,00016) y la de 4.0 bpw con una KL de 0,0114, aproximadamente un cuarto de la del checkpoint AWQ oficial de 4 bits (0,044).

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 512.000 tokens.
- Procesamiento de imágenes (image-text-to-text) con resolución de hasta 4 MP según las recetas del autor.
- Razonamiento matemático y resolución de problemas (MATH-500 con un 94,0% en BF16 sobre un subconjunto de 100 problemas).
- Generación y edición de código, incluyendo edición de bloques de código completos.
- Tool calling y function calling (45 de 46 tareas superadas en todas las ramas evaluadas).
- Extracción estructurada de datos (35 de 40 tareas en BF16 y 8.0 bpw).
- Modo de razonamiento ("thinking") desactivable; los benchmarks se midieron con thinking off.
- Decodificación especulativa mediante cabeza MTP integrada, con salida idéntica a la generación sin drafting.
- Capacidades multilingües limitadas a inglés y chino; se reportan resultados en alemán (MGSM) pero no se declara como idioma soportado.

## Casos de uso

- Análisis de documentos extensos con imágenes: la ventana de 512.000 tokens permite procesar informes completos, contratos o expedientes con figuras y tablas intercaladas en una sola pasada, sin fragmentación ni pérdida de contexto entre secciones.
- Asistencia sobre código en repositorios grandes: con 232.000 tokens de contexto en una GPU de 16 GB (rama 5.0 bpw), el modelo puede recibir un árbol de proyecto amplio y responder preguntas de arquitectura o generar parches coherentes con el resto del código.
- Extracción estructurada de datos desde formularios y facturas escaneadas: la combinación de visión y tool calling permite convertir documentos en JSON validado, con una tasa de acierto de 35/40 tareas en las pruebas del autor.
- Automatización de atención al cliente multimodal: conversaciones multi-turno con capturas de pantalla o fotos de producto adjuntas, gracias a la torre de visión en BF16 y al contexto largo que mantiene el historial completo.
- Razonamiento matemático asistido: resolución de problemas paso a paso con modo thinking activable, adecuado para tutoría o verificación de cálculos en entornos educativos.
- Despliegue en estaciones de trabajo con GPU de consumo: la rama 4.0 bpw (7,6 GB) cabe en una RTX 4090 o incluso en GPUs de 12 GB, permitiendo inferencia local de un modelo multimodal de contexto largo sin depender de la nube.
- Edición de código en pipelines de CI/CD: la decodificación especulativa con MTP acelera la edición de bloques de código (58 tok/s en DGX Spark, 114 tok/s en RTX PRO 4500 con 8.0 bpw), lo que la hace viable para tareas de corrección automática.

## Benchmarks y rendimiento

Resultados comparativos entre BF16 (vLLM) y las cuantizaciones (ExLlamaV3 vía TabbyAPI), decodificación greedy y thinking desactivado:

| Benchmark | BF16 | 8.0 bpw | 6.0 bpw | 4.0 bpw |
|---|---:|---:|---:|---:|
| IFEval (prompt-level strict) | 73,8% | 73,2% | 73,6% | 71,9% |
| MATH-500 (subconjunto de 100) | 94,0% | 95,0% | 92,0% | 94,0% |
| MGSM, alemán | 86,4% | 86,8% | 86,4% | 86,4% |
| Tool calling (46 tareas) | 45/46 | 45/46 | 45/46 | 45/46 |
| Extracción estructurada (40 tareas) | 35/40 | 35/40 | 33/40 | 36/40 |

El autor indica que todas las diferencias quedan dentro de los intervalos de confianza del 95% para esos tamaños de muestra. La rama 5.0 bpw no fue evaluada en benchmarks; su KL se sitúa entre la de 6.0 y 4.0 bpw.

Divergencia KL frente a BF16 y acuerdo top-1 por rama:

| Rama | Bits por peso | Cabeza de salida | Tamano | KL vs BF16 | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| 8.0bpw | 8,0 | 16 bits | 12,1 GB | 0,00016 | 99,7% |
| 6.0bpw | 6,0 | 8 bits | 9,3 GB | 0,0015 | 99,0% |
| 5.0bpw | 5,0 | 8 bits | 8,5 GB | 0,0030 | 98,6% |
| 4.0bpw | 4,0 | 8 bits | 7,6 GB | 0,0114 | 97,3% |

En entrada de imagen, la KL frente a BF16 sobre 200 preguntas visuales es de 0,0003 / 0,0025 / 0,0043 / 0,0145 para 8.0 / 6.0 / 5.0 / 4.0 bpw respectivamente.

Rendimiento en RTX PRO 4500 Blackwell (32 GB), una petición, sin drafting:

| Rama | Contexto | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|---:|
| 8.0bpw | 8k | 1.983 | 38,2 |
| 8.0bpw | 128k | 1.428 | 28,2 |
| 6.0bpw | 8k | 2.037 | 47,6 |
| 6.0bpw | 128k | 1.473 | 33,6 |
| 4.0bpw | 8k | 2.014 | 50,3 |
| 4.0bpw | 128k | 1.497 | 38,9 |

Con 8 peticiones paralelas a 8k, el decode total alcanza 216 tok/s (8.0 bpw) y 261 tok/s (4.0 bpw). Con drafting MTP, en DGX Spark con 5.0 bpw se pasa de 22 tok/s en modo plano a 64 tok/s en código, 57 en matemáticas con thinking y 34 en prosa y chat (2,38x de media en diez tareas, salida idéntica). En RTX PRO 4500 con 8.0 bpw se pasa de 41 tok/s a 114 en código, 109 en matemáticas y 66–68 en prosa y chat (2,49x de media en seis tareas).

## Requisitos de hardware

- VRAM estimada: 7,6 GB (4.0 bpw), 8,5 GB (5.0 bpw), 9,3 GB (6.0 bpw), 12,1 GB (8.0 bpw), incluyendo torre de visión (0,9 GB) y cabeza MTP (0,12 GB).
- Contexto máximo según VRAM (solo modelo): 136k con 12 GB, 232k con 16 GB, 456k con 24 GB, 512k con 32 GB.
- Contexto máximo con escritorio en la misma GPU: 104k con 12 GB, 204k con 16 GB, 424k con 24 GB, 512k con 32 GB.
- GPUs recomendadas: RTX PRO 4500 Blackwell (32 GB) para contexto máximo; RTX 4090 (24 GB) para 456k tokens; GPUs de 16 GB para 232k; GPUs de 12 GB para 136k.
- Cabe en GPUs de consumo: sí, desde 12 GB con la rama 4.0 bpw.
- Opciones de despliegue: ExLlamaV3 mediante TabbyAPI con el fork que incluye soporte de SenseNova Loop (PR #609). Las versiones estándar de ExLlamaV3 y TabbyAPI no cargan el modelo todavía.
- Latencia y throughput: ver tabla de rendimiento; con MTP drafting se alcanzan 114 tok/s en código con 8.0 bpw en RTX PRO 4500 y 64 tok/s en DGX Spark con 5.0 bpw.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación se limita a las cuantizaciones del propio modelo y a las referencias de divergencia KL citadas por el autor.

| Modelo | Parámetros | Contexto | KL vs BF16 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| SenseNova-Loop-9B EXL3 8.0 bpw | 9B | 512k | 0,00016 | Apache 2.0 | Hugging Face (rama 8.0bpw) |
| SenseNova-Loop-9B EXL3 6.0 bpw | 9B | 512k | 0,0015 | Apache 2.0 | Hugging Face (rama 6.0bpw) |
| SenseNova-Loop-9B EXL3 4.0 bpw | 9B | 512k | 0,0114 | Apache 2.0 | Hugging Face (rama 4.0bpw) |
| Checkpoint FP8 de la comunidad (referencia) | 9B | no disponible | 0,0036 | no disponible | no disponible |
| AWQ oficial de 4 bits (referencia) | 9B | no disponible | 0,044 | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés y chino de forma declarada; el rendimiento en otros idiomas, incluido el castellano, no está evaluado.
- Requiere un fork de ExLlamaV3 pendiente de revisión upstream; las versiones estándar de ExLlamaV3 y TabbyAPI no cargan el modelo, lo que complica el despliegue en producción.
- La rama 4.0 bpw pierde más calidad en alemán y chat abierto que en matemáticas, código y tool calling, según las mediciones del autor.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de veracidad ni de sesgos en la información disponible.
- El contexto máximo práctico depende de la VRAM: en GPUs de 12 GB se limita a 136k tokens aunque el modelo soporte 512k.
- La cuantización EXL3 está ligada al ecosistema ExLlamaV3; no es portable a otros motores de inferencia como vLLM o llama.cpp.
- No se dispone de información sobre los datos de entrenamiento del modelo base, lo que impide evaluar sesgos de composición del dataset.
- El número de descargas (24) y likes (1) es muy bajo, por lo que el soporte de la comunidad y la validación independiente son limitados.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Maxrio/SenseNova-Loop-9B-exl3
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Repositorio de recetas y configuraciones: https://github.com/Maxrio9/sensenova-loop-9b-exl3-recipes
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Pull request de soporte SenseNova Loop en ExLlamaV3: https://github.com/turboderp-org/exllamav3/pull/609
- Configuración TabbyAPI 12 GB: https://github.com/Maxrio9/sensenova-loop-9b-exl3-recipes/blob/main/configs/tabby-12gb.yml
- Configuración TabbyAPI 16 GB: https://github.com/Maxrio9/sensenova-loop-9b-exl3-recipes/blob/main/configs/tabby-16gb.yml
- Configuración TabbyAPI 24 GB: https://github.com/Maxrio9/sensenova-loop-9b-exl3-recipes/blob/main/configs/tabby-24gb.yml
- Configuración TabbyAPI 32 GB: https://github.com/Maxrio9/sensenova-loop-9b-exl3-recipes/blob/main/configs/tabby-32gb.yml
