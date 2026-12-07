# kumargulshan/wav2vec2-base-ls100-clean

## Resumen

wav2vec2-base-ls100-clean es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por kumargulshan en el marco de un proyecto académico del DS & AI Lab (noviembre de 2026). Se trata de un ajuste fino de facebook/wav2vec2-base (94,4 millones de parámetros) con una cabeza CTC a nivel de carácter, entrenado exclusivamente sobre las 100,6 horas de LibriSpeech train-clean-100. El modelo se publica como línea base de entrenamiento limpio dentro de un estudio más amplio sobre ASR robusto al ruido con marcado de errores a nivel de palabra.

Su relevancia es fundamentalmente metodológica: sirve como referencia de comparación frente a las variantes del mismo estudio entrenadas con aumento de datos y ruido (B460, B_noisy, B960_rev). No incorpora aumento de ruido en el entrenamiento, por lo que su degradación en condiciones adversas cuantifica el coste de no aplicar técnicas de robustez. Alcanza un WER del 5,85 % en LibriSpeech test-clean en decodificación greedy y del 3,69 % con un modelo de lenguaje de 4 gramos.

Arquitectónicamente es un transformer convolucional estándar de la familia wav2vec2, con salida CTC sobre un vocabulario de 32 símbolos (A–Z, apóstrofo y delimitador de palabra). El modelo está pensado para audio mono a 16 kHz y no genera puntuación ni mayúsculas/minúsculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (CNN feature encoder + transformer encoder + cabeza CTC) |
| Parametros totales | 94.396.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada; el modelo procesa segmentos de audio, no texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-base y conserva su arquitectura: un codificador convolucional de características (congelado durante el ajuste fino) seguido de un transformer encoder y una cabeza lineal CTC a nivel de carácter. El ajuste fino se realizó sobre LibriSpeech train-clean-100 (100,6 horas) durante 36.000 pasos (aproximadamente 59,5 épocas), con learning rate máximo de 5e-5, warm-up del 8 %, decaimiento lineal, semilla 42, AdamW (β 0,9/0,98, weight decay 0,005), recorte de gradiente 1,0 y precisión bf16. Los lotes se agruparon por duración con un máximo de 640 segundos de audio por lote.

Como regularización se aplicó enmascaramiento tipo SpecAugment (tiempo p=0,4 con span 10; características p=0,1 con span 64), LayerDrop 0,1 y congelación del codificador CNN. No se aplicó ningún tipo de aumento de datos: solo habla limpia. El checkpoint se seleccionó por el menor WER medio en dev-clean y dev-other (paso 34.000, WER de desarrollo del 22,08 %). El entrenamiento se ejecutó en una única NVIDIA L40S. La decodificación recomendada por el autor usa un KenLM de 4 gramos de LibriSpeech mediante pyctcdecode (alpha 0,8, beta 2,0, beam 50).

## Capacidades

- Reconocimiento de voz en inglés: transcripción de audio mono a 16 kHz a texto en mayúsculas con apóstrofo y delimitador de palabra.
- Decodificación CTC greedy o con modelo de lenguaje externo (KenLM de 4 gramos vía pyctcdecode).
- Salida a nivel de carácter con vocabulario de 32 símbolos idéntico al de facebook/wav2vec2-base-960h.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento (thinking), visión ni audio generativo.
- Capacidad multilingüe: no disponible; únicamente inglés.
- No genera puntuación ni distingue mayúsculas de minúsculas.

## Casos de uso

- Transcripción de audiolibros y narración limpia: el modelo está entrenado sobre LibriSpeech, voz de audiolibro en inglés, por lo que es adecuado para digitalizar contenido narrado con buena relación señal-ruido.
- Línea base en investigación sobre robustez ASR: sirve como referencia de comparación contra variantes con aumento de ruido del mismo estudio para medir la ganancia de las técnicas de robustez.
- Generación de transcripciones para corpus de evaluación: útil para producir transcripciones de referencia en inglés limpio dentro de pipelines de validación de otros sistemas ASR.
- Preprocesado de audio para búsqueda y indexación: transcripción de archivos de voz en inglés para alimentar índices de búsqueda textual en archivos y bibliotecas de audio.
- Prototipado rápido de ASR en local: con 94 millones de parámetros y 0,4 GB de repositorio, se puede desplegar en una GPU de consumo para pruebas de concepto.
- Evaluación comparativa de decodificadores: permite medir la diferencia entre decodificación greedy y decodificación con KenLM en un mismo conjunto de audio, útil para calibrar pipelines de decodificación.
- Detección de errores a nivel de palabra (contexto del estudio): integrado en el sistema de marcado de errores del proyecto, sirve para identificar palabras con baja confianza en transcripciones limpias.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Condicion | WER greedy (%) | WER + LM 4-gramos (%) |
|---|---|---|
| LibriSpeech test-clean | 5,85 | 3,69 |
| LibriSpeech test-other | 13,03 | 9,04 |
| Todas las condiciones con ruido (agregado) | – | 25,22 |
| Ruido blanco, 0–5 dB | 71,53 | 66,15 |
| Ruido rosa, 0–5 dB | 56,05 | 50,18 |
| Ruido marrón, 0–5 dB (tipo no visto) | 10,26 | 6,94 |
| Sonidos ESC-50, 0–5 dB (tipo no visto) | 38,29 | 32,58 |

La evaluación se realizó sobre 5.559 enunciados de test-clean y test-other bajo 17 condiciones (limpio, ruido blanco, rosa y marrón, y sonidos ambientales ESC-50 a 0, 5, 10, 15 y 20 dB SNR), con un total de 94.503 condiciones de enunciado y 182,7 horas de audio. El ruido se mezcló con semillas fijas por enunciado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4–1 GB en fp32 para los pesos; en la práctica, menos de 2 GB con overhead de activaciones para segmentos cortos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA L40S, pero la inferencia es viable en GPU mucho menores.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para audio de duración moderada.
- Opciones de despliegue: transformers (Wav2Vec2ForCTC), pipeline de automatic-speech-recognition; compatible con endpoints de Hugging Face (tag endpoints_compatible). No se documenta soporte específico para vLLM, llama.cpp ni Ollama, que no están orientados a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrenamiento | WER test-clean (greedy / LM) | Licencia |
|---|---|---|---|---|
| wav2vec2-base-ls100-clean (este) | 94,4 M | 100,6 h limpias | 5,85 / 3,69 | Apache-2.0 |
| wav2vec2-base-960h (Meta) | 94,4 M | 960 h limpias | no disponible en esta ficha | Apache-2.0 |
| wav2vec2-base-ls460-noise-aug (mismo autor) | 94,4 M | 464 h + ruido | no disponible en esta ficha | Apache-2.0 |
| wav2vec2-base-ls960-noise-robust (mismo autor) | 94,4 M | 960 h + ruido, reverberación, velocidad y teléfono | no disponible en esta ficha | Apache-2.0 |

Las variantes del mismo estudio (B460, B_noisy, B960_rev y B960_rev_s2) están publicadas por el mismo autor y constituyen la comparación natural; sus métricas no se incluyen en la información proporcionada para esta ficha.

## Limitaciones y advertencias

- Solo reconoce inglés de audiolibro (LibriSpeech); el habla conversacional, con acento marcado o en campo lejano no está evaluada.
- El ruido de la evaluación es sintético; no se evaluaron grabaciones con hablantes solapados.
- El ruido de banda ancha a SNR muy baja (≤ 0 dB) sigue siendo un caso difícil: WER del 71,53 % en ruido blanco a 0–5 dB en decodificación greedy.
- La salida no incluye puntuación ni distinción de mayúsculas y minúsculas.
- Riesgo de alucinación: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o fuera de dominio; no se documentan sesgos específicos más allá del dominio de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento (LibriSpeech, CC BY 4.0, y MUSAN) imponen sus propias condiciones de atribución.
- No es un modelo de propósito general: no admite texto, visión ni tool calling, por lo que no debe emplearse fuera de tareas ASR.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kumargulshan/wav2vec2-base-ls100-clean
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- Variante B960_rev (mejor modelo del estudio): https://huggingface.co/kumargulshan/wav2vec2-base-ls960-noise-robust
- Variante B960_rev_s2 (miembro del ensemble): https://huggingface.co/kumargulshan/wav2vec2-base-ls960-noise-robust-seed7
- Variante B460: https://huggingface.co/kumargulshan/wav2vec2-base-ls460-noise-aug
- Variante B_noisy: https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug
- Variante B2_lr1e-4: https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug-lr1e-4
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
