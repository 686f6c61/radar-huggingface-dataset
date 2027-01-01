# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko` es una exportación a ONNX del checkpoint en coreano de TinyASR, un modelo de reconocimiento automático del habla (ASR) desarrollado por TelegramMessenger. El modelo original pertenece a la familia TinyASR, basada en arquitectura Zapformer (transformer con atención lineal), y esta versión ha sido convertida por el usuario csukuangfj mediante los scripts de `sherpa-onnx` para su uso en el ecosistema de k2-fsa.

El modelo resuelve tareas de transcripción de voz en coreano y está preparado para despliegue en entornos de producción mediante sherpa-onnx y ONNX Runtime. Incluye grafos FP32 e int8 (cuantización dinámica), lo que lo hace apto para inferencia en CPU o GPU de gama baja.

Su relevancia reside en que ofrece un modelo ASR compacto y cuantizado, con licencia Apache 2.0, listo para integrarse en aplicaciones de transcripción en tiempo real o por lotes mediante sherpa-onnx, sin requerir infraestructura de GPU pesada. El repositorio ocupa 0,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer (transformer con atención lineal) exportado a ONNX; encoder, decoder y joiner |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 e int8 (cuantización dinámica con ONNX Runtime) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.onnx` y `*.int8.onnx`) |

## Arquitectura y entrenamiento

TinyASR se basa en una arquitectura Zapformer, un transformer con atención lineal, y esta exportación incluye tres componentes: encoder, decoder y joiner, conformando un esquema típico de reconocimiento secuencial tipo RNN-T/transducer. Los grafos FP32 se exportan mediante `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, y a partir de ellos se generan los archivos `*.int8.onnx` usando cuantización dinámica de ONNX Runtime. El vocabulario se convierte desde el `tokens.json` original a `tokens.txt`.

El checkpoint base es el de coreano de `TelegramMessenger/TinyASR` (SHA-256 `a1f5fc11fbc3a370d5abb2e7c1e827d029091cd56b7a11e9b00385eea2cf8eb4`). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano.
- Generación de transcripciones a partir de audio, mediante el pipeline encoder-decoder-joiner.
- Inferencia con modelos cuantizados en int8 para reducir requisitos de cómputo y memoria.
- Compatibilidad con el runtime sherpa-onnx para despliegue en aplicaciones de escritorio, móviles y servidores.
- No se documentan capacidades de tool calling, función calling, agentes multi-paso, razonamiento multilingüe, visión, audio generativo ni modo thinking en la información disponible.

## Casos de uso

- Transcripción de voz en tiempo real en aplicaciones coreanas: el modelo puede integrarse en sherpa-onnx para convertir audio en texto de forma continua con latencia baja, usando los grafos int8 en CPU.
- Subtitulado automático de vídeo: se usaría para generar subtítulos en coreano a partir de pistas de audio, ejecutando la inferencia por bloques con el modelo cuantizado.
- Asistentes de voz embebidos en dispositivos: gracias a la cuantización int8 y a la compatibilidad con sherpa-onnx, puede desplegarse en dispositivos con recursos limitados sin GPU dedicada.
- Transcripción de reuniones o llamadas: el modelo puede procesar grabaciones en lote para obtener actas en texto, aprovechando la exportación ONNX para ejecución en servidores CPU.
- Sistemas de atención al cliente con entrada de voz: se integraría como módulo de reconocimiento en pipelines de voz a texto, alimentando el texto resultante a un sistema de diálogo.
- Análisis de contenido audiovisual para indexación: se usaría para transcribir grandes volúmenes de audio coreano y permitir búsqueda textual sobre los resultados.
- Evaluación y prototipado de modelos ASR: los grafos ONNX permiten probar el rendimiento del checkpoint TinyASR en coreano dentro de pipelines de sherpa-onnx sin necesidad de infraestructura de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,8 GB y ofrece pesos FP32 e int8, por lo que la memoria necesaria en inferencia será inferior a ese tamaño en el caso int8.
- GPU recomendadas: no disponibles en la información proporcionada; al estar exportado a ONNX, puede ejecutarse en GPU compatibles con ONNX Runtime (por ejemplo, series NVIDIA con soporte CUDA) o en CPU.
- GPU de consumo: al ser un modelo compacto y cuantizado a int8, es apto para ejecución en CPU y en GPU de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko | no disponible | no disponible | coreano | Apache 2.0 | ONNX (FP32, int8) | Hugging Face |
| TelegramMessenger/TinyASR (checkpoint original) | no disponible | no disponible | multilingüe (incluye ko) | no disponible en la información | safetensors | Hugging Face |
| sherpa-onnx-zipformer-korean-2024-06-24 | no disponible | no disponible | coreano | no disponible en la información | ONNX | Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El modelo está especializado únicamente en coreano; no se documenta soporte para otros idiomas.
- No se han publicado benchmarks ni métricas de precisión (WER/CER) en la información disponible, por lo que el rendimiento real es desconocido.
- Al ser un modelo de ASR, existe riesgo de errores de transcripción en audio con ruido, acentos marcados o vocabulario técnico.
- La cuantización int8 puede introducir una ligera degradación de precisión frente a los grafos FP32.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y la licencia del modelo base TelegramMessenger/TinyASR antes de producción.
- El audio de prueba procede de un repositorio separado (`k2-fsa/sherpa-onnx-zipformer-korean-2024-06-24`), por lo que las evaluaciones realizadas con él no son necesariamente representativas del dominio de producción.
- No se documentan restricciones adicionales de uso ni caveats específicos del autor.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original en coreano: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/ko/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Audio de prueba: https://huggingface.co/k2-fsa/sherpa-onnx-zipformer-korean-2024-06-24/tree/4eecf29bd7799383116985ee57ec79239dbab8b4/test_wavs
