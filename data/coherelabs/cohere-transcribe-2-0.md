# CohereLabs/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2 es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con 2.147 millones de parámetros, desarrollado por Cohere y Cohere Labs. Es el sucesor de `cohere-transcribe-03-2026` y añade tres capacidades nuevas respecto a su predecesor: marcas de tiempo a nivel de palabra con resolución de 10 ms, detección automática del idioma hablado y la posibilidad de generar transcripciones literales (verbatim) o limpias. Además, funciona como alineador forzado.

El modelo cubre 14 idiomas (nueve europeos, cuatro de Asia-Pacífico y árabe) y emplea una arquitectura Conformer encoder-decoder: un encoder FastConformer con embeddings posicionales rotatorios, normalización QK, SwiGLU y RMSNorm, acoplado a un decoder Transformer ligero con atención de consultas agrupadas. Dos cabezas auxiliares sobre el encoder se encargan de la temporización de palabras.

Su relevancia actual radica en que ofrece capacidades de transcripción con timestamps y alineación forzada bajo licencia Apache 2.0, algo poco habitual en modelos ASR de este tamaño, y con integración nativa en Transformers a partir de la versión 5.27.0. Existe además una variante Nano de 450 millones de parámetros con las mismas funciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder-decoder (FastConformer + decoder Transformer con GQA) |
| Parametros totales | 2.147.302.279 (aproximadamente 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada dividido automáticamente en fragmentos de más de 35 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entrada | onda de audio a espectrograma log-Mel, remuestreado a 16 kHz, multicanal promediado a mono |
| Salida | texto transcrito con marcas de tiempo opcionales a nivel de palabra |
| Deteccion de idioma | automática o forzada por parámetro |
| Modos de transcripcion | verbatim (conserva muletillas y repeticiones) o limpio |
| Tamano del repositorio | 4,3 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder. El encoder es un FastConformer que incorpora embeddings posicionales rotatorios, normalización QK, activaciones SwiGLU y RMSNorm para extraer representaciones acústicas. El decoder es un Transformer ligero con atención de consultas agrupadas (GQA) que genera los tokens de texto. Sobre el encoder se sitúan dos cabezas pequeñas que predicen la temporización de cada palabra con resolución de 10 ms, reutilizando la misma pasada del encoder que produce la transcripción.

El entrenamiento se realizó desde cero con un objetivo supervisado de entropía cruzada sobre los tokens de salida. Las dos cabezas de marcas de tiempo se entrenaron con CTC con riesgo de Bayes y entropía cruzada binaria respectivamente. La model card no especifica el número de tokens de audio utilizados, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas con transcripción de audio de cualquier duración (fragmentación automática por puntos de silencio en segmentos de más de 35 s).
- Detección automática del idioma hablado o selección manual mediante código de idioma.
- Generación de marcas de tiempo a nivel de palabra con resolución de 10 ms a partir de la misma pasada del encoder.
- Alineación forzada de transcripciones existentes con el audio.
- Dos modos de salida: transcripción literal (verbatim), que conserva muletillas y repeticiones, y transcripción limpia.
- Decodificación greedy por defecto, con búsqueda por haces configurable mediante `num_beams`.
- Procesamiento por lotes de múltiples audios (rutas, URLs o arrays de 16 kHz mono).
- Integración nativa en Transformers desde la versión 5.27.0 (Python 3.11+).
- No se menciona soporte de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Subtitulado automático de vídeo y audio: las marcas de tiempo a nivel de palabra con resolución de 10 ms permiten generar subtítulos sincronizados sin necesidad de un alineador externo, lo que simplifica pipelines de postproducción.
- Actas y transcripciones de reuniones: el modo limpio elimina muletillas y repeticiones, produciendo documentos legibles directamente, y la detección automática de idioma facilita reuniones multilingües sin configuración previa.
- Análisis de entrevistas y estudios cualitativos: el modo verbatim conserva el habla exacta del entrevistado, lo que resulta útil para investigación social y análisis del discurso donde las pausas y repeticiones son datos relevantes.
- Alineación forzada de corpus: al funcionar como alineador, permite sincronizar transcripciones humanas ya existentes con su audio para construir datasets de entrenamiento ASR o para verificación de calidad.
- Atención al cliente y centros de contacto: la transcripción de llamadas en 14 idiomas con timestamps permite indexar conversaciones, auditar cumplimiento y alimentar sistemas de análisis de sentimiento.
- Accesibilidad: generación de subtítulos en directo o diferidos para contenido audiovisual en español, inglés, francés, alemán y otros diez idiomas bajo licencia permisiva.
- Archivística y digitalización: transcripción por lotes de archivos de audio históricos o periodísticos con marcas temporales para búsqueda y catalogación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (probablemente fp16/bf16): en torno a 4-5 GB para los 2.147 millones de parámetros, más el overhead del runtime y del procesador de audio.
- GPU recomendadas: A100 o H100 para servir con alto throughput y procesamiento por lotes; RTX 4090, RTX 3090 o superiores para inferencia individual sin problemas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16; en cuantizaciones de 8 bits o 4 bits (si están disponibles) cabría en GPUs de 4-6 GB, aunque la información disponible no detalla los formatos de cuantización soportados.
- Opciones de despliegue: Transformers (nativo desde v5.27.0) para uso offline; para servicio en línea o inferencia por lotes de alto rendimiento, la model card remite a una sección específica de serving no incluida en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Timestamps | Alineacion forzada | Licencia |
|---|---|---|---|---|---|
| Cohere Transcribe 2 | 2B | 14 | sí (10 ms) | sí | Apache 2.0 |
| Cohere Transcribe 2 Nano | 450M | 14 | sí | sí | Apache 2.0 |
| Whisper large-v3 | no disponible en la información | no disponible en la información | sí (a nivel de segmento) | no | no disponible en la información |

La información proporcionada solo permite comparar con la variante Nano del mismo autor (450M parámetros, mismas funciones). No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de sesgos por idioma o acento; conviene auditar el rendimiento en dominios específicos antes de producción.
- Riesgo de alucinación: como todo modelo generativo ASR, puede producir texto plausible que no corresponde al audio, especialmente en segmentos con ruido o silencio; se recomienda validación en dominios críticos.
- La cobertura de 14 idiomas deja fuera la mayoría de lenguas del mundo; el rendimiento relativo entre idiomas no está documentado en la información disponible.
- El audio se remuestrea a 16 kHz y se promedia a mono, lo que descarta información de audio multicanal que podría ser útil en algunos escenarios.
- El procesamiento de audio de más de 35 s depende de la fragmentación automática por puntos de silencio; audios con ruido continuo o sin pausas claras podrían fragmentarse de forma subóptima.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero no se documentan garantías ni condiciones de atribución específicas más allá de las estándar de la licencia.
- Requiere Transformers 5.27.0 o superior y Python 3.11+, lo que puede limitar su integración en entornos con versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
