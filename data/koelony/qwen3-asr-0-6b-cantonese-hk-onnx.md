# koelony/Qwen3-ASR-0.6B-Cantonese-HK-ONNX

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK-ONNX es la variante cuantizada en ONNX int8 para navegador del modelo de reconocimiento automático del habla koelony/Qwen3-ASR-0.6B-Cantonese-HK, un modelo de 0.6B de parámetros derivado de la familia Qwen3-ASR y ajustado específicamente para cantonés coloquial de Hong Kong (yue-HK) con alternancia de códigos con inglés. Lo publica el usuario koelony (autor Joe2643) bajo licencia Apache 2.0 y está orientado a inferencia 100 % en cliente mediante onnxruntime-web, con ejecución en WebGPU y respaldo en WASM multihilo.

El paquete pesa aproximadamente 1,17 GB y se distribuye en 54 fragmentos de como máximo 24 MiB indexados por un manifest.json, de modo que puede almacenarse en la Cache API del navegador y servirse desde CDN estáticos. Está especializado en la salida en chino tradicional de Hong Kong (caracteres como 係, 喺, 嘅, 咗, 㗎 o 閂) y en transcripciones con palabras clave (hotwords) y alternancia chino-inglés, dos de los principales retos del ASR en el contexto hongkonés.

Su relevancia actual radica en que hace posible transcripción de voz en el propio dispositivo sin servidor, sin enviar audio a terceros y sin depender de GPU dedicada, algo útil para aplicaciones web de dictado, subtitulado o asistentes con requisitos de privacidad. La versión int8 reduce el peso y permite ejecutarlo en equipos de consumo mediante WebGPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ASR basado en Qwen3-ASR (encoder + decoder), exportado a ONNX en tres sesiones (encoder, decoder_init, decoder_step) |
| Parámetros totales | 0.6B (aproximado, según el nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (variante int8-web-20261114); embeddings en float16 |
| Idiomas soportados | yue (cantonés de Hong Kong), zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (encoder.onnx, decoder_init.onnx, decoder_step.onnx, decoder_weights.data, embed_tokens.bin) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3-ASR, un sistema de reconocimiento del habla con encoder de audio y decoder autorregresivo. Para la exportación a navegador se ha dividido en tres grafos ONNX: encoder.onnx (216,3 MB), decoder_init.onnx (578 KB) y decoder_step.onnx (561 KB), que consume los pesos externos decoder_weights.data (633,5 MB) y los embeddings de tokens en float16 embed_tokens.bin (311,2 MB). El preprocesado utiliza filtros log-mel compatibles con Whisper (mel_filters.bin) y decodificación BPE con vocabulario de 2,78 MB.

El ajuste fino se realizó sobre el modelo base Qwen3-ASR-0.6B para cantonés coloquial de Hong Kong con alternancia de códigos inglés, y la model card indica soporte explícito de hotwords. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal de este repositorio no es arquitectónica, sino de empaquetado: cuantización INT8, troceado en partes de hasta 24 MiB para almacenamiento en navegador y ejecución con onnxruntime-web en WebGPU o WASM multihilo con aislamiento COOP/COEP.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en cantonés de Hong Kong (yue-HK) con salida en chino tradicional.
- Soporte de alternancia de códigos (code-switching) cantonés-inglés, con etiquetas de idioma yue, zh y en.
- Manejo de vocabulario coloquial hongkonés en la salida (係, 喺, 嘅, 咗, 㗎, 閂).
- Soporte de hotwords para sesgar la transcripción hacia términos concretos.
- Preprocesado log-mel estilo Whisper y decodificación BPE.
- Ejecución en navegador con onnxruntime-web sobre WebGPU, con fallback a WASM multihilo.
- No dispone de capacidades de visión, generación libre ni razonamiento; el modelo es exclusivamente de transcripción de voz.

## Casos de uso

- Dictado por voz en aplicaciones web: el paquete ONNX permite transcribir audio del micrófono directamente en el navegador, sin servidor ni envío de datos, gracias a la ejecución WebGPU/WASM.
- Subtitulado en directo de contenido en cantonés e inglés: la alternancia de códigos y la salida en chino tradicional de Hong Kong lo hacen adecuado para vídeos, entrevistas o streaming locales.
- Atención al cliente en Hong Kong: transcripción de llamadas o mensajes de voz con jerga coloquial y términos en inglés, almacenando el texto sin exponer el audio fuera del entorno del usuario.
- Aplicaciones de privacidad y salud: transcripción local en dispositivos de consumo, útil cuando el audio es sensible y no puede salir del terminal del usuario.
- Hotwords en dominios específicos: con el soporte de hotwords se pueden forzar nombres de producto, marcas o jerga técnica en la transcripción.
- Accesibilidad web: transcripción de voz a texto para usuarios con discapacidad auditiva o para crear actas de reuniones en cantonés desde el navegador.
- Integración en PWA y extensiones: la distribución en fragmentos de hasta 24 MiB y el manifest.json facilitan la carga desde CDN y el almacenamiento en la Cache API del navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza una demo pública y menciona benchmarks, pero los datos numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el paquete INT8 ocupa alrededor de 1,17 GB en disco y en memoria; la ejecución completa en GPU necesita espacio para los grafos ONNX y los estados intermedios, por lo que se estima un consumo de memoria gráfica en el entorno de 1,5-2 GB, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (Chrome, Edge y derivados); en servidor no es el formato objetivo.
- Cabe en GPUs de consumo: sí, al ser un modelo de 0.6B en INT8 y ejecutarse sobre WebGPU o WASM, está pensado para portátiles y equipos de escritorio sin GPU dedicada.
- Opciones de despliegue: onnxruntime-web (WebGPU o WASM multihilo con COOP/COEP); para servidor existen las variantes hermanas BF16 con transformers, vLLM, GGUF con llama.cpp y Munia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-Cantonese-HK-ONNX | 0.6B | ONNX INT8 | yue, zh, en | Apache-2.0 | Hugging Face (este repositorio) |
| Qwen3-ASR-0.6B-Cantonese-HK | 0.6B | BF16, Transformers | yue, zh, en | Apache-2.0 | Hugging Face |
| Qwen3-ASR-0.6B-Cantonese-HK-GGUF | 0.6B | GGUF Q4_K_M / Q6_K / Q8_0 | yue, zh, en | Apache-2.0 | Hugging Face |
| Qwen3-ASR-1.7B-Cantonese-HK | 1.7B | BF16 y GGUF | yue, zh, en | Apache-2.0 | Hugging Face |

La diferencia clave de esta variante frente a las hermanas es el formato: ONNX INT8 con troceado para navegador, frente a BF16 para servidor o GGUF para llama.cpp. La versión de 1.7B se presenta como la opción de mayor precisión para servidor o escritorio.

## Limitaciones y advertencias

- El modelo está especializado en cantonés de Hong Kong con alternancia inglés; el rendimiento en chino mandarín o en otros dialectos no está documentado.
- Riesgo de alucinación y errores de transcripción en audio ruidoso, voces superpuestas o acentos no vistos en el ajuste; no se aportan métricas de error.
- La salida utiliza caracteres tradicionales de Hong Kong; aplicaciones que esperen chino simplificado necesitarán conversión posterior.
- La ventana de contexto y el tratamiento de audios largos no se detallan en la información disponible.
- Aunque la licencia es Apache-2.0, la atribución y las condiciones de redistribución deben respetarse en despliegues comerciales.
- El formato ONNX está pensado para inferencia en navegador; no es la variante recomendada para servir en GPU de servidor, donde conviene la versión BF16 o GGUF.
- El paquete requiere cabeceras de aislamiento cruzado (COOP/COEP) para el modo WASM multihilo.
- La cuantización INT8 puede degradar ligeramente la precisión frente al modelo base BF16; no se han publicado comparativas.

## Enlaces

- Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-ONNX
- Modelo base: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Variante GGUF: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Variante 1.7B: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Variante 1.7B GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Código de inferencia: https://github.com/koelony/qwen3-asr-cantonese-hk
- Demo: https://demo.koelony.com/en/
- Demo en cantonés: https://demo.koelony.com/
- Proyecto: https://koelony.com/asr/
- Autor: https://huggingface.co/joe2643
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
