# groxaxo/chatterbox-multilingual-MLX-Q6-G64

## Resumen

Chatterbox Multilingual MLX Q6 G64 es una cuantización de 6 bits del modelo de síntesis de voz Chatterbox Multilingual V3, publicada por el usuario groxaxo. Se trata de un checkpoint empaquetado con el formato affine nativo de MLX (grupos de 64), pensado para ejecutarse en Apple Silicon mediante la librería mlx-audio. El modelo resuelve el problema de generar voz sintética multilingüe con clonación de voz a partir de un audio de referencia, y su relevancia reside en que reduce el peso del checkpoint original en FP32 (2.711 MB) a 718 MB, manteniendo una fidelidad alta respecto al original.

El modelo base es mlx-community/chatterbox-multilingual-v3, una arquitectura de síntesis de voz con decodificador HiFT V3 y un tokenizador S3Tokenizer separado. Cuenta con 677.696.431 parámetros totales y soporta 23 idiomas, entre ellos español, inglés, francés, alemán, chino, japonés, árabe o hindi. La licencia es MIT, lo que facilita su uso comercial, y el pipeline declarado es text-to-speech.

La ficha se centra en las características de esta cuantización concreta: 651 matrices principales en Q6, 37 matrices externas del S3Tokenizer cuantizadas en tiempo de carga mediante el script load_q6.py (688 matrices Q6 en ejecución) y 1.836 tensores no soportados que permanecen en FP32, incluidas las convoluciones. El autor publica mediciones de fidelidad frente a FP32 y Q8, así como advertencias sobre compatibilidad del decodificador V3 en distintas compilaciones de MLX-Audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chatterbox Multilingual V3 con decodificador HiFT V3 y tokenizador S3Tokenizer |
| Parametros totales | 677.696.431 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 6-bit con grupo 64 (Q6 G64); tensores no soportados en FP32 |
| Idiomas soportados | ar, da, de, el, en, es, fi, fr, he, hi, it, ja, ko, ms, nl, no, pl, pt, ru, sv, sw, tr, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx-audio |
| Tamano del checkpoint principal | 718,36 MB |
| Matrices cuantizadas | 651 principales + 37 externas en carga = 688 en ejecucion |
| Tensores sin cuantizar | 1.836 (incluidas convoluciones), en FP32 |
| S3Tokenizer | Descarga separada de 494,87 MB |
| Tamano del repo | 0,7 GB |
| Descargas | 68 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo es una adaptación del checkpoint mlx-community/chatterbox-multilingual-v3, que implementa la arquitectura Multilingual V3 de Chatterbox para síntesis de voz con clonación a partir de audio de referencia. La cuantización se realizó con la herramienta oMLX _quantize_chunked desde la fuente original en FP32, aplicando empaquetado affine nativo de 6 bits con grupos de 64, sin calibración por importancia ni el flujo de calibración de precisión mixta oQ de la familia LLM. El checkpoint principal contiene 651 matrices en Q6; el script load_q6.py incluido cuantiza además 37 matrices externas del S3Tokenizer en el momento de la carga, alcanzando 688 matrices Q6 en ejecución. Los 1.836 tensores no soportados, incluidas las convoluciones, se mantienen en FP32.

El autor advierte de una consideración de compatibilidad: en las compilaciones de MLX-Audio cuyo decodificador HiFT V3 aplica una pendiente negativa final de LeakyReLU de 0,1 antes de conv_post, la fuente oficial V3 usa 0,01 en esa posición. Las pendientes intermedias no cambian y no es necesario recuantizar el modelo, pero conviene verificar la implementación del runtime. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz multilingüe en 23 idiomas, incluido español, con un único checkpoint.
- Clonación de voz a partir de un audio de referencia autorizado que debe aportar el usuario; el modelo no incluye ninguna voz privada ni grabación concreta.
- Generación con decodificador nativo de 10 pasos.
- Ejecución nativa en Apple Silicon mediante MLX y la librería mlx-audio.
- Empaquetado de pesos en safetensors compatible con el cargador estándar de mlx-audio para el checkpoint principal, y con el cargador incluido para la configuración completa con S3Tokenizer.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Generación de audiolibros y narración multilingüe: el modelo permite sintetizar texto en español y otros 22 idiomas con una sola instalación, manteniendo una voz de referencia coherente a lo largo de capítulos largos mediante clonación.
- Doblaje y localización de contenidos: al soportar clonación de voz, se puede generar una versión en otro idioma conservando el timbre del hablante original, útil para vídeos, cursos y material formativo.
- Asistentes de voz en aplicaciones de escritorio para macOS: al ejecutarse sobre MLX en Apple Silicon con un checkpoint de 718 MB, encaja en flujos locales sin depender de servicios en la nube.
- Accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de apoyo a personas con discapacidad visual, con voces personalizadas a partir de una muestra del usuario.
- Prototipado de interfaces conversacionales: integración en entornos de desarrollo para probar respuestas habladas en distintos idiomas antes de pasar a un servicio de producción.
- Generación de avisos y mensajes automatizados: anuncios en transporte, comercio o atención telefónica donde se requiere una voz consistente y multilingüe con latencia moderada (mediana de generación en caliente de 5,839 segundos en las pruebas del autor).
- Investigación en evaluación de TTS: el paquete incluye scripts y mediciones derivadas que permiten reproducir comparativas de fidelidad entre FP32, Q8 y Q6 sin publicar audio privado.

## Benchmarks y rendimiento

El autor publica una comparación controlada frente a FP32 con 12 clips, semillas 42 y 123, seis frases en inglés y español:

| Metrica (media sobre 12 clips) | Q8 G64 | Q6 G64 |
|---|---:|---:|
| Similitud de hablante con decodificador controlado (coseno) | 0,999778 | 0,998462 |
| Error RMS log-mel controlado (dB) | 0,332138 | 1,000980 |
| Similitud de magnitud mel controlada (coseno) | 0,999722 | 0,997190 |
| Convergencia espectral controlada | 0,034758 | 0,111073 |
| Similitud de forma de onda alineada controlada (coseno) | 0,978470 | 0,878268 |
| Similitud de hablante en generación completa (coseno) | 0,954568 | 0,917357 |
| Ediciones de palabra ASR estricta en generación completa | 29/216 (13,43 %) | 43/216 (19,91 %) |
| Mediana de generación en caliente (segundos) | 5,569 | 5,839 |
| RSS máximo de todo el proceso (GiB) | 1,510 | 1,362 |

El propio autor señala que FP32 presenta 18/216 ediciones ASR en generación completa, que Q8 preserva mejor el decodificador original en este corpus, que se observaron omisiones de frases en algunas transcripciones ASR y un caso atípico de ritmo en Q6 de 400 tokens y 16 segundos. La similitud de coseno es un proxy de identidad mediante VoiceEncoder, no una medida MOS ni un porcentaje perceptivo, y el ASR estricto es imperfecto. Tres frases por idioma no bastan para establecer equivalencia ni una clasificación universal. Las mediciones de tiempo se realizaron con batería y actividad de escritorio, y una repetición de Q6 dio una mediana de 5,941 segundos. No se realizaron nuevas mediciones de MOS, tono ni consumo eléctrico en este seguimiento.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el checkpoint principal ocupa 718,36 MB; el S3Tokenizer añade 494,87 MB en disco; el RSS máximo medido del proceso completo fue de 1,362 GiB en Q6 y 1,510 GiB en Q8.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) por el uso de MLX; no se documenta soporte para GPU NVIDIA o AMD en esta cuantización.
- Cabe en equipos de consumo: sí, en cualquier Mac con Apple Silicon y al menos 2 GB de memoria disponible para el proceso.
- Opciones de despliegue: mlx-audio con el cargador estándar para el checkpoint principal o con load_q6.py para la configuración completa; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato MLX.
- Latencia y throughput: mediana de generación en caliente de 5,839 segundos en Q6 y 5,569 segundos en Q8 según el protocolo del autor, con la salvedad de las condiciones de medición descritas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| groxaxo/chatterbox-multilingual-MLX-Q6-G64 | 677.696.431 | no disponible | MIT | safetensors MLX Q6 G64 | 718,36 MB; 688 matrices Q6 en ejecucion |
| groxaxo/chatterbox-multilingual-MLX-Q8-G64 | 677.696.431 (mismo base) | no disponible | MIT | safetensors MLX Q8 G64 | 877,79 MB; mejor fidelidad al decodificador original |
| Checkpoint base en FP32 (mlx-community/chatterbox-multilingual-v3) | 677.696.431 | no disponible | MIT | safetensors MLX FP32 | 2.711,11 MB; referencia de calidad |
| groxaxo/Chatterbox-Multilingual-es-mx-latam-MLX-8bit | no disponible | no disponible | MIT (segun tag del autor) | safetensors MLX 8 bits | Variante LatAm con evaluaciones propias que no certifican este checkpoint |

No se dispone de datos de benchmarks comparativos con otros modelos TTS de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere audio de referencia autorizado por el usuario; el modelo no incluye ninguna voz concreta y su uso para suplantación de identidad sin consentimiento es responsabilidad del usuario.
- La fidelidad de Q6 es inferior a Q8 y a FP32 en todas las métricas controladas publicadas, con una caída notable en la similitud de forma de onda alineada (0,878 frente a 0,978 de Q8).
- Se observaron omisiones de frases en transcripciones ASR y un caso atípico de ritmo en Q6; conviene validar el audio generado en producción.
- La compatibilidad del decodificador HiFT V3 depende de la compilación de MLX-Audio: si aplica una pendiente LeakyReLU de 0,1 en lugar de 0,01 antes de conv_post, la salida puede degradarse.
- El cargador estándar de mlx-audio solo cuantiza el checkpoint principal; para la configuración completa con S3Tokenizer hay que usar load_q6.py.
- El S3Tokenizer se descarga por separado (494,87 MB) y no está incluido en el peso principal.
- Las mediciones publicadas cubren solo tres frases por idioma y dos semillas, por lo que no permiten establecer equivalencia ni una clasificación universal entre cuantizaciones.
- No se documentan sesgos lingüísticos ni demográficos específicos, ni tasas de alucinación, en la información disponible.
- La licencia MIT permite uso comercial, pero el modelo base y las dependencias de MLX-Audio deben verificarse por separado.
- El modelo está orientado a Apple Silicon; no se documenta funcionamiento en otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/groxaxo/chatterbox-multilingual-MLX-Q6-G64
- Modelo base: https://huggingface.co/mlx-community/chatterbox-multilingual-v3
- Cuantización Q8 del mismo autor: https://huggingface.co/groxaxo/chatterbox-multilingual-MLX-Q8-G64
- Variante LatAm Q8: https://huggingface.co/groxaxo/Chatterbox-Multilingual-es-mx-latam-MLX-8bit
- Evaluación de fidelidad (protocolo): evaluation/fidelity-2026-10-10/README.md
- CSV por clip: evaluation/fidelity-2026-10-10/data/per-clip.csv
- Transcripciones: evaluation/fidelity-2026-10-10/data/transcripts.json
- Figuras en PDF: evaluation/fidelity-2026-10-10/figures/all-figures.pdf
- Manifiesto: evaluation/fidelity-2026-10-10/MANIFEST.sha256
- Validación científica: evaluation/fidelity-2026-10-10/data/validation.json
- Límites de validación: evaluation/fidelity-2026-10-10/docs/VALIDATION.md
- Registro de evidencias: evaluation/fidelity-2026-10-10/docs/EVIDENCE.md
- Repositorio de experimentos: https://github.com/groxaxo/experimentos/tree/bb217a2779e39b1d583df286e1c00bac4092df46/chatterbox-multilingual/fidelity-2026-10-10
- Experimento oMLX Q6/Q8: experiments/omlx-q6-q8-2026-10-09/README.md
- Informe de rendimiento, WER y consumo: experiments/omlx-q6-q8-2026-10-09/docs/performance/REPORT.md
- Informe de naturalidad y prosodia: experiments/omlx-q6-q8-2026-10-09/docs/naturalness/REPORT.md
- PDF de naturalidad: experiments/omlx-q6-q8-2026-10-09/docs/naturalness/chatterbox-naturalidad.pdf
- CSV de métricas de naturalidad: experiments/omlx-q6-q8-2026-10-09/docs/naturalness/metrics.csv
- Evaluación Turbo de referencia: https://huggingface.co/groxaxo/Chatterbox-Turbo-MLX-oQ6-G64/tree/7a7622c467c1d8aafb05fb93af739f84804c2093/evaluation
