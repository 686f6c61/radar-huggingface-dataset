# kaptionai/qwen3-asr-web

## Resumen

kaptionai/qwen3-asr-web es un espejo (mirror) fijado de los ficheros necesarios para ejecutar el modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B directamente en el navegador mediante onnxruntime-web y WebGPU. Lo mantiene el proyecto Kaption, que lo utiliza como dependencia descargable en su extensión, y no introduce pesos nuevos: reempaqueta el export ONNX de jiangzhuo9357/Qwen3-ASR-0.6B-ONNX (layout v2, originalmente creado para el proyecto Sokuji) y añade tres artefactos derivados orientados a reducir tamaño y latencia en inferencia web.

El modelo base es Qwen3-ASR-0.6B, un modelo de reconocimiento de voz de aproximadamente 0,6 mil millones de parámetros, publicado por el equipo Qwen bajo licencia Apache-2.0. La arquitectura sigue el patrón encoder-decoder de los sistemas ASR neuronales: un encoder que transforma características mel en representaciones acústicas y un decoder autorregresivo con atención de grupo de consultas (GQA) que genera la transcripción token a token de forma greedy.

La relevancia de este repositorio es práctica: demuestra que un ASR de 0,6B puede cuantizarse a 4 bits y ejecutarse en el navegador con aceleración WebGPU, con latencias del orden de decenas de milisegundos por token en hardware consumer. Es un caso de referencia para quien quiera desplegar ASR local sin servidor, aunque su naturaleza de espejo y su nulo historial de descargas exigen verificar la cadena de procedencia antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR; decoder con GroupQueryAttention (GQA), rotary embeddings y q/k norm; export ONNX |
| Parametros totales | Aproximadamente 0,6 mil millones (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de texto; el decoder usa tablas rotatorias de 2.048 posiciones |
| Tipos de cuantizacion | Encoder: int4 (MatMulNBits, bloque 32, simétrico, accuracy level 4) e int4 con activaciones fp16; decoder: q4f16; embeddings: int8 con escalas f32; activaciones fp16/fp32 según grafo |
| Idiomas soportados | No disponible en la model card; las pruebas del autor cubren zh, zh-TW, ja, ko, tr y ar |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ficheros .onnx con datos externos .data y .bin), tokenizer.json, mel_filters.json |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: distribuye un export ONNX del ASR Qwen3-ASR-0.6B. El pipeline se divide en tres etapas. Primero, un encoder que recibe características mel de forma [1, 128, T] en fp32 y produce audio_features [1, A, 1024] en fp32. Después, un decoder autorregresivo con 28 capas, 8 cabezas de atención GQA y dimensión oculta de 1024, que consume inputs_embeds [1, S, 1024] en fp16, una attention_mask int64 y las cachés past_key_values de cada capa con forma [1, 8, P, 128]. Finalmente, una selección greedy ejecutada en GPU que devuelve únicamente next_token [1] int64, sin exponer los logits.

Kaption aporta tres derivados sobre el export upstream. El encoder.int4.onnx cuantiza todos los pesos MatMul del encoder fp32 a 4 bits con MatMulNBitsQuantizer de onnxruntime, manteniendo activaciones fp32 y el mismo contrato de grafo. El encoder.int4f16.onnx aplica además una pasada de fp16 a las activaciones internas, con 20 MB menos de descarga. El decoder.gqa-q4f16.onnx unifica prefill y step en un solo grafo con topología del model builder de onnxruntime-genai, reduciendo de aproximadamente 1.650 nodos por token a unos 380 y reutilizando en su lugar los bloques cuantizados de decoder_weights.q4f16.data. Los ficheros no modificados conservan hashes SHA-256 idénticos a los LFS upstream, verificables en SHA256SUMS.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) con decoder autorregresivo greedy.
- Procesamiento de audio con extracción de características mel integrada (mel_filters.json).
- Ejecución íntegra en navegador mediante onnxruntime-web y WebGPU, sin backend remoto.
- Soporte de decodificación por pasos con caché KV persistente en búfer de capacidad fija.
- Capacidad multilingüe: las pruebas del autor incluyen chino mandarín, chino tradicional, japonés, coreano, turco y árabe, aunque la lista oficial de idiomas no está publicada.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada más allá del ASR ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado en tiempo real en el navegador: la extensión puede transcribir audio de pestañas o micrófono localmente con WebGPU, sin enviar datos a servidores, usando el decoder GQA optimizado para pasos de 6,5 ms por token en un M4 Pro.
- Transcripción de reuniones y notas de voz en aplicaciones web: el modelo cabe en una descarga de menos de 1 GB y puede ejecutarse en equipos con GPU integrada, como demuestra la prueba en Intel UHD 620 con 81 ms por token.
- Herramientas de accesibilidad: generación de subtítulos en vivo para vídeos y llamadas dentro de una página web, aprovechando la ejecución local para preservar la privacidad del audio.
- Prototipado de ASR sin infraestructura: investigadores que necesiten validar un pipeline de reconocimiento de voz en el cliente pueden usar este espejo como referencia reproducible con hashes verificables.
- Aplicaciones de dictado en editores web: integración del decoder en un bucle de decodificación por pasos con búfer KV fijo, adecuado para sesiones de dictado de duración media.
- Evaluación de cuantización en el borde: el repositorio sirve como banco de pruebas para comparar encoder int4 con activaciones fp32 frente a fp16 en términos de CER/WER y latencia (60 ms frente a 68 ms en M4 Pro).
- Filtrado y moderación de audio en el cliente: transcripción previa de contenido hablado antes de aplicar reglas locales, sin coste de servidor.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones internas del autor sobre notas sintéticas, no benchmarks estándar de ASR.

| Prueba | Metrica | Resultado |
|---|---|---|
| encoder.int4.onnx frente a encoder fp16 upstream (8 notas sintéticas, Chrome, M4 Pro) | CER en CJK | 0,003 |
| encoder.int4.onnx frente a encoder fp16 upstream | WER en turco y arabe | 0,18 frente a 0,21 |
| encoder.int4.onnx | RTF en caliente | 0,062 (misma velocidad que upstream) |
| encoder.int4f16.onnx (15 notas sinteticas) | CER zh / ja / ko | 0,000 / 0,081 / 0,000 frente a 0,007 del encoder con activaciones fp32 |
| encoder.int4f16.onnx | WER tr / ar | 0,185 / 0,163 |
| encoder.int4f16.onnx | Latencia de etapa encoder en Intel UHD 620 | 1,0 s frente a 1,5 s |
| encoder.int4f16.onnx | Latencia de etapa encoder en M4 Pro | 60 ms frente a 68 ms |
| decoder.gqa-q4f16.onnx | Tiempo por token en M4 Pro (Chrome) | 6,5 ms frente a 13 ms de los dos grafos upstream |
| decoder.gqa-q4f16.onnx | Tiempo por token en Intel UHD 620 | 81 ms frente a 136 ms |

No se han publicado resultados de benchmarks estándar (LibriSpeech, Common Voice, FLEURS, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,8 GB y el encoder int4f16 ahorra 20 MB frente a la variante con activaciones fp32.
- GPU recomendadas: cualquier GPU con soporte WebGPU y shader-f16; el autor valida Apple M4 Pro e Intel UHD 620.
- Cabe en GPU consumer e integradas: sí, con las latencias medidas arriba; no se documentan requisitos para A100 o H100 porque el objetivo es el navegador.
- Opciones de despliegue: onnxruntime-web con WebGPU en Chrome; también puede ejecutarse con onnxruntime nativo sobre los mismos grafos ONNX.
- Latencia y throughput: 6,5 ms por token de decoder en M4 Pro y 81 ms en Intel UHD 620; RTF en caliente de 0,062 para el pipeline con encoder int4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kaptionai/qwen3-asr-web (este) | ~0,6B | No disponible (2.048 posiciones rotatorias) | Apache-2.0 | ONNX para navegador | Espejo con derivados int4/GQA de Kaption |
| Qwen/Qwen3-ASR-0.6B | ~0,6B | No disponible | Apache-2.0 | Pesos originales en Hugging Face | Modelo base; requiere export para navegador |
| jiangzhuo9357/Qwen3-ASR-0.6B-ONNX | ~0,6B | No disponible | Apache-2.0 | ONNX layout v2 | Export upstream sin las optimizaciones de Kaption |
| Whisper small / base (OpenAI) | 244M / 74M | 30 s de audio | MIT | Múltiples formatos, incluido ONNX y whisper.cpp | Alternativa consolidada de ASR; no comparable en parámetros exactos ni en resultados publicados aquí |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo, no un modelo original: la responsabilidad de los pesos recae en el equipo Qwen y el export en jiangzhuo9357; conviene verificar SHA256SUMS antes de usarlo.
- Historial nulo: 0 descargas y 0 likes en el momento de la ficha, sin comunidad que valide el repositorio.
- Las métricas publicadas proceden de notas sintéticas y no de corpus estándar, por lo que no permiten extrapolar calidad en producción.
- Requiere WebGPU con shader-f16; en navegadores o GPU sin ese soporte el decoder no funciona.
- La lista oficial de idiomas no está publicada; las pruebas cubren solo seis lenguas y el rendimiento en turco y árabe (WER ~0,16-0,21) es claramente inferior al de CJK.
- Riesgo de alucinación y errores en audio con ruido, acentos o solapamiento de hablantes no cuantificado en la documentación.
- La decodificación es greedy, sin beam search ni puntuaciones de confianza expuestas, lo que limita el post-procesado.
- Aunque la licencia es Apache-2.0, el uso comercial debe respetar las condiciones del modelo base y del export upstream.

## Enlaces

- Repositorio: https://huggingface.co/kaptionai/qwen3-asr-web
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Export ONNX upstream: https://huggingface.co/jiangzhuo9357/Qwen3-ASR-0.6B-ONNX
- Proyecto Sokuji: https://github.com/kizuna-ai-lab/sokuji
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- onnxruntime-genai: https://github.com/microsoft/onnxruntime-genai
