# cstr/lfm3-audio-2b-GGUF

## Resumen

LFM3-Audio-2B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Liquid AI, con aproximadamente 2.000 millones de parametros, que combina un codificador de audio, un proyector multimodal y un modelo de lenguaje LFM3 de la propia casa. Esta ficha corresponde a la conversion a formato GGUF realizada por el usuario cstr, pensada especificamente para el backend `lfm3-audio` del runtime CrispASR.

La relevancia de esta conversion radica en que permite ejecutar el modelo en local con cuantizacion (desde Q4_K de 1,26 GB hasta F16 de 3,96 GB), algo inviable con los pesos originales en entornos de consumo. El modelo soporta 18 idiomas y esta orientado a transcripcion de voz con deteccion automatica de idioma o seleccion explicita mediante prompt.

Es importante senalar que estos GGUF no son intercambiables con los publicados por Liquid AI para llama.cpp: estan construidos para el runtime CrispASR e incluyen el codificador de voz, el proyector de audio y el LM, pero no el detokenizador LiquidCodec ni (funcionalmente) el decodificador de profundidad TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + proyector de audio + LM LFM3 (family Liquid Foundation Models); detalles internos de la arquitectura no disponibles |
| Parametros totales | ~2B (segun el nombre del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q8_0, F16 (normas, sesgos, kernels de convolucion, downsampler, gates de atencion y proyector en F16/F32 en todos los ficheros) |
| Idiomas soportados | 18: ar, da, de, el, en, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh |
| Licencia | LFM Open License v1.0 (licencia "other" en HF) |
| Formato de pesos | GGUF (para CrispASR); pesos originales en formato transformers en LiquidAI/LFM3-Audio-2B |

Tabla de ficheros publicados:

| Fichero | Tamano | Notas |
|---|---:|---|
| `lfm3-audio-2b-q4_k.gguf` | 1,26 GB | Por defecto: backbone Q4_K, embedding/head Q6_K, encoder Q8_0 |
| `lfm3-audio-2b-q8_0.gguf` | 2,12 GB | Q8_0 |
| `lfm3-audio-2b-f16.gguf` | 3,96 GB | Referencia F16 |

## Arquitectura y entrenamiento

La conversion GGUF contiene tres componentes: el codificador de voz (speech encoder), el proyector de audio y el modelo de lenguaje LFM3 (revision `58b8831d` del modelo base). Los tensores del decodificador de profundidad TTS se incluyen para uso futuro, pero el detokenizador LiquidCodec no esta presente, por lo que esta conversion esta orientada a ASR y no a sintesis de voz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones especificas de la arquitectura LFM3 en la informacion proporcionada. La validacion realizada por el autor de la conversion incluye comparaciones etapa por etapa con el modelo original en `transformers` (float32): con un modelo de inicializacion aleatoria con semilla se obtuvo coseno 1.000000 en todas las etapas e identidad de prompt ids, tokens greedy y transcripcion; con el modelo real en Q4_K sobre `jfk.wav` se obtuvieron 158 prompt ids y 26 tokens generados identicos, con coseno final de logits de 0,9994.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 18 idiomas.
- Deteccion automatica del idioma si no se especifica, o seleccion explicita mediante prompt (por ejemplo, `-l de` para "Perform ASR in German").
- Transcripcion de audio en formato WAV via CrispASR.
- Incluye tensores del decodificador de profundidad TTS para uso futuro, aunque sin detokenizador LiquidCodec no se puede generar audio.
- Soporte de tool calling, agentes, vision o razonamiento multi-paso: no disponible en la informacion proporcionada (el pipeline declarado es automatic-speech-recognition).

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo puede procesar audio WAV con deteccion automatica de idioma, util para equipos que no quieren enviar grabaciones a servicios en la nube y necesitan cubrir varios idiomas europeos y asiaticos.
- Subtitulado de contenido multimedia: con 18 idiomas soportados y cuantizacion Q4_K de 1,26 GB, se puede integrar en pipelines de postproduccion para generar subtitulos en castellano, aleman, frances, etc.
- Atencion al cliente con transcripcion previa: usar el modelo como primer eslabon (speech-to-text) antes de pasar el texto a un LLM conversacional, aprovechando el soporte multilingue para llamadas internacionales.
- Sistemas de accesibilidad: transcripcion en tiempo casi real de conversaciones presenciales en dispositivos con GPU consumer, gracias al tamano reducido de las cuantizaciones.
- Analisis de grabaciones de investigacion (entrevistas, fieldwork) en ciencias sociales: procesado por lotes con CrispASR sobre ficheros WAV, con la ventaja de ejecucion local para cumplir requisitos de privacidad de datos.
- Integracion en aplicaciones de escritorio o edge: el fichero Q4_K (1,26 GB) cabe en GPUs de gama media y permite transcripcion offline sin dependencia de API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es la comparacion de fidelidad de la cuantizacion frente al modelo original en `transformers` (float32), con coseno 1.000000 en todas las etapas para el modelo de inicializacion aleatoria y coseno 0,9994 en logits finales para Q4_K sobre `jfk.wav`, con transcripcion identica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q4_K (1,26 GB de pesos mas overhead), ~2,5-3 GB con Q8_0 (2,12 GB) y ~4,5-5 GB con F16 (3,96 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K; RTX 3060/4060 o superiores para Q8_0; RTX 4090, A100 o H100 para F16 con margen amplio.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas para la cuantizacion Q4_K.
- Opciones de despliegue: CrispASR con backend `lfm3-audio` (unico runtime soportado segun la model card). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que los ficheros no son intercambiables con los GGUF de Liquid AI para llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| LFM3-Audio-2B (esta conversion) | ~2B | no disponible | 18 | LFM Open License v1.0 | GGUF para CrispASR |
| Whisper large-v3 (OpenAI) | ~1,55B | 30 s por ventana | ~99 | MIT | safetensors, GGUF (whisper.cpp) |
| Whisper large-v3-turbo | ~809M | 30 s por ventana | ~99 | MIT | safetensors, GGUF |
| SeamlessM4T v2 | ~2,3B | no disponible | ~100 (ASR) | CC-BY-NC-4.0 | safetensors |

Nota: los datos de Whisper y SeamlessM4T se incluyen como referencia general de categoria; no se dispone de comparativas de rendimiento publicadas entre LFM3-Audio-2B y estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los GGUF estan hechos para el runtime CrispASR y no son intercambiables con los GGUF de Liquid AI para llama.cpp; usarlos con otro runtime fallara o dara resultados incorrectos.
- No incluyen el detokenizador LiquidCodec, por lo que no se puede generar audio (TTS) con estos ficheros pese a incluir los tensores del decodificador de profundidad.
- Licencia LFM Open License v1.0: uso gratuito solo para fines no comerciales e investigacion; el uso comercial esta permitido unicamente a entidades legales con ingresos anuales inferiores a 10 millones de USD (las organizaciones sin animo de lucro cualificadas estan exentas para uso no comercial). Verificar antes de desplegar en produccion.
- Riesgo de alucinacion en transcripciones con audio ruidoso o con idiomas poco representados; no se documentan tasas de error (WER) en la informacion disponible.
- Longitud de contexto no disponible, lo que dificulta planificar la transcripcion de audios largos (habria que trocear en segmentos).
- Los ficheros son versiones modificadas (convertidas y cuantizadas) de los pesos originales; la responsabilidad de validacion en produccion recae en el usuario.
- La cuantizacion Q4_K introduce una pequena perdida de fidelidad (coseno 0,9994 en logits finales frente a float32 en la prueba documentada), aceptable para ASR pero a considerar en casos sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/lfm3-audio-2b-GGUF
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
- Licencia LFM Open License v1.0: incluida como `LICENSE` en el repositorio del modelo base y en el de la conversion.
