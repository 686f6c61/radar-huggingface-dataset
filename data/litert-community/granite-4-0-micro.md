# litert-community/granite-4.0-micro

## Resumen
Granite-4.0-Micro es un modelo de lenguaje denso de 3.402.836.480 parámetros desarrollado por IBM, finetuneado a partir de Granite-4.0-Micro-Base y orientado a instrucciones, seguimiento de instrucciones y uso de herramientas (tool calling) en asistentes y agentes. Esta versión concreta, publicada por la comunidad `litert-community`, convierte el checkpoint original al formato LiteRT-LM (`.litertlm`) para su ejecución en dispositivos con Google AI Edge LiteRT-LM, con especial énfasis en inferencia on-device en Android, macOS y CPU.

El modelo es un transformer decoder-only denso con GQA (40 cabezas de atención, 8 cabezas KV), RoPE, SwiGLU y RMSNorm, 40 capas y dimensión oculta de 2560. El checkpoint original soporta una ventana de contexto de 128K tokens y un vocabulario de 100.352 tokens con embeddings compartidos; en estos archivos LiteRT-LM el contexto se reduce a 4096 tokens. IBM declara soporte para doce idiomas, aunque la model card de esta conversión no detalla la lista.

Su relevancia actual radica en que ofrece un modelo de 3B con capacidad de tool calling y seguimiento de instrucciones empaquetado en cuantizaciones int8 (3,77 GB) e int4 (2,20 GB), lo que permite ejecutarlo en GPUs de móviles Android y en CPUs de portátiles con una latencia medible y verificada. La licencia Apache 2.0 y la disponibilidad del runtime de código abierto LiteRT-LM facilitan su integración en productos de borde sin dependencias de nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GQA, RoPE, SwiGLU, RMSNorm); 40 capas, hidden size 2560, 40 cabezas de atención y 8 KV |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 128K en el modelo original de IBM; 4096 en los archivos LiteRT-LM publicados |
| Tipos de cuantizacion | int8 dynamic en capas lineales con activaciones en float; int4 blockwise-32 + OCTAV en capas lineales con embeddings int8 |
| Idiomas soportados | doce idiomas segun IBM (desde ingles hasta chino); lista detallada no disponible en esta model card |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM): `granite-4.0-micro_int8.litertlm` (3,77 GB) y `granite-4.0-micro_int4.litertlm` (2,20 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only denso. El checkpoint original de IBM se publicó bajo la clase hybrid-MoE con 40 capas de atención y ningún experto; para esta conversión se reescribió a la clase plain Granite sin modificar los pesos, según las notas de conversión de la model card. La arquitectura específica incluye GQA con 40 cabezas de consulta y 8 KV, RoPE para codificación posicional, SwiGLU en las FFN y RMSNorm.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO) utilizadas por IBM en el modelo base. La model card sí indica que Granite-4.0-Micro fue finetuneado desde Granite-4.0-Micro-Base para mejorar el seguimiento de instrucciones y el tool calling, y describe la conversión a LiteRT-LM con un grafo GPU-composite (que mejora los tiempos de inferencia en GPU de Mac y Galaxy S26 frente a versiones previas). Las cuantizaciones aplicadas son: int8 dinámico en las capas lineales con activaciones en float y la tabla de embeddings en su propia sección; int4 blockwise-32 + OCTAV en las lineales con embeddings int8.

## Capacidades
- Generación de texto con seguimiento de instrucciones para asistentes conversacionales.
- Tool calling / function calling, reforzado por el finetune del modelo original.
- Uso en agentes basados en herramientas y razonamiento multi-paso según la descripción de IBM.
- Capacidades multilingües: IBM declara doce idiomas, desde inglés hasta chino.
- Inferencia on-device mediante el runtime LiteRT-LM en Android (CPU y GPU OpenCL), macOS (CPU y GPU) y Windows/Linux en CPU.
- Ejecución en dos cuantizaciones con grafos específicos por backend (GPU-composite).
- No dispone de visión ni audio en los archivos publicados: el pipeline es exclusivamente text-generation.

## Casos de uso
- Asistente conversacional on-device en Android: con los archivos int4 (2,20 GB) o int8 (3,77 GB) se puede ejecutar un asistente local en el teléfono sin llamadas a servidor, gestionando turnos de conversación cortos dentro de la ventana de 4096 tokens.
- Tool calling en agentes de borde: el finetune orientado a herramientas permite ejecutar agentes que invoquen APIs locales (calendario, contactos, ficheros) en un dispositivo móvil, con latencia de decodificación verificada en Pixel 8a y Galaxy S26.
- Asistencia de escritura y resumen en portátiles Mac: con la clave int4 y el grafo GPU-composite, la carga completa de una petición de 1024 tokens de prefill más 256 de decodificación tarda 3,04 s en M4 Max.
- Clasificación y extracción de información en CPU de servidor ligero: el archivo int8 en CPU rinde mejor que int4 (17,30 s frente a 20,84 s en el mismo workload en M4 Max), útil para pipelines batch de validación de datos.
- Prototipado offline y privacidad por diseño: al ser Apache 2.0 y ejecutable sin red, se puede embarcar en aplicaciones de toma de notas o correo que no deben enviar datos a terceros.
- Análisis de preguntas cortas en pruebas automatizadas: la model card registra 8/8 en un check de 8 preguntas a temperatura 0 para int8 e int4 en CPU y GPU, además de respuestas correctas a “What is the capital of France?”, lo que valida su uso en smoke tests de integración.
- Razonamiento matemático básico en dispositivos: GSM8K (n=100) obtiene 84 con int8 en CPU, 90 con int8 en GPU y 84 con int4 en GPU, por lo que puede emplearse para problemas aritméticos de primaria sin conexión.

## Benchmarks y rendimiento
Datos publicados en la model card (evaluación propia sobre archivos LiteRT-LM; n=100 en GSM8K):

| Modelo / formato | Backend | GSM8K (n=100) |
|---|---|---|
| bf16 (transformers) | referencia | 86 |
| int8 `.litertlm` | CPU | 84 |
| int8 `.litertlm` | GPU | 90 |
| int4 `.litertlm` | GPU | 84 |

Tiempo de 1024 tokens de prefill más 256 tokens de decodificación a contexto 2048 (segundos):

| Formato / backend | Mac M4 Max | Galaxy S26 |
|---|---|---|
| int4 GPU | 3,04 | 16,70 |
| int8 GPU | 3,61 | 21,83 |
| int8 CPU | 17,30 | 42,25 |
| int4 CPU | 20,84 | 46,03 |

Check de correctitud (8 preguntas, temperatura 0, Mac M4 Max): int8 8/8 en CPU y GPU; int4 8/8 en CPU y GPU; bf16 8/8. En conversaciones de tres turnos, el recuento de tokens del primer prompt coincide con transformers (37/32/37 tokens, sin token de inicio). Todos los grafos decodificadores (7 firmas) se delegaron en GPU de Mac sin errores de validación; en Pixel 8a se ejecutaron en el acelerador OpenCL.

## Requisitos de hardware
- VRAM estimada: aproximadamente 2,2 GB para int4 y 3,8 GB para int8, tamaño de los propios archivos `.litertlm`.
- GPU objetivo: GPU de Mac (Apple Silicon), GPU de Android (OpenCL, probado en Pixel 8a y Galaxy S26) y CPU de equipos de escritorio. No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs de móviles Android y GPUs integradas de Mac; también en CPU de portátiles con memoria disponible superior a 4 GB.
- Opciones de despliegue: runtime LiteRT-LM 0.18.0 (`litert-lm run`), con binario Android precompilado para pruebas en dispositivo; no se documentan otros runners en la información proporcionada.
- Latencia y throughput: los tiempos medidos arriba corresponden a 1024 tokens de prefill más 256 de decodificación; int4 es más rápido en GPU de Mac y Galaxy S26, int8 en CPU. No se publican tokens/s explícitos ni latencia de primer token, salvo que el grafo GPU-composite introduce un tiempo hasta el primer token mayor.

## Comparativa con modelos similares
No hay en la información proporcionada datos de otros modelos comparables (mismo tamaño o tarea) con parámetros, contexto, rendimiento y licencia verificables. La única referencia cruzada es el propio `ibm-granite/granite-4.0-micro` (bf16, contexto 128K, no cuantizado) y `litert-community/granite-4.1-3b`, ambos mencionados en la model card pero sin tabla comparativa de benchmarks.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `litert-community/granite-4.0-micro` | 3,40B denso | 4096 (en `.litertlm`) | `.litertlm` int8/int4 | Apache 2.0 | Conversion on-device |
| `ibm-granite/granite-4.0-micro` | 3,40B denso | 128K | safetensors bf16 | Apache 2.0 | Modelo original, referencia GSM8K 86 |
| `litert-community/granite-4.1-3b` | no disponible | no disponible | `.litertlm` | no disponible | Otra conversion LiteRT-LM, sin comparativa en esta card |

## Limitaciones y advertencias
- Aviso explícito de la model card: en GPU con configuración por defecto, los archivos int8 e int4 pueden copiar mal números largos o entrar en repetición sin error cuando el prompt supera unos 2048 tokens (incluyendo turno de sistema y turnos previos). En ese caso recomienda usar CPU; no garantiza que el fallo no ocurra con los archivos de este repositorio.
- El contexto efectivo en estos archivos es 4096 tokens, muy inferior al 128K del modelo original, lo que limita tareas de contexto largo.
- El archivo int4 `granite-4.0-micro_int4.litertlm` fue reemplazado el 2026-12-14 y sus checksums corregidos el 2026-12-20; las descargas incompletas anteriores a esa fecha pueden mezclar versiones y deben reiniciarse.
- La model card no detalla la lista completa de idiomas ni las técnicas de alineación del modelo original.
- No se reportan pruebas en iOS ni en GPUs de servidor (NVIDIA/AMD), por lo que el despliegue en esos entornos no está validado.
- Riesgo de alucinación no cuantificado: no se publican benchmarks de veracidad; el GSM8K de 84-90 sugiere razonamiento aritmético limitado en problemas de varios pasos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, redistribución y modificación, siempre que se conserven los avisos de copyright y licencia.

## Enlaces
- [litert-community/granite-4.0-micro en Hugging Face](https://huggingface.co/litert-community/granite-4.0-micro)
- [Modelo original ibm-granite/granite-4.0-micro](https://huggingface.co/ibm-granite/granite-4.0-micro)
- [Archivo granite-4.0-micro_int4.litertlm](https://huggingface.co/litert-community/granite-4.0-micro/blob/main/granite-4.0-micro_int4.litertlm)
- [Archivo granite-4.0-micro_int8.litertlm](https://huggingface.co/litert-community/granite-4.0-micro/blob/main/granite-4.0-micro_int8.litertlm)
- [Runtime LiteRT-LM (Google AI Edge)](https://github.com/google-ai-edge/LiteRT-LM)
- [Script de verificación de calidad (john-rocky/hf-to-litertlm)](https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py)
- [litert-community/granite-4.1-3b](https://huggingface.co/litert-community/granite-4.1-3b)
