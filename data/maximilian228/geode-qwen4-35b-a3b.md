# Maximilian228/Geode-Qwen4-35B-A3B

## Resumen

Geode-Qwen4-35B-A3B es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B, desarrollado por el usuario Maximilian228 para la aplicación Android Geode, que ejecuta modelos de lenguaje íntegramente en el teléfono sin nube ni cuenta. El modelo base, de la serie Qwen4 de Qwen, es un mixture of experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, al que se añade una tabla de embeddings n-gram de 20.000 millones de parámetros.

El paquete resuelve el problema de desplegar un MoE de esta envergadura en dispositivos móviles: los expertos enrutados se cuantizan con GPTQ a 4 bits (variante q4i) o 2 bits (variante q2i), se leen desde flash y solo se mantiene en RAM una fracción de la tabla, de modo que el modelo corre con 12 GB de RAM (16 GB recomendable). El repositorio incluye variantes para CPU y para la NPU de Snapdragon, y soporta además entrada de imágenes mediante un codificador de visión opcional.

Es relevante ahora porque demuestra que un MoE de 35B con contexto de hasta 131.072 tokens en la app puede ejecutarse localmente en un smartphone de 64 bits, con una degradación de calidad medible (KL de 0,0800 en 4 bits y 0,41 en 2 bits frente al modelo BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) híbrida: 40 capas (30 Gated DeltaNet, 10 atención dispersa con indexador), 4 flujos de residuo con compuerta, 256 expertos (8 activos por token más uno compartido) |
| Parametros totales | 35.000 millones (más tabla de embeddings n-gram de 20.000 millones) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens en entrenamiento; la app ofrece hasta 131.072 tokens |
| Tipos de cuantizacion | GPTQ 4 bits (q4i), GPTQ 2 bits (q2i), embedding 8 bits (q8), tabla n-gram en FP8 o q4i, matrices densas en bf16/f32 |
| Idiomas soportados | no disponible (los datos de calibración citan inglés, ucraniano, alemán, polaco, código y llamadas a herramientas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de Geode (`geode.v3.json` / `geode.v2.json`), archivos `.bin`; no es GGUF ni compatible con otros runtimes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas Gated DeltaNet con 10 capas de atención dispersa dotadas de indexador, cuatro flujos de residuo con compuerta y 256 expertos enrutados más un experto compartido, de los que 8 responden a cada token. A ello se suma una tabla n-gram de 20.000 millones de parámetros y una capa MTP de borrador para decodificación especulativa. En benchmarks el autor sitúa el modelo ligeramente por debajo de Qwen3.8-Flash-Next con un tercio del tamaño del paquete de este último.

La cuantización se realizó con GPTQ directamente desde el checkpoint BF16 de Qwen. Los expertos enrutados (40 capas) ocupan 18,12 GB en q4i y se leen desde flash; las matrices densas (1,57 GB) y el embedding (540 MB) se cuantizan aparte. La capa MTP también se cuantizó con GPTQ sobre los estados ocultos del propio modelo: sus borradores coinciden con los de la capa MTP BF16 en el 97,9 % de las posiciones de validación. El cálculo de decodificación especulativa siempre se verifica con el modelo principal, de modo que afecta a la velocidad y no a la respuesta. Los datos de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento activable o desactivable.
- Comprensión de imágenes mediante el codificador de visión incluido como complemento (`vision.bin`, 486 MB en q8 GPTQ).
- Generación de código y llamadas a herramientas (tool calling), presentes en los conjuntos de calibración de la cuantización.
- Decodificación especulativa mediante capa MTP, orientada a acelerar la inferencia en el dispositivo.
- Ejecución local completa en Android, sin conexión de red ni cuenta de usuario.
- Ejecución sobre CPU (packs `Q4/` y `Q2/`) o exclusiva en la NPU de Snapdragon (packs `NPU/` y `NPU4/`).
- Complemento "Fewer refusals" para reducir rechazos, disponible en `Q2/refusal/`.
- No se confirman en la información disponible capacidades de audio, vídeo ni agentes autónomos multistep más allá de lo implicado por las llamadas a herramientas.

## Casos de uso

- Asistente personal sin conexión en Android: el pack `Q4/` se ejecuta desde flash con unos pocos expertos cargados en RAM y ofrece hasta 131.072 tokens de contexto en la aplicación Geode, adecuado para conversaciones largas y archivos extensos en un teléfono con 12-16 GB de RAM.
- Asistencia de código en movilidad: con el pack `NPU4/` (expertos de 4 bits) el autor recomienda esta variante para código y tareas de agente por su mayor exactitud, leyendo desde la NPU de Snapdragon 8 Gen 2 o superior.
- Privacidad de datos sensibles: todo el procesamiento ocurre en el dispositivo, lo que permite transcribir o resumir documentos confidenciales sin enviarlos a servicios externos.
- Interacción rapida con respuestas largas: el pack `Q2/` ("Qwen4-35B-A3B Fast") reduce a la mitad el espacio de los expertos y, según mediciones con pantalla apagada en Snapdragon 8 Elite, lee los prompts entre 1,4 y 1,8 veces más rápido que el pack de 4 bits.
- Aplicaciones de campo sin cobertura: el despliegue local permite usar el modelo en entornos sin red, como instalaciones industriales o transporte, con imágenes de apoyo a traves del codificador de visión.
- Prototipado de pipelines con tool calling: el modelo puede integrarse en flujos de llamadas a herramientas y probarse localmente antes de mover la misma lógica a un servidor.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Se publican únicamente métricas de fidelidad de la cuantización frente al modelo BF16, evaluadas con teacher-forced KL sobre 4.472 tokens de inglés, ucraniano, alemán, polaco, código y llamadas a herramientas, con el razonamiento activado y desactivado:

| Variante | KL frente a BF16 | Coincidencia del token top | Tamaño con tabla n-gram FP8 / q4 |
|---|---|---|---|
| `Q4/` (4 bits, FP8 n-gram) | 0,0800 | 93,5 % | 41,7 GB / 32,7 GB |
| `Q4/` (4 bits, q4 n-gram) | 0,0802 | 93,4 % | 41,7 GB / 32,7 GB |
| `Q2/` (2 bits) | 0,41 | 85,1 % | 33,5 GB / 24,5 GB |
| `NPU/` (2 bits NPU) | no disponible | no disponible | 31,4 GB / 21,2 GB |
| `NPU4/` (4 bits NPU) | no disponible | no disponible | 41,5 GB / 31,3 GB |

Además, el autor indica que los borradores de la capa MTP cuantizada coinciden con los de la capa BF16 en el 97,9 % de las posiciones de validación, y que el pack `Q2/` es entre 1,4 y 1,8 veces más rápido en la lectura de prompts y hasta 1,4 veces en la generación, dependiendo del modo de ejecución.

## Requisitos de hardware

- Almacenamiento: entre 21,2 GB (NPU 2 bits con tabla n-gram de 4 bits) y 41,7 GB (Q4 con tabla FP8).
- Memoria: mínimo 12 GB de RAM en teléfono de 64 bits; el autor recomienda 16 GB.
- Packs `Q4/` y `Q2/`: cualquier teléfono de 64 bits con 12 GB o más de RAM; `Q2/` requiere Geode 0.10.35 o posterior.
- Pack `NPU/`: necesita Snapdragon 8 Gen 1 o posterior; Geode 0.10.37 o posterior (en 8 Gen 1, 0.10.46 o posterior y solo texto).
- Pack `NPU4/`: necesita Snapdragon 8 Gen 2 o posterior; geode 0.10.37 o posterior.
- Caché de contexto: 11,4 KB por token más 1,4 KB del indexador, con un máximo de 131.072 tokens configurable en la aplicación.
- Despliegue: exclusivamente mediante la aplicación Geode y su formato propio; no carga en vLLM, llama.cpp, Ollama, TGI ni ningún otro runtime.
- Prestaciones medidas: con pantalla apagada en un Snapdragon 8 Elite con 16 GB de RAM y 10 GB asignados al modelo, el pack `Q2/` lee prompts 1,4-1,8 veces más rápido que `Q4/` y genera hasta 1,4 veces más rápido. No hay cifras de tokens por segundo disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Geode-Qwen4-35B-A3B (`Q4/`) | 35B totales, 3B activos + 20B n-gram | 131.072 en app (1.048.576 en entrenamiento) | Apache 2.0 | Solo app Geode (formato propio) |
| Qwen4-35B-A3B (BF16) | 35B totales, 3B activos + 20B n-gram | 1.048.576 en entrenamiento | no disponible en los datos | Hugging Face (`Qwen/Qwen4-35B-A3B`) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible en los datos |

El autor señala que Qwen4-35B-A3B queda ligeramente por debajo de Qwen3.8-Flash-Next en benchmarks con un tercio del tamaño del paquete de este último. No se dispone de otros modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- El pack `Q2/` degrada la calidad de forma apreciable: KL de 0,41 frente a 0,08 en 4 bits, y la coincidencia del token top cae del 93,5 % al 85,1 %.
- Los pesos están en formato propio de Geode; no son carga­bles en otros runtimes, lo que impide reutilizarlos en servidores o pipelines estándar.
- La aplicación limita el contexto a 131.072 tokens aunque el modelo se entrenó para 1.048.576, por las restricciones de memoria del teléfono.
- El pack `NPU/` con Snapdragon 8 Gen 1 ofrece solo texto y requiere Geode 0.10.46 o posterior.
- Almacenamiento muy elevado para un teléfono: hasta 41,7 GB, con las versiones de 4 bits.
- El recuento de parámetros está sin verificar según Hugging Face; no deben inferirse tamaños de pesos ni VRAM a partir de esa cifra por separado.
- No hay información sobre sesgos, tasas de alucinación, idiomas soportados ni datos de entrenamiento del modelo base.
- Aunque la licencia es Apache 2.0, el uso comercial queda condicionado a operar dentro de la aplicación Geode y su formato, dado que no hay runtime alternativo.
- La cuantización emplea una escala por grupo (FP8 por 16) y una por matriz; no se documentan pruebas amplias con datos multilingües fuera de los idiomas de calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximilian228/Geode-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Aplicación Geode: https://geode.tifu.xyz
- Descargas y likes del repositorio: 1.323 descargas, 1 like, actualizado el 27 de diciembre de 2026.
