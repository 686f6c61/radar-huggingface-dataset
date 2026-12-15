# jssaluja/sggs-asr-sravaani-v5-onnx

## Resumen

`sggs-asr-sravaani-v5-onnx` es una exportación a ONNX con cuantización dinámica int8 de un modelo de reconocimiento automático del habla (ASR) en panyabí, especializado en la transcripción de Gurbani (texto religioso sij) en escritura gurmukhi. Lo publica el usuario `jssaluja` y deriva de un fine-tune CTC-only de `ARTPARK-IISc/SraVaani-1.0`, al que se añadió un vocabulario SentencePiece de 512 piezas orientado a Gurbani y una cabeza CTC.

El modelo está pensado para inferencia en CPU: el grafo ONNX incluye el frontend de audio, el encoder y la cabeza CTC, acepta PCM mono a 16 kHz y devuelve probabilidades logarítmicas por frame a 12,5 frames por segundo. Además de la salida principal de 513 clases (con blank ID 512), expone dos cabezas auxiliares opcionales (`base_log_probs` y `first_log_probs`) que predicen letras base y primeras letras de cada palabra.

Su relevancia es acotada pero concreta: cubre un nicho (transcripción de recitación y canto religioso en panyabí) con un artefacto ligero (674 MB en int8) y sin dependencias de GPU. La licencia no está declarada en la información disponible, lo que limita su uso comercial sin consultar al autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ASR con cabeza CTC (basado en ARTPARK-IISc/SraVaani-1.0); grafo ONNX que incluye frontend, encoder y cabeza CTC |
| Parámetros totales | no disponible (pesos int8 de 674.301.768 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo acústico CTC; procesa audio a 16 kHz, salida a 12,5 frames/s) |
| Tipos de cuantización | int8 dinámica sobre operadores MatMul |
| Idiomas soportados | panyabí (`pa`, `pan`), escritura gurmukhi |
| Licencia | no disponible |
| Formato de pesos | ONNX (`sggs-asr-sravaani-v5.int8.onnx`) + tokenizador SentencePiece (`bpe.model`) + `config.json` |

## Arquitectura y entrenamiento

El modelo es un sistema ASR acústico con cabeza CTC, derivado de `ARTPARK-IISc/SraVaani-1.0` mediante un fine-tune CTC-only sobre datos de Gurbani. El vocabulario es un SentencePiece de 512 piezas específico para Gurbani, con blank ID 512 (última clase) y 513 clases totales de salida. El encoder de SraVaani produce 12,5 frames por segundo y el grafo ONNX integra el frontend de audio (PCM mono float32 a 16 kHz), el encoder y la cabeza CTC en un único artefacto.

El checkpoint exportado es el promedio de las épocas 17, 18, 19, 20 y 21 del entrenamiento. La cuantización int8 es dinámica y se aplica sobre los operadores MatMul, orientada a ejecución en CPU. El modelo no incorpora decodificación con modelo de lenguaje ni alineamiento forzado: es puramente un modelo acústico CTC.

## Capacidades

- Reconocimiento automático del habla en panyabí (gurmukhi) mediante CTC.
- Transcripción de recitación y canto de Gurbani (conjuntos de desarrollo de kirtan y paath).
- Salida de probabilidades logarítmicas por frame (`log_probs`) y número de frames válidos (`out_len`).
- Cabezas auxiliares opcionales: `base_log_probs` (letras base sin signos vocálicos, 46 símbolos + blank 46) y `first_log_probs` (primera letra de cada palabra, 46 símbolos + blank 46).
- Inferencia en CPU mediante ONNX Runtime sin dependencias de GPU.
- No soporta tool calling, agentes, visión, audio de entrada más allá del PCM mono 16 kHz, ni generación de texto libre.

## Casos de uso

- Transcripción de recitación de Gurbani en aplicaciones devocionales: el modelo convierte audio de paath en texto gurmukhi en CPU, adecuado para dispositivos sin GPU en entornos de templo o uso personal.
- Procesamiento por lotes de grabaciones de kirtan: el modelo está evaluado específicamente en el subconjunto de kirtan (677 filas de desarrollo) con WER 0.1839 y CER 0.0778, lo que permite transcribir archivos de canto religioso de forma automatizada.
- Búsqueda y indexación de audio religioso: al generar texto gurmukhi, se puede indexar una biblioteca de grabaciones para búsqueda por texto o por fragmento recitado.
- Herramientas de accesibilidad para comunidades panyabíes: transcripción en tiempo real o diferida de sermones y recitaciones para personas con dificultades auditivas, ejecutándose en portátiles sin GPU.
- Investigación lingüística y de ASR de bajos recursos: el modelo y sus cabezas auxiliares (letras base y primeras letras) permiten estudiar errores de transcripción en un idioma y dominio poco representados.
- Aplicaciones móviles o embebidas: el artefacto int8 de 674 MB y la ausencia de dependencia de GPU facilitan el despliegue en dispositivos con recursos limitados mediante ONNX Runtime.
- Verificación de texto religioso: como la salida es texto acústico bruto, puede usarse como borrador que luego se compara con el texto canónico de Gurbani antes de mostrarlo al usuario.

## Benchmarks y rendimiento

Métricas del checkpoint PyTorch promediado (no del export ONNX int8):

| Conjunto | Filas | WER | CER | CCER | NCER |
|---|---|---|---|---|---|
| Overall (speech dev) | 2.246 | 0,1303 | 0,0418 | 0,0480 | 0,0281 |
| Kirtan | 677 | 0,1839 | 0,0778 | 0,0881 | 0,0772 |
| Paath | 1.569 | 0,1213 | 0,0358 | 0,0412 | 0,0198 |

En un conjunto de validación solo de música, el checkpoint PyTorch emitió texto en 2 de 117 clips. El autor indica explícitamente que estas métricas corresponden al checkpoint PyTorch y no al export ONNX int8; no se han publicado mediciones del artefacto cuantizado.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU con ONNX Runtime (`CPUExecutionProvider`).
- Tamaño en disco: 674.301.768 bytes para el ONNX int8, más 246.542 bytes del tokenizador.
- GPU recomendadas: no disponible; el autor no reporta uso de GPU.
- Cabe en GPU de consumo: no disponible (el artefacto es CPU-ready; no se documenta ejecución en GPU).
- Opciones de despliegue: ONNX Runtime (CPU), con dependencias `onnxruntime`, `sentencepiece`, `soundfile`, `scipy`, `numpy` y `huggingface_hub`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jssaluja/sggs-asr-sravaani-v5-onnx` | Panyabí (gurmukhi) | Encoder + CTC, ONNX int8 | 674 MB (int8) | no disponible | Hugging Face |
| `jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first` | Panyabí (gurmukhi) | Encoder + CTC (PyTorch) | no disponible | no disponible | Hugging Face |
| `ARTPARK-IISc/SraVaani-1.0` | Multilingüe índico (incluye panyabí) | Encoder ASR | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin contactar con el autor.
- Las métricas publicadas corresponden al checkpoint PyTorch, no al export ONNX int8; el rendimiento real del artefacto cuantizado no está medido.
- Es un modelo acústico CTC sin modelo de lenguaje ni alineamiento forzado: no calcula marcas de tiempo por palabra.
- La salida es texto acústico bruto y debe compararse con el texto real de Gurbani antes de mostrarse a usuarios.
- El rendimiento en kirtan (WER 0,1839) es notablemente peor que en paath (WER 0,1213), lo que refleja la dificultad del canto con música.
- En audio solo musical el modelo puede emitir texto espurio (2 de 117 clips en validación).
- Cobertura limitada a panyabí en gurmukhi; no se documenta soporte de otros idiomas ni de otros alfabetos.
- Riesgo de alucinación en pasajes ruidosos o musicales; se recomienda validación posterior.
- El modelo base SraVaani-1.0 y sus derivados no detallan sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v5-onnx
- Modelo base del fine-tune: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first
- Repositorio de entrenamiento (revisión concreta): https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-21-test-2246-heads-base-first/tree/1f022c4d84b9938cfe703e9626bf23d4fa129eff
- Modelo original SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
