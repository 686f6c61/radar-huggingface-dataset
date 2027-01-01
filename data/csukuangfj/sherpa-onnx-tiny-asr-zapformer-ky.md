# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ky

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zapformer-ky` es una exportación a ONNX del modelo de reconocimiento automático del habla TinyASR (arquitectura Zapformer) especializado en el idioma kirguís (código `ky`). Lo publica el desarrollador csukuangfj, mantenedor del proyecto sherpa-onnx, a partir del checkpoint multimodal kazajo-kirguís del repositorio `TelegramMessenger/TinyASR`.

El modelo resuelve la transcripción de voz a texto para kirguís en entornos donde no se dispone de infraestructura de GPU o donde se necesita inferencia ligera y portátil, gracias al formato ONNX y a la cuantización dinámica a int8 incluida en el repositorio. Su relevancia actual radica en que llena un hueco de cobertura para una lengua de bajos recursos como el kirguís dentro del ecosistema sherpa-onnx, que permite desplegarlo en C++, Python, Android, iOS o navegador.

El repositorio ocupa 0,5 GB e incluye los grafos del encoder, decoder y joiner en versión FP32 e int8 junto con el vocabulario (`tokens.txt`), listos para ejecutarse con ONNX Runtime sin necesidad de conversión previa.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | Zapformer (encoder-decoder con joiner, estilo Transducer), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 e int8 (cuantización dinámica de ONNX Runtime) |
| Idiomas soportados | kirguís (`ky`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model.int8.onnx` para encoder, decoder y joiner); vocabulario en `tokens.txt` |
| Tamano del repositorio | 0,5 GB |
| Modelo base | TelegramMessenger/TinyASR (checkpoint kk-ky, SHA-256 `6748de2ff5ff57b2bd66dd311b00f47c011f0611f72989808fcb1d1514f58bb3`) |
| Entrada de audio | PCM de 16 bits (según el ejemplo de prueba con audio de Google FLEURS) |

## Arquitectura y entrenamiento

El modelo subyacente es TinyASR, una arquitectura de tipo Zapformer orientada a reconocimiento del habla, que se exporta como un sistema Transducer compuesto por tres grafos independientes: encoder, decoder y joiner. Esta descomposición es la que permite ejecutar la inferencia de forma incremental y con baja latencia en sherpa-onnx. La exportación se realiza mediante el script `scripts/tiny_asr/export_onnx.py` del repositorio sherpa-onnx, que además aplica cuantización dinámica de ONNX Runtime para generar los ficheros `*.int8.onnx` a partir de los grafos FP32 y convierte el `tokens.json` original en `tokens.txt`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. El checkpoint de origen cubre conjuntamente kazajo y kirguís (`kk-ky`), aunque esta exportación concreta está etiquetada únicamente para kirguís. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en kirguís a partir de audio PCM de 16 bits.
- Inferencia en formato ONNX, ejecutable con ONNX Runtime en CPU sin dependencias de GPU.
- Dos variantes de precisión: FP32 para máxima fidelidad e int8 para menor huella de memoria y mayor velocidad.
- Integración nativa con el runtime sherpa-onnx, que ofrece bindings para C++, Python, Android, iOS, WebAssembly y otras plataformas.
- No se documentan capacidades de traducción, diarización, puntuación, tool calling ni agentes.
- No se documenta modo de razonamiento ni capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de voz en aplicaciones móviles sin conexión: el modelo en int8 y formato ONNX puede embeberse en apps Android o iOS mediante sherpa-onnx para dictado o notas de voz en kirguís sin enviar audio a la nube.
- Subtitulado y archivado de contenido en kirguís: útil para digitalizar grabaciones de radio, entrevistas o material educativo en una lengua con pocos recursos ASR disponibles.
- Atención al cliente en centros de llamadas kirguises: transcripción en tiempo real en servidores CPU, con coste reducido al no requerir GPU.
- Procesamiento por lotes de corpus lingüísticos: investigadores pueden transcribir grandes volúmenes de audio kirguís (por ejemplo, de FLEURS u otros corpus) en infraestructura modesta.
- Sistemas de accesibilidad para personas con discapacidad auditiva: generación de subtítulos en directo en entornos con recursos limitados.
- Integración en asistentes de voz embebidos: el tamaño reducido del repo (0,5 GB, y menos aún usando solo los grafos int8) permite desplegarlo en dispositivos de borde (Raspberry Pi, placas ARM).
- Pipelines de transcripción en backend con sherpa-onnx y Python: combinable con VAD y diarización del mismo ecosistema para construir un sistema completo de actas de reuniones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un modelo ONNX ejecutable en CPU, no requiere VRAM dedicada. El repositorio completo pesa 0,5 GB, y los grafos int8 son sustancialmente menores que los FP32.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU con ONNX Runtime. Cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede acelerar la inferencia, pero no es requisito.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer si se desea aceleración, aunque el diseño apunta a CPU.
- Opciones de despliegue: sherpa-onnx (runtime principal, con bindings C++, Python, Android, iOS, WASM), ONNX Runtime directamente, y cualquier framework que cargue grafos ONNX (por ejemplo, Python `onnxruntime`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa:

| Modelo | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-ky | kirguís (`ky`) | ONNX (FP32 e int8) | Apache 2.0 | Exportación sherpa-onnx del checkpoint kk-ky de TinyASR |
| TelegramMessenger/TinyASR (checkpoint kk-ky) | kazajo y kirguís | safetensors (FP32) | no disponible en la información | Modelo base original en PyTorch |
| Otros modelos ASR kirguís de sherpa-onnx | kirguís | ONNX | variable | No se detallan en la información disponible |

## Limitaciones y advertencias

- Cobertura lingüística limitada al kirguís: aunque el checkpoint de origen cubre kazajo y kirguís, esta exportación está etiquetada solo para `ky`; el rendimiento en kazajo o en mezcla de idiomas no está documentado.
- Posibles sesgos derivados de los datos de entrenamiento de TinyASR, no documentados en la información disponible.
- Riesgo de alucinación o transcripciones erróneas en audio con ruido, acentos no representados o vocabulario técnico fuera del dominio de entrenamiento.
- No se documentan métricas de calidad (WER/CER) ni evaluación formal; el único audio de prueba referenciado es un fichero de Google FLEURS.
- La licencia es Apache 2.0, lo que permite uso comercial, pero conviene verificar la licencia del modelo base TinyASR en su repositorio original antes de producción.
- El modelo no incluye puntuación, normalización de texto ni detección de hablantes; estas funciones deben añadirse en el pipeline.
- Al ser una exportación cuantizada dinámicamente a int8, puede existir una degradación de precisión respecto a los grafos FP32, no cuantificada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ky
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint kk-ky original (safetensors): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/kk-ky/model.safetensors
- Directorio del checkpoint en TinyASR: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- sherpa-onnx (GitHub): https://github.com/k2-fsa/sherpa-onnx
- Audio de prueba (Google FLEURS, ky_kg): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/ky_kg/audio/test.tar.gz
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
