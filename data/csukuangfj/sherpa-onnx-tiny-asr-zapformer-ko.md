# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko

## Resumen

`sherpa-onnx-tiny-asr-zapformer-ko` es una exportación a ONNX del checkpoint coreano de TinyASR (arquitectura Zapformer) publicado por TelegramMessenger, preparada por csukuangfj para su uso con el runtime sherpa-onnx. El modelo realiza reconocimiento automático del habla (ASR) en coreano a partir de audio de entrada, y está pensado para inferencia local y despliegue en dispositivos sin necesidad de frameworks de Python pesados.

El repositorio contiene los grafos ONNX de encoder, decoder y joiner en precisión FP32 y cuantizados dinámicamente a INT8 mediante ONNX Runtime, junto con el vocabulario convertido a `tokens.txt`. Ocupa unos 0,3 GB y se distribuye bajo licencia GPL-3.0, heredada del modelo base.

Su relevancia es práctica: permite ejecutar ASR coreano de un modelo derivado de TinyASR con sherpa-onnx en CPU o GPU, integrándolo en aplicaciones de transcripción, subtitulado o asistentes de voz. No se dispone de datos sobre número de parámetros, contexto ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder, decoder y joiner exportados a ONNX); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y INT8 (cuantización dinámica de ONNX Runtime) |
| Idiomas soportados | coreano (ko) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.onnx` y `*.int8.onnx`) más `tokens.txt` |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint coreano de `TelegramMessenger/TinyASR` (digest SHA-256 del checkpoint original: `a1f5fc11fbc3a370d5abb2e7c1e827d029091cd56b7a11e9b00385eea2cf8eb4`). La exportación se realiza con `scripts/tiny_asr/export_onnx.py` del proyecto sherpa-onnx, que separa encoder, decoder y joiner y aplica cuantización dinámica de ONNX Runtime para generar los ficheros INT8 a partir de los grafos FP32.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá de la propia arquitectura Zapformer y del proceso de exportación y cuantización descrito.

## Capacidades

- Reconocimiento automático del habla en coreano (pipeline `automatic-speech-recognition`).
- Inferencia mediante ONNX Runtime, con variantes FP32 e INT8.
- Integración con sherpa-onnx para despliegue en C++, Python, Android, iOS y otros entornos soportados por el runtime.
- No se documentan capacidades de traducción, diarización, puntuación, marcas de tiempo, tool calling ni agentes.
- No se documentan capacidades multimodales (visión, audio más allá de ASR).

## Casos de uso

- Transcripción de audio en coreano en aplicaciones de escritorio o móvil: el modelo ONNX puede ejecutarse con sherpa-onnx sin dependencias de Python pesadas, lo que facilita empaquetarlo en apps nativas.
- Subtitulado offline de vídeo en coreano: la naturaleza local del modelo permite generar subtítulos sin enviar audio a servicios en la nube.
- Asistentes de voz embebidos: al ser un modelo compacto (repo de 0,3 GB) y exportado a ONNX, es adecuado para dispositivos con recursos limitados.
- Procesamiento por lotes de grabaciones: la variante INT8 reduce el coste computacional en servidores CPU para transcribir grandes volúmenes de audio coreano.
- Integración en pipelines de accesibilidad: transcripción de voz a texto en tiempo real para personas con discapacidad auditiva en entornos coreanohablantes.
- Prototipado de sistemas de comandos por voz: el modelo puede alimentar un módulo de ASR que después pase el texto a un clasificador de intenciones o a un sistema de reglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (0,3 GB) sugiere que el modelo cabe en memoria de GPU consumer, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU consumer: probable por el tamaño del modelo, aunque no confirmada por el autor.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR ONNX de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko` | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face (0 descargas, 0 likes) |
| `TelegramMessenger/TinyASR` (checkpoint coreano original) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |
| `k2-fsa/sherpa-onnx-zipformer-korean-2024-06-24` | no disponible | no disponible | no disponible | no disponible | Hugging Face (usado como fuente de audio de prueba) |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas.

## Limitaciones y advertencias

- Modelo restringido al idioma coreano; no se documenta soporte multilingüe.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden afectar a la distribución de productos propietarios que lo integren; es necesario revisar el cumplimiento antes de usarlo comercialmente.
- Al ser una exportación a ONNX con cuantización dinámica INT8, puede haber una pérdida de precisión de transcripción respecto al checkpoint FP32 original; no se aportan métricas al respecto.
- Riesgo de errores de transcripción en audio ruidoso, con acentos o con vocabulario técnico; no se documentan evaluaciones al respecto.
- No se especifican requisitos de muestreo, formato de audio ni preprocesado en la model card; habrá que consultar la documentación de sherpa-onnx.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El audio de prueba procede de otro repositorio (`k2-fsa/sherpa-onnx-zipformer-korean-2024-06-24`), no del propio modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original coreano: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/ko/model.safetensors
- Directorio de checkpoints: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Audio de prueba: https://huggingface.co/k2-fsa/sherpa-onnx-zipformer-korean-2024-06-24/tree/4eecf29bd7799383116985ee57ec79239dbab8b4/test_wavs
