# koelony/Qwen3-ASR-0.6B-Cantonese-HK-ONNX

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK-ONNX es la distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) Qwen3-ASR-0.6B-Cantonese-HK, publicado por el usuario koelony. Se trata de un modelo de 0,6 mil millones de parametros derivado de Qwen3-ASR, ajustado especificamente para cantonés coloquial de Hong Kong (yue-HK) con mezcla de ingles (code-switching) y salida en chino tradicional de Hong Kong.

El paquete esta pensado para inferencia directamente en navegador mediante onnxruntime-web, con ejecucion en WebGPU y respaldo en WASM multihilo. Los pesos se cuantizan a int8 (variante int8-web-20261114) y se trocean en 54 ficheros de como maximo 24 MiB para facilitar su almacenamiento en la Cache API del navegador y su distribucion desde CDN.

Su relevancia actual radica en que ofrece ASR de cantonés con calidad especifica de dominio (caracteres tradicionales hongkoneses como 係, 喺, 嘅, 咗) sin necesidad de servidor, lo que habilita transcripcion local en aplicaciones web y entornos con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo Qwen3-ASR (transformer), exportado a tres sesiones ONNX: encoder, decoder_init y decoder_step |
| Parametros totales | 0,6B (modelo base de 600 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX int8 (paquete int8-web-20261114); embeddings en float16 |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder_init.onnx, decoder_step.onnx, decoder_weights.data, embed_tokens.bin) troceado en 54 partes de hasta 24 MiB con manifest.json |

Tamano del repositorio: 1,2 GB. Tamano del paquete de artefactos: 1.165.015.959 bytes en 54 ficheros de parte, 1.165.020.780 bytes incluyendo manifest.json (4.821 bytes).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, un sistema encoder-decoder para reconocimiento de voz. En esta distribucion, la inferencia se descompone en tres sesiones ONNX independientes: el encoder (216.349.953 bytes), una fase de inicializacion del decoder (decoder_init.onnx, 578.375 bytes) y un paso iterativo del decoder (decoder_step.onnx, 561.847 bytes) que consume pesos externos en decoder_weights.data (633.466.880 bytes). El preprocesado de audio emplea filtros mel tipo Whisper (mel_filters.bin) y la decodificacion usa BPE con un vocabulario de 2.776.833 bytes.

El ajuste fino se realizo sobre el modelo base koelony/Qwen3-ASR-0.6B-Cantonese-HK, orientado a cantonés coloquial de Hong Kong con salida en chino tradicional de la region y soporte de mezcla de ingles. La cuantizacion a int8 y el troceado en partes de 24 MiB son innovaciones de empaquetado orientadas a la ejecucion en navegador con onnxruntime-web sobre WebGPU y WASM multihilo (requiere aislamiento cross-origin COOP/COEP). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en cantonés de Hong Kong (yue-HK), chino y ingles.
- Manejo de code-switching cantonés-ingles, habitual en el habla real de Hong Kong.
- Salida en chino tradicional de Hong Kong con caracteres coloquiales especificos (係, 喺, 嘅, 咗, 㗎, 閂).
- Soporte de hotwords (palabras clave personalizadas) segun los tags del repositorio y la referencia a la model card del modelo base.
- Inferencia en navegador mediante onnxruntime-web, con backend WebGPU y respaldo WASM multihilo.
- Preprocesado de audio integrado basado en log-mel tipo Whisper y decodificacion BPE.
- Capacidad monodireccional de transcripcion: no se documentan capacidades de vision, audio generativo ni tool calling.

## Casos de uso

- Transcripcion de audio en aplicaciones web sin servidor: el paquete ONNX int8 se carga en el navegador via onnxruntime-web y permite transcribir grabaciones de usuarios localmente, evitando enviar audio a un backend y reduciendo costes de infraestructura.
- Subtitulado de contenido en cantonés de Hong Kong: util para videos, podcasts o reuniones donde los hablantes mezclan cantonés e ingles, gracias al ajuste especifico en yue-HK y code-switching.
- Atencion al cliente en mercados hongkoneses: transcripcion de llamadas o mensajes de voz con salida en chino tradicional de Hong Kong, manteniendo la ortografia coloquial esperada por el usuario.
- Aplicaciones de accesibilidad: dictado por voz en navegador para usuarios que hablan cantonés, aprovechando la ejecucion local para preservar la privacidad.
- Busqueda y catalogacion de archivos de audio: indexacion de grabaciones mediante transcripcion ONNX en pipelines de CDN/estaticos, usando las partes de 24 MiB para carga incremental.
- Prototipado y demos interactivas: el empaquetado con manifest.json y troceado facilita demos publicas en navegador (como demo.koelony.com) sin necesidad de GPU en servidor.
- Transcripcion en entornos con conectividad limitada: una vez cacheados los 54 ficheros en la Cache API, la inferencia puede ejecutarse en cliente sin dependencia continua de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas de benchmarks en BF16 del modelo base koelony/Qwen3-ASR-0.6B-Cantonese-HK, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete int8 ocupa aproximadamente 1,17 GB en disco o cache del navegador, por lo que el pico de memoria de ejecucion sera del orden de esa cifra mas buffers intermedios.
- GPU recomendadas: no se especifican modelos concretos; el diseno apunta a WebGPU en navegador, por lo que cualquier GPU con soporte WebGPU (integrada o dedicada) es candidata.
- Cabe en GPU de consumo: si, al ser un modelo de 0,6B cuantizado a int8; tambien puede ejecutarse en CPU mediante WASM multihilo.
- Opciones de despliegue: onnxruntime-web (WebGPU / WASM con COOP/COEP); para el modelo base en BF16 se mencionan transformers, qwen-asr y vLLM; para GGUF, llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| koelony/Qwen3-ASR-0.6B-Cantonese-HK-ONNX (este) | 0,6B | No disponible | yue, zh, en | Apache-2.0 | ONNX int8 para navegador (onnxruntime-web) |
| koelony/Qwen3-ASR-0.6B-Cantonese-HK | 0,6B | No disponible | yue, zh, en | Apache-2.0 | BF16 Transformers (transformers, qwen-asr, vLLM) |
| koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF | 0,6B | No disponible | yue, zh, en | Apache-2.0 | GGUF Q4_K_M / Q6_K / Q8_0 + mmproj para llama.cpp |
| koelony/Qwen3-ASR-1.7B-Cantonese-HK | 1,7B | No disponible | yue, zh, en | Apache-2.0 | BF16 (y GGUF) para servidor / escritorio |

La diferencia principal entre las variantes es el formato y el objetivo de despliegue: esta version prioriza ejecucion en navegador con cuantizacion int8, mientras que el modelo base en BF16 y la version 1.7B estan orientados a maxima precision en servidor o escritorio.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar ajustado a cantonés de Hong Kong, el rendimiento fuera de ese registro linguistico puede degradarse.
- Riesgo de alucinacion: los modelos ASR pueden generar transcripciones plausibles pero incorrectas en audio ruidoso, con acentos no vistos o en segmentos musicales; no se documentan tasas concretas.
- Limitaciones de contexto o idioma: el soporte se centra en yue, zh y en; no se documenta cobertura de otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base y de los modelos de los que deriva.
- Caveat de despliegue: en navegador, la ejecucion WASM multihilo requiere cabeceras COOP/COEP de aislamiento cross-origin; el paquete debe cargarse respetando el orden de las 54 partes descrito en manifest.json y verificar los SHA-256.
- La cuantizacion int8 puede introducir una perdida de precision frente a la version BF16 del modelo base; no se aportan metricas comparativas en la informacion disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-ONNX
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Variante GGUF: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Variante 1.7B: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Variante 1.7B GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Codigo de inferencia (GitHub): https://github.com/koelony/qwen3-asr-cantonese-hk
- Demo en vivo (ingles): https://demo.koelony.com/en/
- Demo en vivo (cantonés): https://demo.koelony.com/
- Sitio del proyecto: https://koelony.com/asr/
- Sitio del autor: https://koelony.com
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
