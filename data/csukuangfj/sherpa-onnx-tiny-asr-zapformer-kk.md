# csukuangfj/sherpa-onnx-tiny-asr-zapformer-kk

## Resumen

`sherpa-onnx-tiny-asr-zapformer-kk` es una exportación a ONNX del checkpoint kazajo (etiqueta `kk`) de TinyASR, el modelo de reconocimiento automático del habla de Telegram Messenger. El repositorio, publicado por `csukuangfj`, no contiene un modelo entrenado desde cero: empaqueta el checkpoint FP32 original de `TelegramMessenger/TinyASR` en grafos ONNX (encoder, decoder y joiner) listos para inferencia con `sherpa-onnx`, con variantes cuantizadas a INT8 mediante cuantización dinámica de ONNX Runtime.

El modelo resuelve la transcripción de voz en kazajo en entornos donde no es viable desplegar ASR de gran tamaño: su arquitectura Zapformer y su nombre ("TinyASR") apuntan a un modelo compacto orientado a latencia baja y ejecución en CPU. Es relevante porque permite integrar ASR kazajo en aplicaciones locales o embebidas sin depender de servicios en la nube, y porque el repositorio incluye además un checkpoint conjunto kazajo-kirguís en el proyecto upstream.

El repositorio ocupa 0,5 GB e incluye los ficheros ONNX en FP32 y cuantizados, además de `tokens.txt` generado a partir del `tokens.json` original. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (arquitectura de ASR del proyecto TinyASR; encoder, decoder y joiner exportados a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (grafos ONNX originales) e INT8 (cuantizacion dinamica de ONNX Runtime) |
| Idiomas soportados | kazajo (`kk`); el checkpoint upstream cubre kazajo y kirguís (`kk-ky`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.onnx` y `*.int8.onnx`) y `tokens.txt` |

## Arquitectura y entrenamiento

El modelo procede del checkpoint `kk-ky` en FP32 de `TelegramMessenger/TinyASR` (digest SHA-256 `6748de2ff5ff57b2bd66dd311b00f47c011f0611f72989808fcb1d1514f58bb3`). La arquitectura se denomina Zapformer en el nombre del repositorio; la model card no detalla la composición interna de capas, el número de parámetros ni la naturaleza exacta del bloque (transformer, convolucional o híbrido). La topología de despliegue es la típica de un sistema ASR tipo transducer: encoder, decoder y joiner, exportados por separado con `scripts/tiny_asr/export_onnx.py` de `sherpa-onnx`.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá de la exportación a ONNX y la cuantización dinámica INT8 aplicada sobre los grafos FP32. El vocabulario se distribuye como `tokens.txt`, convertido desde el `tokens.json` del proyecto upstream. La model card menciona un audio de prueba en kazajo procedente de Google FLEURS (CC BY 4.0), lo que sugiere validación cualitativa sobre ese corpus, sin métricas publicadas.

## Capacidades

- Reconocimiento automático del habla en kazajo (`kk`), con pipeline `automatic-speech-recognition`.
- Inferencia sobre audio convertido a PCM de 16 bits (según el ejemplo de la model card).
- Ejecución con `sherpa-onnx`, lo que habilita despliegue en CPU, móvil y dispositivos embebidos.
- Variantes cuantizadas INT8 para reducir huella de memoria y acelerar la inferencia en hardware sin GPU.
- Checkpoint upstream con cobertura conjunta kazajo-kirguís, aunque este repositorio declara únicamente `kk`.
- No se documenta soporte de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción local de reuniones y notas de voz en kazajo: el modelo puede ejecutarse con `sherpa-onnx` en el propio dispositivo, evitando enviar audio a servicios externos y cumpliendo requisitos de privacidad.
- Subtitulado de vídeo en kazajo: los grafos ONNX permiten procesar flujos de audio por fragmentos con latencia baja en CPU, integrándose en pipelines de postproducción.
- Atención al cliente en kazajo: transcripción de llamadas o mensajes de voz para alimentar un sistema de tickets o un buscador interno, usando la variante INT8 en servidores sin GPU.
- Aplicaciones móviles de dictado: el tamaño compacto del modelo y la exportación ONNX facilitan la integración en apps Android o iOS mediante `sherpa-onnx`, sin depender de conectividad.
- Sistemas de accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo real en entornos educativos o administrativos de habla kazaja.
- Procesamiento por lotes de archivos de audio en investigación lingüística: la variante FP32 permite transcribir corpus de kazajo (por ejemplo, FLEURS) para estudios comparativos, mientras la INT8 acelera el procesado masivo.
- Integración en dispositivos embebidos o edge (Raspberry Pi y similares): la huella reducida y la ausencia de dependencia de GPU hacen viable el ASR kazajo en kioscos o terminales de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,5 GB y las variantes INT8 reducen aún más la huella, por lo que la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no se indican; al ser un modelo "Tiny" orientado a `sherpa-onnx`, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de memoria, aunque no se publican cifras concretas (dato no disponible).
- Opciones de despliegue: `sherpa-onnx` (opción principal y documentada); los ficheros ONNX también son compatibles con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `csukuangfj/sherpa-onnx-tiny-asr-zapformer-kk` | no disponible | no disponible | kazajo (`kk`) | Apache 2.0 | ONNX (FP32 e INT8) | Exportación de TinyASR para `sherpa-onnx` |
| `TelegramMessenger/TinyASR` (checkpoint `kk-ky`) | no disponible | no disponible | kazajo y kirguís | no disponible en la informacion proporcionada | safetensors (FP32) | Modelo base original |
| Whisper (small/medium, OpenAI) | 244 M / 769 M | 30 s de audio | multilingüe, incluye kazajo | MIT | safetensors, GGUF, ONNX | Alternativa generalista, mucho mayor |
| Vosk (modelos kazajos) | no disponible | streaming | kazajo | Apache 2.0 | formatos propios de Vosk | Alternativa ligera para ASR en tiempo real |

La comparación con Whisper y Vosk es orientativa: no se han publicado métricas de este modelo que permitan contrastar precisión ni velocidad.

## Limitaciones y advertencias

- No hay benchmarks ni métricas de WER/CER publicadas, por lo que no se puede evaluar la precisión frente a alternativas.
- El modelo solo declara kazajo (`kk`); el uso con kirguís u otros idiomas túrquicos no está garantizado en este repositorio.
- Al ser una exportación del checkpoint `kk-ky`, es posible que el rendimiento en kazajo dependa de la proporción de datos de cada idioma en el entrenamiento original (dato no disponible).
- La cuantización INT8 puede introducir degradación de precisión frente a FP32; no se documenta la magnitud de esa pérdida.
- La model card remite a la licencia del modelo upstream para el uso del checkpoint; aunque el repositorio declara Apache 2.0, conviene verificar las condiciones del proyecto `TelegramMessenger/TinyASR` antes de un uso comercial.
- No se documentan sesgos, riesgos de alucinación en transcripción ni limitaciones acústicas específicas.
- El audio debe convertirse a PCM de 16 bits según el ejemplo de la model card; otras frecuencias de muestreo no se especifican.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-kk
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint `kk-ky` original: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/kk-ky/model.safetensors
- Repositorio `sherpa-onnx`: https://github.com/k2-fsa/sherpa-onnx
- Script de exportación: `scripts/tiny_asr/export_onnx.py` en el repositorio anterior
- Audio de prueba (Google FLEURS, kazajo): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/kk_kz/audio/test.tar.gz
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
