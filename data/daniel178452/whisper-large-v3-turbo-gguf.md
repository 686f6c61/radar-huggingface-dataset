# Daniel178452/whisper-large-v3-turbo-gguf

## Resumen

Whisper Large v3 Turbo en formato GGUF es una conversión del modelo de reconocimiento automático de voz (ASR) Whisper Large v3 Turbo de OpenAI, publicada por el usuario Daniel178452 como copia fiel de la conversión original de handy-computer para el runtime transcribe.cpp. El modelo resuelve la transcripción de voz a texto en local, sin conexión a internet, y está pensado para integrarse en aplicaciones de dictado y subtitulado como el proyecto surr para KDE Plasma. Su relevancia radica en que mantiene prácticamente la calidad del Whisper Large v3 completo con la mitad de parámetros y una latencia mucho menor.

Arquitectónicamente es un transformer encoder-decoder con el mismo codificador que Large v3 pero con el decodificador reducido de 32 a 4 capas, lo que da un total de 808.904.208 parámetros frente a los 1,55 mil millones del Large v3. Cubre 100 idiomas y destaca especialmente en portugués de Brasil, con un 13,51% de tasa de error de palabra (WER) en la media de tres conjuntos de evaluación medidos por surr, frente al 13,00% del Large v3 completo.

Se distribuye únicamente en dos cuantizaciones GGUF (Q8_0 y Q5_K_M) bajo licencia MIT, con un tamaño de repositorio de 1,5 GB. No es un modelo de propósito general: es un ASR especializado, sin capacidades de generación de texto libre, razonamiento ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), decodificador reducido a 4 capas |
| Parametros totales | 808.904.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, según arquitectura Whisper) |
| Tipos de cuantizacion | Q8_0 (886 MB) y Q5_K_M (620 MB) |
| Idiomas soportados | 100 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su, yue |
| Licencia | MIT |
| Formato de pesos | GGUF (para transcribe.cpp; no compatible con whisper.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Whisper Large v3 Turbo de OpenAI, que a su vez es una variante optimizada del Whisper Large v3. La innovación principal del Turbo es la reducción del decodificador de 32 a 4 capas manteniendo intacto el codificador, lo que recorta los parámetros de 1,55 mil millones a 809 millones y acelera la inferencia sin degradar apenas la calidad. Whisper emplea un esquema encoder-decoder sobre espectrogramas Mel de audio, con una ventana de 30 segundos por segmento y tokens especiales para detección de idioma, timestamps y transcripción.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; el modelo original de OpenAI se entrenó con 680.000 horas de audio etiquetado o pseudo-etiquetado según el paper de referencia (arXiv:2212.04356), pero ese dato pertenece al Whisper original y no se detalla en esta ficha. La conversión a GGUF la realizó handy-computer para su runtime transcribe.cpp, y Daniel178452 publica una copia idéntica con los mismos SHA-256, sin ninguna modificación, para garantizar la disponibilidad del modelo si la fuente original cambia o desaparece.

## Capacidades

- Transcripción de voz a texto en 100 idiomas, con detección automática de idioma.
- Traducción de voz a texto en inglés (capacidad heredada de Whisper).
- Generación de marcas de tiempo a nivel de segmento.
- Reconocimiento robusto en condiciones de ruido moderado y acentos diversos, según el comportamiento típico de la familia Whisper.
- Ejecución completamente local y offline, sin envío de audio a servidores externos.
- Buen rendimiento específico en portugués de Brasil (13,51% WER).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Dictado por voz en el escritorio: integración en surr para KDE Plasma, donde el usuario mantiene pulsada una tecla, habla y el texto se pega en la posición del cursor; el audio nunca sale del equipo, lo que lo hace adecuado para entornos con requisitos de privacidad.
- Subtitulado automático de reuniones y vídeos: la CLI de surr permite transcribir un archivo de audio o vídeo y exportar un SRT con marcas de tiempo (`surr --transcribe reunion.mp3 --output reunion.srt`), útil para documentar reuniones internas sin subir contenido sensible a la nube.
- Transcripción de notas de voz y entrevistas: con 809 millones de parámetros y cuantización Q5_K_M de 620 MB, cabe en equipos modestos y permite procesar lotes de audio en local con latencia baja.
- Accesibilidad: generación de subtítulos en directo para personas con discapacidad auditiva en aplicaciones de videollamada, aprovechando la velocidad del modelo (341 ms para 10 s de audio en una RTX 3060).
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de una biblioteca de podcasts o clases para indexar y buscar por texto, con la ventaja de que el procesamiento es local y no incurre en costes por minuto de API.
- Aplicaciones de atención al cliente con grabaciones: transcripción de llamadas para análisis de calidad y cumplimiento normativo, manteniendo las grabaciones dentro de la infraestructura de la empresa.
- Prototipado de asistentes de voz: al ser un modelo MIT y ejecutable con transcribe.cpp, sirve como componente ASR en pipelines de voz locales que combinen reconocimiento, un LLM y síntesis de voz.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de la model card, medidos por el proyecto surr:

| Metrica | Whisper Large v3 Turbo (GGUF) | Whisper Large v3 |
|---|---|---|
| WER medio en pt-BR (3 conjuntos) | 13,51% | 13,00% |
| Parametros | 808.904.208 | ~1.550 millones |
| Capas del decodificador | 4 | 32 |
| Latencia (10 s de audio, RTX 3060) | 341 ms | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que por otra parte no aplican a un modelo ASR. Tampoco se aportan cifras de WER para otros idiomas distintos del portugués de Brasil.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q8_0 (886 MB de pesos) y unos 0,7 GB para Q5_K_M (620 MB), más el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la model card cita una RTX 3060 con 341 ms para 10 s de audio. GPU de datacenter como A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta moderna (GTX 1650 en adelante) e incluso puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: transcribe.cpp (runtime nativo de estos GGUF) y surr como aplicación de escritorio. No es compatible con whisper.cpp, que usa el formato ggml-*.bin.
- Latencia y throughput: 341 ms para 10 s de audio en RTX 3060 según la model card; no se proporcionan cifras de throughput agregado ni de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER pt-BR | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper Large v3 Turbo (este) | 808,9 M | 30 s por segmento | 13,51% | MIT | GGUF (transcribe.cpp) |
| Whisper Large v3 | ~1.550 M | 30 s por segmento | 13,00% | MIT | safetensors, GGUF (whisper.cpp) |
| Whisper Large v3 Turbo (original OpenAI) | 809 M | 30 s por segmento | no disponible | MIT | safetensors |
| Whisper Small | ~244 M | 30 s por segmento | no disponible | MIT | safetensors, GGUF |

La comparativa se limita a la familia Whisper porque no se dispone en la información proporcionada de datos de WER de alternativas como Distil-Whisper o modelos ASR de otros proveedores. Frente al Large v3 completo, este Turbo pierde 0,51 puntos de WER en portugués de Brasil pero reduce parámetros a la mitad y multiplica la velocidad; frente al original de OpenAI, la diferencia es solo el formato GGUF y el runtime.

## Limitaciones y advertencias

- Riesgo de alucinación: como todos los modelos Whisper, puede inventar texto en segmentos con silencio, ruido o música, y repetir frases en bucles.
- El WER de 13,51% en portugués de Brasil es una media de tres conjuntos medidos por surr; el rendimiento en otros idiomas y dominios (jerga técnica, acentos fuertes) puede ser considerablemente peor.
- No es compatible con whisper.cpp: quien tenga un pipeline basado en ggml-*.bin deberá migrar a transcribe.cpp o convertir los pesos.
- La ventana de audio es de 30 segundos por segmento; para audio largo el runtime debe segmentar y gestionar los cortes, con riesgo de pérdida de contexto entre segmentos.
- Es una copia sin modificar de la conversión de handy-computer; los posibles errores de conversión o cuantización son responsabilidad del conversor original, no del publicador de esta copia.
- Licencia MIT: permite uso comercial sin restricciones, pero se recomienda conservar el aviso de copyright de OpenAI y de handy-computer incluidos en LICENSE y NOTICE.
- No sirve para tareas de NLP general: no genera texto libre, no razona y no soporta tool calling; usarlo fuera de ASR no tiene sentido.
- La fecha de creación del repositorio (2026-12-02) y el reducido número de descargas (973) y likes (0) sugieren un proyecto reciente y poco validado por la comunidad; conviene verificar los SHA-256 antes de desplegarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daniel178452/whisper-large-v3-turbo-gguf
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Conversión original de handy-computer: https://huggingface.co/handy-computer/whisper-large-v3-turbo-gguf
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Proyecto surr: https://github.com/DanielFreitasDev/surr
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Archivo Q8_0: https://huggingface.co/Daniel178452/whisper-large-v3-turbo-gguf/resolve/main/whisper-large-v3-turbo-Q8_0.gguf
- Archivo Q5_K_M: https://huggingface.co/Daniel178452/whisper-large-v3-turbo-gguf/resolve/main/whisper-large-v3-turbo-Q5_K_M.gguf
