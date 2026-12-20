# GoranSALIH/whisper-large-v3-turbo-kurdish-multidialect

## Resumen

Whisper large-v3-turbo kurdish multidialect es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, desarrollado por el usuario GoranSALIH y publicado en Hugging Face bajo licencia MIT. Su objetivo es cubrir el reconocimiento de voz en kurdo en cinco variantes dialectales: sorani (ckb), kurmanji (kmr), badini (sdh), kurdo meridional (hac) y zazaki (zza), ademas de la etiqueta generica `ku`.

El modelo resuelve un problema concreto: los modelos Whisper originales de OpenAI tienen un soporte muy limitado del kurdo y practicamente nulo de sus dialectos, lo que provoca tasas de error elevadas en transcripcion. Este ajuste fino incorpora ademas puntuacion en la salida (etiqueta `punctuated`), algo poco comun en modelos ASR de lenguas de bajos recursos. Con 808,9 millones de parametros y un repositorio de 1,6 GB en formato safetensors, es relevante para desarrolladores que necesiten transcripcion de audio en kurdo con calidad utilizable y despliegue en infraestructura moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 808.879.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion via faster-whisper/CTranslate2) |
| Idiomas soportados | ku, ckb, kmr, sdh, hac, zza |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper large-v3-turbo, una variante optimizada de Whisper large-v3 en la que se reduce el numero de capas del decoder para acelerar la inferencia manteniendo la calidad del encoder. El modelo base es openai/whisper-large-v3-turbo, y el ajuste fino se ha realizado sobre el mismo para adaptarlo a las cinco variantes dialectales del kurdo.

La informacion disponible indica que el entrenamiento se desarrollo en al menos dos etapas (se menciona "Stage 2, Step 5000" en el conjunto de evaluacion), con un conjunto de test retenido especifico de cinco dialectos kurdos. No se dispone de datos sobre el numero de horas de audio utilizadas, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (en ASR no son habituales). La salida incluye puntuacion, lo que sugiere que el entrenamiento incorporo transcripciones con signos de puntuacion anotados. El modelo es compatible con faster-whisper, lo que facilita su conversion a CTranslate2 para inferencia optimizada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en kurdo en cinco dialectos: sorani, kurmanji, badini, kurdo meridional y zazaki.
- Transcripcion con puntuacion incluida en la salida (etiqueta `punctuated`).
- Compatibilidad con el ecosistema Whisper y con faster-whisper para inferencia acelerada.
- Procesamiento de audio de hasta 30 segundos por ventana, con segmentacion automatica para audios mas largos (comportamiento estandar de Whisper).
- Capacidad multilingue limitada a las variantes kurdas declaradas; no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling, agentes, vision ni audio beyond ASR.

## Casos de uso

- Transcripcion de entrevistas y testimonios en kurdo: el modelo permite convertir grabaciones de campo en texto con puntuacion, util para investigacion linguistica y documentacion de dialectos poco representados.
- Subtitulado de contenido audiovisual en kurdo: integrado en un pipeline de segmentacion de audio (por ejemplo, con ffmpeg y faster-whisper), genera subtitulos con puntuacion para videos educativos o informativos.
- Atencion ciudadana y servicios publicos: transcripcion de llamadas o mensajes de voz en kurdo para su posterior clasificacion o archivado, aprovechando el soporte de los cinco dialectos.
- Archivado de medios de comunicacion: digitalizacion de archivos de radio y television en kurdo para crear indices de busqueda textual.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en comunidades kurdoparlantes.
- Investigacion en NLP de bajos recursos: uso como modelo base para experimentos de ASR, evaluacion de dialectos o generacion de datos etiquetados.
- Integracion en aplicaciones moviles o de escritorio: con cuantizacion via faster-whisper, puede desplegarse en equipos con recursos limitados para dictado o notas de voz en kurdo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto "Kurdish 5-Dialect Held-Out Test Set (Stage 2, Step 5000)". Ninguno de los valores esta verificado (`verified: false`).

| Metrica | Valor |
|---|---|
| WER (%) | 22,94 |
| CER (%) | 8,25 |
| Punctuation F1 (%) | 68,2 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con Whisper large-v3 original u otros modelos ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 1,6-2 GB para los pesos, mas memoria para activaciones y buffers de audio; en la practica, entre 3 y 4 GB de VRAM.
- Con cuantizacion a int8 via faster-whisper/CTranslate2, la huella puede reducirse a aproximadamente 1-1,5 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) para inferencia en fp16; A100, H100 o RTX 4090 para procesamiento por lotes de alto rendimiento.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM, y en CPU con cuantizacion int8 (rendimiento inferior).
- Opciones de despliegue: faster-whisper (recomendado, segun las etiquetas del modelo), Whisper de OpenAI, transformers de Hugging Face, y servidores de inferencia compatibles con Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-kurdish-multidialect | 808,9 M | 30 s por ventana | ku, ckb, kmr, sdh, hac, zza | MIT | Hugging Face (acceso restringido) |
| openai/whisper-large-v3-turbo | aproximadamente 809 M | 30 s por ventana | multilingue (99 idiomas, kurdo muy limitado) | MIT | Abierto |
| openai/whisper-large-v3 | aproximadamente 1.550 M | 30 s por ventana | multilingue (99 idiomas) | MIT | Abierto |

El modelo ajustado comparte tamano y arquitectura con whisper-large-v3-turbo, pero especializa el reconocimiento en dialectos kurdos y anade puntuacion. Frente a whisper-large-v3, es mas ligero (aproximadamente la mitad de parametros) y mas rapido, a costa de una cobertura multilingue mucho menor. No se dispone de comparativas cuantitativas publicadas con otros modelos ASR especificos para kurdo.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados; deben interpretarse con cautela.
- El acceso al modelo es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- La cobertura linguistica se limita a las variantes kurdas declaradas; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- No se dispone de informacion sobre el dataset de entrenamiento, su procedencia ni su licencia, lo que dificulta evaluar sesgos y riesgos de uso comercial.
- Riesgo de alucinacion propio de Whisper en segmentos de silencio, ruido o audio de baja calidad, especialmente en lenguas de bajos recursos.
- El modelo puede presentar sesgos dialectales: el rendimiento puede variar notablemente entre sorani, kurmanji, badini, kurdo meridional y zazaki, y no se publican metricas desglosadas por dialecto.
- La ventana de audio es de 30 segundos; audios mas largos requieren segmentacion y pueden acumular errores en los limites.
- Aunque la licencia es MIT, la ausencia de documentacion sobre los datos de entrenamiento impide garantizar que no existan restricciones adicionales derivadas de los corpus utilizados.
- El modelo tiene muy pocas descargas y likes en el momento de la ficha (28 descargas, 0 likes), lo que indica una validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/GoranSALIH/whisper-large-v3-turbo-kurdish-multidialect
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Repositorio Whisper de OpenAI: https://github.com/openai/whisper
