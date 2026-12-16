# mradermacher/LFM3-Omni-2B-TW-GGUF

## Resumen

LFM3-Omni-2B-TW-GGUF es la version cuantizada en formato GGUF del modelo multimodal justin0711/LFM3-Omni-2B-TW, un modelo de la familia LFM3 Omni de Liquid AI especializado en chino tradicional de Taiwan (zh-TW) y con capacidades de audio, vision y speech-to-speech. La cuantizacion la firma mradermacher, que distribuye conversiones estaticas en una amplia gama de tipos (desde Q2_K hasta f16) junto con el proyector multimodal mmproj en Q8_0 y f16.

El modelo base cuenta con aproximadamente 1.728 millones de parametros (1,7 B) y esta disenado para tareas conversacionales multimodales que incluyen reconocimiento automatico del habla (ASR), sintesis de voz (TTS), vision y generacion de texto. Su relevancia actual radica en ser una de las pocas opciones abiertas de ~2 B con soporte nativo de chino tradicional taiwanes y pipeline omni completo, empaquetada en GGUF para despliegue local eficiente con llama.cpp y entornos compatibles.

La licencia es lfm1.0 (Liquid Foundation Model License), que impone restricciones de uso comercial que deben revisarse antes de integrar el modelo en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia LFM3 Omni de Liquid AI), con modulos de audio y vision; detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (~1,7 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mas mmproj en Q8_0 y f16 |
| Idiomas soportados | Chino (zh, con especializacion en chino tradicional de Taiwan, zh-TW) e ingles (en) |
| Licencia | lfm1.0 (Liquid Foundation Model License) |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM3 Omni de Liquid AI, una arquitectura multimodal disenada para procesar y generar texto, audio y vision en un unico pipeline. El identificador "Omni" y las etiquetas speech-to-speech, tts, asr y vision indican que integra codificadores y decodificadores para audio y vision junto al backbone de lenguaje. No se dispone de detalles publicos en la informacion proporcionada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

El ajuste al chino tradicional de Taiwan se realizo presumiblemente sobre los datasets justin0711/taiwan-mandarin-tts-24k y JacobLinCool/common_voice_25_zh-TW_taiwan_accent, orientados a TTS en mandarin taiwanes y reconocimiento de acento zh-TW. No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO. La cuantizacion GGUF es estatica (no imatrix ni weighted), segun indica el autor de la conversion.

## Capacidades

- Generacion de texto conversacional en chino tradicional (zh-TW) e ingles.
- Reconocimiento automatico del habla (ASR) para audio en mandarin taiwanes.
- Sintesis de voz (TTS) con foco en mandarin de Taiwan.
- Speech-to-speech: entrada de audio y salida de audio en un mismo flujo.
- Procesamiento de vision (entrada de imagenes) mediante el proyector multimodal mmproj.
- Capacidades multimodales combinadas (audio + vision + texto) en un unico modelo de ~1,7 B.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistentes de voz en chino taiwanes: el modelo puede recibir audio del usuario y responder con voz sintetizada (speech-to-speech), adecuado para aplicaciones de atencion al cliente o kioscos en Taiwan gracias a su especializacion en zh-TW.
- Transcripcion de audio (ASR) para contenido en mandarin taiwanes: util para subtitulado o indexacion de grabaciones con acento de Taiwan, aprovechando el ajuste sobre Common Voice zh-TW.
- Generacion de voz (TTS) para locuciones en chino tradicional: el ajuste sobre taiwan-mandarin-tts-24k lo hace apto para narracion de contenidos en zh-TW.
- Descripcion de imagenes y dialogos con vision: el proyector mmproj permite consultas visuales en conversaciones, por ejemplo asistencia a usuarios que comparten capturas o fotos.
- Despliegue local en equipos modestos: al ocupar entre 0,9 y 1,9 GB en cuantizaciones Q2_K a Q8_0, puede ejecutarse en portatiles y mini-PCs con llama.cpp.
- Prototipado rapido de pipelines multimodales: su tamano de ~1,7 B permite iterar rapido en entornos de investigacion sin grandes requisitos de GPU.
- Aplicaciones embebidas o edge con presupuesto de memoria reducido: la version Q4_K_M (1,2 GB) es adecuada para dispositivos con poca RAM/VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB (Q2_K) hasta 2,0 GB (Q8_0) para los pesos, mas ~0,6-1,0 GB adicionales para el proyector multimodal mmproj y el overhead de contexto KV.
- Cabe en GPU consumer de gama baja y media: RTX 3060, RTX 4060, RTX 4090, e incluso GPUs integradas con suficiente RAM compartida.
- Ejecucion en CPU viable con llama.cpp y Ollama gracias a los tamanos de los cuantizados.
- Opciones de despliegue: llama.cpp, Ollama (via importacion de GGUF), y entornos compatibles con GGUF; el modelo base usa transformers con custom_code.
- No se dispone de datos de latencia ni throughput medidos en la informacion proporcionada.
- El repo completo ocupa 17,3 GB porque incluye todas las cuantizaciones; solo es necesario descargar el archivo correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-TW-GGUF | ~1,7 B | No disponible | Audio, vision, speech-to-speech | lfm1.0 | GGUF en HF |
| LFM3-Omni-2B (base sin ajuste TW) | ~1,7 B | No disponible | Audio, vision | lfm1.0 | HF |
| Otros modelos omni ~2 B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para establecer comparativas cuantitativas con alternativas concretas; los modelos de la misma categoria (omni ~2 B con audio y vision) no estan documentados en los datos proporcionados.

## Limitaciones y advertencias

- Cobertura linguistica limitada a chino (zh-TW) e ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado y probablemente sea pobre.
- El modelo base esta ajustado especificamente a mandarin taiwanes, por lo que puede degradarse fuera de ese registro.
- Riesgo de alucinacion inherente a modelos de ~1,7 B, especialmente en tareas de razonamiento complejo o generacion factual.
- La licencia lfm1.0 impone restricciones de uso comercial; es obligatorio revisar el texto de la licencia antes de cualquier despliegue en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad, especialmente en tareas de audio y vision.
- La cuantizacion es estatica (sin imatrix/weighted), por lo que puede haber perdida de calidad respecto a cuantizaciones ponderadas.
- No se documenta longitud de contexto, lo que dificulta planificar aplicaciones con ventanas largas.
- El repo tiene 17,3 GB por incluir todas las variantes; descargar solo el archivo necesario.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines de automatizacion complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-Omni-2B-TW-GGUF
- Modelo base: https://huggingface.co/justin0711/LFM3-Omni-2B-TW
- Vista general y lista de descargas: https://hf.tst.eu/model#LFM3-Omni-2B-TW-GGUF
- Dataset TTS taiwanes: https://huggingface.co/datasets/justin0711/taiwan-mandarin-tts-24k
- Dataset Common Voice zh-TW: https://huggingface.co/datasets/JacobLinCool/common_voice_25_zh-TW_taiwan_accent
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
