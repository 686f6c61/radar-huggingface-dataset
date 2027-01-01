# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko-int8

## Resumen

El modelo `csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko-int8` es una exportación a ONNX con cuantización dinámica INT8 del checkpoint en coreano de TinyASR (familia Zapformer) publicado por TelegramMessenger. Lo ha generado el proyecto sherpa-onnx (autor de la ficha: csukuangfj) para su uso en inferencia de reconocimiento automático del habla (ASR) dentro del ecosistema sherpa-onnx y ONNX Runtime, sin necesidad de framework de entrenamiento.

El modelo resuelve la transcripción de audio a texto en coreano con un empaquetado ligero (repositorio de 0,2 GB) y una arquitectura basada en el esquema Zipformer/Zapformer con encoder, decoder y joiner propios de un sistema transducer. Es relevante ahora porque permite desplegar ASR en coreano en entornos de producción con CPU o GPU modesta usando sherpa-onnx, con licencia Apache 2.0 y pesos en formato ONNX cuantizados a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (transducer tipo Zipformer) con encoder, decoder y joiner |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (ONNX Runtime), a partir de grafos FP32 |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.int8.onnx`) |

Otros datos relevantes: repositorio de 0,2 GB; checkpoint base `ko` en `TelegramMessenger/TinyASR` (SHA-256 `a1f5fc11fbc3a370d5abb2e7c1e827d029091cd56b7a11e9b00385eea2cf8eb4`); vocabulario en `tokens.txt` convertido desde el `tokens.json` original.

## Arquitectura y entrenamiento

El modelo es una arquitectura transducer propia de reconocimiento del habla (encoder, decoder y joiner), exportada por separado a ONNX mediante el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx. La cuantización se realiza con cuantización dinámica de ONNX Runtime sobre los grafos FP32 originales. La model card identifica la estructura como "Zapformer" dentro de la familia TinyASR; no se detalla el número de capas, dimensiones ni mecanismo de atención.

No se dispone de información sobre el corpus de entrenamiento, número de tokens, composición del dataset ni sobre etapas de ajuste (RLHF, DPO u otras) en la información proporcionada. La conversión de `tokens.json` a `tokens.txt` y la exportación a ONNX son los únicos pasos documentados en la ficha del autor.

## Capacidades

- Transcripción automática de voz a texto en coreano (pipeline: `automatic-speech-recognition`).
- Ejecución con ONNX Runtime mediante sherpa-onnx, con el modelo cuantizado a INT8.
- Inferencia local en entornos ligeros sin dependencias de PyTorch para la ejecución.
- Compatibilidad con el conjunto de audio de prueba procedente del repositorio `k2-fsa/sherpa-onnx-zipformer-korean-2024-06-24`.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe, visión ni audio adicional más allá del ASR.

## Casos de uso

- Transcripción de reuniones en coreano: el modelo puede procesar grabaciones y devolver texto mediante sherpa-onnx, adecuado por su tamaño reducido y su licencia Apache 2.0 para uso interno.
- Subtitulado y accesibilidad: integración en pipelines de vídeo para generar subtítulos en coreano con inferencia local, sin enviar audio a servicios externos.
- Atención al cliente por voz: transcripción en tiempo casi real de llamadas o mensajes de voz coreanos en sistemas de IVR, usando el export ONNX sobre CPU.
- Dictado y notas por voz: aplicación de escritorio o móvil que convierte voz en texto en coreano, aprovechando el formato ONNX para despliegue multiplataforma con sherpa-onnx.
- Análisis de contenidos de audio: extracción de transcripciones de pódcasts o archivos de audio coreanos para indexación y búsqueda posterior.
- Integración en sistemas embebidos o dispositivos locales: el tamaño del repositorio (0,2 GB) y la cuantización INT8 facilitan despliegues en hardware con recursos limitados mediante ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB en INT8, por lo que el uso de memoria será reducido respecto a modelos ASR de mayor tamaño.
- GPU recomendadas: no especificadas en la información; al ser un export ONNX con ONNX Runtime, puede ejecutarse en GPU convencionales mediante proveedores CUDA/TensorRT o en CPU.
- Cabe en GPU de consumo: previsiblemente sí, al tratarse de un modelo cuantizado a INT8 y con repositorio de 0,2 GB, aunque no se confirma el dato.
- Opciones de despliegue: sherpa-onnx y ONNX Runtime (el autor lo genera específicamente para sherpa-onnx). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Formato | Contexto/tamano |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko-int8 | ASR Zapformer (transducer) | coreano | Apache 2.0 | ONNX INT8 | repo 0,2 GB |
| k2-fsa/sherpa-onnx-zipformer-korean-2024-06-24 | ASR Zipformer | coreano | no disponible | ONNX | no disponible |
| TelegramMessenger/TinyASR (checkpoint ko FP32) | ASR TinyASR | coreano | Apache 2.0 (según base) | safetensors | no disponible |

No se dispone de métricas de calidad comparadas para establecer una valoración de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Cobertura lingüística limitada al coreano; no está diseñado para otros idiomas.
- La cuantización dinámica a INT8 puede introducir una pérdida de precisión respecto al checkpoint FP32 original; no se documenta el impacto medido.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de exactitud, tasas de error (WER) ni robustez ante ruido.
- No se documentan sesgos conocidos; al estar entrenado con datos no especificados, pueden aparecer sesgos propios del corpus de ASR empleado.
- Riesgo de errores de transcripción (alucinaciones de texto) ante audio con ruido, acentos o términos técnicos; debe validarse en producción.
- La licencia Apache 2.0 del export se remite a la licencia del modelo base; conviene revisar la licencia del repositorio original `TelegramMessenger/TinyASR`.
- El uso del modelo está condicionado a la compatibilidad con la versión de sherpa-onnx/ONNX Runtime; verificar la versión del export.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint FP32 coreano: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/ko/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Audio de prueba: https://huggingface.co/k2-fsa/sherpa-onnx-zipformer-korean-2024-06-24/tree/4eecf29bd7799383116985ee57ec79239dbab8b4/test_wavs
- Licencia: archivo LICENSE del repositorio del modelo.
