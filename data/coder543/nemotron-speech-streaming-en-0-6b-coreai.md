# coder543/nemotron-speech-streaming-en-0.6b-coreai

## Resumen

Nemotron Speech Streaming en 0.6B Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) `nvidia/nemotron-speech-streaming-en-0.6b` de NVIDIA, publicada por el usuario `coder543` para la plataforma Glade sobre las APIs Apple Core AI. El paquete no contiene pesos en formato convencional (safetensors o GGUF), sino artefactos `.aimodel` compilados y especializados en el dispositivo, pensados para ejecutarse en hardware Apple Silicon físico con macOS 27 o iOS 27, aprovechando la Neural Engine (ANE).

El modelo resuelve transcripción de voz en streaming con dos modos de operación que comparten pesos: un modo de calidad con actualizaciones cada 1,12 segundos y un modo de previsualización especulativa cada 160 milisegundos. El bundle incluye un encoder en streaming W8A16, subsampling causal FP16, predictor recurrente FP16, grafos de vocabulario, embeddings y coeficientes de frontend. La entrada es audio mono continuo a 16 kHz.

Su relevancia es práctica: demuestra ASR en streaming de baja latencia íntegramente en dispositivo, sin GPU del proceso anfitrión, con velocidades medidas de hasta 62,2× en tiempo real en un M3 MacBook Air. Es un artefacto de despliegue, no un modelo entrenable, y requiere que el host implemente extracción de características, persistencia de estados de grafo y decodificación recurrente voraz.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder en streaming con subsampling causal, predictor recurrente y decodificador voraz; grafos Core AI para Apple Neural Engine |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de streaming con actualizaciones de calidad de 1,12 s y previsualización de 160 ms |
| Tipos de cuantizacion | Encoder W8A16; subsampling, predictor, vocabulario y embeddings en FP16 |
| Idiomas soportados | inglés (en) |
| Licencia | nvidia-open-model-license (etiqueta `other` en Hugging Face) |
| Formato de pesos | `.aimodel` (assets Core AI especializados en dispositivo); no safetensors ni GGUF |
| Entrada de audio | PCM mono continuo a 16 kHz |
| Plataformas objetivo | Apple Silicon físico con macOS 27 o iOS 27 |
| Tamaño del repositorio | 2,5 GB |
| Modelo base | nvidia/nemotron-speech-streaming-en-0.6b (revisión ebe59e5a817142986528bbbee5dba8db7b38ed50) |

## Arquitectura y entrenamiento

La información disponible no documenta el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se detalla es la arquitectura de despliegue: un encoder en streaming cuantizado a W8A16, un módulo de subsampling causal en FP16, un predictor recurrente en FP16 y grafos de vocabulario, embeddings y coeficientes de frontend. La atención, la convolución, el subsampling y el estado del decodificador recurrente persisten entre actualizaciones, lo que permite procesar audio de forma incremental sin reiniciar el contexto.

La innovación destacable es el modo dual opcional: el host mantiene estados independientes de calidad y previsualización, ejecuta seis actualizaciones especulativas de 160 ms entre actualizaciones de calidad de 1,12 s y después sustituye el estado especulativo por una copia del estado de calidad. Solo se muestran provisionalmente las palabras que exceden la transcripción de calidad, y el estado especulativo nunca alimenta al decodificador de calidad. El archivo `metadata.json` define la geometría de ejecución y los puntos de entrada por defecto y opcionales. La decodificación es voraz y recurrente, implementada por el host.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio mono continuo a 16 kHz.
- Transcripción en streaming con actualizaciones incrementales y estado persistente entre fragmentos.
- Modo de calidad con actualizaciones cada 1,12 s y modo de previsualización especulativa cada 160 ms.
- Entrega parcial de texto provisional y finalización con la transcripción de calidad.
- Política de visualización configurable para retener puntuación especulativa hasta que la calidad la confirme.
- Ejecución en la Neural Engine de Apple sin intervalos de GPU en el proceso anfitrión (según las trazas publicadas).
- No soporta tool calling, function calling, agentes, visión, audio de entrada distinto de voz ni razonamiento multi-paso.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Dictado en aplicaciones iOS y macOS: el modelo transcribe voz en tiempo real en el dispositivo con actualizaciones de calidad cada 1,12 s, sin enviar audio a la nube, lo que reduce latencia y preserva la privacidad.
- Subtitulado en directo de reuniones o clases: el modo de previsualización de 160 ms permite mostrar texto provisional mientras se habla, y las actualizaciones de calidad corrigen la transcripción final.
- Asistentes de voz integrados: la ejecución en ANE libera la GPU y la CPU del dispositivo para otras tareas del asistente, con un footprint medido de 756,6 MB en modo dual en un iPhone 15 Pro Max.
- Transcripción por lotes de grabaciones largas: con 62,2× de RTFx en un M3 MacBook Air, una grabación de 18 minutos se procesa en unos 17,6 s en modo calidad.
- Accesibilidad y subtitulado de vídeo: la salida incremental con estado persistente encaja en pipelines que necesitan texto alineado temporalmente sin cortes por fragmento.
- Aplicaciones offline en campo: al ejecutarse íntegramente en dispositivo, es adecuado para entornos sin conectividad donde se requiere transcripción local de entrevistas o notas de voz.
- Prototipado de interfaces de voz de baja latencia: el modo dual permite experimentar con texto especulativo y políticas de visualización antes de fijar la experiencia de usuario.

## Benchmarks y rendimiento

Los datos publicados miden velocidad de inferencia (RTFx, mayor es mejor) sobre el discurso «We choose to go to the Moon» de John F. Kennedy, con resultados de una repetición completa tras warmup y medianas de tres repeticiones en el extracto corto.

| Dispositivo | Modo | Extracto 20 s | Discurso completo (1.095,3 s) | RTFx completo |
|---|---|---:|---:|---:|
| M3 MacBook Air, 16 GB, macOS 27.0.1 | Calidad 1,12 s | 0,277 s | 17,601 s | 62,2× |
| M3 MacBook Air | Solo 160 ms | 1,516 s | 89,992 s | 12,2× |
| M3 MacBook Air | Dual 160 ms + 1,12 s | 1,588 s | 90,922 s | 12,0× |
| iPhone 15 Pro Max (A17 Pro), iOS 27.0.1 | Calidad 1,12 s | 0,359 s | 21,070 s | 52,0× |
| iPhone 15 Pro Max | Dual 160 ms + 1,12 s | 1,990 s | 117,545 s | 9,3× |

Referencia independiente de velocidad: una ejecución anterior en M3 del nivel de 1,12 s de FluidAudio midió 0,374 s en corto y 22,479 s en completo (48,7×), con medianas de tres ejecuciones y PCM precargado; no se repitió junto a las mediciones del bundle dual.

Preparación y carga en caché:

| Dispositivo | Preparación inicial | Preparación en caché (proceso nuevo) |
|---|---:|---:|
| M3 MacBook Air | 51,5 s (mediana; rango 51,4–52,1 s) | 31,8 ms (mediana) |
| iPhone 15 Pro Max | 55,3 s (observado) | 138–190 ms |

El procesamiento dual completo realiza 979 actualizaciones de calidad y 5.868 de previsualización. El footprint máximo medido en modo dual en iPhone fue de 756,6 MB, excluyendo asignaciones en servicios del acelerador. No se han publicado resultados de benchmarks de precisión (WER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: dispositivos Apple Silicon físicos con macOS 27 o iOS 27; no está pensado para GPU NVIDIA, AMD ni CPU genéricas.
- Memoria: footprint máximo medido de 756,6 MB en modo dual en iPhone 15 Pro Max, excluyendo asignaciones de servicios del acelerador.
- Acelerador: Neural Engine (ANE). Las trazas publicadas registran cero intervalos de GPU en el proceso anfitrión durante las ejecuciones cortas.
- Preparación inicial: unos 51,5 s en M3 MacBook Air y 55,3 s en iPhone 15 Pro Max; con caché de proceso nuevo baja a 31,8 ms en M3 y 138–190 ms en iPhone.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; requiere un host que implemente extracción de características continuas, persistencia de estados de grafo y decodificación recurrente voraz sobre las APIs Core AI.
- Latencia y throughput: 62,2× RTFx en modo calidad en M3 y 52,0× en iPhone 15 Pro Max; el modo dual baja a 12,0× y 9,3× respectivamente. Los intervalos de actualización no equivalen a latencia de palabra medida, y los benchmarks no establecen consumo energético.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coder543/nemotron-speech-streaming-en-0.6b-coreai | 0,6 B | Actualizaciones de 1,12 s y 160 ms | `.aimodel` Core AI | nvidia-open-model-license | Hugging Face, 131 descargas |
| nvidia/nemotron-speech-streaming-en-0.6b | 0,6 B | no disponible | Pesos originales de NVIDIA | nvidia-open-model-license | Hugging Face (modelo base) |
| FluidAudio (nivel 1,12 s, referencia de velocidad) | no disponible | 1,12 s | no disponible | no disponible | Repositorio de FluidAudio, revisión 5c51c5c |

La comparación con alternativas de la misma categoría (otros ASR en streaming para dispositivo) no está disponible en la información proporcionada. El modelo base de NVIDIA es la referencia de corrección oficial; la identidad del checkpoint fuente de FluidAudio no se verificó de forma independiente.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe documentado.
- Es un artefacto de despliegue, no un modelo portable: requiere las APIs Apple Core AI y hardware Apple Silicon con macOS 27 o iOS 27.
- El host debe implementar la extracción de características, la persistencia de estados y la decodificación voraz; el bundle no es autónomo.
- La preparación inicial es costosa (unos 51,5 s en M3 y 55,3 s en iPhone); la caché de proceso nuevo reduce este coste, pero los tiempos no garantizan instalaciones prístinas.
- La forma adicional de previsualización incrementa el trabajo de especialización incluso si el host usa solo el modo de calidad.
- El modo dual realiza trabajo adicional: las actualizaciones cortas consumen mucha memoria y no son siete veces más baratas que las de calidad.
- Las trazas no establecen el dispositivo para todas las invocaciones joint-only (solo 1 de 124 ámbitos contenía una predicción en ANE) ni miden ocupación de ALU, ancho de banda de memoria o energía.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible; deben evaluarse con el checkpoint oficial de NVIDIA como referencia de corrección.
- Licencia `nvidia-open-model-license`: es necesario revisar sus términos antes de uso comercial; la etiqueta de Hugging Face figura como `other`.
- Los benchmarks de velocidad no incluyen la carga de PCM en el caso del Mac y excluyen preparación y warmup; no deben interpretarse como latencia de palabra ni como consumo energético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coder543/nemotron-speech-streaming-en-0.6b-coreai
- Modelo base en Hugging Face: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Revisión del modelo base usada: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b/tree/ebe59e5a817142986528bbbee5dba8db7b38ed50
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio de FluidAudio (referencia de velocidad): no disponible la URL en la información proporcionada; revisión `5c51c5c93afff0d89594a2a93c3103e790ba648c`
