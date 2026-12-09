# coder543/ming-3.0-tts-tiny-glade

## Resumen

Ming 3.0 TTS Tiny for Glade es una conversión híbrida del modelo de síntesis de voz inclusionAI/Ming-3.0-tts-tiny, publicada por el usuario coder543. El resultado empaqueta un backbone de lenguaje de tipo mixture-of-experts (MoE) de 7.9B parámetros que se ejecuta mediante Swift MLX sobre la GPU de Apple Silicon, mientras que las etapas de agregación de audio, inferencia de flujo y el AudioVAE se ejecutan en Core AI sobre la Neural Engine. El checkpoint completo contiene 8.980.997.932 parámetros aprendidos antes de la cuantización, excluyendo buffers registrados y el codificador de hablante CAMP+ distribuido por separado.

El modelo resuelve la síntesis de voz multilingüe (chino, inglés, alemán, español, francés, coreano y japonés) con salida mono a 44,1 kHz, empaquetada para el stack nativo de Apple (macOS 27 e iOS 27). Su relevancia radica en que demuestra un pipeline TTS completo ejecutándose de forma local en hardware de consumo Apple, con un MacBook Air M3 de 16 GB como plataforma de calificación, sin dependencia de Python en la aplicación.

A pesar del calificativo "tiny" en el nombre, se trata de un modelo grande: la conversión está cualificada únicamente en un MacBook Air M3 de 16 GB, y el archivo de pesos de lenguaje mapeado ocupa 5,8 GB decimales. La licencia es MIT y el repositorio tiene un tamaño de 6,9 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas alternas Kimi Delta Attention (KDA) y multi-latent attention (MLA); backbone de lenguaje en MLX + gráficos Core AI para audio |
| Parámetros totales | 8.980.997.932 parámetros aprendidos antes de cuantización (backbone de lenguaje MoE de 7,9B) |
| Parámetros activos | 8 de 128 expertos enrutados por capa, más un experto compartido (no se indica el total de parámetros activos) |
| Longitud de contexto | 4.096 posiciones compartidas entre prompt y posiciones generadas |
| Tipos de cuantización | Expertos enrutados en affine 4-bit con grupos de 64; matrices aprendidas restantes en BF16; estado recurrente, pesos de router y parámetros de decay en FP32; audio en INT8 pesos / FP16 activaciones |
| Idiomas soportados | Chino, inglés, alemán, español, francés, coreano y japonés |
| Licencia | MIT |
| Formato de pesos | Pesos MLX memory-mapped (language/), grafos Core AI (audio/), pesos CAMP+ nativos MLX (speaker/) |

## Arquitectura y entrenamiento

El backbone de lenguaje consta de 24 capas que alternan tres capas Kimi Delta Attention (KDA) con una capa de multi-latent attention (MLA). La primera capa feed-forward es densa; las posteriores seleccionan 8 de 128 expertos enrutados y añaden un experto compartido. El vocabulario de salida no se incluye porque la síntesis consume los estados ocultos finales. No se aplica entrenamiento adicional en esta conversión: es una cuantización y reempaquetado del modelo base inclusionAI/Ming-3.0-tts-tiny.

El pipeline de audio se divide en grafos Core AI para flujo y agregación (INT8 pesos / FP16 activaciones), grafos AudioVAE de codificador/decodificador de referencia y recursos de reconstrucción en host. El codificador de hablante CAMP+ conserva los pesos originales y la descripción de red MLX nativa, con el filterbank Kaldi de origen y las convenciones de pooling de referencia completa. La generación usa el bucle old-shift original, que conserva el latente terminal y emite entre 13 y 250 latentes a 12,5 Hz. El muestreador emplea diez pasos EPSS Euler, guía `unconditional + 2 * (conditional - unconditional)`, sigma 0,25, temperatura 0 y sway -1; ruido y estado en FP32, con velocidad, guía e incrementos temporales reproduciendo los límites de redondeo BF16 originales.

## Capacidades

- Síntesis de voz multilingüe en siete idiomas: chino, inglés, alemán, español, francés, coreano y japonés.
- Salida de audio mono a 44,1 kHz.
- Presets integrados de chino e inglés que no requieren grabación de referencia.
- Habla con prompt ordinario que requiere audio de referencia y su transcripción correspondiente.
- Controles de solo hablante, diseño de voz e instrucciones de forma libre mediante los contratos de tarea upstream.
- Habla paralingüística y guiones multi-hablante ordenados con contratos de tarea separados.
- División de prosa completa en enunciados nativos completos preservando sus silencios.
- Entrega online que devuelve unidades completadas en orden de origen, sin streaming de tramas latentes inacabadas.
- Política por fases por defecto que libera los pesos de lenguaje antes del renderizado de onda; ejecución residente también disponible.
- Memory mapping de pesos para que el sistema operativo gestione páginas respaldadas por archivo.

## Casos de uso

- Síntesis de voz local en macOS: el bundle se descarga y ejecuta con el comando `glade tts`, generando un WAV a partir de texto plano con una voz preset como `US_James`, sin dependencia de Python en la aplicación.
- Lectura de documentos largos en inglés o chino: la división en enunciados nativos completos con ventana de 4.096 posiciones permite procesar prosa extensa agrupando cláusulas y reintentando intentos limitados como piezas más pequeñas.
- Audiolibros y contenido narrado: la salida a 44,1 kHz mono y la preservación de silencios entre enunciados son adecuadas para narración continua con calidad de audio final.
- Asistentes de voz en aplicaciones iOS 27: el producto opcional `GladeMingTiny` expone `MingTinyModelBundle` y `MingTinySynthesizer` con la interfaz de sesión TTS ordenada, integrable en apps nativas.
- Clonación y diseño de voz controlado: los contratos de tarea de solo hablante y diseño de voz permiten generar voces a partir de referencia con transcripción, útil para personalización de locuciones.
- Diálogos multi-hablante: los guiones multi-hablante ordenados permiten generar conversaciones con turnos de voz distintos en un mismo flujo.
- Prototipado de TTS en Apple Silicon: con un MacBook Air M3 de 16 GB como plataforma cualificada, sirve para evaluar pipelines TTS MoE locales antes de escalar a hardware mayor.

## Benchmarks y rendimiento

Rendimiento medido en MacBook Air M3, 16 GB, macOS 27.0.1, runtime Glade Release, voz `US_James`, semilla 1234, ejecución por fases. Texto de entrada: "Sunlight pours through the trees. A gentle breeze moves across the clearing. Welcome to Glade." Un calentamiento con el mismo texto precede a tres pasadas medidas; se excluyen la preparación inicial y la escritura del WAV.

| Pasada | Audio | Generación | RTFx |
|---|---:|---:|---:|
| 1 | 6,72 s | 14,895 s | 0,451× |
| 2 | 6,72 s | 18,717 s | 0,359× |
| 3 | 6,72 s | 13,535 s | 0,497× |
| Mediana | 6,72 s | 14,895 s | **0,451×** |

Una traza de hardware separada confirma prefill/decode de lenguaje en GPU y ejecución en ANE para las 840 llamadas de flujo, 83 de agregación y 22 del decodificador de onda. El archivo de lenguaje mapeado ocupa 5,8 GB decimales; MLX reporta picos de 5,9 GB activos y 0,9 GB en caché, muestreados de forma independiente.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el archivo de lenguaje mapeado ocupa 5,8 GB decimales; MLX reporta picos de 5,9 GB activos y 0,9 GB en caché (no sumables en un pico simultáneo medido).
- Plataforma cualificada: MacBook Air M3 de 16 GB con macOS 27.0.1.
- GPU/ANE: GPU de Apple Silicon para el backbone de lenguaje vía Swift MLX; Neural Engine para los grafos de audio vía Core AI.
- No cualificado: ejecución en iPhone y ajuste de memoria en dicho dispositivo no están verificados.
- Requisito de sistema: Core AI requiere macOS 27 o iOS 27.
- Opciones de despliegue: runtime Glade con el comando `glade tts`; producto opcional `GladeMingTiny` con `MingTinyModelBundle` y `MingTinySynthesizer`; ejecución por fases (por defecto) o residente.
- Latencia y throughput: RTFx mediano de 0,451× en M3 MacBook Air 16 GB (generación más lenta que tiempo real en esa plataforma).
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI para esta conversión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| Ming 3.0 TTS Tiny for Glade | 8,98B (MoE 7,9B backbone) | 4.096 posiciones | 7 idiomas | MIT | Apple Silicon (MLX + Core AI) |
| inclusionAI/Ming-3.0-tts-tiny (base) | MoE 7,9B backbone | 4.096 posiciones | 7 idiomas | no disponible en la información | no disponible en la información |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- El nombre "tiny" es engañoso: el checkpoint contiene 8.980.997.932 parámetros y el archivo de lenguaje mapeado ocupa 5,8 GB.
- Solo está cualificado en un MacBook Air M3 de 16 GB; la ejecución en iPhone y el ajuste de memoria en dicho dispositivo no están verificados.
- Requiere macOS 27 o iOS 27 por la dependencia de Core AI.
- Las diferencias de RMS de condición final retenidas son del 3,31–12,42% en los pasos y particiones de prefill examinados; el enrutamiento discreto de expertos puede amplificar pequeñas diferencias aritméticas. El RMS interno no es una puntuación de calidad perceptiva del habla.
- La entrega online no hace streaming de tramas latentes inacabadas; los intentos incompletos nunca se presentan como habla completada.
- El habla con prompt ordinario exige audio de referencia y su transcripción correspondiente; los presets integrados solo cubren chino e inglés.
- No se incluye ninguna grabación de voz en el repositorio.
- El memory mapping no elimina el working set del modelo de lenguaje.
- El proceso físico más el ledger de Neural Engine alcanza un pico de 1,4 GB, pero no cubre el requisito completo de memoria del modelo mapeado en GPU.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base inclusionAI/Ming-3.0-tts-tiny.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coder543/ming-3.0-tts-tiny-glade
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-tiny
