# agbalu/Matoub-4B

## Resumen

Matoub-4B es un modelo de síntesis de voz (text-to-speech) de 4.310.941.417 parámetros (4,11B) desarrollado por agbalu para el kabyle (taqbaylit, código `kab`, grafía latina), una lengua bereber de bajos recursos. El modelo convierte texto kabyle en audio de 24 kHz de calidad de emisión y soporta clonación de voz zero-shot y acondicionamiento de hablante entre idiomas a partir de grabaciones cortas de referencia.

El modelo se entrenó con 384.960 pares de voz curados procedentes de Common Voice Kabyle. La representación acústica emplea 8 codebooks discretos capaces de recoger la fonología kabyle, incluidas consonantes espirantizadas, faríngeas, enfáticas y geminadas. Es relevante porque cubre una lengua que apenas cuenta con sistemas TTS de código abierto serios, y lo hace con una arquitectura personalizada que se carga vía `trust_remote_code=True`.

La licencia es AĞBALU Community Model License 1.0: gratuita para uso personal no comercial, educativo, investigación y comunidad, pero el uso empresarial, servicios de pago y salidas monetizadas exigen un acuerdo comercial aparte. Además, persisten restricciones de los términos upstream de Boson (Higgs).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo con representación acústica de 8 codebooks discretos y vocoder neuronal; arquitectura personalizada (`custom_code`) |
| Parametros totales | 4.310.941.417 (4,11B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 posiciones |
| Tipos de cuantizacion | 4-bit NormalFloat (NF4) vía BitsAndBytes; el vocoder permanece en alta precisión |
| Idiomas soportados | kab (kabyle/taqbaylit); acondicionamiento de hablante con referencias en otros idiomas (p. ej. inglés o francés) |
| Licencia | agbalu-community-model-1.0 (`license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un sistema de text-to-speech de arquitectura personalizada, cargable con `AutoModelForTextToWaveform` y `trust_remote_code=True`, que mapea texto kabyle a una representación acústica discreta de 8 codebooks y de ahí a waveform a 24.000 Hz mediante un vocoder neuronal. El contexto de 8.192 posiciones cubre texto y audio de referencia; si un texto no cabe, se divide y se reensambla, eliminando silencios iniciales y finales, y recortando silencios internos de más de 320 ms a 140 ms.

El entrenamiento se realizó sobre 384.960 pares de voz curados de Common Voice Kabyle. No se detalla en la información disponible el número total de tokens de audio, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. La generación usa muestreo configurable (`temperature=0.8`, `top_p=0.8`, `top_k=30`, `max_new_positions=1500` como valores por defecto) y una escala de adaptador única para todos los idiomas de referencia.

## Capacidades

- Síntesis de voz kabyle (taqbaylit) en grafía latina a 24 kHz.
- Clonación de voz zero-shot a partir de audio de referencia.
- Acondicionamiento de hablante entre idiomas: la referencia puede estar en kabyle u otro idioma (inglés, francés), proporcionando el texto exacto de la referencia en su idioma original.
- Voz expresiva y fonología kabyle compleja (espirantizadas, faríngeas, enfáticas, geminadas) mediante 8 codebooks discretos.
- Gestión automática de textos largos mediante segmentación y unión.
- Auditoría de generación mediante `SpeechOutput.report` (duración, checksum, sampler y traza por segmento).
- No se mencionan tool calling, function calling, capacidades de agente, razonamiento o multimodalidad; el modelo es exclusivamente text-to-speech.

## Casos de uso

- Producción de audio en kabyle: narración, diálogo y contenido hablado para medios locales, gracias a su salida de 24 kHz y a la naturalidad del audio.
- Accesibilidad: lectores de pantalla e interfaces por voz para hablantes de kabyle, usando el modelo como motor TTS detrás de una aplicación educativa o de sistema.
- Aprendizaje de idiomas: generación de material de pronunciación y referencias habladas de calidad para una lengua de bajos recursos.
- Investigación en voz: estudio de síntesis de voz con acondicionamiento de referencia e investigaciones de clonación de voz entre idiomas con lenguas de bajos recursos.
- Doblaje o locución de contenidos de comunidad: grabaciones de referencia de un hablante concreto para clonar su voz en guiones kabyle, siempre bajo uso no comercial según licencia.
- Generación de audiolibros o podcasts en kabyle: segmentación automática de textos largos, con la auditoría `report` para controlar duración y calidad.
- Preservación lingüística: creación de corpus hablados sintéticos para documentación y enseñanza del kabyle.

## Benchmarks y rendimiento

Resultados de la validación del autor sobre 16 enunciados de seis hablantes distintos:

| Metrica | Valor |
|---|---|
| Enunciados | 16 |
| Terminados correctamente | 15 / 16 |
| Similitud de voz media (coseno WavLM, `microsoft/wavlm-base-plus-sv`) | 0,881 |
| Exceso de CER respecto al suelo de audio real (transcripción con Fadhma-300M) | 0,045 |

El valor de similitud de voz de 0,881 mide la retención de identidad del hablante entre referencias, y el exceso de CER cuantifica el error de carácter respecto a grabaciones humanas de los mismos textos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 8,8 GB en safetensors; en precisión completa (bf16) requiere del orden de 9-10 GB, más el vocoder y el estado de generación.
- En 4-bit NF4 con BitsAndBytes y `compute_dtype=torch.bfloat16` el modelo está pensado para GPUs de consumo; el autor apunta a RTX 3060, T4 y GPUs de portátil de 8 GB.
- GPUs recomendadas: no disponibles como lista explícita; el modelo puede ejecutarse en una RTX 3060 o T4 en 4-bit, y en tarjetas de mayor VRAM en bf16.
- Cabe en GPU de consumo: sí, en el rango indicado (por ejemplo RTX 3060 o portátil de 8 GB) usando cuantización NF4.
- Opciones de despliegue: librería `transformers` (5.17.0), `torch` y `torchaudio` (2.11.0), `soundfile`, `onnxruntime`, y `bitsandbytes` 0.50.2 con `accelerate` 1.15.0 para la cuantización 4-bit. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Entorno de inferencia: `generate()` devuelve un tensor float en CPU a 24.000 Hz; las éticas de muestreo y la escala del adaptador se configuran en `model.config.inference`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matoub-4B | 4,11B | 8.192 | kab (referencia en otros idiomas) | agbalu-community-model-1.0 (uso comercial con acuerdo aparte) | Hugging Face (agbalu/Matoub-4B) |
| Alternativas TTS de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |
| XTTS / modelos TTS multilingües generales | no disponible en la información suministrada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada; no se han contrastado cifras de parámetros, contexto o rendimiento con alternativas.

## Limitaciones y advertencias

- Licencia restrictiva: AĞBALU Community Model License 1.0 permite uso personal no comercial, educativo, investigación y comunidad; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago, contactando con el correo indicado en la model card.
- Restricciones upstream: los términos comerciales de Boson (Higgs) en `LICENSE` y `NOTICE` siguen aplicando y no pueden ser otorgados ni eximidos por agbalu.
- Riesgo de alucinación acústica y fallos de generación: en la validación, 1 de 16 enunciados no terminó correctamente; el muestreo es único y no busca candidatos ni descarga ASR/verificador de hablante.
- Calidad de la referencia: se necesita audio claro y continuo de un único hablante, sin música, voces superpuestas ni reverberación; no hay duración de referencia óptima establecida.
- El texto de referencia debe ser la transcripción exacta en su idioma original; para referencias en inglés o francés no debe traducirse al kabyle, lo que introduce dependencia de transcripciones correctas.
- Cobertura lingüística limitada: el modelo está entrenado para kabyle (kab), por lo que otros idiomas solo se usan para acondicionar al hablante, no como salida objetivo.
- Uso no permitido: identificación biométrica, suplantación y aplicaciones críticas de seguridad.
- Dependencia de `trust_remote_code=True` por la arquitectura personalizada, lo que implica revisar el código remoto antes de ejecutarlo en producción.
- Sin datos publicados de sesgos ni de evaluación en producción; evaluaciones realizadas solo sobre 16 enunciados y 6 hablantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Matoub-4B
- Licencia del modelo: https://huggingface.co/agbalu/Matoub-4B/blob/main/LICENSE-MODEL
- Correo de contacto comercial: mailto:abderahmane.ainouche.ai@gmail.com
- Modelo de verificación de hablante utilizado en la evaluación: https://huggingface.co/microsoft/wavlm-base-plus-sv
