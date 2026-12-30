# infosave/MiniCPM-o-5_5-cmf

## Resumen

MiniCPM-o 5.5 — CMF for Cortiq es una conversion cuantizada del modelo multimodal OpenBMB MiniCPM-o 5.5 al formato CMF (un archivo por perfil) para el runtime Cortiq. El paquete incluye en un unico archivo el modelo de lenguaje, el tokenizador, la plantilla de chat, los codificadores de vision y microfono, el decodificador de voz, las caracteristicas de voz por defecto y los vocoders offline y en streaming, sin necesidad de codigo remoto ni servicios externos de voz.

La arquitectura del bloque de texto es de estilo Qwen3.5 con 30 capas Gated DeltaNet y 10 capas de atencion completa; cada capa MoE enruta a 8 de 256 expertos mas un experto compartido. El archivo Q4TP conserva matrices de expertos en 4 bits y embeddings, LM head y proyecciones de atencion en 8 bits, con una tamano de 22,74 GB.

Es relevante porque permite ejecutar un pipeline any-to-any (texto, imagen, video, audio y voz) completamente local con una sola descarga y un unico runtime, lo que simplifica el despliegue de conversaciones en vivo con interrupcion y streaming de voz en hardware de consumo alto o GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer: 30 capas Gated DeltaNet + 10 de atencion completa, con capas MoE (8 de 256 expertos + experto compartido); vision MiniCPM-V 4.7, audio tower y stack de voz Token2wav |
| Parametros totales | No disponible (el repo ocupa 22,7 GB en Q4TP; el numero de parametros no se indica) |
| Parametros activos | No disponible (MoE con 8 de 256 expertos por capa, sin cifra agregada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4TP (matrices de expertos en 4 bits; embeddings, LM head y proyecciones de atencion en 8 bits; enrutamiento, controles recurrentes y normas en mayor precision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivo unico autocontenido, runtime Cortiq) |

## Arquitectura y entrenamiento

El checkpoint original de OpenBMB MiniCPM-o 5.5 combina un bloque de texto con arquitectura estilo Qwen3.5: 30 capas Gated DeltaNet (atencion linear/recurrente) y 10 capas de atencion completa, con capas MoE que enrutan a 8 de 256 expertos mas un experto compartido por capa. El indice del origen no incluye pesos fisicos de MTP ni cabezas especulativas, por lo que no hay decodificacion especulativa nativa en esta conversion.

En el lado multimodal se mantiene el camino de vision de MiniCPM-V 4.7, el audio tower con sus proyecciones y el stack de voz Token2wav, que incluye Conformer, flow decoder, HiFT original y HiFT causal. La conversion a CMF se hizo directamente desde el checkpoint `openbmb/MiniCPM-o-5_5`, empaquetando tambien tokenizador, plantilla de chat y vocoders. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en modo chat con plantilla integrada.
- Comprension de imagenes (image-text-to-text) con el camino de vision MiniCPM-V 4.7.
- Comprension de video: muestreo de un fotograma por segundo, hasta 64 fotogramas, con soporte MP4 (requiere ffmpeg/ffprobe), directorios de fotogramas y Y4M.
- Comprension de audio (audio-text-to-text) con entrada WAV mono a 16 kHz.
- Text-to-speech y speech-to-speech con salida WAV mono a 24 kHz.
- Conversacion en vivo: microfono abierto durante la decodificacion, sintesis y reproduccion; el modelo decide si escuchar o hablar una vez por segundo; interrupcion local que cancela la sintesis pendiente y conserva el historial.
- Vision de camara en vivo: un worker proyecta ultima imagen disponible, dando prioridad al habla frente al encolado de imagenes antiguas.
- Endpoint WebSocket local `/v1/realtime` como extension de Cortiq, separado de las respuestas de audio no streaming en `/v1/chat/completions`.
- Capacidades multilingues: no disponibles explicitamente en la informacion proporcionada.
- No se menciona soporte de tool calling ni de function calling.
- Modo thinking: no mencionado en la informacion disponible.

## Casos de uso

- Asistente de voz para escritorio local: ejecutando `cortiq serve` con el archivo CMF, el modelo mantiene conversacion continua con microfono abierto, sintetiza respuestas y permite interrupciones sin depender de APIs de voz externas.
- Descripcion y analisis de imagenes offline: mediante `cortiq run --image`, un desarrollador puede integrar descripciones de fotos o capturas en procesos batch sin acceso a red.
- Vigilancia de video resumida: `--video` con muestreo de 1 fps y hasta 64 fotogramas permite resumir cambios en clips MP4 o en directorios de fotogramas, util en revision de grabaciones de camaras.
- Atencion al cliente con vision: en una aplicacion de soporte, el modelo puede analizar capturas del usuario (por ejemplo, pantallas de error) junto con su pregunta y emitir respuesta hablada o escrita.
- Sesiones de camara en tiempo real: desplegado con backend CUDA en NVIDIA, el endpoint `/v1/realtime` permite usar la camara del navegador como entrada y la vision del modelo como salida sincronizada con voz.
- Extraccion de informacion de audio: transcripcion y respuesta a preguntas formuladas por voz usando WAV de 16 kHz, aprovechando el audio tower incluido.
- Prototipado de agentes multimodales offline: en entornos sin internet, el paquete autocontenido evita descargar codigo o modelos adicionales y simplifica entornos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada. Si se incluyen mediciones de rendimiento del autor:

| Medicion | Entorno | Resultado |
|---|---|---|
| Prompt tokens/s | RTX 3060 12 GB, i9-11900K, 62 GiB RAM, CUDA, `cortiq bench --ctx 512 --tokens 128` | 719–723 |
| Decode tokens/s | Mismo entorno, tres ejecuciones | 63,9–64,0 |
| Latencia de chat (128 tokens, chat completions en caliente) | Mismo entorno, sin contar audio | 2,60–2,68 s |
| Lag de camara en prueba con Q8_2F | Prueba puntual de camara | Hasta 2,57 s con respuesta correcta |

Estas cifras corresponden a mediciones solo de texto sobre el archivo multimodal completo; no representan latencia de voz ni comparan con otros runtimes.

## Requisitos de hardware

- Tamano del archivo Q4TP: 22,74 GB, por lo que el modelo no cabe entero en una GPU de 12 GB (segun el propio autor).
- VRAM estimada: reservar espacio para el archivo completo si cabe en GPU; con GPUs de menor VRAM, el runtime necesita RAM del host para los expertos fuera de la tarjeta. No se indica un minimo VRAM concreto.
- GPU de prueba: RTX 3060 de 12 GB con CUDA en Linux; el autor recomienda usar Q4TP para llamadas en vivo en esa GPU.
- Para video en vivo en NVIDIA se recomienda el build nativo CUDA (`cargo install cortiq-cli --version 0.9.83 --locked --features cuda`).
- Rendimiento en Apple silicon y otros aceleradores: no establecido (solo resultados en una unica GPU).
- Opciones de despliegue: runtime Cortiq 0.9.83 o superior, tanto `cortiq serve` (con endpoint local `/v1/realtime`) como `cortiq run` para inferencia offline. No se menciona soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia: en la RTX 3060, chat de 128 tokens en 2,60–2,68 s; lag de camara de hasta 2,57 s en una prueba con Q8_2F.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 CMF Q4TP (este) | No disponible | No disponible | CMF (Cortiq) | Apache 2.0 | Archivo unico con vision, audio y voz |
| openbmb/MiniCPM-o-5_5 (original) | No disponible | No disponible | Pesos originales (Hugging Face) | Apache 2.0 | Checkpoint base; requiere codigo y dependencias del autor |
| Otros modelos any-to-any de tamano similar | No disponible | No disponible | No disponible | No disponible | No se proporcionan referencias comparables en la informacion |

La informacion disponible no incluye cifras de parametros, contexto ni benchmarks de los modelos comparables, por lo que no es posible una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: reconocimiento de voz, razonamiento e interpretacion de camara pueden equivocarse; hay que revisar las salidas importantes.
- El modelo no cabe completo en una GPU de 12 GB; parte de los expertos debe residir en RAM del host.
- La extension `/v1/realtime` es un WebSocket local propio de Cortiq, distinto de `/v1/chat/completions`; no debe exponerse un servidor sin autenticacion a internet.
- El acuse de transporte corto no equivale a la latencia de una respuesta hablada.
- Los fotogramas de camara se muestrean, no se procesan a la frecuencia del navegador; el video se muestrea a 1 fps hasta 64 fotogramas.
- Para MP4 se requiere instalar ffmpeg y ffprobe; la entrada de audio debe ser WAV mono a 16 kHz y la salida es WAV mono a 24 kHz.
- El contexto completo o un dispositivo sobrecargado pueden cerrar la sesion en vivo; hay que iniciar una llamada nueva para reiniciar el contexto.
- Los resultados medidos en una unica GPU no garantizan el rendimiento en Apple silicon u otros aceleradores.
- Licencia Apache 2.0: permite uso comercial; deben conservarse las notas de atribucion correspondientes al modelo original y al paquete.
- El repositorio no tiene descargas ni likes en el momento de la consulta y no documenta los idiomas soportados; conviene validar el idioma de destino antes de produccion.

## Enlaces

- Hugging Face (paquete CMF): https://huggingface.co/infosave/MiniCPM-o-5_5-cmf
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Checkpoint concreto: https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/360ce87c6f5b6d88a0744d1cf1c5e267f2ca91be
- Repositorio Cortiq/CMF: https://github.com/infosave2007/cmf
- Release Cortiq 0.9.83: https://github.com/infosave2007/cmf/releases/tag/v0.9.83
- Documentacion de MiniCPM-o 5.5 en Cortiq: https://github.com/infosave2007/cmf/blob/v0.9.83/docs/MINICPM_O_55.md
- Commit de medicion: https://github.com/infosave2007/cmf/commit/0c55b2c1a9f8b1cd55a7145550ebf61d26232826
