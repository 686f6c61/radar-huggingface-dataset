# CaptionSmith/indictrans2-en-indic-dist-200M-ONNX-int8

## Resumen

IndicTrans2 200M (en→indic) INT8 es una variante cuantizada a 8 bits del modelo de traducción automática IndicTrans2, desarrollado originalmente por AI4Bharat y exportado a ONNX por el usuario naklitechie. Este repositorio concreto, publicado por CaptionSmith, aplica cuantización dinámica INT8 sobre el bundle ONNX fp32 para reducir el tamaño del artefacto de 1,3 GB a 335 MB (26% del original), a costa de una pérdida de fidelidad respecto al modelo PyTorch de referencia.

El modelo traduce de inglés a once lenguas índicas (hindi, bengalí, tamil, telugu, maratí, gujarati, canarés, malabar, panyabí, oriya y urdu) mediante una arquitectura transformer encoder-decoder de aproximadamente 200 millones de parámetros. Su relevancia radica en que documenta de forma explícita el compromiso entre tamaño y calidad de la cuantización INT8: solo el 79,7% de las frases de prueba producen exactamente los mismos tokens que el modelo original.

El autor lo etiqueta explícitamente como artefacto de investigación y no para producción. Para uso real recomienda el ONNX fp32 (verificado bit-exacto frente a PyTorch) o el modelo PyTorch original. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2) |
| Parametros totales | ~200M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (per_channel=True, QuantType.QInt8) |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, or, ur |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder, decoder, decoder_with_past) |

## Arquitectura y entrenamiento

El modelo subyacente es IndicTrans2 en su variante distilled de 200M parámetros, un transformer encoder-decoder diseñado para traducción entre inglés y lenguas índicas. El repositorio no aporta detalles sobre el dataset de entrenamiento original ni sobre el proceso de destilación; esa información corresponde a la publicación de AI4Bharat y no se reproduce aquí.

La innovación técnica de este artefacto concreto es la cadena de conversión: PyTorch original → export ONNX fp32 (bit-exacto, 528/528 coincidencias) → cuantización dinámica INT8 con `onnxruntime.quantization.quantize_dynamic`. El bundle se divide en tres grafos ONNX (encoder de 72 MB, decoder de 136 MB, decoder_with_past de 127 MB) con los sidecars `.data` inlineados en un único protobuf. La inferencia se ejecuta mediante un bucle manual `encoder.run` + `decoder.run` con `num_beams=1`, `do_sample=False` y `max_new_tokens=128`, y requiere el tokenizer lento y el pipeline `IndicProcessor` de AI4Bharat para el postprocesado de escritura nativa.

## Capacidades

- Traducción unidireccional inglés → once lenguas índicas.
- Generación de texto en escritura nativa tras el postprocesado con `IndicProcessor` (el modelo emite Devanagari para lenguas no Devanagari antes del postproceso).
- Manejo de vocabulario genérico, léxico especializado, numerales y terminología política (categorías evaluadas en los benchmarks).
- Traducción de frases con fechas, horas y cifras.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No soporta visión ni audio.
- No soporta instrucciones conversacionales; es un modelo de traducción puro.

## Casos de uso

- Traducción por lotes de documentación técnica del inglés a hindi o bengalí en entornos con recursos limitados: el bundle de 335 MB cabe en memoria de dispositivos modestos y permite procesar corpus grandes sin GPU dedicada.
- Prototipado rápido de pipelines de localización: al ser un único protobuf ONNX, se integra en servicios Python con `onnxruntime` sin dependencias de PyTorch ni de CUDA.
- Traducción en el borde (edge computing) para aplicaciones móviles o embebidas donde el presupuesto de almacenamiento es crítico y se tolera cierta variación en la redacción.
- Evaluación comparativa de técnicas de cuantización: sirve como caso de estudio reproducible del impacto de INT8 dinámico sobre un modelo de traducción, con métricas por lengua y por categoría ya publicadas.
- Generación de subtítulos o textos auxiliares en lenguas índicas a partir de fuentes en inglés, aceptando que algunas frases perderán matices (por ejemplo, la omisión de "please" en bengalí).
- Investigación académica sobre traducción automática de bajos recursos: permite experimentar con las once lenguas objetivo sin infraestructura pesada.
- Filtrado o pre-traducción en pipelines de moderación de contenido donde la coincidencia exacta con el modelo original no es requisito.

## Benchmarks y rendimiento

Los benchmarks comparan la salida INT8 con la del modelo PyTorch original sobre 528 frases de prueba (48 por lengua). El bundle ONNX fp32 intermedio es bit-exacto (528/528), por lo que toda divergencia proviene de la cuantización.

| Metrica | Resultado |
|---|---|
| Coincidencia exacta global (tokens) | 421/528 = 79,7% |
| Categoria generic | 110/132 = 83% |
| Categoria lexicon | 107/132 = 81% |
| Categoria numerals | 100/132 = 76% |
| Categoria politics | 104/132 = 79% |

| Lengua | Coincidencia exacta | Tasa |
|---|---|---|
| ben_Beng | 34/48 | 71% |
| guj_Gujr | 38/48 | 79% |
| hin_Deva | 40/48 | 83% |
| kan_Knda | 35/48 | 73% |
| mal_Mlym | 37/48 | 77% |
| mar_Deva | 40/48 | 83% |
| ory_Orya | 41/48 | 85% |
| pan_Guru | 38/48 | 79% |
| tam_Taml | 37/48 | 77% |
| tel_Telu | 40/48 | 83% |
| urd_Arab | 41/48 | 85% |

No se han publicado resultados de benchmarks estándar (BLEU, chrF, MMLU) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en INT8; el bundle completo ocupa 335 MB en disco y se ejecuta en CPU con `onnxruntime`.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, una RTX 3060 o superior acelera el bucle decoder, pero no es necesaria.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: `onnxruntime` (Python, C++, C#), integrable en servicios FastAPI o Flask. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de chat ni GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Fidelidad vs PyTorch | Licencia |
|---|---|---|---|---|---|
| Este repo (INT8 ONNX) | ~200M | ONNX INT8 | 335 MB | 79,7% exacto | MIT |
| naklitechie/indictrans2-en-indic-dist-200M-ONNX | ~200M | ONNX fp32 | 1,3 GB | 100% (bit-exacto) | MIT |
| naklitechie/indictrans2-en-indic-dist-200M | ~200M | safetensors | ~750 MB | referencia | MIT |
| IndicTrans2 original (AI4Bharat) | 200M (dist) | PyTorch | ~750 MB | referencia | MIT |

## Limitaciones y advertencias

- El autor lo declara explícitamente como artefacto de investigación y no apto para producción.
- Pérdida de fidelidad del 20,3%: 107 de 528 frases divergen del original, con sinónimos, omisión o adición de fórmulas de cortesía y variantes diacríticas.
- Casos documentados de degradación grave: en panyabí, la frase "I would like a cup of tea, please" produce repeticiones ("ਚਾਹ ਚਾਹ ਚਾਹ ਚਾਹ ਚਾਹ") en lugar de una traducción coherente.
- La categoría de numerales es la más afectada (76% de coincidencia), lo que desaconseja su uso en contextos donde las cifras sean críticas.
- Solo traduce de inglés a lenguas índicas; no soporta la dirección inversa ni otros pares.
- No es un modelo conversacional ni sigue instrucciones.
- Riesgo de alucinación y de omisión de matices en frases largas o complejas.
- Requiere el tokenizer lento y el pipeline `IndicProcessor` de AI4Bharat para obtener escritura nativa correcta; sin ese postproceso la salida queda en Devanagari.
- Licencia MIT permite uso comercial, pero la calidad del artefacto INT8 hace desaconsejable su uso en producción sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CaptionSmith/indictrans2-en-indic-dist-200M-ONNX-int8
- Modelo base ONNX fp32: https://huggingface.co/naklitechie/indictrans2-en-indic-dist-200M-ONNX
- Modelo PyTorch original (export): https://huggingface.co/naklitechie/indictrans2-en-indic-dist-200M
- Repositorio IndicTrans2 de AI4Bharat: no disponible en la información proporcionada
- Paper de IndicTrans2: no disponible en la información proporcionada
- Documentación de `onnxruntime.quantization`: no disponible en la información proporcionada
