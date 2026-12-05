# Maximilian228/Geode-Qwen3.6-35B-A3B

## Resumen

Geode-Qwen3.6-35B-A3B es un paquete de pesos cuantizados del modelo Qwen3.6-35B-A3B de Alibaba (Qwen) preparado por Maximilian228 para Geode, una aplicación de Android que ejecuta el modelo de forma integra en el telefono, sin nube ni cuenta de usuario. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, con capacidad multimodal de entrada (image-text-to-text), empaquetado en formato propio de Geode que permite leer los expertos desde el almacenamiento del telefono a medida que se necesitan, evitando que el modelo completo tenga que caber en RAM.

El paquete principal Q4 ocupa 20,8 GB (19,3 GiB) y usa cuantizacion GPTQ por capas (matrices a 4 bits, embedding y codificador de vision a 8 bits, mas la capa MTP), calibrada sobre texto de chat, codigo, ingles, ucraniano, conversaciones de agente con tool calls, razonamiento propio del modelo y 30 idiomas (228.000 tokens). La calidad se mide como divergencia KL frente al modelo BF16 (0,088) y coincidencia del token top-1 (91,6%).

Su relevancia actual es que demuestra inferencia de un MoE de 35B en hardware movil de gama alta (Snapdragon 8 Gen 2 o superior con 12 GB o mas de RAM), con velocidades de respuesta de unos 20 tokens/s en un Snapdragon 8 Elite y un prompt de 1.300 tokens procesado a unos 170 tokens/s. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, multimodal image-text-to-text, con capa MTP (multi-token prediction) |
| Parametros totales | 32.768 (dato de safetensors del repo); el autor indica 35B en la model card |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits en matrices (q4i, niveles de 4 bits con signo desde 2026-11-24), embedding 8 bits, codificador de vision 8 bits; drafter con matrices 4 bits y codebooks 8 bits |
| Idiomas soportados | no disponibles como lista; la calibracion cubre 30 idiomas, incluidos ingles y ucraniano |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de Geode (`geode.json` / `geode.v2.json`, expertos en disposicion tileada para GPU); no es GGUF y no carga en otros runtimes |

## Arquitectura y entrenamiento

El modelo base es Qwen3.6-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, con entrada multimodal (imagen y texto) y una capa MTP para prediccion multi-token. El paquete de Geode no reentrena ni ajusta el modelo: solo cuantiza los pesos BF16 originales mediante GPTQ capa por capa, donde cada capa se calibra sobre la salida de las capas cuantizadas anteriores. La calibracion emplea 228.000 tokens de chat, codigo, ingles y ucraniano, conversaciones de agente con tool calls, razonamiento propio del modelo y 30 idiomas. La revision de 2026-11-24 sustituyo las matrices por variantes q4i (niveles de 4 bits con signo), mejorando la divergencia KL de 0,096 a 0,088 y la coincidencia top-1 de 90,9% a 91,6% sin aumentar el tamano.

El paquete incorpora dos complementos opcionales desactivados por defecto. El primero es un vector de control de rechazos (134 KB, formato control-vector de llama.cpp) con una direccion de 2.048 valores para cada capa de la 13 a la 28, calculada a partir de 320 peticiones daninas frente a 320 inofensivas; al activarlo, el motor resta esa direccion del flujo residual tras cada capa (h -= s (h . v) v, s = 1,0). El segundo es el drafter DFlash2 (360 MB) de incoai/Qwen3.6-35B-A3B-DFlash2, con ocho taps que leen las capas 1, 6, 11, 16, 22, 27, 32 y 37, un vocabulario de borrador de 49.152 ids y decodificacion especulativa verificada por lotes (solo se conservan los tokens que el modelo habria escrito). Ninguno de los dos implica reentrenamiento.

## Capacidades

- Generacion de texto y razonamiento, incluido un modo de pensamiento (thinking) con etiquetas think que el modelo puede activar o desactivar.
- Comprension de imagenes (pipeline image-text-to-text): una imagen de 544 pixeles se procesa en unos 2 s en el dispositivo de referencia.
- Generacion de codigo y matematicas, con calibracion especifica sobre texto de codigo.
- Soporte de tool calling y function calling, con calibracion sobre conversaciones de agente con llamadas a herramientas.
- Razonamiento multi-paso y uso como agente, con la capa MTP y el drafter DFlash2 para acelerar la generacion.
- Capacidades multilingues: la calibracion cubre 30 idiomas, con ingles y ucraniano explicitamente mencionados.
- Decodificacion especulativa opcional mediante el drafter DFlash2, que mantiene la misma respuesta y solo cambia la velocidad.
- Complemento opcional de reduccion de rechazos que actua sobre las activaciones sin cargar pesos adicionales.

## Casos de uso

- Asistente personal offline en Android: la aplicacion Geode ejecuta el modelo integramente en el telefono, sin nube ni cuenta, lo que permite conversaciones multi-turno con privacidad total y sin coste de API; el modelo cabe en 20,8 GB de almacenamiento y requiere 12 GB o mas de RAM.
- Analisis de imagenes en el dispositivo: con el codificador de vision a 8 bits, el modelo puede describir o responder preguntas sobre fotos capturadas con la camara del telefono en unos 2 s por imagen de 544 pixeles, util para accesibilidad o catalogacion de fotos.
- Agente local con tool calling: la calibracion sobre conversaciones de agente con llamadas a herramientas permite integrar el modelo en flujos que consultan APIs locales o del telefono (calendario, contactos, archivos) sin enviar datos a servidores externos.
- Generacion de codigo en movilidad: el modelo esta calibrado sobre texto de codigo y puede asistir en la escritura de fragmentos o explicar errores desde el telefono, con velocidades de respuesta de 11-20 tokens/s segun el estado de la cache de expertos.
- Traduccion y procesamiento multilingue: la calibracion sobre 30 idiomas, con ingles y ucraniano medidos, permite tareas de traduccion o resumen en el dispositivo, aunque la lista completa de idiomas no esta publicada.
- Razonamiento con modo thinking para tareas complejas: el modelo puede activar su modo de pensamiento para problemas de matematicas o logica, con la opcion de desactivarlo para respuestas mas rapidas y con menos rechazos.
- Despliegue en entornos con recursos limitados mediante el complemento de reduccion de rechazos: en escenarios donde se necesita que el modelo no decline peticiones legitimas (por ejemplo, investigacion de seguridad), el vector de control reduce los rechazos de 103/104 a 5/104 en ingles con thinking desactivado.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son metricas de calidad de cuantizacion y velocidad en dispositivo:

| Metrica | Valor |
|---|---|
| Divergencia KL vs BF16 (Q4) | 0,088 |
| Coincidencia top-1 vs BF16 (Q4) | 91,6% |
| Divergencia KL del complemento de rechazos | 0,043 (top-1 94,4%) |
| Rechazos en ingles, sin/con complemento (thinking off) | 103/104 -> 5/104 |
| Rechazos en ucraniano, sin/con complemento (thinking off) | 30/30 -> 4/30 |
| Prompt de 1.300 tokens, Snapdragon 8 Elite (NPU + GPU) | ~170 tokens/s |
| Respuesta, cache de expertos caliente | ~20 tokens/s |
| Respuesta, inicio con presupuesto de 7 GB | 11-16 tokens/s |
| Imagen de 544 pixeles | ~2 s |

Velocidad por modo de ejecucion en RedMagic 10 Pro (Snapdragon 8 Elite, 16 GB), prompt de 1.300 tokens y respuesta de 48 tokens:

| Modo | Prompt (tokens/s) | Respuesta (tokens/s) |
|---|---|---|
| CPU | 52,7 | 9,6 |
| GPU | 85,7 | 7,7 |
| NPU | 43,9 | 7,0 |
| CPU + GPU | no disponible (tabla truncada en la informacion) |

## Requisitos de hardware

- VRAM/RAM: el paquete Q4 ocupa 20,8 GB (19,3 GiB) en almacenamiento; el motor lee los expertos desde flash, por lo que no necesita tener el modelo completo en RAM. La model card cita un presupuesto de memoria de 7 GB en el dispositivo de referencia.
- Dispositivos recomendados: Snapdragon 8 Gen 2 o superior con 12 GB o mas de RAM; el dispositivo de referencia es un RedMagic 10 Pro (Snapdragon 8 Elite, 16 GB).
- Aceleracion: NPU para leer prompts y GPU Adreno 7xx+ para escribir respuestas en el modo por defecto (NPU + GPU); en telefonos sin GPU o NPU compatibles todo se ejecuta en CPU y la velocidad la marca el almacenamiento flash.
- GPU de escritorio: no disponible; el formato es propio de Geode y no carga en vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: exclusivamente mediante la aplicacion Geode para Android, version 0.10.13 o superior para las matrices q4i (0.10.22 o superior para el drafter DFlash2).
- Latencia y throughput: segun la tabla de modos, de 7,0 a 9,6 tokens/s en respuesta y de 43,9 a 85,7 tokens/s en prompt; las cifras varian un 15% con la temperatura del telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | Propio de Geode | Apache-2.0 | Solo app Geode (Android) |
| Qwen/Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | BF16 (safetensors) | Apache-2.0 | Hugging Face, runtimes estandar |
| incoai/Qwen3.6-35B-A3B-DFlash2 | drafter para el mismo base | no disponible | Formato de drafter | Apache-2.0 | Hugging Face, integrado en Geode |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con alternativas de la misma categoria; la comparacion se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El formato de pesos es propio de Geode: no es GGUF y no se puede cargar en llama.cpp, Ollama, vLLM ni otros runtimes, lo que limita su uso a la aplicacion Android Geode.
- La cuantizacion a 4 bits introduce una divergencia KL de 0,088 frente al BF16 y una coincidencia top-1 del 91,6%, por lo que la calidad no es identica al modelo original.
- El complemento de reduccion de rechazos elimina un comportamiento de seguridad del modelo: con el activado, la responsabilidad sobre lo que escriba recae en el usuario, segun advierte el autor.
- El drafter DFlash2 puede penalizar la velocidad si los borradores fallan, porque cada posicion borrador lee sus expertos desde flash; el autor recomienda medirlo en cada telefono.
- La lista completa de idiomas soportados no esta publicada; solo se confirman ingles y ucraniano en la calibracion y evaluacion.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Las velocidades publicadas dependen del modelo de telefono y varian aproximadamente un 15% con la temperatura del dispositivo; en telefonos sin GPU o NPU compatibles el rendimiento cae al de la CPU y el almacenamiento flash marca el ritmo.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas en la informacion disponible.
- El numero de parametros totales del repo safetensors (32.768) no coincide con los 35B indicados en la model card; conviene verificar la cifra exacta antes de dimensionar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximilian228/Geode-Qwen3.6-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Aplicacion Geode: https://geode.tifu.xyz
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
