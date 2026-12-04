# changh95/Qwen3-ASR

## Resumen

Qwen3-ASR es un modelo de reconocimiento automático del habla (ASR) desarrollado por el equipo Qwen de Alibaba, publicado en dos variantes de 1.7B y 0.6B parámetros activos. El repositorio `changh95/Qwen3-ASR` es un port de terceros, no afiliado a Alibaba, que empaqueta los pesos originales sin modificar para su ejecución sobre aceleradores Tenstorrent p150 mediante el stack `tt-model` y `tt-nn`. No se trata de un modelo nuevo, sino de una distribución de despliegue del modelo oficial de Qwen adaptada a hardware no convencional.

El modelo resuelve transcripción de voz a texto en 30 idiomas y 22 dialectos chinos, con identificación automática de idioma y sesgo por contexto libre (nombres, hotwords, temática). La arquitectura combina un codificador de audio convolucional más transformer con un decodificador de texto Qwen3 de 28 capas. La relevancia de este port es que demuestra la viabilidad de servir ASR de baja latencia sobre una única tarjeta Tenstorrent p150, con perfiles de servicio seleccionables (`1.7b` por defecto y `0.6b`, aproximadamente el doble de rápido).

El paquete incluye extracción de características oficial, plantilla de prompt, forzado de idioma, prompts de contexto, parseo de salida, limpieza de repeticiones, división de audio largo en puntos silenciosos y el algoritmo oficial de re-decodificación en streaming. El codificador y el prefill se ejecutan en el dispositivo como grafos trazados de `tt-nn`, mientras que la decodificación de audio, el remuestreo y el log-mel se ejecutan en la CPU host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio convolucional + transformer con decodificador Qwen3 de 28 capas |
| Parametros totales | 1.7B (perfil `1.7b`) y 0.6B (perfil `0.6b`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de atención del codificador de 8 s; audio dividido en puntos silenciosos) |
| Tipos de cuantizacion | bf16 (pesos del codificador), bf16 (atención del decodificador), bfp8 (MLP del decodificador y capa de salida) |
| Idiomas soportados | 30 idiomas y 22 dialectos chinos (lista completa no disponible en la información proporcionada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos originales de Qwen), megakernel empaquetado en caché propia de `tt-model` |

## Arquitectura y entrenamiento

El modelo emplea un codificador de audio compuesto por tres convoluciones sobre fragmentos de 1 s de un espectrograma log-mel de 128 bins, seguido de 24 capas transformer (variante 1.7B) o 18 capas (variante 0.6B), con atención dentro de ventanas de 8 s. Las salidas del codificador entran en un decodificador de texto Qwen3 de 28 capas con anchura 2048 (1.7B) o 1024 (0.6B) como tokens de audio. El decodificador genera la secuencia `language <nombre><asr_text>` seguida de la transcripción.

En el port a Tenstorrent p150, el codificador y el prefill se ejecutan en el dispositivo como grafos trazados de `tt-nn`. Cada token decodificado es un lanzamiento de un megakernel de decodificador que abarca las 28 capas y la capa de salida atada de 151936 columnas en bfp8, con pesos transmitidos desde DRAM por 32 núcleos, atención en 16 núcleos y decodificación greedy o muestreo en el dispositivo. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada; la model card remite a las tarjetas originales de Qwen.

## Capacidades

- Transcripción de voz a texto en 30 idiomas y 22 dialectos chinos.
- Identificación automática de idioma o forzado mediante código ISO o nombre en inglés.
- Aceptación de contexto libre en texto (nombres, hotwords, temática) que sesga la transcripción.
- Salida con marcas de tiempo por segmento (formato SRT) y granularidades de timestamp.
- Streaming de deltas de texto vía SSE (`stream=true`).
- División automática de audio largo en puntos silenciosos, sin superar el límite.
- Re-decodificación en streaming según el algoritmo oficial.
- Decodificación greedy o con muestreo (temperatura configurable).
- Limpieza de repeticiones en la salida.
- Entrada de audio en WAV, FLAC, OGG, MP3, PCM crudo de 16 bits o float, cualquier frecuencia de muestreo, mono o multicanal.
- API HTTP compatible con el endpoint OpenAI `/v1/audio/transcriptions` (multipart), aunque el servidor no es una API de chat compatible con OpenAI.

## Casos de uso

- Transcripción de archivos de audio: el modelo procesa WAV, FLAC, OGG o MP3 de cualquier frecuencia de muestreo y devuelve texto plano o SRT, adecuado para digitalizar reuniones y entrevistas en una sola p150.
- Subtitulado con marcas de tiempo: la salida `response_format=srt` y `timestamp_granularities[]` permite generar subtítulos sincronizados para vídeo sin post-procesado adicional.
- Subtítulos en directo desde audio en streaming: el endpoint admite `stream=true` con deltas SSE, lo que habilita captions de baja latencia en retransmisiones o videollamadas.
- Interfaces de voz: la identificación automática de idioma y el sesgo por contexto (nombres propios, hotwords) reducen errores en asistentes conversacionales y comandos de voz.
- Transcripción multilingüe con dialectos chinos: los 30 idiomas y 22 dialectos permiten cubrir mercados asiáticos y europeos con un único modelo desplegado.
- Sesgado por contexto en dominios técnicos: pasar un prompt con terminología médica, legal o de producto mejora la precisión de la transcripción en jerga especializada.
- Procesamiento por lotes en un solo dispositivo: el perfil `0.6b` ofrece aproximadamente el doble de velocidad para volúmenes altos donde la precisión del `1.7b` no es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware específico: una tarjeta Tenstorrent p150 (no se ejecuta en GPU convencionales según la información proporcionada).
- Disco: aproximadamente 6 GB libres para los dos checkpoints, hasta 2.4 GB para los pesos del megakernel empaquetado (1.7 GB para `1.7b`, 0.6 GB para `0.6b`) y unos 2 GB de kernels compilados, más la imagen de contenedor.
- VRAM: no aplica en el sentido convencional; la memoria del dispositivo p150 debe alojar los pesos del megakernel y los kernels compilados.
- Despliegue: `tt serve changh95/Qwen3-ASR` (requiere Tenstorrent CLI y Docker) o `tt-model serve changh95/Qwen3-ASR` sin la CLI.
- Perfiles de servicio: `1.7b` (por defecto, el más preciso) y `0.6b` (aproximadamente el doble de rápido), ambos sobre malla P150.
- La primera puesta en marcha compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Latencia y throughput: no disponibles en la información proporcionada, salvo la relación aproximada de 2x entre perfiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3-ASR (este port, 1.7B) | 1.7B | ventana de audio de 8 s por segmento | 30 idiomas + 22 dialectos chinos | apache-2.0 | Tenstorrent p150 |
| Qwen3-ASR (este port, 0.6B) | 0.6B | ventana de audio de 8 s por segmento | 30 idiomas + 22 dialectos chinos | apache-2.0 | Tenstorrent p150 |
| Qwen3-ASR-1.7B-hf (original) | 1.7B | no disponible | 30 idiomas + 22 dialectos chinos | apache-2.0 | GPU convencionales (transformers) |
| Qwen3-ASR-0.6B-hf (original) | 0.6B | no disponible | 30 idiomas + 22 dialectos chinos | apache-2.0 | GPU convencionales (transformers) |

Los dos checkpoints originales de Qwen comparten pesos y licencia con este port; la diferencia estriba en el backend de ejecución (transformers nativo frente a `tt-nn` sobre p150). No se dispone de datos de benchmarks para comparar rendimiento entre ambos backends.

## Limitaciones y advertencias

- Es un port de terceros no afiliado ni respaldado por Alibaba ni por el equipo Qwen; la responsabilidad de validación recae en el usuario.
- Requiere hardware Tenstorrent p150; no es desplegable en GPU convencionales tal como se empaqueta.
- El servidor expone la API propia del modelo, no una API de chat compatible con OpenAI; solo el endpoint `/v1/audio/transcriptions` es compatible con OpenAI.
- La lista completa de los 30 idiomas no está disponible en la información proporcionada; conviene consultar la tarjeta original de Qwen.
- Los detalles de entrenamiento y sesgos conocidos no están documentados en este port; se remite a las tarjetas originales.
- Riesgo de alucinación inherente a modelos generativos de ASR, especialmente con audio ruidoso o jerga fuera del contexto proporcionado.
- La atención del codificador está limitada a ventanas de 8 s; el audio largo se divide en puntos silenciosos, lo que puede fragmentar transcripciones en habla continua sin pausas.
- La primera ejecución requiere compilación de kernels (varios minutos) y espacio en disco para cachés de pesos y kernels.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de los pesos originales de Qwen.
- Solo se sirve una petición a la vez según el uso previsto declarado; no está pensado para alta concurrencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/Qwen3-ASR
- Modelo base 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Modelo base 0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Colección Qwen3-ASR: https://huggingface.co/collections/Qwen/qwen3-asr
- Código oficial: https://github.com/QwenLM/Qwen3-ASR
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Muestra de audio LibriSpeech: https://huggingface.co/changh95/Qwen3-ASR/resolve/main/code/tt_qwen3_asr/samples/librispeech_en/sample.wav
