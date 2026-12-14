# mlboydaisuke/Tashkeel-350M-v2-LiteRT

## Resumen

Tashkeel-350M-v2-LiteRT es la conversión on-device del modelo Etherll/Tashkeel-350M-v2, un ajuste fino para diacritización árabe (tashkeel) del modelo IBM Granite 4.0-h-350M. Lo publica el usuario mlboydaisuke en Hugging Face y su aportación consiste en empaquetar los pesos en formato `.litertlm` para el runtime LiteRT-LM de Google AI Edge, orientado a ejecución en teléfonos y equipos de escritorio. El modelo resuelve una tarea muy concreta: añadir las vocales y marcas diacríticas al texto árabe sin vocalizar, un paso previo habitual en pipelines de TTS, búsqueda y normalización lingüística.

La relevancia de esta ficha es doble. Por un lado, el modelo base es pequeño (350M parámetros) y está especializado, lo que permite inferencia local con latencias bajas. Por otro, la conversión documenta con detalle el comportamiento del runtime en hardware real: paridad byte a byte con la referencia fp32 de Hugging Face en 10 pruebas, rendimiento medido en Apple M4 Max, Galaxy S26 y Pixel 8a, y una advertencia sobre la reutilización de motores de inferencia entre conversaciones.

El repositorio ocupa 1,2 GB y contiene dos variantes: fp16 (769 MB) e int8 dinámico (481 MB). El modelo base es un híbrido con capas Mamba2, lo que condiciona el soporte del runtime y requiere LiteRT-LM 0.15 o superior. La licencia es Apache 2.0 tanto en el modelo base como en el empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Mamba2 (base: IBM Granite 4.0-h-350M) |
| Parametros totales | 350M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (convs y SSM en fp32) e int8 dinámico (lineales y embedding) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base en safetensors |
| Tamano de los artefactos | fp16: 769 MB; int8: 481 MB; repo completo: 1,2 GB |
| Runtime requerido | LiteRT-LM >= 0.15 (recomendado >= 0.20.0 por el fix de motores compartidos) |
| Modelo base | Etherll/Tashkeel-350M-v2 |
| Dataset de entrenamiento del base | Misraj/Sadeed_Tashkeela |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de ibm-granite/granite-4.0-h-350m sobre el dataset Misraj/Sadeed_Tashkeela, orientado a la tarea de diacritización árabe. La arquitectura de Granite 4.0-h combina bloques transformer con capas de estado recurrente Mamba2, lo que da al modelo una huella de memoria distinta a la de un transformer puro y explica que la conversión a LiteRT-LM necesite enlazar el estado híbrido de Mamba2 a través de la sección ExecutorMetadata del bundle. Esa dependencia es la razón del requisito de LiteRT-LM 0.15 o superior.

La conversión se realizó con la herramienta hf-to-litertlm (receta `granite_work/convert_granite4h.py`, fechada el 25 de agosto de 2026). Se incrustó la plantilla de chat del checkpoint, byte a byte idéntica a la del Granite base (6418/6418), y se aplica en tiempo de ejecución. Un detalle relevante: se elimina el token de inicio de los metadatos porque la plantilla de Granite no lleva BOS inicial y, a escala 350M, anteponer `<|end_of_text|>` convierte una diacritización correcta en basura, según medición del propio autor sobre este checkpoint.

La verificación se hizo comparando la salida greedy del bundle contra la referencia fp32 de Hugging Face sobre cadenas renderizadas idénticas: el ejemplo de la model card más nueve pruebas de árabe estándar moderno sin diacritizar. El resultado es de 10/10 idénticas byte a byte para fp16 y 8/10 para int8, donde los dos fallos son inversiones de una sola diacrítica en modo greedy atribuibles a la cuantización, no a la conversión. No se documenta en la información disponible el proceso de alineación (RLHF/DPO) del modelo base ni el volumen de tokens de entrenamiento.

## Capacidades

- Diacritización de texto árabe (tashkeel): añade vocales cortas y marcas de geminación, sukun y tanwin sobre texto sin vocalizar.
- Generación de texto autoregresiva con plantilla de chat embebida, aplicada en tiempo de ejecución.
- Inferencia on-device en CPU y GPU móvil mediante LiteRT-LM, con delegación completa a LiteRT GPU en el archivo int8.
- Ejecución en Android (Galaxy S26 con Adreno, Pixel 8a con Mali) y en escritorio (medido en Apple M4 Max).
- Soporte de cuantización int8 dinámica en lineales y embedding, con convs y SSM en fp32 en la variante fp16.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al árabe; no se declaran otros idiomas.

## Casos de uso

- Preprocesado para síntesis de voz en árabe: el modelo inserta las diacríticas que un motor TTS necesita para pronunciar correctamente palabras ambiguas sin vocalizar; su tamaño de 350M permite ejecutarlo en el mismo dispositivo que el sintetizador.
- Normalización de corpus árabes: procesar textos sin vocalizar de fuentes web o redes sociales para generar versiones diacritizadas destinadas a entrenamiento de modelos lingüísticos o a anotación lingüística.
- Búsqueda y recuperación en árabe: diacritizar consultas y documentos antes de indexar reduce la ambigüedad léxica y mejora la coincidencia en sistemas de búsqueda sobre texto no vocalizado.
- Aplicaciones educativas de aprendizaje del árabe: mostrar la vocalización correcta de un texto introducido por el estudiante, con la ventaja de que el modelo corre localmente y no requiere enviar contenido a un servidor.
- Accesibilidad y lectura asistida: añadir diacríticos a textos largos para lectores con dificultades de decodificación o para personas que aprenden árabe como segunda lengua, ejecutando la inferencia en el propio teléfono.
- Transcripción y subtitulado: diacritizar transcripciones automáticas de audio árabe antes de publicarlas, en un paso de postproceso que puede correr en el dispositivo sin coste de API.
- Herramienta de línea de comandos para lingüistas: con el archivo int8 y LiteRT-LM, procesar lotes de frases en un portátil o en un móvil de gama media para revisión manual posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se documentan métricas de conversión y de rendimiento del runtime.

Paridad de tarea frente a la referencia fp32 de Hugging Face:

| Archivo | Cuantizacion | Tamano | Paridad en 10 pruebas |
|---|---|---:|---|
| `Tashkeel-350M-v2_fp16.litertlm` | fp16 (convs/SSM fp32) | 769 MB | 10/10 idénticas byte a byte |
| `Tashkeel-350M-v2_int8.litertlm` | int8 dinámico (lineales + embedding) | 481 MB | 8/10 (dos inversiones de una diacrítica) |

Rendimiento en Apple M4 Max (LiteRT-LM 0.16.0, `-p 256 -d 256 --runs 3 --cache no`, CPU):

| Archivo | Prefill (tok/s) | Decode (tok/s) | TTFT |
|---|---:|---:|---:|
| fp16 | 661,6 | 58,2 | 0,40 s |
| int8 | 761,3 | 97,2 | 0,35 s |

Rendimiento en Android (LiteRT-LM 0.16.0, prompt de 224 tokens, `--benchmark`, dos ejecuciones en frío por fila):

| Telefono | Archivo | Backend | Prefill (tok/s) | Decode (tok/s) | RSS pico |
|---|---|---|---:|---:|---:|
| Galaxy S26 (SM8850, Adreno) | int8 | CPU | 192–212 | 67,2–69,0 | 1110 MiB |
| Galaxy S26 | int8 | GPU (LITERT_CL, delegación completa) | 752–755 | 46,3 | 2254–2256 MiB |
| Galaxy S26 | fp16 | CPU | 66–77 | 23,2–23,7 | 5149–5151 MiB |
| Pixel 8a (Tensor G3, Mali) | int8 | CPU | 112 | 47,3–49,1 | 1068–1072 MiB |
| Pixel 8a | int8 | GPU (LITERT_CL, delegación completa) | 251–263 | 18,3–18,4 | 3672–3689 MiB |

## Requisitos de hardware

- VRAM/RAM estimada: el archivo int8 necesita en torno a 1,1 GB de RSS pico en móvil; el fp16 en CPU móvil sube a unos 5,1 GB porque el runtime lo descomprime a fp32 en memoria. En escritorio, el fp16 es viable con holgura en cualquier equipo con 8 GB de RAM.
- GPU recomendadas: no requiere GPU dedicada; el objetivo es CPU móvil. Para escritorio, cualquier CPU moderna sirve; en servidor no se documentan pruebas con A100 o H100.
- GPU de consumo: no se han publicado mediciones en RTX 4090 ni similares; el runtime objetivo es LiteRT-LM, no vLLM ni TGI.
- Despliegue: LiteRT-LM (versión 0.15 o superior; se recomienda 0.20.0 o posterior por el arreglo de motores compartidos del 3 de noviembre de 2026). Backends CPU y GPU (`LITERT_CL`) en Android.
- Latencia: TTFT de 0,35 s (int8) y 0,40 s (fp16) en M4 Max con prefill de 256 tokens. En Galaxy S26 con int8 y CPU, 67–69 tok/s de decodificación; en Pixel 8a, 47–49 tok/s.
- Recomendación práctica del autor: usar CPU en teléfonos, ya que decodifica más rápido que la GPU (S26: 67–69 frente a 46 tok/s; Pixel 8a: 47–49 frente a 18), consume entre un tercio y la mitad de la memoria pico y evita los 22,4–25,5 s de inicialización del motor en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Tashkeel-350M-v2-LiteRT (este) | 350M | no disponible | ar | Apache 2.0 | `.litertlm`, LiteRT-LM | Empaquetado on-device con paridad verificada |
| Etherll/Tashkeel-350M-v2 | 350M | no disponible | ar | no disponible en la informacion | safetensors, transformers | Modelo base del que deriva este bundle |
| ibm-granite/granite-4.0-h-350m | 350M | no disponible | multilingue | Apache 2.0 | safetensors, transformers | Modelo generalista; requiere ajuste para tashkeel |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato de despliegue.

## Limitaciones y advertencias

- Un motor de inferencia por conversación: en LiteRT-LM 0.18.0, reutilizar un Engine que ya ejecutó otra conversación reutiliza tokens de prompt compartidos y no reinicia el estado recurrente. El autor documenta que el archivo int8 respondió con una cadena vacía a una pregunta sobre la capital de Francia en un Engine reutilizado, frente a una respuesta correcta en un Engine nuevo. El fallo se corrigió en LiteRT-LM main el 3 de noviembre de 2026 (commit e1f86b05) y está incluido en la versión 0.20.0, pero este modelo no se probó con Engine compartido en esa versión.
- La GPU móvil añadió una letra (alef, ا) al final de la última palabra en una frase de prueba de 10 palabras, tanto en Galaxy S26 como en Pixel 8a; la CPU no lo hizo. Es un motivo adicional para preferir CPU en producción móvil.
- La variante int8 pierde paridad exacta en 2 de 10 pruebas, con inversiones de una sola diacrítica en modo greedy. Para aplicaciones donde la exactitud diacrítica sea crítica, usar fp16.
- El modelo está entrenado únicamente para árabe y para la tarea de diacritización. Las preguntas de cultura general del test de motores quedan fuera de su dominio y no deben tomarse como medida de calidad.
- No se documentan sesgos específicos, tasas de alucinación ni comportamiento en contextos largos; la longitud de contexto no está disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset Sadeed_Tashkeela y del modelo base antes de un despliegue en producción.
- El requisito de LiteRT-LM 0.15 o superior limita el despliegue a plataformas compatibles con ese runtime; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Tashkeel-350M-v2-LiteRT
- Modelo base: https://huggingface.co/Etherll/Tashkeel-350M-v2
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-4.0-h-350m
- Dataset de entrenamiento: https://huggingface.co/datasets/Misraj/Sadeed_Tashkeela
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Release v0.20.0 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Commit del arreglo de motores compartidos: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Informe del problema de motores compartidos: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
