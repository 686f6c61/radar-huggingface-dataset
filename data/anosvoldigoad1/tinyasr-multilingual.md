# AnosVoldigoad1/TinyASR-Multilingual

## Resumen

TinyASR-Multilingual es un repositorio multimodal de reconocimiento automático del habla (ASR) publicado por el usuario AnosVoldigoad1 en Hugging Face bajo licencia Apache 2.0. No se trata de un único modelo de pesos neuronales, sino de un "hub" autohospedado que reúne 38 paquetes acústicos TinyASR en formato TZF7 int4, junto con utilidades complementarias: un detector de actividad de voz (Silero VAD v5), un detector automático de idioma hablado (TinyLID), un modelo de puntuación y párrafos (TinyPAR) y un modelo de lenguaje KenLM bilingüe persa/inglés de 140 millones de palabras. El conjunto de paquetes cubre más de una veintena de códigos de idioma, entre ellos inglés, persa, árabe, ruso, español, francés, alemán, chino, japonés, coreano y turco.

El problema que resuelve es el de ofrecer un pipeline ASR completo que funcione en CPU en tiempo real y sin conexión, con un tamaño por modelo acústico de entre 28 y 37 MiB. Esto lo hace adecuado para aplicaciones de escritorio, edge y entornos con requisitos de privacidad estrictos, donde no es viable ni deseable depender de APIs en la nube. Los formatos y herramientas están orientados a integración directa en aplicaciones que descargan los paquetes bajo demanda mediante el `manifest.json` incluido en el repositorio.

Su relevancia actual radica en la combinación de licencia permisiva (Apache 2.0), despliegue 100 % local, huella reducida y un esquema de decodificación con shallow fusion sobre KenLM que reduce el WER. El repositorio ocupa 1,5 GB en total y no presenta descargas ni "likes" en el momento de redactar esta ficha, lo que indica una publicación reciente o de alcance limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ASR acústico TinyASR (modelos TZF7 int4) con VAD (Silero VAD v5), detección de idioma (TinyLID), puntuación (TinyPAR TPAR4) y decodificación beam con shallow fusion sobre KenLM 4-gram |
| Parametros totales | No disponible (el repositorio distribuye paquetes acústicos de 28-37 MiB, sin detallar parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Acústico: TZF7 int4; KenLM: cuantización de pesos `-q 8 -b 8` con poda `--prune 0 1 2 2` |
| Idiomas soportados | Multilingüe; códigos declarados: en, fa, ar, ru, es, fr, de, zh, ja, ko, tr. Los paquetes cubren además uk, it, pt, az, hi, mr, ur, id, ms, nl, sv, no, da, is, af, pl, cs, sk (lista parcial en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf.gz` (paquetes acústicos TZF7), `.onnx.gz` (VAD), `.bin.gz` (TinyLID), `.tpar.gz` (puntuación), `.bin` (KenLM) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de los modelos acústicos TinyASR más allá de su formato TZF7 en int4 y su capacidad de ejecución en CPU en tiempo real. El pipeline se organiza en tres componentes encadenados: primero, Silero VAD v5 detecta segmentos de voz; después, TinyLID identifica el idioma hablado y selecciona el paquete acústico adecuado; finalmente, un decodificador beam (`beam = 8`) aplica shallow fusion con un modelo KenLM de 4-gramas y un ajuste de OOV (`OOV-Clamp = -8.5`), con normalización de caracteres persas (`ي/ى→ی` y `ك→ک`). TinyPAR añade puntuación y separación en párrafos sobre la transcripción.

El KenLM bilingüe persa/inglés se entrenó con 140 millones de palabras curadas: 65 millones procedentes de Wikipedia, 55 millones de conversación y web y 20 millones de prosa técnica y de programación. La model card no aporta datos sobre el conjunto de entrenamiento de los modelos acústicos, número de horas de audio, composición del dataset, ni si se emplearon técnicas como RLHF o DPO, que en un pipeline ASR no resultan habituales.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre archivos o flujos de audio en más de veinte idiomas.
- Detección automática de voz mediante Silero VAD v5, que segmenta el audio para evitar transcripciones de silencio o ruido.
- Detección automática del idioma hablado mediante TinyLID (modelo de 3,70 MiB).
- Reconstrucción de puntuación y párrafos mediante TinyPAR (TPAR4, 0,68 MiB).
- Decodificación beam con shallow fusion sobre KenLM, con normalización de caracteres para escritura persa y árabe.
- Ejecución completamente offline y en CPU, sin llamadas a servicios externos.
- Descarga selectiva de paquetes bajo demanda a través del `manifest.json`.
- Soporte de idiomas de escritura derecha a izquierda, como árabe y persa, según se indica en la model card.

## Casos de uso

- Aplicaciones de escritorio con transcripción local: integrar el paquete `en-es-it-pt` en una aplicación de notas de voz que descargue el paquete bajo demanda usando el `manifest.json`, evitando salida de datos a la nube.
- Subtitulado de video en tiempo real: usar VAD + TinyLID + paquete acústico para transcribir y puntuar mediante TinyPAR, con aplicación posterior de marcas de tiempo.
- Asistentes de voz en edge: un asistente doméstico en un dispositivo con CPU integrada puede transcribir comandos en varios idiomas sin acceso a internet y con latencia controlada al ejecutar modelos de ~30 MiB.
- Transcripción de audio médico o legal con requisitos de privacidad: el procesado 100 % local y la ejecución en CPU permiten despliegue en máquinas aisladas sin GPU.
- Pipeline multilingüe en herramientas de accesibilidad: conversión de audio a texto localizado con detección automática de idioma, útil para actas, entrevistas y clases grabadas.
- Evaluación e integración mediante shallow fusion: equipos que despliegan un ASR con KenLM propio (p. ej. en persa/inglés) pueden sustituir el KenLM incluido por un modelo de dominio doméstico y medir la mejora en WER.
- Integración en entornos CI o aplicaciones de terceros: los paquetes de ~30 MiB y la licencia Apache 2.0 permiten empaquetarlos en distribuidores, suites de transcripción o sistemas de captura de notas sin coste de licencia.

## Benchmarks y rendimiento

| Benchmark | WER | CER | Notas |
|---|---:|---:|---|
| FA30 (Persa limpio) | 8,64 % | 1,81 % | `en-fa.tzf` + `bilingual_fa_en_4gram.bin` (`alpha=0.12`, `beta=0.80`) |
| Noisy15 (12 dB SNR) | 9,80 % | 2,66 % | Shallow fusion robusto a ruido |
| EN30 (inglés) | 8,21 % | 3,89 % | `alpha=0.20`, `beta=1.50` |
| Inglés por defecto (`en-ru-uk`) | 7,80 % | 3,40 % | Benchmark oficial FLEURS |

## Requisitos de hardware

- Inferencia en CPU: los paquetes acústicos TZF7 int4 están diseñados para ejecución en CPU en tiempo real; no requieren GPU.
- Memoria: cada paquete acústico ocupa entre 28 y 37 MiB; el conjunto completo del repositorio suma 1,5 GB. Silero VAD ocupa 1,85 MiB, TinyLID 3,70 MiB, TinyPAR 0,68 MiB y el KenLM bilingüe 136,77 MiB.
- GPU: no disponible o no necesaria; no se indica compatibilidad con GPU ni modelos recomendados.
- Despliegue: no se indica soporte para vLLM, llama.cpp, Ollama o TGI; el formato TZF7 es propio de TinyASR y la integración se realiza mediante el cliente TinyASR y el `manifest.json`.
- Latencia y throughput: la model card solo indica "CPU real-time" para los paquetes; no se aportan cifras concretas de latencia ni de velocidad de procesamiento.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros sistemas ASR (como Whisper, wav2vec 2.0 o NeMo) ni datos que permitan establecer una tabla comparativa fiable. Los únicos datos cuantitativos disponibles son los benchmarks internos recogidos en la sección anterior.

## Limitaciones y advertencias

- La model card lista 10 idiomas en el campo `language` (en, fa, ar, ru, es, fr, de, zh, ja, ko, tr), pero el texto indica 38 paquetes con cobertura adicional; la lista completa de idiomas y paquetes no está íntegramente detallada en la información disponible.
- No se describen los datos de entrenamiento de los modelos acústicos (horas, procedencia, sesgos), por lo que no es posible evaluar sesgos ni calidad fuera de los benchmarks indicados.
- El repositorio registra 0 descargas y 0 "likes", y fue creado el 31 de diciembre de 2026; se trata de un artefacto muy reciente y fuera de una distribución ampliamente validada.
- La ejecución del pipeline depende del cliente TinyASR y de los formatos propios (.tzf, .tpar), lo que limita la portabilidad frente a formatos estándar como GGUF o ONNX.
- Los paquetes están comprimidos en `.gz` y la descarga selectiva exige implementar la lógica del `manifest.json`.
- La licencia Apache 2.0 permite uso comercial y modificación, siempre que se conserven los avisos de copyright y la licencia.
- En entornos ruidosos el rendimiento cae ligeramente (9,80 % de WER en Noisy15 frente a 8,64 % en FA30); no hay datos para condiciones peores de SNR.
- No se aportan garantías sobre calibración de tiempos, calidad en audio largo ni comportamiento ante cambios de idioma dentro de una misma grabación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnosVoldigoad1/TinyASR-Multilingual
- Paquetes acústicos: https://huggingface.co/AnosVoldigoad1/TinyASR-Multilingual/tree/main/models
- KenLM bilingüe persa/inglés: https://huggingface.co/AnosVoldigoad1/TinyASR-Multilingual/tree/main/kenlm
- Manifest: https://huggingface.co/AnosVoldigoad1/TinyASR-Multilingual/resolve/main/manifest.json
- Silero VAD: https://huggingface.co/AnosVoldigoad1/TinyASR-Multilingual/resolve/main/models/silero_vad.onnx.gz
- TinyLID: https://huggingface.co/AnosVoldigoad1/TinyASR-Multilingual/resolve/main/models/tinylid.bin.gz
- TinyPAR: https://huggingface.co/AnosVoldigoad1/TinyASR-Multilingual/resolve/main/models/tinypar.tpar.gz
- Pakete `en-ru-uk`: https://huggingface.co/AnosVoldigoad1/TinyASR-Multilingual/resolve/main/models/en-ru-uk.tzf.gz
- Pakete `en-fa`: https://huggingface.co/AnosVoldigoad1/TinyASR-Multilingual/resolve/main/models/en-fa.tzf.gz
- Pakete `fa`: https://huggingface.co/AnosVoldigoad1/TinyASR-Multilingual/resolve/main/models/fa.tzf.gz
- Colección P-AI-Studio: https://huggingface.co/P-AI-Studio
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
