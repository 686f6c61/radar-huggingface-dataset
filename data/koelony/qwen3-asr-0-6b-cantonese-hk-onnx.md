# koelony/Qwen3-ASR-0.6B-Cantonese-HK-ONNX

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK-ONNX es la distribucion en formato ONNX int8 de un modelo de reconocimiento automatico del habla (ASR) afinado especificamente para cantonés coloquial de Hong Kong (`yue-HK`) con alternancia de codigo hacia ingles y salida en chino tradicional de Hong Kong. Lo desarrolla el autor independiente koelony (usuario `@joe2643`) a partir de su propio modelo base `koelony/Qwen3-ASR-0.6B-Cantonese-HK`, que a su vez deriva de la familia Qwen3-ASR de Alibaba. El modelo resuelve un nicho concreto: transcripcion fiable de habla cantonesa real, con caracteres tradicionales propios del cantonés (係, 喺, 嘅, 咗, 㗎, 閂) en lugar de la normalizacion hacia mandarin que aplican muchos ASR genericos.

La relevancia de esta variante concreta esta en el empaquetado: un paquete web de aproximadamente 1,17 GB dividido en 54 ficheros de como maximo 24 MiB, disenado para ejecutarse integramente en el navegador mediante `onnxruntime-web` sobre WebGPU, con fallback a WASM multihilo. Esto permite desplegar ASR cantones sin backend, sin enviar audio a servidores externos y con cache local via Cache API.

El modelo tiene 0,6 mil millones de parametros, licencia Apache-2.0 y soporte declarado para tres idiomas: cantonés (`yue`), chino (`zh`) e ingles (`en`). Es una pieza de infraestructura para productos orientados a Hong Kong y a comunidades diasporicas de habla cantonesa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer para ASR (Qwen3-ASR), exportado a ONNX en tres sesiones: encoder, decoder_init y decoder_step |
| Parametros totales | 0,6 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 para el paquete web (`variant: int8-web-20261114`); el modelo base se distribuye en BF16 y existe variante GGUF con Q4_K_M, Q6_K y Q8_0 |
| Idiomas soportados | `yue` (cantonés), `zh` (chino), `en` (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder_init.onnx, decoder_step.onnx con datos externos decoder_weights.data y embeddings float16 en embed_tokens.bin), mas manifest.json, vocab.json, tokenizer_config.json, config.json y mel_filters.bin |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, un sistema encoder-decoder para reconocimiento del habla. En esta distribucion ONNX se separa en tres grafos: un encoder (216,3 MB) que procesa las caracteristicas log-mel estilo Whisper, un decoder de inicializacion (578 KB) y un decoder de paso autoregresivo (562 KB) que reutiliza pesos externos de 633,5 MB. Los embeddings de tokens se almacenan por separado en precision float16 (311,2 MB). El paquete incluye los filtros mel (102,9 KB) y el vocabulario BPE (2,8 MB), de modo que el pipeline completo de preprocesado y decodificacion puede ejecutarse en el navegador.

El afinado se ha orientado a cantonés coloquial de Hong Kong con alternancia de codigo cantones-ingles, un fenomeno muy comun en el habla real de la region. La model card menciona soporte de hotwords contextuales (terminos personalizados que sesgan la decodificacion) y remite a la model card del modelo base para las tablas de benchmarks en BF16 y los detalles de hotwords. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla para cantonés de Hong Kong (`yue-HK`) con salida en chino tradicional de Hong Kong, incluyendo caracteres coloquiales propios del cantonés.
- Manejo de alternancia de codigo cantones-ingles dentro de la misma emision.
- Soporte de hotwords contextuales para sesgar la transcripcion hacia vocabulario especifico (nombres propios, terminos tecnicos, marcas).
- Preprocesado integrado: filtros log-mel y tokenizer BPE incluidos en el paquete, sin dependencias externas de audio.
- Ejecucion en navegador con `onnxruntime-web` sobre WebGPU y fallback a WASM multihilo con aislamiento cross-origin (COOP/COEP).
- Carga incremental por partes de maximo 24 MiB con verificacion SHA-256 por fichero logico, apta para Cache API y CDN estaticas.
- Capacidad multilingue limitada a los tres idiomas declarados (`yue`, `zh`, `en`); no se declaran capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso, al ser un modelo puramente ASR.

## Casos de uso

- Subtitulado en tiempo real de contenido audiovisual cantones: el modelo transcribe audio a texto en chino tradicional de Hong Kong, adecuado para plataformas de video con audiencia en Hong Kong y la diaspora.
- Aplicaciones web de dictado sin backend: al ejecutarse en el navegador via WebGPU o WASM, permite dictado por voz con privacidad total, ya que el audio no sale del dispositivo del usuario.
- Transcripcion de reuniones y llamadas con mezcla cantones-ingles: el soporte de code-switching evita la perdida de terminos ingleses frecuentes en entornos profesionales de Hong Kong.
- Asistentes de voz para atencion al cliente: la salida en caracteres coloquiales cantoneses (嘅, 咗, 喺) mejora la naturalidad de respuestas generadas aguas abajo por un LLM.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de grabaciones para hacerlas buscables, con hotwords para nombres de personas y entidades locales.
- Herramientas de accesibilidad: subtitulado en vivo de conversaciones presenciales o videollamadas en navegador, sin instalacion de software ni envio de datos a la nube.
- Prototipado rapido de productos ASR para el mercado de Hong Kong: el empaquetado ONNX y la licencia Apache-2.0 permiten integrar el modelo en demos y MVPs sin infraestructura de servidor GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explicitamente a la model card del modelo base (`koelony/Qwen3-ASR-0.6B-Cantonese-HK`) para las tablas de benchmarks en BF16. Tampoco se proporcionan cifras de latencia ni throughput para la variante ONNX int8 en navegador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete completo ocupa 1,17 GB en disco o cache, y en ejecucion la memoria necesaria depende del backend (WebGPU o WASM).
- GPU recomendadas: al ejecutarse en navegador, depende de la GPU del cliente; se beneficia de WebGPU en GPUs integradas modernas y discretas. Para despliegue servidor del modelo base en BF16 se requieren GPUs con al menos 2-4 GB de VRAM, aunque no se detalla en la informacion disponible.
- Cabe en GPU consumer: si, el modelo de 0,6B parametros es apto para GPUs consumer; en navegador depende de la implementacion WebGPU del navegador.
- Opciones de despliegue: `onnxruntime-web` (WebGPU y WASM multihilo) para navegador; el modelo base admite `transformers`, `qwen-asr` y vLLM; existe variante GGUF para `llama.cpp`, OraType, `transcribe.cpp` y Hex.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: 1.165.015.959 bytes en 54 ficheros parciales (1.165.020.780 bytes incluyendo manifest.json), con partes de maximo 25.165.824 bytes para compatibilidad con Cache API y CDN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-Cantonese-HK-ONNX (este) | 0,6B | no disponible | yue, zh, en | Apache-2.0 | ONNX int8 para navegador |
| koelony/Qwen3-ASR-0.6B-Cantonese-HK (base) | 0,6B | no disponible | yue, zh, en | Apache-2.0 | BF16, Transformers, vLLM |
| koelony/Qwen3-ASR-1.7B-Cantonese-HK | 1,7B | no disponible | yue, zh, en | Apache-2.0 (segun repositorio hermano) | BF16 y GGUF, servidor/escritorio |
| Whisper (familia OpenAI) | 0,039B a 1,55B | 30 s de audio por ventana | multilingue | MIT | multiples; no afinado especificamente a cantonés coloquial |

La comparativa con Whisper es orientativa: la informacion disponible no incluye resultados de benchmarks que permitan comparar precision entre ambos. La ventaja diferencial de este modelo frente a alternativas genericas es el afinado especifico a cantonés de Hong Kong con code-switching y salida en caracteres tradicionales coloquiales, ademas del empaquetado para navegador.

## Limitaciones y advertencias

- Modelo especializado en un unico dominio linguistico: fuera de cantonés, chino e ingles su rendimiento no esta garantizado ni documentado.
- No se han publicado benchmarks en la informacion disponible; la evaluacion de calidad debe hacerse contra el modelo base o mediante pruebas propias.
- Riesgo de alucinacion y de transcripcion incorrecta en audio con ruido, acentos no hongkoneses o mezcla de idiomas distinta de la cantones-ingles.
- La variante int8 puede presentar una perdida de precision respecto al modelo base en BF16; no se cuantifica en la informacion disponible.
- La ejecucion en navegador depende de soporte WebGPU o de WASM multihilo con cabeceras COOP/COEP correctamente configuradas; entornos restringidos pueden no funcionar.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-ASR del que deriva la cadena.
- El modelo tiene 0,6B parametros; la variante de 1,7B del mismo autor se posiciona como el nivel de mayor precision para servidor o escritorio, por lo que este modelo puede quedarse corto en escenarios de alta exigencia.
- No dispone de capacidades de vision, audio generativo, tool calling ni razonamiento; es exclusivamente un sistema ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-ONNX
- Modelo base: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Variante GGUF: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Variante de 1,7B: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Variante GGUF de 1,7B: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Repositorio de codigo de inferencia: https://github.com/koelony/qwen3-asr-cantonese-hk
- Demo en vivo (ingles): https://demo.koelony.com/en/
- Demo en vivo (cantonés): https://demo.koelony.com/
- Pagina del proyecto: https://koelony.com/asr/
- Sitio del autor: https://koelony.com
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
