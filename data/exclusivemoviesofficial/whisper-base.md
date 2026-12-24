# ExclusiveMoviesOfficial/whisper-base

## Resumen

Whisper base es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado originalmente por OpenAI. Este repositorio concreto, `ExclusiveMoviesOfficial/whisper-base`, es un espejo no modificado de los pesos de `openai/whisper-base` en la revisión `e37978b90ca9030d5170a5c07aadb050351a65bb`, republicado por EXCLUSIVE MOVIES LTD bajo la misma licencia Apache-2.0 del original. No ha sido entrenado, ajustado ni evaluado por el publicador del espejo.

El modelo resuelve el problema de transcribir audio a texto en decenas de idiomas y de traducir voz a otro idioma sin necesidad de ajuste fino, gracias a un entrenamiento con 680 000 horas de datos etiquetados mediante supervisión débil. Se trata de un transformer encoder-decoder (secuencia a secuencia) de aproximadamente 74 millones de parámetros, adecuado para entornos con recursos limitados donde se requiere una ventana de contexto de 30 segundos por segmento de audio.

Su relevancia actual radica en que es la variante multilingüe de menor tamaño intermedio de la familia Whisper: ofrece buen equilibrio entre precisión y requisitos de cómputo, y su licencia permisiva permite uso comercial e integración en productos sin restricciones de atribución adicionales más allá de las de Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (secuencia a secuencia) |
| Parametros totales | 72 593 920 (≈74 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (entrada); no disponible longitud de tokens de texto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 99 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

Whisper base es un transformer encoder-decoder con aproximadamente 74 millones de parámetros. El encoder procesa la señal de audio representada como espectrograma y el decoder genera la transcripción o traducción token a token. El modelo se entrenó sobre 680 000 horas de datos etiquetados obtenidos mediante supervisión débil a gran escala, según se describe en el artículo *Robust Speech Recognition via Large-Scale Weak Supervision* (Radford et al., OpenAI). Los modelos multilingües, como esta variante, se entrenaron simultáneamente para reconocimiento del habla (transcripción en el mismo idioma del audio) y traducción de voz (transcripción en un idioma distinto del audio).

No se dispone de información detallada sobre si se aplicaron técnicas de RLHF o DPO, ni sobre la composición exacta del conjunto de datos en esta ficha. La información disponible indica que los modelos Whisper se caracterizan por su capacidad de generalización a muchos dominios sin ajuste fino. El publicador de este repositorio confirma que los pesos son idénticos byte a byte a los de `openai/whisper-base`; no se ha realizado ningún entrenamiento adicional.

## Capacidades

- Reconocimiento automático del habla (ASR) en el mismo idioma del audio, en 99 idiomas.
- Traducción de voz a texto entre idiomas (capacidad propia de los modelos multilingües Whisper).
- Procesamiento de segmentos de audio de hasta 30 segundos como unidad de entrada.
- Detección de actividad de voz y marcas de tiempo por segmento (comportamiento estándar de Whisper, aunque no detallado en la información proporcionada).
- No dispone de tool calling, function calling ni capacidades de agentes.
- No es un modelo de texto generativo general; su dominio es audio y transcripción.

## Casos de uso

- Transcripción automática de reuniones y videoconferencias: el modelo puede procesar segmentos de 30 segundos de audio y generar transcripciones en el idioma original o traducidas, siendo adecuado por su ligereza y soporte multilingüe.
- Subtitulado automático de vídeo: generación de subtítulos en decenas de idiomas usando el modo de traducción de voz, sin aplicar ajuste fino, lo que simplifica el pipeline para contenido internacional.
- Atención al cliente por voz: integración en sistemas IVR para transcribir llamadas en tiempo real o diferido en múltiples idiomas, con una huella de parámetros que permite despliegue en infraestructura modestia.
- Archivado y búsqueda de contenido audiovisual: transcripción de grandes volúmenes de grabaciones (pódcast, entrevistas, radios) para habilitar búsqueda por texto; el modelo de 74 M permite procesar lotes en CPU o GPU consumer.
- Accesibilidad para personas con discapacidad auditiva: conversión de audio en directo a texto en aplicaciones de asistencia, con latencia baja si se despliega en GPU.
- Transcribir notas de voz de usuarios en aplicaciones móviles o de mensajería: soporte en 99 idiomas permite atender bases de usuarios internacionales sin fine-tuning por idioma.
- Extracción de datos estructurados a partir de audio para pipelines de análisis: transcripción de llamadas de ventas o consultas médicas, seguida de procesamiento posterior con modelos de lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index de la model card):

| Dataset | Configuracion / idioma | Metrica | Valor | Verificado |
|---|---|---|---|---|
| LibriSpeech | clean, en, test | WER | 5.01 % | No |
| LibriSpeech | other, en, test | WER | 12.85 % | No |
| Common Voice 11.0 | hi, test | WER | 131 % | No |

Nota: el valor de WER en Common Voice 11.0 (hindi) del 131 % es el declarado tal cual en la model card; indica un rendimiento deficiente en ese conjunto para esta configuración.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 a 0,6 GB en fp32/fp16 para los pesos (74 M parámetros), más el overhead de activaciones para ventanas de audio de 30 segundos; sería inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: funciona en cualquier GPU con más de 1 GB de VRAM; recomendado para producción usar T4, L4, A10, RTX 3060 o superiores.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1050 ti o superior con 2 GB o más), e incluso en CPU para uso no crítico.
- Opciones de despliegue: Transformers (PyTorch, TensorFlow, JAX), llama.cpp/whisper.cpp, faster-whisper, Hugging Face Inference Endpoints; vLLM no aplica de forma estándar a modelos de audio de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny | 39 M | 30 s audio | Apache-2.0 | 99 (multilingüe) | Hugging Face |
| whisper-base (este) | 74 M | 30 s audio | Apache-2.0 | 99 (multilingüe) | Hugging Face |
| whisper-small | 244 M | 30 s audio | Apache-2.0 | 99 (multilingüe) | Hugging Face |
| whisper-medium | 769 M | 30 s audio | Apache-2.0 | 99 (multilingüe) | Hugging Face |
| whisper-large | 1550 M | 30 s audio | Apache-2.0 | 99 (multilingüe) | Hugging Face |

WER comparativo no disponible en la información proporcionada para los modelos alternativos.

## Limitaciones y advertencias

- Es un espejo no oficial de `openai/whisper-base`; la responsabilidad de los pesos recae en el modelo original de OpenAI.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos fuertes o dominios muy alejados del entrenamiento.
- El WER de 131 % reportado en Common Voice 11.0 (hindi) indica que el rendimiento en ese caso concreto es muy limitado y no debe asumirse una equidistancia de rendimiento entre los 99 idiomas.
- La ventana de audio de 30 segundos implica que los audios largos requieren segmentación previa y ensamblaje de transcripciones, lo que puede introducir errores en los límites.
- Licencia Apache-2.0: permite uso comercial, pero se deben conservar los avisos de licencia y atribución correspondientes al modelo original de OpenAI.
- El repositorio tiene 0 likes y 142 descargas en el momento de la consulta, lo que indica un uso limitado y no conviene tratarlo como referencia principal frente al repositorio oficial.
- No se ha verificado ni auditado por el publicador del espejo; no hay evaluaciones independientes propias de este repositorio.

## Enlaces

- Repositorio del espejo: https://huggingface.co/ExclusiveMoviesOfficial/whisper-base
- Modelo original: https://huggingface.co/openai/whisper-base
- Paper: https://arxiv.org/abs/2212.04356
- Repositorio de código: https://github.com/openai/whisper
- Aviso de trazabilidad del espejo: https://huggingface.co/ExclusiveMoviesOfficial/whisper-base/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Licencia del modelo: https://huggingface.co/ExclusiveMoviesOfficial/whisper-base/blob/main/LICENSE
