# esatapedico/Qwen3.8-27B-NVFP4-BUDGET-GGUF

## Resumen

Qwen3.8-27B-NVFP4-BUDGET-GGUF es una conversión a GGUF del modelo Qwen3.8-27B, un modelo denso de 27B parámetros con capacidades nativas de visión y lenguaje (VLM), desarrollado originalmente por el equipo Qwen. Esta versión concreta la publica el usuario esatapedico y se centra en ofrecer la variante de menor huella de memoria posible del modelo, pensada para tarjetas gráficas de 16 GB de VRAM con arquitectura Blackwell (sm_120). El modelo base emplea una arquitectura híbrida de Gated DeltaNet y Gated Attention con 64 capas y una ventana de contexto nativa de 262.144 tokens.

La conversión parte de la versión NVFP4 publicada por Unsloth y elimina la cabeza MTP (multi-token prediction) de decodificación especulativa, de modo que el modelo carga en cualquier build de llama.cpp sin la ruta `draft-mtp`. El resultado son dos ficheros GGUF de aproximadamente 14,6-14,7 GB que comparten un backbone NVFP4 de 448 tensores byte-idéntico, con los tensores de cabeza (lm_head y embeddings) fijados a los tipos más pequeños posibles.

Es relevante ahora porque demuestra que un modelo de 27B con visión y contexto de 262k puede servirse en una sola GPU de consumo de 16 GB, a costa de una segunda cuantización del camino de atención y de una pérdida de precisión medible en benchmarks (MMLU en torno al 80 %). Es una opción de despliegue de bajo presupuesto, no una alternativa de máxima calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + Gated Attention, transformer denso con 64 capas |
| Parametros totales | 26.895.999.080 (26,9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (backbone), Q3_K y Q2_K (cabezas); dos variantes: BUDGET y STARVED |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1.467 tensores por fichero) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27B parámetros que combina capas de Gated DeltaNet con capas de Gated Attention en una disposición híbrida de 64 bloques. La versión original se distribuye en formato NVFP4 (punto flotante de 4 bits con escalas, optimizado para Blackwell) y soporta de forma nativa entrada de imágenes y vídeo mediante un proyector multimodal separado (`mmproj-BF16.gguf`). La ventana de contexto nativa es de 262.144 tokens.

Esta conversión concreta aplica una segunda cuantización sobre el backbone NVFP4: el camino de atención se re-cuantiza desde el F8 del origen a NVFP4, y los tensores de cabeza se fijan a tipos reducidos. La variante BUDGET usa Q3_K para `output.weight` y Q2_K para el embedding de tokens; STARVED usa Q2_K en ambos. Ambas eliminan la cabeza MTP (`qwen35.nextn_predict_layers=0`), por lo que no hay decodificación especulativa. El backbone de 448 tensores es byte-idéntico entre toda la familia, verificado con SHA-256 por tensor, y se acompaña de 1.017 tensores F32 de normas, escalas y puertas, incluidas 280 escalas `.scale` añadidas en la reedición de compatibilidad de diciembre de 2026. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre las fases de RLHF o DPO del modelo original en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con contexto largo (hasta 262.144 tokens nativos).
- Razonamiento y matemáticas, con un modo de pensamiento desactivable (los benchmarks se midieron con thinking off).
- Comprensión de imágenes y vídeo de forma nativa mediante el proyector multimodal `mmproj-BF16.gguf`.
- Capacidades multilingües, con inglés como idioma principal y soporte de otros idiomas.
- Carga en llama.cpp estándar sin necesidad de la ruta `draft-mtp`, al haberse eliminado la cabeza de predicción multi-token.
- No incluye decodificación especulativa ni cabeza MTP en esta variante.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Despliegue en una única GPU de consumo de 16 GB: ambas variantes caben en una RTX 5070 Ti con picos de 15,9 GiB (BUDGET) y 15,7 GiB (STARVED), lo que permite servir un modelo de 27B con visión en hardware de gama media.
- Análisis de documentos largos: con 262k tokens de contexto nativo y un prefill medido de unos 2.288 t/s en una RTX 5070 Ti, es adecuado para resumir o extraer información de documentos de decenas de miles de tokens en una sola pasada.
- Procesamiento de imágenes y vídeo en local: emparejado con el proyector BF16, permite tareas de descripción, extracción de texto (OCR) o respuesta a preguntas visuales sin enviar datos a la nube.
- Prototipado e investigación con presupuesto ajustado: al ser la variante más pequeña de la familia, sirve para validar pipelines de inferencia antes de migrar a los niveles MTP de mayor calidad.
- Asistente conversacional autoalojado: la licencia Apache 2.0 y el formato GGUF facilitan integrarlo en servicios propios con llama.cpp como backend.
- Evaluación comparativa de cuantizaciones: la existencia de dos niveles (BUDGET y STARVED) con backbone idéntico permite medir el impacto de la cuantización de las cabezas en la calidad de salida.
- Generación de texto por lotes en entornos con VRAM limitada: si se omite el proyector (`--mmproj`), se liberan aproximadamente 1 GB que pueden destinarse a contexto adicional.

## Benchmarks y rendimiento

Rendimiento medido en una RTX 5070 Ti (16 GB, Blackwell), contexto de 32k, KV en q4_0, documento fuente de 28k tokens y `max_tokens` 2000. Ejecución única, valores indicativos; el prefill es una media que degrada a medida que crece el contexto y no es comparable con mediciones de otro contexto o hardware.

| Nivel | Prefill (t/s) | Decode (t/s) | Tiempo por petición (s) | distinct_ratio |
|---|---|---|---|---|
| BUDGET (Q3_K / Q2_K) | 2287,3 | 27,05 | 126,5 | 0,9877 |
| STARVED (Q2_K / Q2_K) | 2289,2 | 27,37 | 98,7 | 1,0 |

Calidad de tarea (suite unificada, 11-11-2026; MMLU con log-prob de letra y thinking off, n=1000; GSM8K n=200):

| Nivel | Tamano | MMLU | GSM8K | PPL |
|---|---|---|---|---|
| STARVED | 14,59 GB | 79,56 % | 0,915 | 3,7429 |
| BUDGET | 14,72 GB | 80,26 % | 0,895 | 3,5 |

## Requisitos de hardware

- VRAM estimada: BUDGET alcanza un pico de 15,9 GiB y STARVED de 15,7 GiB en una RTX 5070 Ti, ambos dentro de 16 GB.
- GPU recomendadas: tarjetas Blackwell de 16 GB (RTX 5070 Ti es la referencia medida). Para contexto muy largo o mayor margen, se recomiendan GPUs con 24 GB o más.
- Cabe en GPU de consumo: sí, en una única tarjeta de 16 GB con arquitectura Blackwell (sm_120); el soporte NVFP4 depende de esa generación.
- Opciones de despliegue: llama.cpp (builds posteriores al PR #28898 para las escalas `.scale`). No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Proyector multimodal: `mmproj-BF16.gguf` del repositorio MTP, cargado con `--mmproj`; ocupa aproximadamente 1 GB adicional.
- Throughput medido: unos 2.288 t/s de prefill y 27 t/s de decode a 32k de contexto en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVFP4-BUDGET (este) | 26,9B | 262.144 | 80,26 % | Apache 2.0 | Sin MTP, 14,72 GB, 16 GB VRAM |
| Qwen3.8-27B-NVFP4-STARVED (misma familia) | 26,9B | 262.144 | 79,56 % | Apache 2.0 | Sin MTP, 14,59 GB, mínima huella |
| Qwen3.8-27B-NVFP4-MTP (familia hermana) | 26,9B | 262.144 | no disponible en esta ficha | Apache 2.0 | Con cabeza MTP y decodificación especulativa |
| unsloth/Qwen3.8-27B-GGUF | 26,9B | 262.144 | no disponible | Apache 2.0 | Variantes GGUF sin NVFP4, referencia del autor |

## Limitaciones y advertencias

- Pérdida de precisión por doble cuantización: el camino de atención se re-cuantiza de F8 a NVFP4 y las cabezas se fijan a Q2_K/Q3_K, lo que reduce la calidad frente a los niveles MTP de la familia (MMLU de 79,56-80,26 % frente a niveles superiores).
- Dependencia de hardware: el backbone NVFP4 está orientado a Blackwell (sm_120); en GPUs de generaciones anteriores el rendimiento o la compatibilidad pueden verse comprometidos.
- Sin decodificación especulativa: al eliminar la cabeza MTP, el decode se limita a unos 27 t/s en la GPU de referencia, inferior a lo que ofrecerían las variantes con MTP.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad en la información disponible.
- Sesgos: no se documenta información sobre sesgos conocidos del modelo base ni de esta conversión.
- Idiomas: la model card solo declara inglés y multilingüe sin detallar cobertura; el rendimiento en castellano no está medido.
- Contexto: aunque el contexto nativo es de 262.144 tokens, el prefill degrada con la longitud y la VRAM de 16 GB limita el contexto práctico según la cuantización del KV.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original de Qwen y de la conversión NVFP4 de Unsloth.
- Los benchmarks son de ejecución única y no comparables con mediciones de otro hardware, contexto o arnés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen3.8-27B-NVFP4-BUDGET-GGUF
- Modelo base NVFP4 (Unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- Repositorio de la familia MTP: https://huggingface.co/esatapedico/Qwen3.8-27B-NVFP4-MTP-GGUF
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Sitio del autor: https://www.esatapedico.com
