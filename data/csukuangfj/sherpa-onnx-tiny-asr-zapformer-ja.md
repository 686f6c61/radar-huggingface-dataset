# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja

## Resumen

TinyASR Zapformer (ja) es una exportación ONNX del checkpoint en japonés de TelegramMessenger/TinyASR, publicada por csukuangfj para su uso con la librería sherpa-onnx. Se trata de un modelo de reconocimiento automático del habla (ASR) de arquitectura tipo zapformer, que corresponde probablemente a la familia de conformer/encoder compacto utilizada en la toolkit k2-fsa, aunque la model card no detalla la arquitectura exacta. El modelo toma audio como entrada y genera transcripciones en japonés.

La relevancia práctica de esta ficha está en que permite ejecutar ASR en japonés completamente offline en CPU o GPU de consumo mediante sherpa-onnx, sin depender de servicios en la nube y con pesos ya cuantizados a int8. El repositorio ocupa unos 0.5 GB e incluye los grafos ONNX del encoder, decoder y joiner en FP32 e int8. No obstante, la licencia GPL-3.0 y la ausencia de benchmarks publicados o información detallada sobre tamaño y rendimiento limitan su evaluación rigurosa para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | zapformer (encoder-decoder con joiner, estilo conformer/transducer; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime sobre grafos FP32) |
| Idiomas soportados | japones (ja) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (encoder, decoder y joiner en FP32 e int8) |

## Arquitectura y entrenamiento

La model card indica que los grafos ONNX proceden del checkpoint desquantizado en japonés de TelegramMessenger/TinyASR, con SHA-256 `7b9be41eb965c671307c74a477389b986192d01b4b35a2bf525268e3bc014121`. La exportación la realiza sherpa-onnx mediante el script `scripts/tiny_asr/export_onnx.py`, que separa encoder, decoder y joiner y aplica cuantización dinámica de ONNX Runtime para generar los archivos `*.int8.onnx`. También convierte el archivo upstream `tokens.json` a `tokens.txt`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicó RLHF, DPO u otra técnica de alineación. La arquitectura concreta etiquetada como zapformer no viene descrita en la model card; por los tres componentes exportados (encoder, decoder, joiner) se deduce un esquema de reconocimiento tipo transducer, pero se desconoce su configuración interna (capas, dimensión oculta, mecanismos de atención, etc.).

## Capacidades

- Reconocimiento automático del habla en japonés (transcripción de audio a texto).
- Inferencia offline mediante sherpa-onnx en CPU y GPU.
- Ejecución de variantes cuantizadas int8 para entornos con recursos restringidos.
- Compatibilidad con el pipeline `automatic-speech-recognition` de Hugging Face.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- Capacidades multilingües: no disponibles; el modelo está etiquetado solo para japonés.

## Casos de uso

- Transcripción de reuniones en japonés en entornos con requisitos de privacidad: ejecución local con sherpa-onnx evita enviar audio a servicios externos, adecuado para empresas con datos sensibles.
- Subtitulado de vídeos y contenido audiovisual en japonés: el pipeline ASR permitiría generar subtítulos offline dentro de flujos de edición batch.
- Aplicaciones móviles o embebidas con reconocimiento de voz offline: el formato ONNX con cuantización int8 y un repositorio de 0.5 GB facilita el despliegue en dispositivos sin conexión.
- Asistentes de voz en tiempo real sobre CPU: sherpa-onnx está optimizado para inferencia de baja latencia en procesadores sin GPU dedicada para esquemas encoder-decoder ligeros.
- Anotación y transcripción de datasets de audio en japonés: útil para investigación lingüística o creación de corpus en un entorno reproducible.
- Integración en pipelines de accesibilidad (dictado, lectura de comandos por voz) en aplicaciones de escritorio con soporte limitado a japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/tamaño del repositorio: aproximadamente 0.5 GB de pesos ONNX (incluyendo versiones FP32 e int8); la memoria de inferencia real no está documentada.
- Al ser un modelo etiquetado como "tiny" y con variantes int8, el despliegue es viable en CPU, lo que permite ejecutarlo en portátiles y equipos de escritorio sin GPU.
- GPU recomendadas: no disponibles de forma específica; el formato ONNX permite ejecución en GPU consumer con ONNX Runtime, aunque no hay datos de rendimiento.
- Opciones de despliegue: sherpa-onnx (principal, con su toolkit y scripts), ONNX Runtime directamente, y posible integración en pipelines ASR basados en sherpa-onnx en lugar de vLLM, llama.cpp u Ollama, que no están orientados a modelos transducer de ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja | no disponible | no disponible | japonés | GPL-3.0 | no disponible |
| TelegramMessenger/TinyASR (checkpoint base) | no disponible | no disponible | multilingüe según upstream | no disponible | no disponible |
| Modelos ASR de sherpa-onnx (p. ej. sense-voice exports) | no disponible | no disponible | varios (zh, en, ja, ko, yue en algunos) | según modelo upstream | no disponible |

No se ha encontrado en la información proporcionada una comparativa cuantitativa con alternativas concretas; los datos disponibles no permiten establecer diferencias formales de parámetros, contexto o rendimiento frente a otros modelos similares.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial conlleva obligaciones copyleft; conviene revisar el alcance de la licencia antes de integrarlo en productos propietarios.
- Idiomas: solo soporta japonés; usar con otras lenguas producirá resultados incorrectos.
- No hay benchmarks publicados, lo que impide verificar calidad (WER) frente a alternativas.
- No se documentan sesgos lingüísticos ni de datos de entrenamiento; el riesgo de sesgo no es evaluable.
- Riesgo de alucinación en ASR: como en cualquier modelo transducer, puede generar transcripciones inestables en audio con ruido, acentos marcados o fuera de dominio.
- Información incompleta sobre parámetros, contexto y rendimiento: no se recomienda fijar expectativas de latencia o memoria sin medición propia.
- El modelo depende del ecosistema sherpa-onnx y de ONNX Runtime; el mantenimiento y compatibilidad con versiones futuras no están garantizados por la model card.
- El audio de test citado proviene de un repositorio separado y no forma parte del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja
- Repositorio base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint desquantizado en japonés: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/ja/model.dequantized.safetensors
- Directorio de checkpoints: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Audio de test: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/tree/2365baeacb507f821a0c8120fcee3d484dba7a07/test_wavs
