# FastFlowLM/Qwen3-ASR-1.7B-NPU2

## Resumen

Qwen3-ASR-1.7B-NPU2 es una variante del modelo de reconocimiento automático de voz Qwen3-ASR-1.7B, desarrollado por el equipo Qwen (Alibaba) y redistribuido por FastFlowLM bajo el identificador `FastFlowLM/Qwen3-ASR-1.7B-NPU2`. Se trata de un modelo de 1.700 millones de parámetros especializado en transcripción de voz y identificación de idioma, con soporte para 30 idiomas y 22 dialectos chinos, además de acentos del inglés de distintas regiones. El sufijo NPU2 sugiere una adaptación orientada a aceleradores NPU, aunque la model card no detalla las modificaciones concretas respecto al modelo original.

El modelo se construye sobre la base multimodal Qwen3-Omni y emplea datos de entrenamiento de voz a gran escala. Según la documentación del autor, la versión de 1.7B alcanza rendimiento de vanguardia entre los modelos ASR de código abierto y compite con las API comerciales más potentes. Su relevancia actual radica en que ofrece una alternativa abierta (licencia Apache 2.0) para transcripción en producción, con inferencia unificada en modo streaming y offline, y soporte para audio largo.

El repositorio ocupa 3,9 GB y no registra descargas ni valoraciones en el momento de la consulta, lo que indica que es una publicación reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR basado en Qwen3-Omni; detalles de capas no especificados) |
| Parametros totales | 1.7B (según el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 30 idiomas (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro) y 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 3,9 GB; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

La model card indica que la familia Qwen3-ASR (1.7B y 0.6B) se apoya en la capacidad de comprensión de audio del modelo fundacional Qwen3-Omni y se entrena con datos de voz a gran escala. No se especifican el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La arquitectura concreta (transformer, híbrida, etc.) no se detalla en la información disponible.

Como innovaciones destacables, el autor menciona la inferencia unificada de streaming y offline con un único modelo, el soporte para transcribir audio largo y la inclusión de un componente complementario, Qwen3-ForcedAligner-0.6B, que predice timestamps para unidades arbitrarias en hasta 5 minutos de voz en 11 idiomas y supera en precisión a modelos de alineación forzada end-to-end. También se publica un toolkit de inferencia con backend vLLM para batch, serving asíncrono y streaming.

## Capacidades

- Reconocimiento automático de voz (ASR) en modo offline y streaming con un solo modelo.
- Identificación de idioma integrada (language identification) para 30 idiomas.
- Soporte de 22 dialectos chinos (Anhui, Dongbei, Fujian, Gansu, Guizhou, Hebei, Henan, Hubei, Hunan, Jiangxi, Ningxia, Shandong, Shaanxi, Shanxi, Sichuan, Tianjin, Yunnan, Zhejiang, cantonés con acento de Hong Kong y de Guangdong, wu, minnan).
- Reconocimiento de acentos del inglés de múltiples países y regiones.
- Transcripción de voz cantada, canciones y audio con música de fondo (BGM).
- Transcripción de audio largo.
- Predicción de timestamps mediante el modelo complementario Qwen3-ForcedAligner-0.6B (11 idiomas, hasta 5 minutos).
- Integración con vLLM para inferencia en batch y serving asíncrono.
- No se mencionan capacidades de tool calling, agentes, visión ni modo de razonamiento en la información disponible.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa audio largo y mantiene calidad en entornos acústicos complejos, lo que permite generar actas automáticas de reuniones multi-participante con identificación de idioma.
- Subtitulado y doblaje de vídeo: gracias al soporte de streaming y a Qwen3-ForcedAligner-0.6B para timestamps, se pueden generar subtítulos sincronizados en 11 idiomas a partir de audio de hasta 5 minutos por segmento.
- Atención al cliente por voz: la identificación de idioma integrada y los 30 idiomas soportados permiten enrutar llamadas multilingües y transcribir conversaciones en tiempo real con backend vLLM.
- Análisis de contenido musical y podcasts: el modelo reconoce voz cantada y canciones con música de fondo, útil para indexar y buscar contenido en plataformas de audio.
- Accesibilidad y transcripción en directo: el modo streaming facilita la generación de transcripciones en vivo para personas con discapacidad auditiva en eventos y clases.
- Procesamiento de audio en dialectos chinos: los 22 dialectos cubiertos permiten transcribir contenido regional que los modelos ASR genéricos suelen fallar, por ejemplo en centros de atención telefónica en China.
- Pipeline de datos para entrenamiento de modelos de voz: la salida con timestamps y la inferencia en batch con vLLM permiten etiquetar grandes volúmenes de audio para otros proyectos de machine learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card afirma que la versión de 1.7B alcanza rendimiento de vanguardia entre modelos ASR de código abierto y compite con API comerciales, y que la versión de 0.6B alcanza 2000 veces de throughput con concurrencia de 128, pero no se incluyen tablas numéricas de MMLU, WER u otras métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 1.7B en precisión completa (FP16) requiere aproximadamente 3,4 GB solo para pesos, más memoria para activaciones y audio; en cuantización de 8 bits rondaría los 1,7 GB, pero estos cálculos no están confirmados por el autor.
- GPU recomendadas: no especificadas. El autor recomienda FlashAttention 2 para reducir memoria y acelerar la inferencia, especialmente con entradas largas y batches grandes.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más de VRAM en cuantización, aunque no hay datos oficiales.
- Opciones de despliegue: paquete `qwen-asr` con backend transformers y backend vLLM; imagen Docker oficial; integración con vLLM para batch y streaming. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: la versión 0.6B alcanza 2000 veces de throughput con concurrencia de 128 según el autor; no hay cifras para la versión 1.7B.
- La variante NPU2 sugiere despliegue en aceleradores NPU, pero no se detallan requisitos ni compatibilidades.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B (original) | 1.7B | No disponible | 30 idiomas + 22 dialectos | Apache 2.0 | Hugging Face / ModelScope |
| Qwen3-ASR-0.6B | 0.6B | No disponible | 30 idiomas + 22 dialectos | Apache 2.0 | Hugging Face / ModelScope |
| Qwen3-ASR-1.7B-NPU2 | 1.7B | No disponible | No especificado en la ficha (hereda del original) | Apache 2.0 | Hugging Face (FastFlowLM) |
| Whisper large-v3 | 1.55B | No disponible | ~99 idiomas | MIT | OpenAI / Hugging Face |

La comparativa con Whisper large-v3 es orientativa por tamaño similar (1,55B frente a 1,7B), pero no se dispone de datos de rendimiento comparativos en la información proporcionada. El modelo original Qwen3-ASR-1.7B es la referencia directa; la variante NPU2 no documenta diferencias funcionales respecto a él.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se cuantifica; como todo modelo ASR, puede generar transcripciones incorrectas en audio con ruido extremo o voces superpuestas.
- Limitaciones de contexto o idioma: aunque soporta 30 idiomas y 22 dialectos chinos, no se especifica la cobertura de acentos fuera del inglés ni el rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: el repositorio no tiene descargas ni valoraciones, lo que sugiere que no ha sido validado por la comunidad; la variante NPU2 no documenta sus cambios respecto al modelo original; no hay datos de benchmarks ni de requisitos de hardware específicos para esta variante.
- La model card no detalla el formato de pesos ni los tipos de cuantización disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Qwen3-ASR-1.7B-NPU2
- Repositorio GitHub del proyecto: https://github.com/QwenLM/Qwen3-ASR
- Paper referenciado en tags: arxiv:2601.21337 (no se dispone de URL directa verificada en la información)
- Modelos originales en Hugging Face: Qwen/Qwen3-ASR-1.7B, Qwen/Qwen3-ASR-0.6B, Qwen/Qwen3-ForcedAligner-0.6B (referenciados en la model card)
- ModelScope: mismos identificadores que en Hugging Face (referenciados en la model card)
