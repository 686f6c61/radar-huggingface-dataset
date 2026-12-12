# florianvoss/whisper-medium-a16w8

## Resumen

Whisper Medium A16W8 es una versión precompilada y cuantizada de OpenAI Whisper Medium, adaptada por el usuario florianvoss para ejecutarse en la plataforma de hardware SiMa.ai Modalix. No se trata de un checkpoint estándar de Transformers, sino de un conjunto de artefactos compilados (archivos ELF y configuración del devkit) que consume el runtime Neat de SiMa.ai. El modelo base es un transformer encoder-decoder de 769 millones de parámetros especializado en reconocimiento automático del habla y traducción de voz a inglés.

La relevancia de esta ficha radica en que ejemplifica el despliegue de un modelo ASR de referencia en aceleradores de borde (edge AI) mediante cuantización A16W8 (activaciones de 16 bits, pesos de 8 bits). Frente al checkpoint original de OpenAI, esta variante reduce el peso del repositorio a 2,4 GB y está pensada para inferencia de baja latencia en dispositivos Modalix, no en GPU convencionales.

El modelo conserva las capacidades multilingües del Whisper Medium original (99 idiomas declarados), la ventana de audio máxima de 30 segundos y las 448 posiciones máximas del decodificador. Su licencia Apache 2.0 permite uso comercial, aunque las limitaciones del runtime propietario de SiMa.ai condicionan el despliegue real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder Transformer |
| Parametros totales | 769 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos; 448 posiciones máximas del decodificador |
| Tipos de cuantizacion | A16W8 (activaciones 16 bits, pesos 8 bits) |
| Idiomas soportados | 99 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos compilados ELF para SiMa.ai Modalix y configuración del devkit (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Medium: un transformer encoder-decoder con atención estándar, diseñado para transcribir audio y traducirlo al inglés. El modelo original fue entrenado por OpenAI sobre 680.000 horas de audio supervisado multilingüe, con una combinación de tareas de transcripción y traducción. Esta variante no aporta cambios arquitectónicos; su única modificación es la cuantización A16W8 y la compilación para el acelerador Modalix.

No se dispone de información sobre el proceso de calibración de la cuantización, el conjunto de datos empleado para ello ni si se aplicaron técnicas de destilación o ajuste fino posterior. Los scripts de compilación (`compile.sh`, `gen_models--openai--whisper.py`) se incluyen por reproducibilidad, pero la model card no detalla hiperparámetros ni metodología de cuantización más allá del esquema A16W8.

## Capacidades

- Transcripción automática del habla multilingüe en 99 idiomas.
- Traducción de voz a texto en inglés desde cualquiera de los idiomas soportados.
- Procesamiento de ventanas de audio de hasta 30 segundos por inferencia.
- Ejecución en dispositivo de borde mediante el runtime Neat de SiMa.ai Modalix.
- Integración en aplicaciones C++ mediante la API `ASRModel` en proceso.
- Servicio HTTP mediante `GenAIServer` para clientes remotos.
- No proporciona marcas de tiempo a nivel de palabra o segmento.
- No incluye diarización de hablantes.

## Casos de uso

- Transcripción de reuniones y notas de voz en dispositivos de borde: el modelo procesa segmentos de hasta 30 segundos y permite dividir grabaciones largas en fragmentos para su transcripción local sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado automático de contenido audiovisual: se puede integrar en pipelines que segmentan vídeo en clips de 30 segundos y generan subtítulos en el idioma original o traducidos al inglés, aprovechando la cobertura de 99 idiomas.
- Asistentes de voz embebidos en hardware Modalix: la API `ASRModel` permite invocar la transcripción dentro de la propia aplicación C++ con baja sobrecarga, útil en dispositivos industriales o de automoción que requieren procesamiento local.
- Servicio de transcripción por HTTP para aplicaciones web: mediante `GenAIServer` y el endpoint `/v1/models`, se puede exponer el modelo como API REST para que clientes remotos envíen audio y reciban texto.
- Traducción de voz a inglés en atención al cliente internacional: el modelo puede transcribir y traducir llamadas o mensajes de voz de clientes en cualquiera de los idiomas soportados, facilitando la gestión centralizada en inglés.
- Procesamiento de audio en entornos con conectividad limitada: al ejecutarse en Modalix, el modelo permite transcribir en campo (por ejemplo, en inspecciones o auditorías) sin depender de servicios en la nube.
- Investigación en cuantización de modelos ASR: los artefactos y scripts de compilación permiten estudiar el impacto de A16W8 en la precisión de Whisper Medium sobre hardware específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan resultados de precisión o rendimiento para este artefacto compilado A16W8, y que los resultados de la model card del modelo original de OpenAI corresponden al checkpoint sin cuantizar y no deben atribuirse a esta build.

## Requisitos de hardware

- Hardware objetivo: dispositivo SiMa.ai Modalix con runtime Neat instalado o actualizado.
- VRAM estimada: no disponible; el modelo se ejecuta en el acelerador Modalix, no en GPU convencional.
- GPU recomendadas: no aplica; no es cargable con `transformers.AutoModel` ni con runtimes estándar de GPU.
- Compatibilidad con GPU de consumo: no; requiere hardware Modalix.
- Opciones de despliegue: API `ASRModel` en proceso (C++), `GenAIServer` para servicio HTTP, y el tutorial `tutorial_021_serve_genai_models`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Whisper Medium A16W8 (esta ficha) | 769 M | 30 s | A16W8 | Apache 2.0 | SiMa.ai Modalix (Neat) |
| openai/whisper-medium | 769 M | 30 s | FP32/FP16 | Apache 2.0 | GPU/CPU con Transformers |
| openai/whisper-small | 244 M | 30 s | FP32/FP16 | Apache 2.0 | GPU/CPU con Transformers |
| openai/whisper-large-v3 | 1550 M | 30 s | FP32/FP16 | Apache 2.0 | GPU/CPU con Transformers |

La comparativa se limita a parámetros, ventana de audio y licencia, ya que no hay datos de rendimiento publicados para esta build cuantizada. Frente a los checkpoints originales, la diferencia principal es el soporte de hardware: esta variante solo se ejecuta en Modalix, mientras que los originales funcionan en GPUs y CPUs convencionales.

## Limitaciones y advertencias

- Los artefactos solo se ejecutan en SiMa.ai Modalix y no pueden cargarse con `transformers.AutoModel`.
- La ventana de audio está limitada a 30 segundos; las grabaciones más largas deben segmentarse antes de la inferencia.
- No genera marcas de tiempo a nivel de palabra o segmento.
- No realiza diarización de hablantes.
- La cuantización puede introducir diferencias menores respecto al modelo de precisión completa.
- Whisper puede alucinar texto durante silencios o audio con ruido, y su rendimiento es desigual entre idiomas, acentos y dominios; se recomienda evaluar con datos representativos antes de desplegar en producción.
- No se han publicado métricas de precisión o latencia específicas para esta build, por lo que no se puede garantizar su comportamiento frente al modelo original.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el despliegue depende del runtime Neat de SiMa.ai, cuyos términos de uso deben verificarse por separado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/florianvoss/whisper-medium-a16w8)
- [Modelo base openai/whisper-medium](https://huggingface.co/openai/whisper-medium)
- [Paper de Whisper (arXiv:2212.04356)](https://arxiv.org/abs/2212.04356)
- [SiMa.ai Neat: getting started](https://developer.sima.ai/software/getting-started/)
- [GenAI Model API](https://developer.sima.ai/software/develop-apps/development-workflow/genai-model)
- [Serve GenAI Models](https://developer.sima.ai/software/tutorials/serve-genai-models)
