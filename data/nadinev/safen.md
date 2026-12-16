# nadinev/safen

## Resumen

`safen` es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario `nadinev` en Hugging Face, obtenido mediante ajuste fino (*fine-tuning*) de `openai/whisper-large-v3`. Está especializado en inglés sudafricano (etiqueta `za-en`) y se distribuye con la etiqueta `accent-labs`, lo que indica que forma parte de un esfuerzo por adaptar Whisper a variantes acentuales del inglés poco representadas en los datos originales de entrenamiento.

El modelo resuelve el problema de la degradación de precisión de Whisper cuando se transcribe inglés hablado con acento sudafricano, un caso frecuente en aplicaciones de subtitulado, atención al cliente y transcripción de reuniones en Sudáfrica. Con 1.543.490.560 parámetros, hereda la arquitectura encoder-decoder Transformer de Whisper large-v3 y su ventana de contexto de audio de 30 segundos por segmento.

Es relevante ahora porque los modelos ASR generalistas suelen tener sesgos acentuales marcados, y los ajustes finos por acento publicados abiertamente (licencia Apache 2.0) permiten a desarrolladores desplegar transcripción local sin depender de APIs propietarias. El acceso está restringido (*gated*): requiere aceptar condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 (~1,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper large-v3 procesa segmentos de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas en el repo) |
| Idiomas soportados | en (ingles; especializado en ingles sudafricano, `za-en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3`, un Transformer encoder-decoder con aproximadamente 1,54 mil millones de parámetros. El encoder procesa espectrogramas log-Mel de 80 canales (en Whisper large-v3, 128 canales Mel) y el decoder genera tokens de texto autorregresivamente, con tokens especiales para marcas de tiempo y cambio de idioma. Whisper se entrenó originalmente con 680.000 horas de audio etiquetado y 5 millones de horas de audio no etiquetado, con una mezcla multilingüe y multitarea (transcripción, traducción, identificación de idioma, detección de actividad de voz).

El ajuste fino de `nadinev/safen` se ha realizado sobre `openai/whisper-large-v3` con datos etiquetados como `south-african-english` / `za-en` y `accent-labs`. No se dispone en la información proporcionada del número de horas de audio de ajuste, la composición exacta del dataset, ni si se aplicaron técnicas como LoRA, congelación parcial de capas o ajuste completo. Tampoco se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con especialización en inglés sudafricano.
- Transcripción con marcas de tiempo (heredadas de Whisper large-v3, si el ajuste no las ha degradado).
- Detección de idioma y multitarea ASR propias de la familia Whisper (no confirmadas tras el ajuste).
- Traducción a inglés desde otros idiomas: capacidad nativa de Whisper, no verificada tras el ajuste fino.
- Procesamiento de audio en segmentos de hasta 30 segundos por ventana.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Subtitulado y transcripción de contenido audiovisual sudafricano: el modelo puede generar transcripciones con marcas de tiempo de entrevistas, podcasts o vídeos con acento sudafricano, reduciendo los errores léxicos que un Whisper genérico comete con ese acento.
- Atención al cliente en call centers de Sudáfrica: integración en pipelines de transcripción de llamadas para análisis de calidad, resumen automático y búsqueda en grabaciones, aprovechando la especialización acentual sin enviar audio a APIs externas.
- Actas de reuniones corporativas: transcripción local de reuniones de hasta 30 segundos por segmento, encadenando segmentos para generar actas y resúmenes con modelos de lenguaje posteriores.
- Accesibilidad y subtitulado en directo: despliegue en servidores con GPU para generar subtítulos en tiempo casi real de conferencias y clases con ponentes sudafricanos.
- Investigación lingüística y sociolingüística: corpus de transcripciones de inglés sudafricano para estudios de variación acentual, con la ventaja de una licencia Apache 2.0 que permite redistribuir derivados.
- Evaluación comparativa de ASR por acento: uso como línea base especializada frente a Whisper large-v3 genérico en benchmarks internos de precisión por variante acentual.
- Transcripción de archivos de audio en entornos con requisitos de soberanía de datos: al ser un modelo abierto y desplegable en infraestructura propia, encaja en organizaciones que no pueden enviar audio a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB de pesos más overhead de activaciones y buffers de audio; en la práctica, entre 4 y 6 GB de VRAM.
- VRAM estimada en cuantización int8: alrededor de 1,6-2 GB de pesos; en int4 (si se generan cuantizaciones GGUF/CT2): alrededor de 1 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX A6000 para servidores de inferencia medianos.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080 y superiores; también en GPUs con 6-8 GB si se usa cuantización.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), `faster-whisper` (CTranslate2, requiere conversión), `whisper.cpp` (requiere conversión a GGML), vLLM no aplica de forma estándar a Whisper, TGI no soporta Whisper de forma nativa.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nadinev/safen | ~1,54 mil millones | 30 s por segmento | en (za-en) | Apache 2.0 | Gated en HF |
| openai/whisper-large-v3 | ~1,54 mil millones | 30 s por segmento | multilingüe (99 idiomas) | MIT | Abierto en HF |
| openai/whisper-large-v3-turbo | ~809 millones | 30 s por segmento | multilingüe | MIT | Abierto en HF |
| whisper-medium | ~769 millones | 30 s por segmento | multilingüe | MIT | Abierto en HF |

La ventaja de `safen` frente a `whisper-large-v3` es la especialización en inglés sudafricano; su desventaja es que pierde cobertura multilingüe y que no hay benchmarks publicados que cuantifiquen la mejora. Frente a `whisper-large-v3-turbo` es más pesado y lento, pero potencialmente más preciso en el dominio acentual objetivo. Las cifras de parámetros de los modelos comparados provienen de sus respectivas model cards públicas.

## Limitaciones y advertencias

- No hay benchmarks publicados: no se puede verificar cuantitativamente la mejora frente a `whisper-large-v3` en inglés sudafricano.
- El ajuste fino sobre un único acento puede degradar el rendimiento en otros acentos del inglés o en otros idiomas, dado que Whisper large-v3 es multilingüe y este modelo declara solo `en`.
- Riesgo de alucinación en segmentos con silencio, ruido o audio musical, comportamiento conocido de la familia Whisper que el ajuste no elimina necesariamente.
- Acceso restringido (*gated*): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar pipelines automatizados.
- El repositorio tiene 3 descargas y 0 likes: es un modelo reciente y sin validación comunitaria, por lo que se recomienda evaluarlo en datos propios antes de usarlo en producción.
- No se documenta el dataset de ajuste ni el proceso de entrenamiento, lo que limita la reproducibilidad y la evaluación de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper large-v3 tiene licencia MIT, compatible con la redistribución.
- La ventana de 30 segundos por segmento exige estrategias de encadenamiento y solapamiento para audios largos, con riesgo de errores en las fronteras de segmento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nadinev/safen
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio oficial de Whisper: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
