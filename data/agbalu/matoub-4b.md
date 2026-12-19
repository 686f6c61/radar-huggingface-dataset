# agbalu/Matoub-4B

## Resumen

Matoub-4B es un modelo de síntesis de voz (text-to-speech) en cabilio (taqbaylit, código `kab`, escritura latina) desarrollado por el usuario agbalu. Convierte texto en cabilio en audio de 24 kHz de calidad de difusión y soporta clonación de voz zero-shot, es decir, imita la voz de un hablante a partir de una grabación de referencia corta, que puede estar en cabilio u otro idioma (clonación de voz entre idiomas). El modelo tiene 4.109.540.864 parámetros (4,11 B) y se entrenó sobre 384.960 pares de voz curados procedentes de Common Voice Kabyle.

La relevancia del modelo radica en que el cabilio es una lengua de bajos recursos, con pocos sistemas TTS disponibles y menos aún con clonación de voz. Matoub-4B emplea una representación de audio discreta de 8 codebooks que captura la fonología del cabilio, incluidas consonantes espirantizadas, faringalizadas, enfáticas y geminadas. Se distribuye en Hugging Face con arquitectura personalizada que requiere `trust_remote_code=True` y una licencia comunitaria propia (AƔBALU Community Model License 1.0) con restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arquitectura personalizada de text-to-speech (transformer backbone + vocoder neuronal), cargada con `trust_remote_code=True` |
| Parametros totales | 4.109.540.864 (4,11 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 posiciones |
| Tipos de cuantizacion | 4-bit NormalFloat (NF4) con bitsandbytes; el backbone se comprime y el vocoder permanece en alta precisión |
| Idiomas soportados | Cabilio (`kab`, taqbaylit); la referencia de voz puede estar en otro idioma |
| Licencia | AƔBALU Community Model License 1.0 (uso no comercial gratuito; uso comercial requiere acuerdo de pago) |
| Formato de pesos | safetensors (tamaño del repo: 8,8 GB) |

## Arquitectura y entrenamiento

El modelo es un sistema TTS de arquitectura personalizada que combina un backbone transformer con un vocoder neuronal. La salida de audio se genera a través de una representación de audio discreta de 8 codebooks, diseñada para representar la fonología del cabilio, incluyendo consonantes espirantizadas, faringalizadas, enfáticas y geminadas. El modelo se entrenó sobre 384.960 pares de voz curados de Common Voice Kabyle. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

El proceso de inferencia acepta texto objetivo en cabilio, audio de referencia y la transcripción exacta de ese audio en su idioma original. `generate()` produce una única locución con la escala de adaptador entrenada; no busca candidatos ni descarga verificadores de voz o ASR. Los textos que no caben en la ventana de 8.192 posiciones junto con la referencia se dividen y se unen, eliminando silencios iniciales y finales y recortando silencios internos superiores a 320 ms hasta 140 ms. La configuración de muestreo (temperatura 0,8, top_p 0,8, top_k 30, max_new_positions 1500) reside en `model.config.inference`.

## Capacidades

- Síntesis de voz en cabilio a 24 kHz con calidad de difusión.
- Clonación de voz zero-shot a partir de una grabación de referencia corta de un solo hablante.
- Clonación de voz entre idiomas: la referencia puede estar en cabilio, inglés, francés u otro idioma, siempre que se aporte su transcripción exacta en el idioma original.
- Representación fonológica específica del cabilio (consonantes espirantizadas, faringalizadas, enfáticas y geminadas).
- Generación de una locución por llamada, con informe de auditoría (`SpeechOutput.report`) que incluye duración, checksum, sampler y traza por segmento.
- Segmentación automática de textos largos que exceden la ventana de 8.192 posiciones.
- Cuantización NF4 para ejecución en GPU de consumo.
- No soporta tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada más allá de la referencia de voz.

## Casos de uso

- Producción de audio en cabilio: narración, diálogo y contenido hablado para medios, podcasts o audiolibros, aprovechando la síntesis a 24 kHz y la clonación de voz para mantener una voz consistente entre segmentos.
- Accesibilidad: lectores de pantalla e interfaces de voz para hablantes de cabilio, donde la clonación permite personalizar la voz del usuario a partir de una grabación corta.
- Aprendizaje de idiomas: material de pronunciación y referencias habladas de cabilio, usando el modelo para generar ejemplos con voces de referencia controladas.
- Investigación en voz: síntesis de voz entre idiomas y condicionamiento por referencia, con la representación discreta de 8 codebooks como objeto de estudio para lenguas de bajos recursos.
- Doblaje y localización de contenido: clonación de voz entre idiomas para adaptar material existente al cabilio manteniendo la identidad del hablante original, siempre que se cuente con su transcripción exacta.
- Prototipado de interfaces conversacionales en cabilio: integración en pipelines de TTS para asistentes o sistemas de atención en entornos de investigación y comunitarios, con cuantización NF4 para GPUs de 8 GB.

## Benchmarks y rendimiento

La model card reporta una validación sobre 16 locuciones de seis hablantes, cada una generada una vez con el sampler empaquetado. La similitud de hablante es el coseno de embeddings WavLM (`microsoft/wavlm-base-plus-sv`) y la fidelidad de transcripción se mide con Fadhma-300M.

| Metrica | Valor |
|---|---|
| Locuciones evaluadas | 16 |
| Terminadas | 15 / 16 |
| Coseno medio de voz | 0,881 |
| Exceso de CER sobre el suelo de audio real | 0,045 |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 8,8 GB en safetensors; en precisión completa se requiere aproximadamente 9-10 GB de VRAM más overhead. Con cuantización NF4 el backbone se comprime y el vocoder permanece en alta precisión, lo que permite ejecución en GPUs de 8 GB.
- GPU recomendadas: RTX 3060, T4 y portátiles con 8 GB para el modo NF4; GPUs de mayor memoria (A100, H100, RTX 4090) para precisión completa.
- Cabe en GPU de consumo: sí, con cuantización NF4 (la model card menciona explícitamente RTX 3060, T4 y GPUs de portátil de 8 GB).
- Opciones de despliegue: `transformers` (versión 5.17.0), `torch` 2.11.0, `torchaudio` 2.11.0, `soundfile`, `onnxruntime`; cuantización con `bitsandbytes` 0.50.2 y `accelerate` 1.15.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La salida es un tensor float en CPU a 24.000 Hz y `max_new_positions` limita las posiciones de codec generadas (no muestras de波形).

## Comparativa con modelos similares

No se dispone de información sobre modelos TTS comparables en cabilio en la información proporcionada. Como referencia de categoría (TTS con clonación de voz zero-shot), no se han encontrado datos comparativos publicados en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Matoub-4B | 4,11 B | 8.192 | AƔBALU Community Model License 1.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al entrenarse con Common Voice Kabyle, el modelo hereda la distribución de hablantes y acentos de ese corpus.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la síntesis puede producir errores de pronunciación o prosodia en textos fuera de la distribución de entrenamiento; el exceso de CER de 0,045 indica cierta degradación respecto a grabaciones humanas.
- Limitaciones de contexto o idioma: el texto objetivo debe estar en cabilio; la ventana de 8.192 posiciones obliga a segmentar textos largos. No hay una duración óptima de referencia establecida para esta versión.
- Restricciones de licencia: uso no comercial gratuito para desarrollo personal, educación, investigación y uso comunitario; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago. Las condiciones de Boson (Higgs) en `LICENSE` y `NOTICE` siguen aplicando y AƔBALU no puede ceder ni renunciar a los derechos comerciales de Boson.
- Caveats para producción: el modelo no es adecuado para identificación biométrica, suplantación de identidad ni aplicaciones críticas de seguridad. `generate()` no busca candidatos ni descarga verificadores; la calidad depende de la referencia de audio (voz clara, continua, un solo hablante, sin música de fondo, voces superpuestas ni reverberación fuerte) y de la exactitud de `reference_text`. La arquitectura personalizada requiere `trust_remote_code=True`, lo que implica ejecutar código del autor.

## Enlaces

- Hugging Face: https://huggingface.co/agbalu/Matoub-4B
- Licencia del modelo: https://huggingface.co/agbalu/Matoub-4B/resolve/main/LICENSE-MODEL
- Contacto comercial: abderahmane.ainouche.ai@gmail.com
- Modelo de verificación de hablante citado: https://huggingface.co/microsoft/wavlm-base-plus-sv
