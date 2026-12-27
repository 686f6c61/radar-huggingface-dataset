# ankitsundriyal48032/hinglish-telephony-asr-nemotron-0.6b

## Resumen

Se trata de una serie de ajustes finos (fine-tunes) experimentales del modelo de reconocimiento automático del habla `nvidia/nemotron-3.5-asr-streaming-0.6b`, publicados por el usuario ankitsundriyal48032. El objetivo es transcribir conversaciones telefónicas de negocios en hinglish (mezcla de hindi e inglés) procedentes de líneas telefónicas de la India, un dominio con ruido de canal, códecs de compresión y habla espontánea que los modelos generalistas suelen degradar.

El autor conserva todos los checkpoints intermedios (v2, v3, v3b y v3c) para permitir reproducir o continuar el experimento. La versión recomendada es `v3c/finetuned.nemo`, que incorpora más datos centrados en llamadas y obtiene la mejor exactitud de la serie, aunque por un margen pequeño sobre v3. El modelo se distribuye en formato NeMo (`.nemo`), se carga con `ASRModel.restore_from` y espera audio mono a 16 kHz.

Es relevante ahora porque el modelo base de 0,6B parámetros pertenece a la familia Nemotron de NVIDIA, orientada a streaming de bajo coste, y este ajuste demuestra que es posible especializarlo para un dominio muy concreto (centros de llamadas indios) sin infraestructura de entrenamiento masiva. No obstante, el propio autor advierte de que los motores comerciales de pago siguen siendo claramente más precisos en audio de centros de llamadas indios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Nemotron 3.5 ASR streaming; neural network de reconocimiento del habla con soporte de streaming) |
| Parametros totales | 0,6B (nominal, segun el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo ASR; no aplica ventana de contexto textual, sino ventanas de audio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi), inglés (en), con foco en hinglish |
| Licencia | OpenMDW 1.1 (etiquetada como `other` en Hugging Face; enlace: https://openmdw.ai/license/1-1/) |
| Formato de pesos | NeMo (`.nemo`) |
| Tamano del repo | 23,0 GB (incluye todos los checkpoints v2, v3, v3b y v3c) |
| Audio de entrada | Mono, 16 kHz |
| Libreria | NeMo |
| Tarea | Automatic Speech Recognition (pipeline: `automatic-speech-recognition`) |
| Modelo base | nvidia/nemotron-3.5-asr-streaming-0.6b |
| Descargas / Likes | 78 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-12-24 / 2026-12-24 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del `nvidia/nemotron-3.5-asr-streaming-0.6b`, un modelo de reconocimiento automático del habla de aproximadamente 0,6B parámetros del que el autor no detalla la arquitectura interna (no se especifica si usa capas de atención completa, atención lineal o un diseño híbrido con estado recurrente). El entrenamiento se centró en audio telefónico en hindi e inglés, incorporando habla telefónica propia del autor (no publicada), además de los conjuntos públicos IndicVoices, Vaani y otras fuentes abiertas de habla en hindi y hinglish. El autor advierte de que parte de las transcripciones del corpus interno son automáticas, no revisadas por humanos, lo que introduce ruido de etiquetado en el entrenamiento.

La evolución del experimento queda documentada en cuatro checkpoints: `v2` introdujo habla telefónica propia combinada con IndicVoices y ya superaba al modelo base en llamadas; `v3` añadió más habla pública en hindi con una mejora grande respecto a v2; `v3b` continuó desde v3 con 421 horas adicionales sin mejora apreciable; y `v3c` se entrenó con datos dominados por llamadas, logrando el mejor resultado por un margen pequeño. No constan detalles sobre función de pérdida, metodología de validación numérica ni datos de benchmarks. El autor indica que una etapa final con un detector de actividad de voz suave (umbral bajo y unos 400 ms de padding) ayudó más que entrenamiento adicional.

## Capacidades

- Transcripción automática de voz (ASR) de audio telefónico en hindi, inglés y hinglish.
- Soporte de streaming, heredado del modelo base `nemotron-3.5-asr-streaming-0.6b`.
- Adaptación a dominios de centro de llamadas (call-centre) con ruido de canal y habla espontánea.
- Procesamiento de llamadas en estéreo transcribiendo cada canal por separado (instruccion del autor).
- Integración con la librería NeMo mediante `ASRModel.restore_from`.
- Deteccion de voz recomendada con umbral bajo y ~400 ms de padding para mejorar el resultado.
- No se documentan capacidades de traducción, emoción, diarización ni puntuación.

## Casos de uso

- **Transcripción de llamadas de centro de llamadas indio**: el modelo procesa audio mono a 16 kHz y se integraría tras un paso de detección de actividad de voz para evitar silencios, reduciendo el coste de transcripción de grabaciones de negocio en hindi e inglés.
- **Analítica de conversaciones de atención al cliente**: transcripciones en hinglish que alimentan pipelines de búsqueda, clasificación de tickets o detección de temas recurrentes en llamadas de soporte.
- **Identificación de llamadas en estéreo por canal**: en grabaciones con dos canales, transcribiendo cada canal de forma independiente se obtienen transcripciones separadas por interlocutor sin diarización adicional.
- **Asistencia en soporte de primer nivel en vivo**: con inferencia streaming y 0,6B parámetros, el modelo puede ejecutarse sobre GPU hardware modesto para subtitulados o ayuda en tiempo real al agente.
- **Reproducción y continuación de experimentos**: al conservarse los checkpoints v2, v3, v3b y v3c, un equipo de investigación puede comparar el impacto de cada conjunto de datos o continuar el ajuste con nuevos datos propios.
- **Prototipos de subtitulado telefónico con hardware de gama media**: el tamaño de 0,6B y el formato NeMo permiten desplegar en una sola GPU sin necesidad de clústeres.
- **Investigación comparativa sobre ASR hinglish**: como ajuste de referencia para evaluar modelos base y comerciales frente a una línea base abierta ajustada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo documenta cualitativamente que v3 mejora "grandemente" sobre v2, que v3b queda aproximadamente igual a v3 y que v3c es "el mejor, por un margen pequeño". Además, indica que los motores comerciales de pago son "claramente más precisos" en audio de centros de llamadas indios.

## Requisitos de hardware

- **VRAM estimada para inferencia (0,6B parámetros)**: no se proporcionan datos oficiales, pero un modelo de 0,6B en precisión completa (FP16) requiere aproximadamente 1,2–1,5 GB de memoria más los estados de ejecución y buffers de audio; en cuantización INT8 o INT4 bajaría a menos de 1 GB.
- **GPU recomendadas**: no especificadas por el autor. Por tamaño, cabría en GPU de consumo como RTX 3060 en adelante, y sin problemas en A10, L4, A100, H100 para despliegues con muchas solicitudes concurrentes.
- **GPU de consumo**: es muy probable que funcione en RTX 3060 12 GB, RTX 3070, RTX 4060 Ti, RTX 4090 y similares, dado el tamaño de 0,6B. No hay confirmación explícita del autor.
- **Opciones de despliegue**: carga mediante la librería NeMo (`ASRModel.restore_from("v3c/finetuned.nemo")`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son motores no orientados a ASR de NeMo).
- **Latencia y throughput**: no disponibles.
- **Formato de audio**: mono, 16 kHz. En estéreo, transcribir cada canal por separado.
- **Repo de 23 GB**: requiere espacio en disco suficiente para alojar todos los checkpoints; solo `v3c/finetuned.nemo` es necesario en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| hinglish-telephony-asr-nemotron-0.6b (v3c) | 0,6B | Hinglish telefónico / call-centre | OpenMDW 1.1 | Hugging Face (78 descargas, 1 like) |
| nvidia/nemotron-3.5-asr-streaming-0.6b (modelo base) | 0,6B | ASR general multilingüe con streaming | No disponible en la informacion | Hugging Face |
| Motores comerciales de pago (ASR para centro de llamadas indio) | No disponible | Hinglish telefónico | Propietaria | Servicios comerciales |
| IndicVoices / Vaani (datasets, no modelos) | No aplica | Habla hindi/indic | Variable | Datos abiertos (usados en el entrenamiento) |

En rendimiento, el autor afirma que su ajuste v2 ya supera al modelo base en llamadas, mientras que los motores comerciales de pago siguen siendo claramente superiores en audio de centros de llamadas indios. No se dispone de comparación con otros modelos abiertos de ASR (p. ej. Whisper, MMS, IndicWhisper) en la informacion proporcionada.

## Limitaciones y advertencias

- Los motores comerciales de pago siguen siendo claramente más precisos en audio de centros de llamadas indios; el modelo es experimental y no está pensado para reemplazar a servicios de producción sin evaluación propia.
- Los correos deletreados, nombres propios y números son el punto más débil; no deben usarse sin verificación humana.
- Las respuestas cortas ("haan", "nahi") a veces se omiten en la transcripción.
- Gran parte del texto de entrenamiento interno fue transcrito por máquinas y no corregido por humanos, lo que introduce ruido en las etiquetas.
- Licencia OpenMDW 1.1: es necesario revisar sus términos antes de un uso comercial; el repositorio está etiquetado como `license: other` en Hugging Face.
- Las fuentes de datos de entrenamiento incluyen corpus que no declaran licencia, por lo que el autor advierte de revisar la posición legal antes de un uso comercial.
- No se proporcionan transcripciones ni audio en el repositorio, solo los checkpoints y el fichero `SHA256SUMS`.
- No se han publicado números de benchmarks, por lo que no es posible comparar de forma cuantitativa con otros modelos.
- El repo ocupa 23 GB al conservar todos los checkpoints; no es necesario descargar todo para usar v3c.
- Advertencia de uso: revisar siempre transcripciones críticas (números de cuenta, direcciones, nombres) antes de integrarlas en sistemas de negocio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ankitsundriyal48032/hinglish-telephony-asr-nemotron-0.6b
- Modelo base: nvidia/nemotron-3.5-asr-streaming-0.6b (referenciado en la model card; enlace no proporcionado en la informacion)
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset IndicVoices: referenciado en la model card, sin enlace directo proporcionado
- Dataset Vaani: referenciado en la model card, sin enlace directo proporcionado
