# Kakarot2812/matcha-tts-ljspeech

## Resumen

Matcha-TTS (LJSpeech) es una implementación en PyTorch del modelo de síntesis de voz Matcha-TTS, entrenada desde cero sobre el conjunto de datos LJSpeech por el usuario Kakarot2812. Se trata de un modelo de text-to-speech (TTS) no autorregresivo basado en flow matching condicional con transporte óptimo (OT-CFM), que combina un codificador de texto con RoPE, un mecanismo de alineamiento monotónico (MAS) acelerado con Numba y un decodificador de flujo 1D U-Net con bloques Transformer SnakeBeta.

El modelo resuelve el problema de generar audio inteligible y de calidad a partir de texto en inglés, ofreciendo una alternativa rápida y ligera (69,3 MB de pesos, inferencia con RTF inferior a 0,06) frente a modelos autorregresivos más pesados. Es relevante para desarrolladores que necesitan un TTS entrenable, reproducible y de bajo coste computacional, ya que el entrenamiento se realizó en tan solo 2 GPU NVIDIA T4 y el checkpoint es de solo inferencia.

El repositorio tiene un tamaño de 0,1 GB, 0 descargas y 0 likes en el momento de la consulta, y la licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS: codificador de texto con RoPE, MAS monotónico (Numba), decodificador de flujo 1D U-Net + Transformer SnakeBeta, objetivo OT-CFM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch de 69,3 MB, inferencia-only) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt), checkpoint `matcha_tts_ljspeech_step60000.pt` |

## Arquitectura y entrenamiento

Matcha-TTS es un modelo de síntesis de voz no autorregresivo que utiliza flow matching condicional con transporte óptimo (OT-CFM). El codificador de texto emplea embeddings posicionales rotatorios (RoPE), y el alineamiento entre texto y audio se resuelve mediante Monotonic Alignment Search (MAS) implementado con Numba para acelerar el entrenamiento. El decodificador de flujo es una U-Net 1D con bloques Transformer que incorporan activaciones SnakeBeta, una variante paramétrica de las activaciones periódicas habituales en modelos de audio.

El modelo se entrenó desde cero sobre LJSpeech durante 60.000 pasos (153 épocas) en 2 GPU NVIDIA T4. Para la síntesis de audio utiliza un vocoder HiFi-GAN preentrenado LJ_V1 a 22,05 kHz con 80 bins de log-mel y un denoiser de 2,5e-4. El checkpoint publicado es de solo inferencia y pesa 69,3 MB.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano.
- Generación de mel-espectrogramas y waveforms de audio mediante flow matching.
- Control del número de pasos de inferencia (n_timesteps) y de la temperatura de muestreo.
- Salida de alineamientos de atención (attn) junto con el audio y el mel.
- Inferencia rápida: RTF entre 0,04 y 0,06 según configuración.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni capacidades multimodales más allá de TTS.
- Capacidad multilingüe limitada al inglés (entrenado exclusivamente en LJSpeech).

## Casos de uso

- Audiolibros y narración automatizada: el modelo puede convertir texto en inglés en voz sintética con un RTF bajo (0,04-0,06), lo que permite generar horas de audio en minutos sobre hardware modesto.
- Asistentes de voz en inglés: integrable en pipelines de TTS para aplicaciones de lectura de notificaciones o respuestas habladas, gracias a su checkpoint ligero de 69,3 MB y su inferencia no autorregresiva.
- Generación de voces para prototipos y demos: al ser un modelo entrenado desde cero y reproducible en 2 T4, es adecuado para experimentación académica y validación de ideas de TTS.
- Sistemas de accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces de voz en inglés, con control de calidad mediante el número de pasos de inferencia (MAT-2, MAT-4, MAT-10).
- Investigación en flow matching para audio: el código y checkpoint permiten reproducir y extender experimentos con OT-CFM, MAS y SnakeBeta en el dominio del habla.
- Generación de datasets de audio sintético: producción masiva de utterances en inglés para aumentación de datos o pruebas de sistemas de reconocimiento de voz.
- Evaluación de vocoders: al usar HiFi-GAN LJ_V1 como vocoder, sirve como banco de pruebas para comparar vocoders y configuraciones de denoiser.

## Benchmarks y rendimiento

Evaluación sobre 30 utterances no vistas del conjunto de test de LJSpeech:

| Condición | Paso | UTMOS (media ± std) | RTF (media ± std) |
|---|---:|---:|---:|
| VOC (GT Mel + HiFi-GAN) | - | 4,243 ± 0,217 | 0,0353 ± 0,0057 |
| latest.pt, MAT-2 | 60000 | 3,946 ± 0,272 | 0,0445 ± 0,0063 |
| latest.pt, MAT-4 | 60000 | 4,185 ± 0,231 | 0,0456 ± 0,0067 |
| latest.pt, MAT-10 | 60000 | 4,319 ± 0,134 | 0,0551 ± 0,0155 |
| best.pt, MAT-2 | 43010 | 3,705 ± 0,259 | 0,0398 ± 0,0060 |
| best.pt, MAT-4 | 43010 | 4,017 ± 0,282 | 0,0420 ± 0,0073 |
| best.pt, MAT-10 | 43010 | 4,207 ± 0,205 | 0,0524 ± 0,0122 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 69,3 MB, por lo que la huella en memoria es reducida y cabe en GPU consumer.
- GPU recomendadas: el entrenamiento se realizó en 2 NVIDIA T4; para inferencia basta una GPU consumer o incluso CPU.
- Cabe en GPU consumer: sí, por el tamaño reducido del checkpoint (69,3 MB) y el bajo coste del decodificador de flujo.
- Opciones de despliegue: inferencia mediante PyTorch con el script `infer.py` (`synthesize_text`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: RTF entre 0,0398 y 0,0551 según configuración (MAT-2, MAT-4, MAT-10), lo que implica síntesis más rápida que tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matcha-TTS (LJSpeech, Kakarot2812) | TTS flow matching | no disponible (checkpoint 69,3 MB) | no disponible | no disponible | Hugging Face |
| Matcha-TTS original (arXiv:2309.03199) | TTS flow matching | no disponible | no disponible | no disponible | Paper y código de referencia |
| HiFi-GAN LJ_V1 (vocoder) | Vocoder GAN | no disponible | no disponible | no disponible | Usado como vocoder en este modelo |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; los modelos comparables no están detallados en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés (LJSpeech); no soporta otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de validación comunitaria ni mantenimiento.
- Riesgo de alucinación en TTS: puede generar pronunciaciones incorrectas o artefactos en texto fuera del dominio de LJSpeech.
- El checkpoint es de solo inferencia; no se incluyen scripts de entrenamiento en la información disponible.
- La calidad depende del vocoder HiFi-GAN LJ_V1 preentrenado y de la configuración de pasos (MAT-2 reduce calidad frente a MAT-10).
- No es un modelo de lenguaje: no soporta razonamiento, código, tool calling ni agentes.
- El dataset LJSpeech tiene una única voz femenina; el modelo no cubre diversidad de hablantes.

## Enlaces

- Hugging Face: https://huggingface.co/Kakarot2812/matcha-tts-ljspeech
- Paper Matcha-TTS: https://arxiv.org/abs/2309.03199
- Dataset LJSpeech: https://huggingface.co/datasets/ljspeech
