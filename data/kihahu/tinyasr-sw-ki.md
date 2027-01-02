# kihahu/tinyasr-sw-ki

## Resumen

TinyASR `sw-ki` es un modelo de reconocimiento automático del habla (ASR) en streaming, cuantizado a 4 bits, desarrollado por el usuario kihahu sobre el modelo base TelegramMessenger/TinyASR. Está especializado en dos lenguas de África oriental: kiswahili (`sw`) y gĩkũyũ/kikuyu (`ki`), e incluye ortografía nativa kikuyu con vocabulario SentencePiece BPE separado para cada idioma (2.080 piezas en total, 324 de ellas con diacríticos kikuyu).

El modelo combina un codificador causal de streaming Zapformer v10 con un decodificador Token-and-Duration Transducer (TDT), con 64.40M de parámetros en tiempo de ejecución, procesamiento en fragmentos de 320 ms y cuantización INT4 con quantización-aware training (QAT). Su peso es de solo 35,07 MiB, lo que lo hace apto para ejecución 100% offline en CPU, dispositivos móviles y navegador mediante WebAssembly sin dependencias externas.

Su relevancia actual radica en que ofrece ASR de calidad razonable para lenguas escasamente representadas en modelos comerciales, con licencia Apache-2.0 y entrenado exclusivamente con datos públicos permisivos (CC0-1.0 y CC-BY-4.0, 272,15 horas balanceadas al 50% entre `sw` y `ki`), lo que facilita su adopción en producción sin restricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer v10 causal (encoder de streaming) + Token-and-Duration Transducer (TDT) |
| Parametros totales | 64.40M en runtime (INT4 QAT); 245.7 MiB en float32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Procesamiento por fragmentos de 320 ms en modo streaming; ventana completa en `full_context` |
| Tipos de cuantizacion | INT4 QAT (formato TZF7, 35,07 MiB); float32 (245,7 MiB) |
| Idiomas soportados | `sw` (kiswahili) y `ki` (kikuyu/gĩkũyũ) |
| Licencia | Apache-2.0 |
| Formato de pesos | TZF7 (runtime `tinyasr`); float32 soup como referencia |

## Arquitectura y entrenamiento

El modelo emplea un codificador causal de streaming Zapformer v10 seguido de un decodificador Token-and-Duration Transducer (TDT). La arquitectura TDT predice simultáneamente tokens y duraciones, lo que permite emitir transcripciones incrementales durante el streaming sin necesidad de re-procesar audio previo. El procesamiento se realiza en fragmentos de 320 ms, con detección de actividad de voz (Silero VAD) en las evaluaciones reportadas.

El entrenamiento se llevó a cabo sobre 272,15 horas de audio en `sw` y `ki` (50% cada uno), procedentes exclusivamente de corpus públicos permisivos (CC0-1.0 y CC-BY-4.0): `fsicoli/common_voice_17_0`, `google/fleurs`, `Tonykip/kenyan-swahili-asr-clean`, `MCAA1-MSU/anv_data_ke` y `Professor/kikuyu-speech-data`. No se utilizaron datos `CC-BY-SA`, `CC-BY-NC`, `ND` ni pseudo-etiquetas de profesores cerrados. El modelo se cuantizó a INT4 mediante QAT (quantization-aware training), reduciendo el tamaño de 245,7 MiB (float32) a 35,07 MiB sin degradación estadísticamente significativa de WER según las comparaciones reportadas. El tokenizador utiliza bloques SentencePiece BPE separados de 1.024 piezas para cada idioma, con 324 piezas de diacríticos kikuyu (`ĩ`, `ũ`, `Ĩ`, `Ũ`) y 0 `<unk>` en dev.

## Capacidades

- Reconocimiento automático del habla en kiswahili (`sw`) y kikuyu (`ki`) con ortografía nativa, preservando diacríticos kikuyu.
- Streaming en tiempo real: modo `live_session` con fragmentos de 320 ms y `beam=1`.
- Modo `full_context` con decodificación por haz (`beam=4`) para transcripción de mayor precisión.
- Despliegue offline sin dependencias: runtime en Rust, API C, móvil y WebAssembly en navegador.
- Ejecución en CPU con velocidades de 55–77× tiempo real en `full_context` y 4,2–8,3× en `live_session`.
- No se reportan capacidades de tool calling, agentes, visión, audio más allá de ASR ni razonamiento multietapa; el modelo es específicamente un ASR.

## Casos de uso

- Transcripción de voz en aplicaciones móviles offline en África oriental: el modelo de 35 MiB se integra en apps móviles mediante el runtime Rust/C API y transcribe kiswahili o kikuyu sin conexión a internet, gracias a su tamaño reducido y procesamiento por fragmentos de 320 ms.
- Subtitulado en directo en navegador: el modo WebAssembly (demo `kihahu.github.io/tinyasr-sw-ki/`) permite transcripción en vivo en el navegador sin subir audio a servidores, útil en contextos de privacidad o conectividad limitada.
- Atención al cliente en kiswahili: con 55–77× tiempo real en CPU, se pueden procesar grandes volúmenes de llamadas grabadas para transcripción batch y análisis posterior en centros de contacto de la región.
- Documentación de lenguas minoritarias: el soporte nativo de diacríticos kikuyu (DiacF1 de 78,87–82,69% en los conjuntos de prueba) permite crear corpus escritos y herramientas de preservación lingüística para gĩkũyũ.
- Sistemas de voz para entornos con poca conectividad: al ejecutarse en CPU con 159–236 MiB de RSS pico, puede desplegarse en dispositivos de bajo consumo (Raspberry Pi, móviles de gama media) para dictado o comandos de voz en `sw`/`ki`.
- Integración en pipelines de investigación ASR: la licencia Apache-2.0 y los datos de entrenamiento permisivos permiten reentrenar o afinar el modelo para otras lenguas africanas sin restricciones legales, usando los resultados publicados en `eval_results/` como referencia.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) con el motor Rust `tinyasr` compilado, Silero VAD (`chunk_ms=320`) y métricas normalizadas (Unicode NFC, minúsculas, puntuación normalizada):

| Conjunto de prueba | Idioma | Clips | INT4 full-context (beam=4) WER / CER | INT4 live 320 ms (beam=1) WER / CER | Float32 soup (beam=4) WER / CER | INT4 − Soup WER (IC 95%, p) | Velocidad CPU (b=4 / live) | RSS pico (b=4) |
|---|---|---:|---|---|---|---|---|---|
| `fleurs_sw_ke_test` | sw | 487 | 17,82% / 7,07% | 18,94% / 7,43% | 17,88% / 6,85% | −0,06 ([−0,46, +0,34], p=0,85) | 58,7× / 4,2× RT | 228,6 MiB |
| `cv17_sw_test` | sw | 12.253 | 18,68% / 7,49% | 20,55% / 8,26% | 18,67% / 7,40% | +0,01 ([−0,11, +0,14], p=0,88) | 55,7× / 6,1× RT | 161,1 MiB |
| `anv_ke_ki_test` (38 hablantes no vistos) | ki | 4.360 | 20,49% / 4,85% (DiacF1 78,87%) | 21,73% / 5,28% (DiacF1 77,77%) | 20,36% / 4,80% (DiacF1 79,06%) | +0,13 ([−0,02, +0,30], p=0,10) | 55,2× / 5,4× RT | 209,3 MiB |
| `gate1a_ki_200` | ki | 200 | 16,23% / 3,22% (DiacF1 82,69%) | 17,07% / 3,41% (DiacF1 82,20%) | 16,19% / 3,10% (DiacF1 82,64%) | +0,04 ([−0,48, +0,58], p=0,95) | 77,5× / 8,3× RT | 228,4 MiB |

El autor reporta que la cuantización INT4 QAT no produce degradación estadísticamente significativa de WER en ninguno de los cuatro conjuntos frente al modelo float32 (245,7 MiB), logrando una reducción de tamaño de 7×. Las métricas de WER/CER sin normalizar (mayúsculas y puntuación) están publicadas en `eval_results/sw_ki_tinyasr_benchmark.json`. No se han publicado resultados de benchmarks de otros modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 159–236 MiB de RSS pico en modo `full_context` (beam=4); el modelo INT4 ocupa 35,07 MiB en disco.
- GPU recomendadas: no son necesarias; el autor reporta ejecución en CPU (ARM64) con 4–8 hilos. Para despliegue en GPU no hay datos disponibles.
- Cabe en cualquier GPU de consumo e incluso en CPU de bajo consumo y dispositivos móviles; también en Raspberry Pi y navegador vía WebAssembly.
- Opciones de despliegue: runtime `tinyasr` (Rust, API C, móvil, WebAssembly); no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es ASR con formato TZF7, no compatible por defecto con esos motores).
- Latencia y throughput: 55–77× tiempo real en `full_context` (beam=4) y 4,2–8,3× en `live_session` (beam=1, fragmentos de 320 ms) sobre CPU; las cifras para conjuntos ≥400 clips reflejan 4 hilos y 4 shards en paralelo, y `gate1a_ki_200` refleja 8 hilos en un solo proceso.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos alternativos de ASR para `sw`/`ki` en la información proporcionada; se indica "no disponible". A modo de referencia estructural, este modelo se distingue por su tamaño (35,07 MiB INT4), su licencia Apache-2.0 y su soporte nativo de kikuyu, pero no se han publicado comparaciones cuantitativas con otros modelos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento se basa en corpus públicos (Common Voice, FLEURS, ANV Kenya, entre otros), cuya composición demográfica y dialectal puede no representar toda la variación de `sw` y `ki`.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con hablantes fuera de dominio; el WER de ~16–21% en los conjuntos reportados implica un margen de error apreciable en producción.
- Limitaciones de idioma: solo soporta `sw` y `ki`; no hay datos de rendimiento en otros idiomas. El vocabulario SentencePiece es específico de estos dos idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial; los datos de entrenamiento son CC0-1.0 y CC-BY-4.0, pero el autor no documenta si se cumplen los requisitos de atribución de CC-BY en derivados.
- Caveats para producción: los benchmarks son declarados por el autor y marcados como no verificados; el formato TZF7 y la librería `tinyasr` son específicos y no estándar, lo que puede dificultar la integración con herramientas ASR convencionales. El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción externa.

## Enlaces

- Hugging Face: https://huggingface.co/kihahu/tinyasr-sw-ki
- Studio WebAssembly offline: https://kihahu.github.io/tinyasr-sw-ki/
- Repositorio runtime `tinyasr`: https://github.com/dkaraush/tinyasr
- Resultados de evaluación: `eval_results/sw_ki_tinyasr_benchmark.json` (en el repositorio de Hugging Face)
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Conjuntos de datos: `fsicoli/common_voice_17_0`, `google/fleurs`, `Tonykip/kenyan-swahili-asr-clean`, `MCAA1-MSU/anv_data_ke`, `Professor/kikuyu-speech-data`
