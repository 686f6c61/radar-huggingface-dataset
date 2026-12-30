# litert-community/Ornith-1.5-9B

## Resumen

Ornith-1.5-9B es un modelo de lenguaje de 9B parámetros de la familia Ornith-1.5, desarrollado por ornith-ai y post-entrenado a partir de Qwen/Qwen3.5-9B. La versión aquí reseñada es la conversión que mantiene litert-community al formato LiteRT-LM (.litertlm) de Google para ejecución en dispositivo (on-device) y edge, con archivos int8, Mixed INT4 y variantes para GPU. Se trata de un modelo denso pensado para despliegue en una sola GPU, orientado a razonamiento y a tareas de codigo agente, con una ventana original de 262.144 tokens que en estos ficheros queda reducida a 4096.

Su relevancia inmediata reside en dos factores: por un lado, Ornith describe el entrenamiento de Ornith-1.5 como un proceso de auto-mejora extremo a extremo en el que el propio modelo genera tareas de entrenamiento, descubre estrategias de resolución y mejora su política mediante aprendizaje por refuerzo; por otro, la conversión a LiteRT-LM permite ejecutar el modelo en portátiles con GPU Apple Silicon mediante la ruta GPU, algo que en la práctica lo acerca a flujos de desarrollo locales sin depender de APIs externas.

La arquitectura subyacente es la híbrida de Qwen3.5: 32 capas, de las cuales 24 usan atención lineal GatedDeltaNet y 8 usan atención completa. Los pesos distribuidos aquí corresponden solo al decodificador de texto (8.953.803.264 de los 9.653.104.368 parámetros del release original), sin la torre de visión ni la cabeza de predicción multi-token. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 32 capas (24 GatedDeltaNet de atención lineal + 8 de atención completa, una cada cuatro); hidden size 4096; 16 cabezas de atención con 4 KV de 256; atención lineal con 16 cabezas clave y 32 de valor de 128; vocabulario de 248.320 tokens con embeddings sin atar |
| Parametros totales | 8.953.803.264 en estos ficheros (solo decodificador de texto); el release completo upstream suma 9.653.104.368 incluyendo torre de visión y cabeza MTP |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens en el modelo original; 4096 tokens en los ficheros LiteRT-LM |
| Tipos de cuantizacion | int8, Mixed INT4 (int4 mixto con fp16 en la variante GPU composite v0200) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .litertlm (LiteRT-LM); checkpoint upstream en safetensors (bf16, ~19 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura híbrida de Qwen3.5, en la que solo las 8 capas de atención completa mantienen un KV cache creciente (con presupuesto de 4096 tokens en estos ficheros), mientras que las 24 capas de atención lineal GatedDeltaNet mantienen un estado convolucional y recurrente de tamaño constante. Esta combinación reduce el coste de memoria del contexto frente a un transformer denso clásico y explica que el modelo pueda ejecutarse con cuantización int4 en GPU de consumo. El checkpoint upstream es multimodal y lleva una cabeza de predicción multi-token, pero la conversión LiteRT-LM conserva únicamente el decodificador de texto, con la misma carga textual que `Qwen3_5ForCausalLM`.

Ornith-1.5 se describe como un paso hacia la construcción de modelos fundacionales mediante auto-mejora extremo a extremo: el modelo genera sus propias tareas de entrenamiento, descubre estrategias para resolverlas y mejora su política mediante aprendizaje por refuerzo. La documentación no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La conversión a LiteRT-LM se realizó con litert-torch (commit 115a1360) y el parche híbrido de Qwen3.5 de hf-to-litertlm, probada sobre litert-lm 0.18.0 en un Mac Studio M4 Max.

## Capacidades

- Generación de texto y razonamiento: modelo de razonamiento cuyo turno del asistente abre por defecto con un bloque delimitado por etiquetas think; en estos ficheros el pensamiento se desactiva mediante la plantilla de chat, de modo que se escriben etiquetas think vacías y la respuesta contiene solo la contestación.
- Codificación agente: etiquetado como `agentic-coding`, con resultados reportados por el vendedor en Terminal-Bench 2.1 y SWE-bench Verified.
- Conversación multi-turno: la plantilla de chat reproduce byte a byte las representaciones de Ornith con `enable_thinking=False` en conversaciones sin herramientas.
- Extracción de datos estructurados: el ejemplo propio de la model card propone extraer fechas de texto libre.
- Despliegue on-device y edge: conversión específica con soporte de backend GPU y CPU.
- Capacidades multilingües: no disponibles en la información proporcionada (el vocabulario de 248.320 tokens sugiere cobertura amplia, pero no se detallan idiomas).
- Visión y predicción multi-token: presentes en el checkpoint upstream, ausentes en estos ficheros.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo "Ornith-1.5-9B-Mobile": mencionado en la documentación, aunque no existe repositorio público con ese nombre en el momento de escritura; estos ficheros no corresponden a dicha variante.

## Casos de uso

- Asistencia en desarrollo local en portátiles con Apple Silicon: la variante `mixed_int4_fp16_gpu_composite_v0200.litertlm` (6,03 GB) se ejecuta sobre la GPU de un Mac con LiteRT-LM 0.20.0 o posterior; en el M4 Max referido se midieron 45,6 tok/s en decodificación con la variante mixed_int4.
- Agentes de código en entornos acotados: los resultados del vendedor en SWE-bench Verified (70,6) y Terminal-Bench 2.1 (46,2) lo sitúan para tareas de parcheo de repositorio y ejecución terminal en un entorno con contexto de 4096 tokens.
- Extracción de información de documentos cortos: el ejemplo de la propia model card (extraer fechas de una frase) refleja el uso típico con la ventana de 4096 tokens: extracción de entidades y campos de correos, notas o formularios.
- Clasificación y resumen de texto en el dispositivo: al ejecutarse en CPU con int8 (fichero de 9,20 GB) mediante LiteRT-LM 0.19.x, resulta apto para pipelines de procesamiento por lotes sin conexión a servicios externos.
- Generación de código asistida en el editor: con temperatura 0,6 y sin penalización de presencia (recomendación de Ornith para codificación precisa), el modelo puede integrarse como autocompletado o generación de funciones en un IDE local.
- Prototipado de asistentes de chat sin flechas de pensamiento: la plantilla incluida devuelve directamente la respuesta, adecuada para interfaces donde no se quiere exponer el razonamiento intermedio pero sí aprovechar el post-entrenamiento en razonamiento.
- Evaluación comparativa de cuantizaciones en edge: la colección de ficheros (int8, mixed int4, composites GPU) permite medir latencia y consumo de memoria sobre el mismo modelo base en distintos backends.

## Benchmarks y rendimiento

Resultados reportados por el vendedor (Ornith) y no verificados en la conversión LiteRT-LM; medias de cinco ejecuciones:

| Benchmark | Ornith-1.5-9B | Ornith-1.0-9B | Qwen3.5-9B |
|---|---:|---:|---:|
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | 43,1 | 21,3 |
| SWE-bench Verified | 70,6 | 69,4 | 53,2 |

Rendimiento de inferencia medido en la conversión: 45,6 tok/s en decodificación con `Ornith-1.5-9B_mixed_int4.litertlm` sobre la GPU de un Mac Studio M4 Max con litert-lm 0.18.0 (medición del 15 de octubre de 2026). El estado de ejecución en teléfono se remite a la sección de rendimiento de la model card, no incluida en la información proporcionada.

No se han publicado en la información disponible otros resultados (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- GPU Apple Silicon (ruta recomendada para Mac): 6,03 GB de fichero para `mixed_int4_fp16_gpu_composite_v0200.litertlm`, con LiteRT-LM 0.20.0 o posterior; probabilidad alta de primera ejecución con descarga de 6,03 GB. Medido en M4 Max a 45,6 tok/s (con la variante mixed_int4).
- CPU de propósito general: `Ornith-1.5-9B_int8.litertlm`, 9,20 GB, indicado para LiteRT-LM 0.19.x.
- VRAM en bf16 (si se usase el checkpoint upstream en ese formato): aproximadamente 19 GB, según Ornith, con despliegue en una sola GPU.
- GPU de consumo: no se detallan modelos concretos (RTX 4090, A100, H100) en la información proporcionada; la conversión está validada en Mac M4 Max y el autor solo indica que el 9B es "para despliegue eficiente en una sola GPU".
- Aceleración de cuantización en contexto: solo las 8 capas de atención completa acumulan KV cache con presupuesto de 4096 tokens; las 24 lineales mantienen estado constante.
- Opciones de despliegue: LiteRT-LM (librería `litert-lm`, versión 0.21.0 para la ejecución de ejemplo con `uvx`; 0.18.0 y 0.19.x en las pruebas). No hay indicios de soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Precauciones de versión: no usar los ficheros `_v0200` en LiteRT-LM 0.19.2; el antiguo `Ornith-1.5-9B_int8_gpu_composite_v0200.litertlm` devuelve texto ilegible en la GPU de esa versión sin dar error, y el fichero del 24 de diciembre de 2026 no se probó allí.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B (estos ficheros) | 8,95B densos (texto) / 9,65B release completo | 262.144 original; 4096 en conversión | Terminal-Bench 2.1: 46,2; SWE-bench Verified: 70,6 | MIT | .litertlm en Hugging Face (4229 descargas) |
| Ornith-1.0-9B | 9B | no disponible | Terminal-Bench 2.1: 43,1; SWE-bench Verified: 69,4 | no disponible | Conversión en litert-community |
| Qwen3.5-9B | 9B, misma arquitectura híbrida | no disponible en la información | Terminal-Bench 2.1: 21,3; SWE-bench Verified: 53,2 | no disponible | Upstream en Hugging Face |

La conversión de Ornith-1.5-9B reutiliza la ruta de conversión de las versiones previas (Ornith-1.0-9B, Qwen3.5-4B, 2B y 0.8B), lo que permite comparar tamaños de la misma familia con el mismo runtime.

## Limitaciones y advertencias

- Contexto reducido en la conversión: la ventana de 262.144 tokens del modelo original queda en 4096 tokens en estos ficheros; no sirven para tareas de contexto largo.
- Sin torre de visión ni cabeza de predicción multi-token: no hay capacidades multimodales en estos ficheros, aunque el checkpoint upstream las incluya.
- Razonamiento desactivado: no existe interruptor de pensamiento en esta plantilla; el modelo responde directamente con el bloque de etiquetas think vacío, de modo que se pierde parte del comportamiento de razonamiento por defecto.
- Riesgo de alucinación: como modelo generativo de texto sin datos de calibración, puede producir contenido incorrecto; el ejemplo de la model card y los benchmarks no sustituyen una evaluación propia.
- Idiomas no documentados: no se especifican idiomas soportados; conviene validar el comportamiento en castellano antes de producción.
- Sesgos conocidos: no disponible en la información proporcionada.
- Comportamiento incompatible entre versiones del runtime: los ficheros `_v0200` fallan sin error visible en LiteRT-LM 0.19.2 (texto ilegible en GPU); usar la versión de runtime indicada en cada fichero.
- Variante "Mobile" inexistente en repositorio público: la documentación la menciona, pero no hay artefacto verificable al respecto.
- Licencia MIT: permite uso comercial sin restricciones de copyleft, sin obligación de publicar modificaciones, pero se recomienda revisar el aviso de copyright de la conversión.
- Resultados de benchmark reportados por el vendedor y no reproducidos por litert-community; no hay verificación independiente.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/litert-community/Ornith-1.5-9B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio del modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- uv: https://github.com/astral-sh/uv
- Ficheros mencionados en la model card:
  - https://huggingface.co/litert-community/Ornith-1.5-9B/blob/main/Ornith-1.5-9B_mixed_int4_fp16_gpu_composite_v0200.litertlm
  - https://huggingface.co/litert-community/Ornith-1.5-9B/blob/main/Ornith-1.5-9B_int8.litertlm
  - https://huggingface.co/litert-community/Ornith-1.5-9B/blob/main/Ornith-1.5-9B_int8_gpu_composite_v0200.litertlm
- Conversiones de la familia: https://huggingface.co/litert-community/Ornith-1.0-9B, https://huggingface.co/litert-community/Qwen3.5-4B, https://huggingface.co/litert-community/Qwen3.5-2B, https://huggingface.co/litert-community/Qwen3.5-0.8B
