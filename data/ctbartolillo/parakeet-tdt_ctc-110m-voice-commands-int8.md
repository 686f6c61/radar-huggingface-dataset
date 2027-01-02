# Ctbartolillo/parakeet-tdt_ctc-110m-voice-commands-int8

## Resumen

Parakeet TDT+CTC 110M voice commands int8 es un ajuste fino del modelo de reconocimiento de voz NVIDIA Parakeet TDT+CTC 110M, publicado por el usuario Ctbartolillo en Hugging Face. Se trata de un modelo híbrido CTC/TDT orientado específicamente al reconocimiento de comandos de voz en el hogar, pensado como reemplazo directo del modelo `parakeet-tdt-int8` incluido en Home Assistant Voice Incubator (OHF-Voice/voice-incubator).

El modelo parte de la arquitectura FastConformer de 110 millones de parámetros de NVIDIA y ha sido entrenado con aproximadamente 60.000 comandos sintéticos de Home Assistant generados con Kokoro-82M y Qwen3-TTS, 1.097 comandos públicos multi-hablante (UR) y 4.584 fragmentos de LibriSpeech train-clean-100. Además, aplica una mezcla de pesos WiSE-FT (0,75 pesos ajustados + 0,25 pesos originales) para evitar la degradación en inglés general.

Su relevancia radica en que consigue, con un modelo de solo 110 M de parámetros y 164 MiB de encoder en INT8, resultados en campo lejano (Echo 355: 75,8 % exacto y 9,7 % WER) que igualan o superan a modelos de 600 M como Parakeet 0.6B stock (75,2 % exacto, 10,5 % WER). El paquete completo de ficheros ocupa 187 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido CTC + TDT (Transducer) |
| Parametros totales | 110 M (modelo base); el bundle ONNX ocupa 187 MB en total |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 solo en MatMul del encoder (ConvInteger=0); decoder y joiner en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, joiner.onnx) + ctc_head.npz + tokens.txt |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura FastConformer híbrida CTC + TDT de NVIDIA Parakeet TDT+CTC 110M, con un encoder compartido (164 MiB en ONNX con cuantización INT8 únicamente en operaciones MatMul y 12 claves de metadatos NeMo), un decoder LSTM TDT en FP32 (15 MiB) y un joiner TDT en FP32 (5,4 MiB). Adicionalmente incluye una cabeza CTC lineal (`ctc_head.npz`, 2,0 MiB, matriz 1025 × 512) para la coincidencia de palabras clave y gramática mediante `adapt_ctc`. El vocabulario `tokens.txt` mantiene los 1.024 tokens originales, sin cambios respecto al modelo stock.

El entrenamiento utilizó exclusivamente datos abiertos y permisivos: unos 60.000 comandos sintéticos de Home Assistant generados con Kokoro-82M y Qwen3-TTS (ambos Apache-2.0), aumentados con respuestas de sala de OpenSLR-28 (Apache-2.0), ruido de fondo y arranques de wake word recortados simulados; 1.097 comandos públicos multi-hablante de smart home (UR, CC-BY-4.0) con 25 frases reservadas para evaluación; y 4.584 clips de LibriSpeech train-clean-100 (CC-BY-4.0). Se congelaron las 6 capas inferiores del encoder y no se modificó `tokens.txt`. Los lotes mezclaron aproximadamente 40 % Home Assistant, 5 % UR y 55 % LibriSpeech, con pérdida ponderada 0,3 CTC + 0,7 TDT durante 2.000 pasos con decaimiento coseno y EMA. Finalmente se aplicó WiSE-FT con proporción 0,75 pesos ajustados + 0,25 pesos originales. Los dígitos y porcentajes se normalizaron a palabras habladas en las transcripciones de entrenamiento, ya que el vocabulario no contiene tokens de dígitos ni de `%`.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés para comandos cortos de hogar inteligente.
- Decodificación dual: TDT para texto libre y CTC para coincidencia de palabras clave y gramáticas restringidas (`adapt_ctc`).
- Reconocimiento robusto en campo lejano con reverberación de sala, ruido de fondo y arranques recortados de wake word.
- Normalización de números y porcentajes a palabras habladas (18/18 números correctos, 0 tokens `<unk>` en Voice PE).
- Integración directa con `sherpa-onnx` y con Home Assistant Voice Incubator como reemplazo del modelo stock `parakeet-tdt-int8`.
- Compatibilidad con el mecanismo `Engine.decide` de Voice Incubator para el filtrado de falsos positivos.
- No soporta tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Asistente de voz doméstico en Home Assistant: el modelo sustituye directamente a `parakeet-tdt-int8` en Voice Incubator, con el mismo formato de bundle de 5 ficheros y los mismos metadatos NeMo, por lo que no requiere cambios en el pipeline.
- Reconocimiento de comandos en dispositivos de campo lejano: la mejora en Echo (75,8 % exacto frente a 58,9 % del stock) lo hace adecuado para micrófonos alejados del hablante con reverberación y ruido ambiental.
- Coincidencia de palabras clave y gramáticas: mediante `ctc_head.npz` y `adapt_ctc`, se puede restringir el reconocimiento a un conjunto cerrado de frases de activación o comandos, con 91,1 % exacto en UR All.
- Dispositivos embebidos con recursos limitados: el encoder INT8 de 164 MiB y el bundle total de 187 MB permiten ejecución en hardware con poca memoria mediante `sherpa-onnx`.
- Filtrado de falsos positivos en asistentes de voz: con `Engine.decide`, el modelo mantiene 0/140 falsos positivos en frases cercanas a comandos y 0/300 en inglés general, lo que evita activaciones erróneas por conversación cotidiana.
- Evaluación comparativa de modelos ASR pequeños: sirve como referencia de que un modelo de 110 M ajustado con datos sintéticos puede igualar a modelos de 600 M en dominio específico (Echo 355: 269/355 frente a 267/355 de Parakeet 0.6B stock).

## Benchmarks y rendimiento

Resultados de texto libre (TDT), con Exact (mayor es mejor) y WER (menor es mejor):

| Conjunto de prueba | Stock 110M (Exact \| WER) | Este modelo (Exact \| WER) |
|---|---|---|
| Echo (355) | 58,9 % \| 17,5 % | 75,8 % \| 9,7 % |
| Voice PE (72) | 80,6 % \| 3,7 % | 91,7 % \| 1,8 % |
| UR All (587) | 88,9 % \| 2,5 % | 94,0 % \| 1,6 % |
| UR Unseen (144) | 86,8 % \| 3,1 % | 93,1 % \| 2,1 % |
| OHF (300) | 89,3 % \| 2,0 % | 88,0 % \| 2,2 % |
| Libri (150) | 48,7 % \| 7,6 % | 45,3 % \| 7,8 % |
| Near cmd (140) | 86,4 % \| 2,3 % | 85,7 % \| 2,5 % |
| Promedio* | 81,8 % \| 5,2 % | 88,0 % \| 3,3 % (+6,2 \| −1,9) |

Resultados del coincidente de palabras clave (CTC):

| Conjunto de prueba | Stock 110M (Exact \| WER) | Este modelo (Exact \| WER) |
|---|---|---|
| Echo (355) | 53,8 % \| 18,8 % | 69,6 % \| 11,0 % |
| Voice PE (72) | 73,6 % \| 5,5 % | 83,3 % \| 3,7 % |
| UR All (587) | 80,4 % \| 4,1 % | 91,1 % \| 1,9 % |
| UR Unseen (144) | 79,9 % \| 4,3 % | 92,4 % \| 1,7 % |
| OHF (300) | 85,7 % \| 2,6 % | 85,7 % \| 2,6 % |
| Libri (150) | 48,7 % \| 7,5 % | 43,3 % \| 7,7 % |
| Near cmd (140) | 86,4 % \| 2,2 % | 85,7 % \| 2,5 % |
| Promedio* | 76,6 % \| 6,3 % | 84,6 % \| 3,9 % (+8,0 \| −2,3) |

Referencia de Echo 355 (TDT) frente a modelos de 0,6 B:

| Modelo | Tamaño | Echo 355 (Exact \| WER) |
|---|---|---|
| Stock 110M | 110 M | 209/355 (58,9 % \| 17,5 %) |
| Stock 0.6B | 600 M | 267/355 (75,2 % \| 10,5 %) |
| Este modelo | 110 M | 269/355 (75,8 % \| 9,7 %) |
| Fluid 0.6B | 600 M | 281/355 (79,2 % \| 8,9 %) |

Seguridad en Voice Incubator (examples/home.yaml):

| Comprobación | Stock 110M | Este modelo |
|---|---|---|
| VI Fixtures (en gramática) | 20/20 (ac 0,56) | 20/20 (ac 0,19) |
| Raw near_ft (sin Engine.decide) | 18/140 | 22/140 |
| Raw ohf_ft | 1/300 | 1/300 |
| Falsas alarmas de Engine.decide (near / ohf) | 0/140 \| 0/300 | 0/140 \| 0/300 |

\* Promedio no ponderado de las 6 filas sin Libri.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle INT8 completo ocupa 187 MB (encoder 164 MiB, decoder 15 MiB, joiner 5,4 MiB, ctc_head 2,0 MiB, tokens.txt 9,7 KB), por lo que cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del bundle es viable en cualquier GPU consumer y en CPU.
- Cabe en GPU consumer: sí, prácticamente cualquier GPU consumer actual y también en CPU con `sherpa-onnx`.
- Opciones de despliegue: `sherpa-onnx` (librería indicada en el repo) y Home Assistant Voice Incubator. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento Echo 355 (Exact \| WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (int8) | 110 M | no disponible | 75,8 % \| 9,7 % | CC-BY-4.0 | ONNX sherpa-onnx |
| NVIDIA Parakeet TDT+CTC 110M (stock) | 110 M | no disponible | 58,9 % \| 17,5 % | CC-BY-4.0 | Hugging Face |
| NVIDIA Parakeet 0.6B (stock) | 600 M | no disponible | 75,2 % \| 10,5 % | no disponible en la información | Hugging Face |
| Fluid 0.6B | 600 M | no disponible | 79,2 % \| 8,9 % | no disponible en la información | no disponible en la información |

## Limitaciones y advertencias

- Los conjuntos de evaluación Echo (355) y Voice PE (72) proceden de solo 2 hablantes de inglés estadounidense en un mismo hogar, por lo que la generalización a otros hablantes está poco validada.
- No se han probado acentos distintos del inglés estadounidense ni los márgenes de confusión de `adapt-ctc-wake`.
- En la comprobación en bruto del recognizer sin el filtrado `Engine.decide`, los falsos positivos en `near_ft` suben ligeramente de 18/140 a 22/140 (aunque dentro de `Engine.decide` siguen siendo 0/140).
- Riesgo de alucinación: no se reportan datos específicos, pero al ser un modelo ASR especializado en comandos cortos, su uso sobre texto libre fuera de dominio (LibriSpeech cae a 45,3 % exacto y 7,8 % WER) puede producir transcripciones poco fiables.
- `tokens.txt` no incluye tokens de dígitos ni de `%`; cualquier entrada con números debe normalizarse a palabras habladas.
- No soporta otros idiomas distintos del inglés.
- Licencia CC-BY-4.0: el uso comercial está permitido con atribución al autor y a los datasets de origen (Kokoro-82M, Qwen3-TTS, OpenSLR-28, UR, LibriSpeech).
- El propio autor indica que utilizó herramientas de IA para los scripts de entrenamiento y evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Ctbartolillo/parakeet-tdt_ctc-110m-voice-commands-int8
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Repositorio de referencia: OHF-Voice/voice-incubator (no se proporciona URL directa en la información disponible)
