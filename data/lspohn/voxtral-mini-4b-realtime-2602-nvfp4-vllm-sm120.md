# lspohn/Voxtral-Mini-4B-Realtime-2602-NVFP4-vLLM-SM120

## Resumen

Voxtral Mini 4B Realtime 2602 NVFP4 es una cuantización de tipo parcial del checkpoint de reconocimiento de voz en tiempo real Voxtral Mini 4B Realtime 2602 de Mistral AI, publicada por Lucas Spohn (Idana AG, Friburgo). El modelo original combina un encoder de audio con un decoder transformer de 4B parámetros y está diseñado para transcripción de flujo continuo (streaming) con baja latencia, no para transcripción por lotes offline. Esta versión cuantizada sustituye las proyecciones MLP del decoder por pesos NVFP4 (4 bits) manteniendo encoder, atenciones, embeddings, normalizaciones y cabeza de salida en BF16, con activaciones BF16 en todos los tokens (esquema W4A16).

El interés de esta ficha no está en el modelo base, sino en la ingeniería de despliegue: el autor empaqueta un plugin de cuantización para vLLM 0.33.0 orientado exclusivamente a GPUs SM120 (familia Blackwell consumer, incluidas RTX 5070 Ti, 5080 y 5090), con kernel Marlin y caché KV en FP8 E4M3. Según las mediciones del autor en una RTX 5070 Ti de 16 GiB, la carga del modelo pasa de 8,43 GiB a 5,52 GiB (un 35 % menos) y el throughput mejora entre un 31 % y un 43 % según el número de clientes concurrentes, con un impacto en calidad de ±0,16 puntos porcentuales de WER sobre el conjunto de evaluación FLEURS de 2.000 grabaciones.

Es relevante ahora porque demuestra que es viable servir ASR en tiempo real con múltiples streams concurrentes en una GPU de consumo, algo que hasta hace poco requería hardware de datacenter. La contrapartida es una dependencia fuerte de la arquitectura SM120 y de una versión concreta de vLLM, lo que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio + decoder transformer (Voxtral Realtime); cuantización parcial NVFP4 en 78 proyecciones MLP del decoder |
| Parametros totales | 4B (modelo base Voxtral Mini 4B Realtime) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 posiciones (configuración del launcher) |
| Tipos de cuantizacion | NVFP4 (pesos MLP, W4A16) + BF16 (resto de pesos) + FP8 E4M3 (caché KV) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo para vLLM, con plugin de cuantización propietario) |

## Arquitectura y entrenamiento

El modelo base Voxtral Mini 4B Realtime 2602 es un sistema de reconocimiento automático del habla desarrollado por Mistral AI, con un encoder acústico que procesa audio PCM y un decoder transformer autorregresivo de 4B parámetros. Está optimizado para inferencia en streaming: recibe audio a 16 kHz en mono PCM16 y emite transcripciones de forma incremental. Los detalles de preentrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación de esta publicación es la estrategia de cuantización parcial: solo se cuantizan a NVFP4 las proyecciones gate, up y down de las 26 capas MLP del decoder (78 lineales en total), mientras que encoder, atenciones, embeddings, normalizaciones y cabeza de salida permanecen en BF16. Las activaciones se mantienen en BF16 en todas las posiciones de token (W4A16), lo que preserva la estabilidad numérica del encoder acústico y de la atención. La caché KV se almacena en FP8 E4M3 por defecto. El runtime usa el kernel Marlin de vLLM 0.33.0 con grafos `FULL_DECODE_ONLY`, límite de 128 tokens por lote y un plugin de cuantización propio (`idana_voxtral_vllm_nvfp4`) que debe instalarse antes de cargar el checkpoint. El launcher incluye gestión térmica: pausa a 80 °C durante al menos 15 minutos y reanuda a 75 °C o menos.

## Capacidades

- Reconocimiento automático del habla en streaming para alemán e inglés, con entrada de audio mono PCM16 a 16 kHz.
- Transcripción concurrente de múltiples streams (probado con 8 streams de 150–165 segundos y 32 streams cortos de 10–16 segundos).
- Procesamiento por lotes de ficheros WAV mediante la CLI `voxtral-nvfp4-transcribe`, con conexiones concurrentes independientes por fichero.
- Modo `--unpaced` para enviar audio tan rápido como sea posible, útil para transcripción de ficheros ya grabados.
- Servidor compatible con endpoint WebSocket `/v1/realtime` en `ws://127.0.0.1:8000/v1/realtime`, con nombre de modelo `voxtral`.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (el modelo está especializado en ASR).
- Capacidades de visión o audio más allá del ASR: no disponible.

## Casos de uso

- Subtitulado en directo de reuniones y webinars en alemán o inglés: el modelo acepta audio en streaming y mantiene hasta 8 streams concurrentes con una latencia de finalización máxima de 1,058 s en las pruebas del autor, lo que encaja con la generación de subtítulos casi en tiempo real en una sola RTX 5070 Ti.
- Transcripción de llamadas de atención al cliente: con 8 conexiones simultáneas verificadas y un throughput mediano de 48,56 segundos de audio por segundo de reloj en modo sin ritmo, un único servidor puede procesar la cola de grabaciones de un turno de soporte en minutos.
- Archivo y documentación de entrevistas o sesiones clínicas: la CLI permite pasar varios WAV en una sola invocación con conexiones independientes, adecuada para procesar lotes de grabaciones pregrabadas sin infraestructura adicional.
- Prototipado de asistentes de voz en local: el endpoint WebSocket `/v1/realtime` y el servidor compatible con vLLM permiten integrar el modelo en pipelines de agentes conversacionales que necesiten ASR de baja latencia sin enviar audio a la nube.
- Investigación en ASR y evaluación de cuantización: el checkpoint incluye `EVALUATION.md` con intervalos de confianza y errores por idioma sobre 42.648 palabras de referencia, lo que facilita reproducir y comparar el impacto de NVFP4 frente a BF16.
- Despliegue en estaciones de trabajo con GPU consumer: al reducir la asignación de carga a 5,52 GiB y dejar el servidor completo en unos 13,4 GiB de 16 GiB, cabe junto a otros servicios en una RTX 5070 Ti, algo inviable con el checkpoint BF16 en el mismo presupuesto.
- Transcripción de streams cortos de alta concurrencia (por ejemplo, fragmentos de 10–16 segundos en un pipeline de moderación de audio): las pruebas con 32 clientes y tres cohortes completaron 96/96 peticiones con p95 de 0,599 s.

## Benchmarks y rendimiento

Mediciones del autor sobre una RTX 5070 Ti (SM120), con ajustes de vLLM/Triton equivalentes y el mismo presupuesto de GPU:

| Metrica | BF16 pesos + BF16 KV | NVFP4 pesos + FP8 KV |
|---|---:|---:|
| VRAM de carga del modelo | 8,43 GiB | 5,52 GiB (−35 %) |
| Throughput, 1 cliente | 1,00x | 1,312x |
| Throughput, 2 clientes | 1,00x | 1,348x |
| Throughput, 4 clientes | 1,00x | 1,418x |
| Throughput, 8 clientes | 1,00x | 1,426x |
| WER alemán (1.000 grabaciones) | 4,987 % | 5,143 % (+0,156 pp) |
| WER inglés (1.000 grabaciones) | 5,165 % | 5,006 % (−0,158 pp) |

Otras mediciones reportadas:

| Prueba | Resultado |
|---|---|
| 8 streams simultáneos de 150–165 s | Todos completan; retardo máximo de finalización 1,058 s |
| 32 streams de 10–16 s, tres cohortes | 96/96 completan; p95 0,599 s, máximo 0,612 s |
| Throughput fijo a 32 clientes, seis ejecuciones | Mediana 48,56 s de audio por segundo de reloj |
| Ganancia de FP8 KV sobre NVFP4 + BF16 KV a 32 clientes | 5,3 % (IC 95 % pareado 2,9–7,6 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por tratarse de un modelo ASR. La evaluación de calidad se realizó sobre las mismas 2.000 grabaciones FLEURS ya evaluadas previamente, no sobre un conjunto independiente nuevo; 19 de los 34 errores ingleses evitados provienen de una salida BF16 previamente vacía.

## Requisitos de hardware

- VRAM de carga del modelo: 5,52 GiB con NVFP4 + FP8 KV, frente a 8,43 GiB en BF16 + BF16 KV.
- VRAM total del servidor en la configuración probada: aproximadamente 13,4 GiB de 16 GiB, con un pool reservado de 2 GiB para otros servicios y margen.
- GPU objetivo: arquitectura SM120 exclusivamente (RTX 5070 Ti, RTX 5080, RTX 5090 y RTX PRO Blackwell con SM120). El plugin rechaza otras arquitecturas; B200/GB200 (SM100) y B300/GB300 (SM103) no están soportados.
- Cabe en GPU consumer: sí, verificado en RTX 5070 Ti de 16 GiB. Otras tarjetas SM120 con VRAM suficiente se consideran compatibles, aunque su rendimiento no se ha medido.
- Despliegue: vLLM 0.33.0 con kernel Marlin, plugin `idana_voxtral_vllm_nvfp4` 0.2.0, Python 3.12, CUDA 13 y Linux. El launcher `voxtral-nvfp4-serve` configura contexto 8192, límite de 128 tokens por lote y grafos `FULL_DECODE_ONLY`.
- Throughput: 48,56 s de audio por segundo de reloj a 32 clientes en modo sin ritmo; 1,31–1,43x respecto a BF16 según concurrencia.
- Latencia de finalización: máximo 1,058 s con 8 streams largos; p95 de 0,599 s con 32 streams cortos.
- Gestión térmica incluida: pausa a 80 °C durante al menos 15 minutos y reanudación a 75 °C o menos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|---|
| Voxtral Mini 4B Realtime 2602 NVFP4 (esta ficha) | 4B | 8192 | de, en | Apache 2.0 | SM120, RTX 5070 Ti 16 GiB | Plugin vLLM propio, caché KV FP8, 8 streams concurrentes probados |
| Voxtral Mini 4B Realtime 2602 (BF16, Mistral AI) | 4B | no disponible | de, en | Apache 2.0 | GPU con suficiente VRAM | Referencia de calidad; 8,43 GiB de carga, 1,00x throughput base |
| Voxtral Mini 4B Realtime 2602 NVFP4 MLP SM120 (variante Transformers) | 4B | no disponible | de, en | Apache 2.0 | SM120 | Alternativa nativa en Transformers del mismo autor, con cargador secuencial |

No se dispone de datos de benchmarks comparativos con otros sistemas ASR (Whisper, Parakeet, etc.) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 solo está soportada en GPUs SM120; el plugin rechaza explícitamente otras arquitecturas, incluidas las de datacenter Blackwell (SM100 y SM103). No es portable a A100, H100 ni a GPUs AMD.
- Dependencia de una versión concreta de vLLM (0.33.0), del kernel Marlin y de un plugin propietario; las actualizaciones de vLLM pueden romper la compatibilidad.
- Solo soporta alemán e inglés; no hay evidencia de calidad en otros idiomas.
- El modelo está especializado en ASR: no es adecuado para generación de texto general, razonamiento, código, tool calling ni tareas de agente.
- El contexto de 8192 posiciones impone un techo finito de duración de stream; las pruebas largas cubren 150–165 segundos, no sesiones ilimitadas. Los niveles de concurrencia 9–15 no se han medido.
- Con 16 streams largos las peticiones terminaron muy por encima del objetivo de 2 s de finalización, y las pruebas de 24 y 32 streams largos agotaron el tiempo. El throughput con cohortes cortas no demuestra capacidad sostenida para 32 conversaciones largas.
- La evaluación de calidad no es una confirmación independiente: reutiliza las mismas 2.000 grabaciones FLEURS ya evaluadas, y 19 de los 34 errores ingleses evitados proceden de una única salida BF16 previamente vacía. El WER alemán empeora 0,156 pp.
- Riesgo de alucinación y de errores de transcripción inherente a los sistemas ASR, especialmente en audio con ruido, acentos no nativos o solapamiento de hablantes; no hay datos específicos sobre sesgos demográficos en la información disponible.
- La licencia Apache 2.0 permite uso comercial del checkpoint, pero conviene verificar las condiciones del modelo base de Mistral AI y del plugin de cuantización antes de desplegar en producción.
- El launcher aplica pausas térmicas a 80 °C; en entornos con refrigeración insuficiente el throughput efectivo puede caer de forma notable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lspohn/Voxtral-Mini-4B-Realtime-2602-NVFP4-vLLM-SM120
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Variante nativa en Transformers del mismo autor: https://huggingface.co/lspohn/Voxtral-Mini-4B-Realtime-2602-NVFP4-MLP-SM120
- Perfil del autor: https://huggingface.co/lspohn
- Documento de evaluación del repositorio: `EVALUATION.md` (incluido en el repo de Hugging Face)
- vLLM: https://github.com/vllm-project/vllm
- uv (gestor de entornos usado en el quick start): https://docs.astral.sh/uv/
