# ingot-mlx/Qwen4-35B-A3B-MLX-4bit-calib

## Resumen

Qwen4-35B-A3B-MLX-4bit-calib es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Frente a la conversión estándar de 4 bits por redondeo directo, esta versión aplica GPTQ con un conjunto de calibración para elegir los valores cuantizados, manteniendo exactamente el mismo diseño de ficheros (nombres, formas, dtypes y `config.json` idénticos) que mlx-community/Qwen4-35B-A3B-4bit-text.

El resultado es una reducción del 76 % en la divergencia KL media respecto al modelo bf16 original, a igual tamaño (31,26 GB de pesos) y misma velocidad de inferencia. El modelo es solo texto: no incluye la torre de visión ni la capa MTP del original, por lo que no acepta entrada de imágenes. Está pensado para ejecutarse en Apple Silicon mediante MLX, con el runtime ingot o con mlx-lm.

La relevancia de esta ficha radica en que demuestra que una calibración cuidadosa (GPTQ secuencial capa a capa) puede recuperar gran parte de la calidad perdida en la cuantización a 4 bits sin aumentar el tamaño ni cambiar el formato de despliegue, algo especialmente crítico en modelos MoE con componentes sensibles como los mezcladores de flujo de hiperconexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención lineal, mezcladores de flujo de hiperconexión, índice de atención dispersa (QSA) y tablas de embedding n-gram |
| Parametros totales | 55.518.002.048 (según safetensors); el autor indica 35B totales + 20,5B en tablas de embedding n-gram |
| Parametros activos | ~3B por token (MoE, 35B totales) |
| Longitud de contexto | 128K (con ingot en Mac de 32 GB); 64K con plan de 24 GB; no especificado para mlx-lm |
| Tipos de cuantizacion | 4 bits afín, tamaño de grupo 64, escalas y sesgos en bf16; router MoE en bf16; ~4,5 bits por peso en promedio |
| Idiomas soportados | No disponible (la model card no detalla idiomas; los datos de calibración incluyen inglés, español, francés, alemán y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (58 shards), librería MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35B parámetros totales y ~3B activos por token, más 20,5B parámetros adicionales en tablas de embedding n-gram. Incorpora atención lineal, mezcladores de flujo de hiperconexión, un índice de atención dispersa (QSA) que empieza a seleccionar bloques de claves más allá de los 2.048 tokens de contexto, y una capa MTP (multi-token prediction). Esta conversión concreta no incluye la torre de visión ni la capa MTP del original.

El proceso de cuantización emplea GPTQ secuencial capa a capa: cada capa se calibra sobre las salidas de las capas ya cuantizadas, transmitiendo los pesos bf16 desde disco (el modelo bf16 de 113 GB no necesita caber en memoria). Dentro de cada capa, los módulos se cuantizan en el orden del flujo de datos: proyecciones n-gram, mezclador de flujo antes de la atención, atención o atención lineal (con la proyección del indexador), mezclador de flujo antes del MoE y el MoE (experto compartido y luego cada experto con su propia matriz de Hessian ponderada por sus puntuaciones de router). El conjunto de calibración tiene ~490K tokens: 41 % texto genérico público (calibration_datav3 de bartowski y extractos de Project Gutenberg en inglés, español, francés, alemán y chino), 31 % conversaciones generadas por el propio Qwen4-35B-A3B a partir de prompts de oasst1 en varios idiomas y tareas de código, con y sin razonamiento, y 29 % texto privado del autor (notas técnicas, código y sesiones de agente de programación) no publicado.

La innovación principal es el uso de GPTQ con calibración en lugar de redondeo directo, lo que reduce la divergencia KL media de 0,510 a 0,121 y eleva la coincidencia top-1 del 75,7 % al 88,2 %. El autor señala que la mayor parte de la pérdida en la conversión estándar proviene de los mezcladores de flujo de hiperconexión redondeados a 4 bits: aislados, con el resto en bf16, dan una KL de 0,405; tras GPTQ bajan a 0,007.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código, incluyendo tareas de agente de programación con tool calling (la calibración incluye transcripciones largas de tool-calling).
- Capacidades multilingües parciales: los datos de calibración cubren inglés, español, francés, alemán y chino, aunque la model card no declara una lista oficial de idiomas soportados.
- Soporte de contexto largo de hasta 128K tokens con ingot (64K con el plan de 24 GB).
- Modo de razonamiento: la calibración incluye conversaciones con y sin razonamiento, pero la model card no detalla la interfaz de activación.
- Sin visión: la torre de visión no está incluida, por lo que la entrada de imágenes no funciona.
- Sin capa MTP: no se incluye la predicción multi-token del original.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en entornos de desarrollo sobre Apple Silicon para autocompletar, explicar y refactorizar código, aprovechando su soporte de tool calling y su calibración específica con sesiones de agente de programación.
- Agentes de tool calling multi-paso: con 128K de contexto y entrenamiento/calibración en transcripciones largas de herramientas, es adecuado para pipelines de agentes que encadenan llamadas a APIs y razonamiento intermedio.
- Atención al cliente automatizada: la ventana de 128K permite gestionar conversaciones multi-turno con historial extenso y documentación adjunta, ejecutándose en un Mac de 32 GB sin GPU dedicada.
- Procesamiento de documentación técnica multilingüe: la calibración con texto en inglés, español, francés, alemán y chino lo hace utilizable para resúmenes y extracción de información en esos idiomas, aunque la cobertura oficial no está declarada.
- Prototipado e investigación en local: investigadores pueden evaluar el comportamiento de un MoE de 35B en hardware de consumo Apple, con la ventaja de que el formato es idéntico al de la conversión estándar y se puede intercambiar sin cambiar el código de carga.
- Generación de código en pipelines de CI/CD: al ejecutarse con mlx-lm o ingot en un Mac, puede automatizar revisiones de código, generación de tests o documentación sin depender de servicios en la nube.
- Despliegue en entornos con restricciones de privacidad: al ser local y con licencia Apache 2.0, es apto para procesar datos sensibles sin enviarlos a terceros.

## Benchmarks y rendimiento

La model card no publica benchmarks downstream (MMLU, HumanEval, GSM8K, etc.); solo reporta métricas de divergencia KL frente al modelo bf16 sobre 36.569 tokens no usados en calibración.

| Variante | Pesos de texto | KL media | KL p99 | Coincidencia top-1 | KL genérico | KL privado | KL agente |
|---|---|---|---|---|---|---|---|
| mlx-community 4bit-text (redondeo) | 31,26 GB | 0,510 | 4,65 | 75,7 % | 0,456 | 0,553 | 0,743 |
| mlx-community oQ4e-mtp (precisión mixta) | 33,81 GB (+8 %) | 0,083 | 1,19 | 90,7 % | 0,065 | 0,098 | 0,277 |
| Este modelo (GPTQ calibrado) | 31,26 GB | 0,121 | 1,60 | 88,2 % | 0,109 | 0,131 | 0,335 |

Frente a la conversión 4-bit estándar: −0,389 de KL media (IC 95 % −0,449 a −0,336), es decir, −76 %, a igual tamaño y formato. Frente a oQ4e: diferencia de +0,038 (IC 95 % −0,046 a −0,032), con oQ4e un 8 % más grande y con distinto diseño de ficheros.

## Requisitos de hardware

- VRAM/memoria unificada: 31,26 GB de pesos; 1,8 GB en pesos densos, 18,1 GB en expertos y 11,5 GB en tablas n-gram.
- Mac mínimo con ingot: 32 GB (medido), con las tablas n-gram en SSD (16 filas de 72 bytes por token, caché CPU de 0,5 GB) y contexto de 128K.
- Con ingot en 24 GB: expertos parcialmente desde SSD (caché de 11,3 GB), contexto de 64K; decodificación medida a 44-48 tok/s en el Mac de 32 GB con esa caché.
- Con ingot en 16 GB: caché de 4,6 GB, no medido.
- Con mlx-lm: todo el modelo va a memoria GPU, incluidas las tablas n-gram; en un Mac de 32 GB se queda sin memoria (medido). Se recomienda un Mac de 48 GB o más (mlx-community reporta ~32 GB de pico para su conversión del mismo tamaño; no medido por el autor). Leyendo las tablas n-gram por filas desde el fichero, mlx-lm alcanzó un pico de 19,9 GB en el Mac de 32 GB.
- Opciones de despliegue: MLX con ingot (https://github.com/ingot-mlx/ingot) o mlx-lm.
- Latencia y throughput: 44-48 tok/s en decodificación con ingot y caché de expertos en Mac de 32 GB; no se reportan más cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GPTQ calibrado) | 55,5B totales / ~3B activos | 128K (ingot, 32 GB) | 0,121 | Apache 2.0 | MLX, safetensors |
| mlx-community/Qwen4-35B-A3B-4bit-text | 55,5B totales / ~3B activos | No disponible | 0,510 | Apache 2.0 | MLX, safetensors |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 55,5B totales / ~3B activos | No disponible | 0,083 | Apache 2.0 | MLX, safetensors (precisión mixta) |
| Qwen/Qwen4-35B-A3B (bf16) | 55,5B totales / ~3B activos | No disponible | 0 (referencia) | Apache 2.0 | Safetensors bf16 (113 GB) |

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP no están incluidas; la entrada de imágenes no funciona.
- El índice de atención dispersa (QSA) no se ha ejercitado en la evaluación: las secuencias de prueba tienen como máximo 1.024 tokens y el indexador solo actúa más allá de 2.048 tokens, por lo que el efecto sobre la calidad en contexto largo no está medido.
- No se han medido benchmarks downstream (MMLU, suites de código, etc.); solo divergencia KL.
- La partición privada de la evaluación (texto técnico en español e inglés, código y sesiones de agente) no se publica, por lo que esas columnas son indicativas.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la model card; los datos de calibración incluyen texto público y generado, con posible sesgo de dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- En producción con mlx-lm se necesita un Mac de 48 GB o más; con ingot se puede bajar a 32 GB o incluso 24 GB con contexto reducido.
- El formato de ficheros es idéntico al de la conversión estándar, lo que permite intercambiarlos, pero no es compatible con el diseño de precisión mixta de oQ4e.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ingot-mlx/Qwen4-35B-A3B-MLX-4bit-calib
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Conversión 4-bit estándar: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Conversión de precisión mixta: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Runtime ingot: https://github.com/ingot-mlx/ingot
