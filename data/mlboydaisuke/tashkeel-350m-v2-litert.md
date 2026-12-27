# mlboydaisuke/Tashkeel-350M-v2-LiteRT

## Resumen

Tashkeel-350M-v2-LiteRT es una conversión a formato LiteRT-LM del modelo Etherll/Tashkeel-350M-v2, un ajuste fino para diacritización (tashkeel) de texto árabe construido sobre ibm-granite/granite-4.0-h-350m. El modelo resuelve la tarea de restaurar las marcas diacríticas del árabe (vocales cortas y signos auxiliares) sobre texto sin vocalizar, un paso necesario para síntesis de voz, enseñanza del idioma y búsqueda precisa en corpus árabes. El repositorio lo publica mlboydaisuke y solo empaqueta los pesos para ejecución local en dispositivos, sin modificar el modelo subyacente.

El interés de esta versión radica en su despliegue: se distribuye como paquetes `.litertlm` para el runtime LiteRT-LM, con cuantización dinámica int8 (481 MB) o fp16 (769 MB), lo que permite inferencia en CPU de móvil y de escritorio con decodificación de 58 a 97 tokens por segundo en un Apple M4 Max y de 67 a 69 tokens por segundo en la CPU de un Galaxy S26. La arquitectura es híbrida Mamba2 más atención del linaje Granite 4.0, con 350 millones de parámetros totales.

La publicación es reciente (agosto de 2026, con actualización en diciembre de 2026) y tiene nula tracción en la plataforma (0 descargas, 0 likes). Su valor es operativo: es una opción abierta con licencia Apache 2.0 para diacritización árabe totalmente offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 y atención (linaje Granite 4.0 h-350m) |
| Parámetros totales | 350 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp16 (pesos fp16, convoluciones y SSM en fp32) y dinámica int8 (capas lineales y embedding) |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamaño de ficheros | fp16: 769 MB; int8: 481 MB |
| Modelo base | Etherll/Tashkeel-350M-v2 |
| Runtime requerido | litert-lm ≥ 0.15 |
| Skill | Text generation |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de ibm-granite/granite-4.0-h-350m, un transformer híbrido que combina capas Mamba2 con capas de atención. Esa arquitectura obliga a LiteRT-LM a resolver el estado recurrente (Mamba2) a través de la sección ExecutorMetadata, motivo por el que el runtime debe ser 0.15 o superior.

Según la model card, el ajuste se realizó sobre el conjunto de datos Misraj/Sadeed_Tashkeela. No se especifican el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas añadidas por el autor del ajuste; todo el crédito crediticio se atribuye al autor original Etherll.

La conversión a `.litertlm` se realizó con la herramienta hf-to-litertlm (receta `granite_work/convert_granite4h.py`, 2026-08-25). Se incrustó la plantilla de chat, idéntica byte a byte a la del modelo base Granite (6418/6418), y se eliminó el token de inicio de metadatos porque la plantilla de Granite no lleva BOS y, a 350 M, un `<|end_of_text|>` antepuesto convierte una diacritización correcta en basura.

## Capacidades

- Diacritización de texto árabe (tashkeel): restauración de vocales cortas y signos diacríticos sobre texto sin vocalizar.
- Generación de texto autorregresiva en árabe.
- Plantilla de chat incrustada y aplicada en tiempo de ejecución (misma que Granite 4.0 h-350m).
- Ejecución local offline en dispositivos (móvil, portátil, escritorio) mediante LiteRT-LM.
- Soporte de backend CPU y GPU en el runtime LiteRT-LM (delegación completa a LiteRT GPU verificada en Galaxy S26 con Adreno y Pixel 8a con Mali para el fichero int8).
- No se documenta soporte de tool calling, agentes, visión, audio, ni modo de razonamiento con etiquetas think.

## Casos de uso

- Diacritización automática de corpus árabes para búsqueda y recuperación: dado texto plano sin vocales (noticias, libros, transcripciones), el modelo restaura los diacríticos para mejorar la precisión de motores de búsqueda y recuperación léxica.
- Preprocesamiento para síntesis de voz (TTS) árabe: el módulo TTS necesita texto vocalizado para pronunciar correctamente homógrafos; en móviles con 481 MB de int8 y decodificación de 67-69 tok/s en CPU es viable embarcar el modelo junto al TTS sin salir del dispositivo.
- Aplicaciones de aprendizaje de idioma offline: ejercicios de lectura vocalizada en apps educativas que funcionan sin red; con licencia Apache 2.0 y distribución en `.litertlm` se integra en el APK o instalador.
- Etiquetado y normalización en pipelines de datos en servidor: como paso previo en el build de datasets árabes en máquinas con CPU (58 tok/s en M4 Max con fp16), evitando llamadas a API externas.
- Transcripción histórica y archivo: procesar documentos escaneados y transcritos para satisfacer requisitos de vocalización; la versión fp16 ofrece paridad byte a byte 10/10 con el fp32 de referencia en las pruebas de diacritización.
- Evaluación local de calidad de diacritización en investigación: comparar variantes de diacritización (esta u otras alternativas) en entornos sin GPU con un runtime determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible. Sí hay rendimiento medido:

Rendimiento en Apple M4 Max (litert-lm 0.16.0, `-p 256 -d 256 --runs 3 --cache no`, CPU):

| Fichero | Prefill (tok/s) | Decode (tok/s) | TTFT |
|---|---:|---:|---:|
| fp16 | 661.6 | 58.2 | 0.40 s |
| int8 | 761.3 | 97.2 | 0.35 s |

Rendimiento en Android (litert-lm 0.16.0 `litert_lm_advanced_main`, prompt de 224 tokens, `--benchmark`, 2 ejecuciones en frío por fila):

| Dispositivo | Fichero | Backend | Prefill (tok/s) | Decode (tok/s) | RSS pico |
|---|---|---|---:|---:|---:|
| Galaxy S26 (SM8850, Adreno) | int8 | CPU | 192–212 | 67.2–69.0 | 1110 MiB |
| Galaxy S26 | int8 | GPU (LITERT_CL, delegación completa) | 752–755 | 46.3 | 2254–2256 MiB |

Paridad de tarea frente al HF fp32 de referencia (10 pruebas de diacritización):

| Fichero | Cuantización | Tamaño | Paridad |
|---|---|---:|---|
| fp16 | fp16 pesos, fp32 en convoluciones y SSM | 769 MB | 10/10 idéntico byte a byte |
| int8 | dinámica int8 en lineales y embedding | 481 MB | 8/10 (dos flips de un diacrítico en greedy) |

## Requisitos de hardware

- VRAM/RAM: la versión int8 ocupa 481 MB en disco y unos 1110 MiB de RSS pico medidos en un Galaxy S26 en CPU. La versión fp16 ocupa 769 MB en disco; el runtime unpacka fp16 a fp32 en RAM en CPU, por lo que requiere más memoria viva.
- GPU recomendadas: no se especifican; la tarjeta solo reporta CPU de escritorio (Apple M4 Max) y CPU/GPU de móvil (Adreno y Mali). No hay datos de H100, A100, RTX 4090, etc.
- Cabe en GPU de consumo: sí, con margen amplio dado el tamaño de 350 M de parámetros, aunque no se documentan mediciones en GPU de escritorio.
- Opciones de despliegue: LiteRT-LM ≥ 0.15 (en CPU); backend GPU de LiteRT (`LITERT_CL`) verificado en móvil. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0.35-0.40 s de TTFT en M4 Max; 67-69 tok/s de decodificación en CPU de Galaxy S26 y 46.3 tok/s en GPU móvil; 58.2 tok/s (fp16) y 97.2 tok/s (int8) de decode en M4 Max.
- Init de motor: el backend GPU en Galaxy S26 añade 22.4-22.8 s de inicialización y duplica el pico de memoria frente a CPU; en móvil se recomienda CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tashkeel-350M-v2-LiteRT | 350 M | No disponible | Apache 2.0 | `.litertlm` (fp16, int8) | Empaquetado para LiteRT-LM, offline |
| Etherll/Tashkeel-350M-v2 | 350 M | No disponible | No disponible en la ficha | Pesos HF del modelo base | Modelo original de diacritización; el paquete LiteRT es una cuantización del mismo |
| ibm-granite/granite-4.0-h-350m | 350 M | No disponible | No disponible en la ficha | Pesos HF | Modelo base sobre el que se hizo el ajuste; capacidades generales multilingües, no especializado en tashkeel |

No se han documentado en la información disponible alternativas específicas de diacritización árabe comparables.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado solo para árabe y para la tarea de diacritización. En consultas fuera de dominio (por ejemplo preguntas generales en inglés) las respuestas carecen de valor; el autor lo indica expresamente en la model card.
- La versión int8 tiene dos flips de un diacrítico frente al fp32 de referencia (paridad 8/10). Para usos sensibles (edición, publicación, archivo) conviene la fp16.
- El fallo reportado en GPU móvil: en el Galaxy S26 y el Pixel 8a, con delegación completa a LiteRT GPU, el test de 10 palabras añadió una letra alef (`ا`) al final de la última palabra, cosa que no ocurrió en CPU. Usar CPU como backend por defecto en móvil.
- Bug de runtime en litert-lm 0.18.0: reutilizar un Engine para varias conversaciones no reinicia el estado recurrente Mamba2 y reutiliza tokens de prompt compartidos (reporte abierto en LiteRT-LM, issue 3165). El autor recomienda crear un Engine por conversación; el fix está en main desde el 2026-11-03 (commit e1f86b05) y en la release v0.20.0, pero este modelo no se ha probado con Engine compartido en v0.20.0.
- Requiere litert-lm ≥ 0.15 por el enlace de estado Mamba2 con ExecutorMetadata; versiones anteriores no pueden cargar el paquete.
- No se dispone de longitud de contexto documentada ni de resultados de calidad fuera de las pruebas de diacritización.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales; no plantear su uso en esos escenarios.
- Licencia Apache 2.0 en el paquete; sin embargo, el modelo base y las condiciones del dataset Sadeed_Tashkeela no se detallan en esta ficha, por lo que en producción conviene verificar las licencias de la cadena de dependencias.

## Enlaces

- Repositorio LiteRT en Hugging Face: https://huggingface.co/mlboydaisuke/Tashkeel-350M-v2-LiteRT
- Modelo base: https://huggingface.co/Etherll/Tashkeel-350M-v2
- Modelo Granite 4.0 h-350m: https://huggingface.co/ibm-granite/granite-4.0-h-350m
- Dataset Misraj/Sadeed_Tashkeela: https://huggingface.co/datasets/Misraj/Sadeed_Tashkeela
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Release LiteRT-LM v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
- Commit del fix de Engine compartido: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Issue de reporte del Engine compartido: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
