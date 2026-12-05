# mehdi-hf/persian-g2p-0.6b

## Resumen

`persian-g2p-0.6b` es un modelo de conversión grafema-fonema (G2P) para persa (farsi) desarrollado por el usuario de Hugging Face `mehdi-hf`. Se trata de un fine-tuning del modelo base `Qwen/Qwen3-0.6B-Base` (596.049.920 parámetros) orientado a una tarea muy concreta: transformar texto persa escrito en su representación fonémica, resolviendo dos problemas clásicos del persa: la desambiguación de homógrafos y la marcación explícita del ezafe (el morfema enclítico `-e`/`-ye` que no se escribe pero se pronuncia).

El modelo resuelve un cuello de botella habitual en pipelines de síntesis de voz (TTS) en persa: la falta de un G2P fiable que determine la pronunciación correcta de palabras ambiguas según el contexto y que marque el ezafe de forma determinista. Para ello emplea un transformer decoder-only de tipo causal (la arquitectura de Qwen3) reutilizado como modelo de secuencia a secuencia mediante prompting, con generación greedy.

Su relevancia actual radica en tres factores: supera al baseline publicado `Homo-GE2PE` en las métricas de la benchmark `SentenceBench` sin fuga de datos (0 % de solapamiento con test), ofrece una licencia Apache-2.0 limpia (entrenado solo con datos CC0-1.0) y añade soporte nativo de diacríticos persas (fatha, kasra, damma) con override determinista del ezafe mediante kasra. Existe además un modelo hermano minúsculo (`persian-g2p-tiny`, 8,26 M parámetros, MIT) para despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen3), fine-tuning de `Qwen/Qwen3-0.6B-Base` |
| Parametros totales | 596.049.920 (596 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso trunca a 512 tokens de entrada y genera hasta 256 tokens) |
| Tipos de cuantizacion | No disponible en la model card (pesos en safetensors; el repo ocupa 4,8 GB, lo que sugiere bfloat16/fp32) |
| Idiomas soportados | Persa (farsi, `fa`) exclusivamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B-Base`, un transformer decoder-only causal de 596 M parámetros. No se modifica la arquitectura: el G2P se aborda como una tarea de generación condicionada por un prompt en el que se pide la conversión de una frase persa a fonemas en la llamada "Repr. 1" (representación ASCII con `-e`/`-ye` para el ezafe). La inferencia se realiza con decodificación greedy (`do_sample=False`).

El entrenamiento se hizo sobre una versión estrictamente libre de fugas, deduplicada y con licencia CC0-1.0 del dataset `MahtaFetrat/HomoRich-G2P-Persian`, con aumentación de tipo "kasra-override". Posteriormente se aplicó un fine-tuning de continuación de 2.000 pasos sobre 256.000 ejemplos equilibrados de texto plano, con kasra y con vocales internas diacritizadas, lo que permitió soportar los tres diacríticos cortos (fatha, kasra, damma) sin romper la tokenización BPE. También se corrigió el mapeo erróneo `; → Z` del dataset original para el grafema persa `ژ`, recuperando 7.253 frases y logrando una salida limpia de `Z` en el 100 % de los casos de prueba. No se documentan fases de RLHF ni DPO; el ajuste es supervisado sobre pares grafema-fonema.

## Capacidades

- Conversión grafema-fonema (G2P) de texto persa a representación fonémica ASCII (Repr. 1) con marcadores explícitos de ezafe `-e` y `-ye`.
- Desambiguación de homógrafos en contexto: distingue, por ejemplo, `تست` como `tost` frente a `test`, `ملک` como `malek` frente a `melk`, `مرد` como `mord` frente a `mard`, `درهم` como `derham` frente a `darham`.
- Marcación determinista del ezafe mediante kasra (`ـِ`): si el texto incluye kasra, el modelo fuerza el ezafe (10/10 en la prueba de override).
- Soporte nativo de los tres diacríticos cortos persas (fatha, kasra, damma) con vocabulario BPE intacto; suite completa de diacríticos al 72,7 % (16/22), frente al 36,4 % previo.
- Conversión sin pérdida de la salida Repr. 1 a IPA mediante un mapeo documentado en la model card.
- Generación por lotes (batching) con padding a la izquierda, pensada para integrarse en pipelines de TTS.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; es un modelo especializado de una sola tarea.

## Casos de uso

- Síntesis de voz (TTS) en persa: el modelo actúa como etapa G2P previa al sintetizador, proporcionando la secuencia de fonemas y la posición del ezafe, imprescindibles para una prosodia correcta en frases como `ketAb-e jadid-e man`.
- Diccionarización y transliteración: generación automática de transcripciones fonémicas o IPA para léxicos, subtítulos o materiales de aprendizaje de persa, aprovechando la conversión documentada de Repr. 1 a IPA.
- Preprocesado de corpus para ASR: alinear texto escrito con pronunciación para entrenar o evaluar modelos de reconocimiento de voz en persa, especialmente en palabras homógrafas que el modelo resuelve por contexto.
- Normalización para pipelines de lectura en voz alta: convertir artículos o libros electrónicos a fonemas antes de enviarlos a un motor TTS, con procesamiento por lotes gracias al padding a la izquierda del tokenizador.
- Evaluación lingüística y anotación: asistir en la anotación de ezafe y de homógrafos en corpus persas, usando la salida del modelo como propuesta que un humano revisa.
- Investigación en G2P: servir de referencia reproducible (licencia Apache-2.0, datos CC0-1.0, sin fugas) para comparar nuevas aproximaciones contra la benchmark `SentenceBench` publicada por el autor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `SentenceBench` (400 filas, 0 % de solapamiento con test):

| Modelo | Parametros | Licencia | Sin fugas | PER valido (4k) ↓ | PER SB ↓ | PER SB (glotal) ↓ | WER SB ↓ | Homografo oficial (212) ↑ | Homografo ambig. total (359) ↑ | Ezafe F1 ↑ (P / R) | Override kasra | Velocidad (A100) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| Baseline (`Homo-GE2PE`) | 8,26 M | MIT | No (403 con fuga) | — | 3,21 % | 3,39 % | 16,04 % | 70,28 % | 77,44 % | 86,76 % (84,2 / 89,5) | 10/10 | 43,7 s/s |
| `persian-g2p-tiny` | 8,26 M | MIT | Si (0 fuga) | 1,76 % | 3,20 % | 3,34 % | 15,34 % | 69,81 % | 77,44 % | 87,07 % (80,0 / 95,5) | 10/10 | 49,5 s/s |
| **`persian-g2p-0.6b`** | **596 M** | **Apache-2.0** | **Si (0 fuga)** | **1,44 %** | **3,18 %** | **3,35 %** | **14,79 %** | **72,17 %** | **80,50 %** | **88,89 % (83,1 / 95,5)** | **10/10** | 26,5 s/s |

Suite de diacríticos: override de kasra final de palabra 10/10 (100 %); suite completa de diacríticos 16/22 (72,7 %), frente a 8/22 (36,4 %) antes del ajuste de continuación. Corrección del grafema `ژ` a `Z`: 10/10 (100 %).

## Requisitos de hardware

- VRAM estimada: con pesos en bfloat16, unos 1,2 GB para el modelo; en la práctica, 2-3 GB contando activaciones y caché KV para secuencias de hasta 512 tokens de entrada y 256 de salida.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; las pruebas de velocidad se hicieron en A100 (26,5 frases/s). Una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en todas las GPU modernas con 4 GB o más (RTX 3050 en adelante, Apple Silicon con Metal, etc.).
- Opciones de despliegue: `transformers` (referencia de la model card), `text-generation-inference` (etiqueta del repo) y endpoints compatibles; al ser un modelo denso de 596 M en safetensors, también es convertible a GGUF para llama.cpp u Ollama, aunque no se documenta en la model card.
- Latencia y throughput: 26,5 frases/s en A100 según la benchmark del autor; notablemente más lento que el modelo tiny (49,5 frases/s), pero con mejor precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PER SB ↓ | WER SB ↓ | Homografo oficial ↑ | Ezafe F1 ↑ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---:|---|---|
| `persian-g2p-0.6b` | 596 M | No disponible | 3,18 % | 14,79 % | 72,17 % | 88,89 % | Apache-2.0 | Hugging Face |
| `persian-g2p-tiny` | 8,26 M | No disponible | 3,20 % | 15,34 % | 69,81 % | 87,07 % | MIT | Hugging Face |
| `Homo-GE2PE` (baseline) | 8,26 M | No disponible | 3,21 % | 16,04 % | 70,28 % | 86,76 % | MIT | Referencia publicada |

El modelo de 596 M mejora al tiny y al baseline en todas las métricas principales, a costa de un throughput aproximadamente 1,9 veces menor que el tiny en A100 y de un tamaño 72 veces mayor.

## Limitaciones y advertencias

- Especializado exclusivamente en persa: no procesa otros idiomas ni tareas generales de generación de texto, pese a derivar de un modelo base multilingüe.
- Riesgo de alucinación en la salida fonémica: al ser un decoder generativo, puede producir fonemas plausibles pero incorrectos en palabras fuera de distribución o en frases muy largas; no se documenta verificación automática de la salida.
- Longitud de contexto no especificada: el ejemplo de uso trunca la entrada a 512 tokens, lo que limita el procesamiento de párrafos largos en una sola pasada.
- Dependencia del formato de prompt exacto documentado ("Convert this Persian sentence to phonemes (Repr. 1 with -e/-ye ezafe):\n{text}\nPhonemes:"); desviarse de él puede degradar la calidad.
- La salida es Repr. 1 en ASCII, no IPA directo: requiere aplicar el mapeo `REPR1_TO_IPA` documentado para obtener transcripción IPA.
- La suite completa de diacríticos alcanza solo el 72,7 % (16/22), por lo que quedan casos sin resolver en textos plenamente vocalizados.
- Rendimiento inferior al modelo tiny en velocidad (26,5 frente a 49,5 frases/s en A100), lo que puede ser relevante en despliegues de alto volumen.
- No se documentan sesgos específicos más allá de los heredados del corpus de entrenamiento; al ser un modelo de conversión fonémica, el riesgo de sesgo social es bajo, pero el corpus puede reflejar variedades del persa no representadas.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia de los datos CC0-1.0 declarados si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mehdi-hf/persian-g2p-0.6b
- Modelo hermano tiny: https://huggingface.co/mehdi-hf/persian-g2p-tiny
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/MahtaFetrat/HomoRich-G2P-Persian
- Paper de referencia (arXiv:2505.12973): https://arxiv.org/abs/2505.12973
