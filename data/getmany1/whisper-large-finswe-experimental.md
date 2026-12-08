# GetmanY1/whisper-large-finswe-experimental

## Resumen

El modelo `GetmanY1/whisper-large-finswe-experimental` es un ajuste fino (finetune) del modelo de reconocimiento automatico del habla (ASR) `KBLab/kb-whisper-large`, publicado por el usuario GetmanY1 en Hugging Face. El modelo base es, a su vez, una adaptacion al sueco del conocido Whisper large de OpenAI, desarrollada por KBLab (Biblioteca Nacional de Suecia). Este ajuste se presenta como un experimento orientado al sueco (`sv`), con el objetivo aparente de adaptar el modelo base a un dominio o conjunto de datos especifico.

Se trata de un modelo de la familia Whisper, con arquitectura transformer encoder-decoder disenada para transcripcion de audio a texto. El repositorio contiene 2.496.665.600 parametros en formato safetensors, lo que corresponde al tamano tipico de Whisper large (aproximadamente 1.550 millones de parametros en el modelo original, aunque el conteo aqui reportado es mayor, posiblemente por incluir pesos duplicados o estados adicionales). El modelo se distribuye bajo una licencia no especificada en la informacion disponible.

La relevancia de este modelo es limitada y experimental: cuenta con muy pocas descargas (10) y ningun like, y la model card es practicamente inexistente, limitandose a metadatos de idioma y modelo base. No se han publicado detalles sobre el proceso de entrenamiento, los datos utilizados ni los resultados obtenidos. Por tanto, debe considerarse un artefacto de investigacion preliminar, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 2.496.665.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper large original: 448 tokens de texto, ventana de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (`sv`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large, un transformer encoder-decoder entrenado originalmente por OpenAI para transcripcion y traduccion de voz. El modelo base `KBLab/kb-whisper-large` es un finetune de Whisper large adaptado al sueco por KBLab, que a su vez sirve como punto de partida para este ajuste experimental. No se dispone de informacion sobre el numero de tokens de audio utilizados, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aumentacion de datos en este finetune concreto.

La model card no documenta innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Dado el caracter experimental del modelo y la ausencia de documentacion, se desconoce si el ajuste se realizo sobre un subconjunto de datos, con que hiperparametros o con que objetivo especifico (posiblemente adaptacion a un acento, dominio o tarea concreta dentro del sueco).

## Capacidades

- Transcripcion de audio a texto en sueco (ASR), heredada de la arquitectura Whisper.
- Reconocimiento de voz con posible robustez a variaciones acusticas segun el ajuste realizado (no documentado).
- Capacidad multilingue limitada: el modelo declara solo `sv`, aunque Whisper large soporta multiples idiomas; el finetune puede haber reducido el rendimiento en otros idiomas.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento (thinking mode), vision ni audio mas alla de la entrada de voz.
- No se documenta traduccion de voz a texto (speech translation) en este ajuste concreto.

## Casos de uso

- Transcripcion de reuniones en sueco: el modelo puede convertir grabaciones de audio en texto para actas o resumenes, aprovechando la ventana de 30 segundos por segmento de Whisper y el ajuste al sueco.
- Subtitulado automatico de contenido audiovisual en sueco: adecuado para generar subtitulos en videos, podcasts o clases, aunque la falta de benchmarks impide garantizar calidad en dominios ruidosos.
- Investigacion en ASR para sueco: util como punto de partida para experimentos academicos sobre adaptacion de dominio, comparacion de finetunes o analisis de errores.
- Prototipado de asistentes de voz en sueco: permite construir demos de dictado o comandos de voz, siempre con validacion manual previa a produccion.
- Transcripcion de entrevistas o notas de voz: para periodistas o investigadores que trabajen en sueco y necesiten un primer borrador de transcripcion.
- Evaluacion comparativa de finetunes de Whisper: sirve como referencia experimental frente a `kb-whisper-large` u otros ajustes, aunque sin metricas publicadas su utilidad comparativa es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~2.500 millones de parametros en safetensors (aproximadamente 5 GB en fp16), se estiman unos 6-8 GB de VRAM en fp16, y alrededor de 3-4 GB en cuantizacion de 8 bits (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: NVIDIA A100, H100 o V100 para inferencia en fp16 con buen throughput; RTX 3090/4090 (24 GB) para fp16 sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante); en cuantizacion podria caber en 6 GB.
- Opciones de despliegue: transformers (Pipeline de ASR), faster-whisper (si los pesos son compatibles con CTranslate2, no confirmado), whisper.cpp (requiere conversion a GGML, no confirmado), vLLM no aplica a ASR de Whisper de forma estandar.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la implementacion (transformers frente a faster-whisper).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GetmanY1/whisper-large-finswe-experimental | 2.496.665.600 | no disponible (Whisper: 448 tokens texto / 30 s audio) | sv | no disponible | Hugging Face (10 descargas) |
| KBLab/kb-whisper-large (modelo base) | ~1.550 M (Whisper large) | 448 tokens texto / 30 s audio | sv | no disponible en la informacion | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 448 tokens texto / 30 s audio | multilingue (99 idiomas) | MIT (segun el modelo original de OpenAI) | Hugging Face, ampliamente soportado |
| openai/whisper-large-v2 | ~1.550 M | 448 tokens texto / 30 s audio | multilingue | MIT | Hugging Face |

Nota: los datos de parametros del modelo base y de Whisper large son aproximados y pueden variar segun el conteo de pesos; la comparativa de rendimiento no puede realizarse por falta de benchmarks publicados de este finetune.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe datos de entrenamiento, hiperparametros ni evaluacion, lo que impide validar su calidad.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible pero incorrecto en segmentos de silencio, ruido o audio de baja calidad.
- Limitacion idiomatica: declarado solo para sueco; el rendimiento en otros idiomas no esta garantizado e incluso puede haberse degradado respecto al modelo base.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe contactarse con el autor o asumir restricciones hasta verificacion.
- Caracter experimental: con 10 descargas y 0 likes, no hay evidencia de uso en produccion ni validacion por la comunidad.
- Sesgos conocidos: no documentados; los sesgos del corpus de entrenamiento de Whisper y de kb-whisper-large pueden persistir.
- Compatibilidad de despliegue incierta: no se confirma que los pesos funcionen con faster-whisper, whisper.cpp u otras implementaciones optimizadas.
- Fecha de creacion y actualizacion inusuales (2026): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/GetmanY1/whisper-large-finswe-experimental
- Modelo base: https://huggingface.co/KBLab/kb-whisper-large
- Whisper large (OpenAI): https://huggingface.co/openai/whisper-large-v3
- Repositorio oficial de Whisper: https://github.com/openai/whisper
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
