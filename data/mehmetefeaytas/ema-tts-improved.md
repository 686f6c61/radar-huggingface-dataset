# mehmetefeaytas/ema-tts-improved

## Resumen

EMA-TTS Improved es un modelo de síntesis de voz (text-to-speech) en turco, especializado en el dominio bancario y de atención al cliente. Lo desarrolla el usuario de Hugging Face mehmetefeaytas como un ajuste fino (fine-tuning) del modelo base canberkkkkkk/ema-tts, del que hereda la arquitectura de flow-matching con un decodificador acústico basado en diffusion transformer. El modelo resuelve un problema concreto: la pronunciación correcta de cifras, importes, fechas y terminología financiera en turco dentro de locuciones de banca telefónica.

El modelo cuenta con 63,5 millones de parámetros y un repositorio de 0,8 GB, lo que lo sitúa en la categoría de modelos TTS ligeros. Se entrenó sobre el corpus Antalia Voice Corpus (5.008 horas, un único hablante) y emplea el AudioVAE2 de OpenBMB/VoxCPM2 como espacio latente de audio. La salida es audio WAV mono a 48 kHz.

Su relevancia actual radica en que es un ejemplo de adaptación de dominio sobre un TTS open source con licencia Apache-2.0, con documentación de entrenamiento reproducible (resumen JSON, valores de pérdida y hashes SHA-256 de los pesos) y una evaluación de regresión basada en WER con Whisper en turco. No obstante, el propio autor advierte de que no se trata de un modelo listo para producción sin una validación adicional a mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching con diffusion transformer (decodificador acústico); text encoder, duration predictor, aligner y AudioVAE2 congelados |
| Parametros totales | 63.535.433 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa el texto de entrada como una sola pieza en la inferencia por defecto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 (pesos y código); el corpus de entrenamiento es CC-BY-4.0 y su atribución debe conservarse |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un TTS de dos etapas: un front-end de texto (text encoder, duration predictor y aligner) que permanece congelado y un decodificador acústico condicional de flow-matching que se actualiza durante el ajuste fino. El audio se genera en el espacio latente del AudioVAE2 de OpenBMB/VoxCPM2, que también está congelado, y se decodifica a 48 kHz. La innovación principal del ajuste no está en la arquitectura sino en la estrategia de adaptación: se entrenaron solo los pesos del solver acústico con AdamW (2 épocas, lr=1e-5, weight decay 0.01, acumulación de gradiente 8, clipping 1.0, semilla 20260925) y se monitorizaron los pesos publicados con EMA (decay=0.999).

Los datos provienen del Antalia Voice Corpus (5.008 horas, un solo hablante, CC-BY-4.0). Se usaron todos los registros (1.073) para preservar la calidad del turco general, pero se sobremuestrearon seis veces los 33 registros de los subconjuntos bancarios `numeric-01` (saldos, créditos, tarjetas) y `phonetic-04` (llamada de banca telefónica), hasta 1.185 ejemplos ponderados y 298 actualizaciones del optimizador. La pérdida de flow pasó de 1,6068 en la primera época a 1,4661 en la segunda.

El detalle técnico más relevante es que la adaptación completa degradaba los finales de frase en las pruebas de escucha y reconocimiento, por lo que el checkpoint publicado es una interpolación que suma el 25 % de la diferencia de adaptación a los pesos base. El autor documenta la comparación de WER con Whisper en turco sobre cuatro frases fijas de banca: adaptación completa con segmentación intra-día 0,5516; pesos originales con inferencia oficial 0,3736; interpolación al 25 % con inferencia oficial 0,3543.

## Capacidades

- Síntesis de voz en turco a partir de texto, con salida WAV mono a 48 kHz.
- Pronunciación cuidada de cifras, importes en liras turcas, fechas y términos bancarios (saldo, crédito, tarjeta, transferencia).
- Control de semilla para reproducibilidad (`model.say(text, seed=42)`).
- Perfil de inferencia por defecto optimizado: 48 pasos midpoint, `length_scale=1.06`, mínimo de 3 fotogramas latentes por palabra y 6 fotogramas de cola tras la última palabra real.
- Post-proceso de audio integrado: suavizado ligero en la banda 5,5–8,5 kHz (se conserva el 70 % de la señal original), normalización a −1 dBFS de pico y 120 ms de silencio en ambos extremos para evitar recortes en reproductores.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de síntesis de voz.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Prototipos de asistente bancario telefónico: el modelo genera locuciones con importes y condiciones de productos (por ejemplo, «Kredi başvurunuz onaylandı. Aylık ödeme tutarınız sekiz bin yedi yüz elli Türk lirasıdır.») con una prosodia adaptada al dominio financiero.
- Avisos de seguridad de tarjeta: frases como la del bloqueo temporal por seguridad y la reactivación desde banca móvil están entre las validadas por el autor, lo que lo hace adecuado para mensajes automatizados de notificación.
- Confirmación de transferencias: la locución de transferencia completada con el importe y el destinatario se resolvió de forma completa en las pruebas, útil para sistemas de confirmación por voz.
- Accesibilidad: lectura en voz alta de extractos, saldos y movimientos para usuarios con discapacidad visual, aprovechando la salida a 48 kHz y el post-proceso pensado para reproducción en dispositivos.
- Generación de datos sintéticos de atención al cliente: creación de diálogos de banca para entrenar o evaluar sistemas de reconocimiento de voz y NLU en turco, con la advertencia de que el audio es sintético.
- Investigación en adaptación de dominio TTS: el repositorio incluye `training_summary.json` y `train_banking.py`, lo que permite reproducir el ajuste y estudiar el efecto de la interpolación de checkpoints y del sobremuestreo de subconjuntos.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a un TTS). La única evaluación disponible es una prueba de regresión de WER/CER con transcripción Whisper en turco sobre cuatro frases fijas de banca:

| Configuracion | WER medio |
|---|---|
| Adaptacion completa + segmentacion intra-dia | 0,5516 |
| Pesos originales + inferencia oficial | 0,3736 |
| Interpolacion al 25 % + inferencia oficial (publicado) | 0,3543 |

El autor indica explícitamente que este conjunto de cuatro frases no constituye una afirmación de calidad generalizable y que no se ha realizado evaluación MOS ni evaluación humana a gran escala.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 63,5 millones de parámetros y pesos safetensors de 0,8 GB, la inferencia en fp32 requiere del orden de 1–2 GB de VRAM, aunque el consumo real del pipeline (AudioVAE2 y decodificador) no está cuantificado en la información disponible.
- GPU recomendadas: no disponible. El código de ejemplo selecciona `cuda` si está disponible y cae a CPU en caso contrario.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no hay cifras publicadas de VRAM ni de latencia por GPU concreta.
- Opciones de despliegue: el repositorio incluye su propio pipeline (`inference.py`, clase `EmaTTS`) con `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. Los ejemplos publicados tienen duraciones de 5,16 s, 6,16 s, 7,16 s y 6,08 s de audio, pero sin tiempos de generación asociados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| EMA-TTS Improved (este) | 63,5 M | no disponible | tr | Apache-2.0 | Ajuste de dominio bancario sobre EMA-TTS; WER de regresión 0,3543 |
| canberkkkkkk/ema-tts (base) | no disponible | no disponible | tr | Apache-2.0 | Modelo original sin adaptación; WER de regresión 0,3736 con la misma prueba |
| OpenBMB/VoxCPM2 (AudioVAE2) | no disponible | no disponible | no disponible | no disponible | Solo se usa su AudioVAE2 como espacio latente; no es un TTS comparable directamente |

No se dispone de datos de otros TTS en turco en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo solo habla turco; no hay soporte multilingüe.
- Riesgo de degradación en finales de frase: la adaptación completa los rompía y por eso se publicó una interpolación al 25 %, lo que indica fragilidad en los límites de oración.
- La evaluación se limita a cuatro frases fijas con WER de Whisper; no hay MOS ni evaluación humana amplia, y el propio autor pide validar con un conjunto independiente mayor antes de usar en producción.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o ininteligible de cifras, IBAN y formatos bancarios no vistos; el autor recomienda verificar específicamente textos, números y formatos de IBAN de cada entidad.
- Uso prohibido por el autor: suplantación de identidad, fraude, ingeniería social, clonación de voz sin permiso y confirmación de operaciones financieras reales. El audio debe declararse siempre como sintético.
- La licencia Apache-2.0 cubre el código y los pesos derivados, pero el corpus Antalia Voice Corpus es CC-BY-4.0 y su atribución debe conservarse en cualquier distribución del modelo o de derivados.
- El modelo se publica con `inference: false` en la model card y solo 45 descargas, por lo que no hay evidencia de uso en producción ni de robustez fuera del dominio bancario.
- No hay información sobre cuantizaciones, por lo que el despliegue en entornos con poca memoria no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mehmetefeaytas/ema-tts-improved
- Modelo base EMA-TTS: https://huggingface.co/canberkkkkkk/ema-tts
- AudioVAE2 de OpenBMB/VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Dataset Antalia Voice Corpus: https://huggingface.co/datasets/cloud0day3/antalia-voice-corpus
