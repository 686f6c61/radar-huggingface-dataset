# injaneity/cohere-transcribe-2.0-nano-sg

## Resumen

cohere-transcribe-2.0-nano-sg es un ajuste fino (fine-tune) del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado por el usuario injaneity. Está especializado en inglés de Singapur, singlish y conversaciones con cambio de código (code-switching) entre inglés, mandarín, malayo y tamil. Con 456 millones de parámetros, se posiciona como una alternativa compacta para despliegue local y en dispositivos de borde (edge), manteniendo la licencia Apache 2.0 del modelo base.

El modelo aborda un problema concreto: los sistemas ASR genéricos rinden mal con las variedades del inglés singapurense y con el habla mezclada de varios idiomas, que son la norma en contextos reales de Singapur. Según la model card, sobre un conjunto de evaluación congelado de 582 clips y 8 particiones, el ajuste reduce el error (MER) del Nano sin ajustar del 32,70 % al 18,91 % en la métrica All-8 verbatim, superando también a Qwen3-ASR-1.7B (22,70 %) y al Cohere 2B base (23,46 %) con cuatro veces menos parámetros.

Es relevante ahora porque demuestra que un modelo de 450M puede superar a alternativas de 1,7B y 2B en un dominio específico mediante ajuste fino selectivo y una estrategia de "souping" de pesos, con un coste de entrenamiento declarado de 1,59 dólares en una H100 durante unos 13 minutos. El modelo incluye además un léxico de entidades de Singapur (68.161 entradas) para reordenación opcional sin LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (cohere_asr_v2), 24 capas de encoder y 4 de decoder |
| Parametros totales | 455.985.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, zh, ms, ta (con soporte de code-switching entre ellos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 896 MiB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de 24 capas de encoder y 4 de decoder, con subsampler y una cabeza de alineación (alignment head). El ajuste fino emplea una estrategia de tasa de aprendizaje diferencial sobre todas las 24 capas del encoder: 6e-6 para las capas 0 a 5 y 2e-5 para las capas 6 a 23, con 4e-5 para el decoder y los embeddings. El subsampler y la cabeza de alineación (taps 8 y 18) permanecieron congelados durante el entrenamiento.

Los datos de entrenamiento proceden de 76.927 registros auditados del corpus IMDA NSC (MERaLiON/Multitask-National-Speech-Corpus-v1), complementados con recortes En–Zh de menos de 4 segundos, anclas limpias y anclas de silencio. El proceso completo se ejecutó en una H100 en aproximadamente 13 minutos, con un coste declarado de 1,59 dólares en Modal. Tras el ajuste se aplicó un "weight souping" con mezcla del 75 % de R2 y 25 % de R5, restaurando las BatchNorm de R2. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre transcripciones.

## Capacidades

- Reconocimiento automático del habla en inglés de Singapur, singlish y conversaciones con cambio de código entre inglés, mandarín, malayo y tamil.
- Dos modos de transcripción: "clean" (limpieza de disfluencias y formato) y "verbatim" (transcripción literal).
- Manejo de entidades locales de Singapur gracias al léxico opcional sg_gazetteer.json (68.161 entradas) con reordenación Method A sin LLM.
- Robustez ante ruido: en la partición sg_noisy_5db obtiene 10,41 % MER, frente al 23,52 % del Nano sin ajustar.
- Baja tasa de alucinación declarada: 0,34 % sobre los 582 clips de evaluación.
- Integración con transformers mediante AutoModelForSpeechSeq2Seq y AutoProcessor, con decodificación por haces (num_beams=3).
- Paquete de conveniencia cohere_transcribe_sg con la clase SingaporeTranscriber.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Transcripción de notas de voz y mensajes de audio en aplicaciones de mensajería: el modelo está entrenado sobre habla conversacional de Singapur y admite el modo "clean" para eliminar disfluencias, lo que lo hace adecuado para convertir audios de usuario en texto legible.
- Subtitulado de medios locales: la partición sg_real_media (92 clips verbatim) y la métrica Clean-4 Real SG Media (12,74 % MER) indican un rendimiento razonable en contenido audiovisual de Singapur, útil para generar subtítulos automáticos.
- Atención al cliente en centros de contacto singapurenses: el soporte de code-switching inglés-mandarín-malayo-tamil permite transcribir llamadas donde el cliente alterna idiomas, algo frecuente en la región.
- Despliegue en dispositivos de borde: con 456M parámetros y pesos BF16 de 896 MiB, cabe en hardware modesto y puede ejecutarse localmente sin depender de la nube, lo que resulta útil para grabadoras o asistentes de voz embebidos.
- Investigación lingüística y anotación de corpus: la salida verbatim y la baja tasa de alucinación (0,34 %) facilitan la transcripción fiel para estudios sociolingüísticos del singlish.
- Sistemas de accesibilidad: transcripción en tiempo casi real de conversaciones multilingües para personas con dificultades auditivas en entornos donde se mezclan inglés y lenguas maternas.
- Pipelines de análisis de reuniones: la combinación de modo clean y el léxico de entidades permite extraer actas con nombres propios y lugares de Singapur correctamente escritos.

## Benchmarks y rendimiento

Resultados sobre el conjunto congelado de 582 clips y 8 particiones (MER %, menor es mejor; decodificación ciega con 3 haces):

| Particion (n) | Nano sin ajustar | Qwen3-ASR 1.7B | Cohere 2B base | Nano SG (solo) | Nano SG (+ Method A) |
|---|---|---|---|---|---|
| sg_read_phonetic (100) | 5,48 | 4,98 | 4,98 | 5,69 | 5,76 |
| sg_local_entities (100) | 38,08 | 21,00 | 32,86 | 12,81 | 11,63 |
| sg_conversational (60) | 24,14 | 23,81 | 21,63 | 19,73 | 19,73 |
| sg_code_switching (60) | 37,54 | 36,11 | 32,94 | 25,44 | 25,44 |
| sg_noisy_5db (50) | 23,52 | 13,64 | 17,41 | 10,41 | 10,59 |
| seame_sg_cs (60) | 88,38 | 38,42 | 34,39 | 28,91 | 29,04 |
| sg_real_media (92, verbatim) | 29,56 | 27,74 | 28,16 | 32,74 | 32,74 |
| edacc_anchor (60) | 14,92 | 15,90 | 15,30 | 15,52 | 15,83 |
| NSC-4 Macro MER | 26,31 | 21,48 | 23,10 | 15,92 | 15,64 |
| All-8 Verbatim MER | 32,70 | 22,70 | 23,46 | 18,91 | 18,84 |
| All-8 Hybrid MER | no disponible | no disponible | no disponible | 18,01 | 17,95 |
| Clean-4 Real SG Media | no disponible | 15,12 | 11,46 | 12,74 | 12,74 |
| Tasa de alucinacion (582 clips) | 1,55 % | 0,52 % | 0,69 % | 0,34 % | 0,34 % |

Los intervalos de confianza bootstrap pareados al 95 % (5.000 remuestreos) frente a Qwen3-ASR-1.7B son de −4,91 a −2,80 pp en All-8 y de −6,90 a −4,26 pp en NSC-4; frente a Cohere 2B base, de −5,75 a −3,41 pp en All-8 y de −8,81 a −5,60 pp en NSC-4.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan unos 896 MiB, por lo que la inferencia cabe holgadamente en GPUs con 4 GB o más.
- GPU recomendadas: H100 o A100 para procesamiento por lotes de alto rendimiento; RTX 4090, RTX 3090 o RTX 4060 Ti para uso individual.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM; también es viable en CPU para audios cortos.
- Opciones de despliegue: transformers (AutoModelForSpeechSeq2Seq), el paquete cohere_transcribe_sg, y endpoints compatibles (tag endpoints_compatible). No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El léxico opcional añade 1,7 ms por clip según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-8 MER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-sg | 456M | no disponible | 18,91 % | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 456M | no disponible | 32,70 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B | 1,7B | no disponible | 22,70 % | no disponible | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 | 2B (aproximado) | no disponible | 23,46 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El ajuste está especializado en variedades de Singapur; su rendimiento en otras variedades del inglés o en habla no singapurense no se ha evaluado y podría degradarse respecto al modelo base.
- El rendimiento en tamil es notablemente peor que en el resto de idiomas: 41,42 % MER en la subpartición tamil de code-switching, frente al 19,24 % en mandarín.
- En la partición sg_real_media (verbatim) el modelo empeora respecto al Nano sin ajustar (32,74 % frente a 29,56 %), lo que indica una posible regresión en medios reales.
- Existe riesgo de alucinación, aunque declarado en solo el 0,34 %; en produccion conviene validar salidas en audios muy ruidosos o con silencios largos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni se documentan sesgos específicos más allá de los derivados del corpus IMDA NSC.
- No se documentan la longitud de contexto ni los tipos de cuantización, lo que limita la planificación de despliegues con cuantización de 4 u 8 bits.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/injaneity/cohere-transcribe-2.0-nano-sg
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo hermano de 2B: https://huggingface.co/injaneity/cohere-transcribe-2.0-sg
- Repositorio de codigo, CLI y suite de evaluacion: https://github.com/injaneity/cohere-transcribe-2-sg
- Dataset de entrenamiento: https://huggingface.co/datasets/MERaLiON/Multitask-National-Speech-Corpus-v1
- Modelo comparado Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo comparado Cohere 2B: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
