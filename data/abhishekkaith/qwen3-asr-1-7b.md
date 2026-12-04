# abhishekkaith/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) desarrollado por el equipo Qwen de Alibaba. Forma parte de la familia Qwen3-ASR, junto con la variante Qwen3-ASR-0.6B, y se construye sobre la base del modelo fundacional multimodal Qwen3-Omni, aprovechando su capacidad de comprensión de audio. El modelo aborda dos tareas en un único sistema: identificación de idioma y transcripción de voz, cubriendo 30 idiomas y 22 dialectos chinos.

La ficha que nos ocupa corresponde a `abhishekkaith/Qwen3-ASR-1.7B`, una copia no oficial y sin modificaciones del modelo original `Qwen/Qwen3-ASR-1.7B` en la revisión `7278e1e70fe206f11671096ffdd38061171dd6e5`. El autor de la copia la mantiene para garantizar que todas las máquinas descarguen exactamente los mismos ficheros. No es un lanzamiento oficial y los creadores originales no lo respaldan.

El modelo tiene 2.349.217.408 parámetros reales según los pesos en safetensors (4,7 GB de repositorio) y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que, según la model card original, alcanza un rendimiento de estado del arte entre los modelos ASR de código abierto y resulta competitivo con las APIs comerciales propietarias más potentes, con soporte unificado de inferencia en streaming y offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-Omni (modelo fundacional multimodal con comprensión de audio); detalles especificos de la arquitectura no disponibles |
| Parametros totales | 2.349.217.408 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30 idiomas (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro) y 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo más allá de indicar que se apoya en la capacidad de comprensión de audio del modelo fundacional Qwen3-Omni. Se trata, por tanto, de un modelo de ASR construido sobre un backbone multimodal, no de un transformer ASR clásico. La familia incluye además Qwen3-ForcedAligner-0.6B, un modelo complementario de alineamiento forzado que predice marcas de tiempo para unidades arbitrarias en hasta 5 minutos de audio en 11 idiomas.

El entrenamiento se realizó con datos de voz a gran escala, según la model card. No se especifica el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación específicas. Sí se destaca la unificación de inferencia en streaming y offline en un solo modelo, el soporte de audio largo y un toolkit de inferencia propio que incluye inferencia por lotes con vLLM, servicio asíncrono, streaming y predicción de marcas de tiempo.

## Capacidades

- Identificación de idioma y reconocimiento de voz en 30 idiomas, incluyendo acentos de inglés de múltiples países y regiones.
- Reconocimiento de 22 dialectos chinos (Anhui, Dongbei, Fujian, Gansu, Guizhou, Hebei, Henan, Hubei, Hunan, Jiangxi, Ningxia, Shandong, Shaanxi, Shanxi, Sichuan, Tianjin, Yunnan, Zhejiang, cantonés con acento de Hong Kong y de Guangdong, wu y minnan).
- Transcripción de voz, voz cantada y canciones con música de fondo (BGM).
- Inferencia unificada en modo streaming y offline con un único modelo.
- Transcripción de audio largo.
- Predicción de marcas de tiempo mediante el modelo complementario Qwen3-ForcedAligner-0.6B (hasta 5 minutos de audio en 11 idiomas).
- Robustez en entornos acústicos complejos y patrones de texto desafiantes, según la model card.
- Toolkit de inferencia con backend transformers y backend vLLM, con soporte de inferencia por lotes, servicio asíncrono y streaming.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo transcribe con marcas de tiempo mediante Qwen3-ForcedAligner-0.6B, lo que permite generar subtítulos sincronizados para contenido en 30 idiomas y dialectos chinos.
- Transcripción de reuniones y actas: con soporte de audio largo e inferencia en streaming, puede transcribir conversaciones multi-participante en tiempo real o de forma diferida.
- Atención al cliente por voz: la identificación de idioma integrada permite enrutar llamadas automáticamente y transcribir la conversación sin un paso previo de detección de idioma.
- Análisis de contenido musical y podcasts: al soportar voz cantada y canciones con BGM, es adecuado para indexar y buscar contenido en plataformas de audio.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos multilingües y con acentos diversos.
- Procesamiento por lotes a gran escala: el backend vLLM permite servir transcripciones masivas con throughput alto; la variante 0.6B de la familia alcanza 2000 veces de throughput con concurrencia 128, lo que orienta sobre la escalabilidad de la familia.
- Investigación lingüística y dialectología: la cobertura de 22 dialectos chinos facilita estudios de variación dialectal y corpus anotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que el modelo alcanza rendimiento de estado del arte entre modelos ASR de código abierto y es competitivo con APIs comerciales propietarias, pero no incluye tablas con cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 2.349.217.408 parámetros, en precisión completa (fp16) los pesos ocuparían aproximadamente 4,7 GB, por lo que se necesita algo más de esa cifra para activaciones y buffers.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card; por tamaño de pesos, es plausible en GPUs de consumo con suficiente VRAM, pero no hay confirmación oficial.
- Opciones de despliegue: paquete `qwen-asr` (backend transformers y backend vLLM), imagen Docker oficial, vLLM para inferencia por lotes y servicio asíncrono, y descarga de pesos vía ModelScope o Hugging Face CLI.
- Latencia y throughput: no disponible para el modelo 1.7B; la model card cita 2000 veces de throughput con concurrencia 128 para la variante 0.6B.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Modo de inferencia | Licencia |
|---|---|---|---|---|
| Qwen3-ASR-1.7B | 2.349.217.408 | 30 idiomas + 22 dialectos | Offline / streaming | Apache 2.0 |
| Qwen3-ASR-0.6B | no disponible | 30 idiomas + 22 dialectos | Offline / streaming | Apache 2.0 |
| Qwen3-ForcedAligner-0.6B | no disponible | 11 idiomas | NAR (alineamiento) | Apache 2.0 |

No se dispone de datos de benchmarks ni de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- La ficha corresponde a una copia no oficial del modelo original; no es un lanzamiento respaldado por los creadores.
- No se documentan sesgos conocidos, pero un modelo ASR multilingüe puede presentar disparidades de precisión entre idiomas y dialectos.
- Riesgo de alucinación en la transcripción: no se documenta en la model card; conviene validar en producción, especialmente con audio ruidoso o con BGM.
- La cobertura de dialectos se limita a variedades del chino; otros dialectos regionales no están soportados.
- No se especifican limitaciones de longitud de contexto ni de duración máxima de audio para el modelo principal (el alineador admite hasta 5 minutos).
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de una copia conviene verificar la procedencia y la integridad de los ficheros frente al repositorio original.
- No hay datos publicados de benchmarks que permitan verificar de forma independiente las afirmaciones de rendimiento.

## Enlaces

- Repositorio de la copia: https://huggingface.co/abhishekkaith/Qwen3-ASR-1.7B
- Modelo original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Revisión original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/tree/7278e1e70fe206f11671096ffdd38061171dd6e5
- Paper referenciado en los tags: arxiv:2601.21337
- Imagen de introducción: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/qwen3_asr_introduction.png
- Diagrama de arquitectura: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/overview.jpg
