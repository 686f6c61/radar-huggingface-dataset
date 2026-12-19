# ARTPARK-IISc/SraVaani-1.5

## Resumen

SraVaani-1.5 es un modelo de reconocimiento automático del habla (ASR) desarrollado por ARTPARK-IISc, una colaboración entre ARTPARK y el Indian Institute of Science. Se trata de un ajuste fino (finetune) de SraVaani-1.0 orientado a la transcripción de voz en hindi y otras lenguas indoarias, con cobertura declarada de 25 idiomas que incluyen hindi, kannada, malayalam, télugu, inglés, guyaratí, panyabí, oriya, bengalí, tamil, asamés, sánscrito, nepalí, maratí, maithili, konkani, bodo, dogri, manipuri, santali, sindhi, urdu, cachemirí y otras lenguas del subcontinente indio.

El modelo emplea una arquitectura de tipo TDT (Token-and-Duration Transducer), indicada explícitamente en la etiqueta `sravaani_tdt`, que combina la decodificación de tokens con la predicción de duraciones para reducir el número de pasos de decodificación en comparación con los transductores clásicos. Está publicado con licencia MIT, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face. El tamaño del repositorio es de 0,9 GB, lo que sugiere un modelo de escala media apta para despliegue en GPU de consumo.

Su relevancia actual radica en la escasez de modelos ASR abiertos con cobertura amplia de lenguas indoarias de bajos recursos, un ámbito donde la mayoría de los sistemas comerciales tienen un rendimiento muy desigual. SraVaani-1.5 se apoya en los corpus Vaani y Vaani-transcription-part del propio ARTPARK-IISc para ampliar la cobertura lingüística respecto a su versión anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), etiqueta `sravaani_tdt` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 25: hi, kn, ml, te, en, gu, pa, or, bn, ta, as, sa, ne, mr, mai, kok, brx, doi, mni, sat, sd, ur, ks y otros del subcontinente indio |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,9 GB; requiere `custom_code`) |
| Pipeline | automatic-speech-recognition |
| Modelo base | ARTPARK-IISc/SraVaani-1.0 |
| Tamano del repositorio | 0,9 GB |
| Acceso | Restringido (gated) en Hugging Face |
| Descargas | 89 |
| Likes | 10 |
| Creado / actualizado | 2026-12-09 / 2026-12-17 |

## Arquitectura y entrenamiento

SraVaani-1.5 se basa en una arquitectura TDT (Token-and-Duration Transducer), una variante de los transductores de secuencia a secuencia en la que el decodificador predice conjuntamente el siguiente token y su duración, lo que permite avanzar varios fotogramas de audio en un solo paso y reducir el coste computacional frente a los RNN-T tradicionales. La etiqueta `custom_code` del repositorio indica que la inferencia requiere código personalizado, probablemente por la implementación específica del módulo TDT.

El modelo es un ajuste fino de SraVaani-1.0 sobre los conjuntos de datos Vaani y Vaani-transcription-part de ARTPARK-IISc, orientados a voz y transcripción en lenguas indias. No se dispone de información sobre el número de tokens o horas de audio empleados, la composición exacta del dataset, ni sobre si se aplicaron técnicas de alineación o refuerzo (RLHF/DPO), que en un modelo ASR no serían el mecanismo habitual. Tampoco se documenta en la información disponible ninguna innovación adicional más allá de la propia arquitectura TDT.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 25 idiomas del subcontinente indio y en inglés.
- Cobertura multilingüe amplia: hindi, kannada, malayalam, télugu, tamil, bengalí, guyaratí, panyabí, oriya, asamés, sánscrito, nepalí, maratí, maithili, konkani, bodo, dogri, manipuri, santali, sindhi, urdu, cachemirí, entre otros.
- Decodificación eficiente mediante TDT, con predicción conjunta de token y duración.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo de razonamiento explícito (etiquetas think).
- No se documenta capacidad de traducción ni de diálogo; el pipeline declarado es exclusivamente `automatic-speech-recognition`.

## Casos de uso

- Transcripción de reuniones y actas en hindi y otras lenguas indias: el modelo puede convertir grabaciones de audio en texto para generar actas automáticas en entornos administrativos o educativos del subcontinente, aprovechando su cobertura de 25 idiomas.
- Subtitulado y accesibilidad de vídeo: integrado en un pipeline de procesamiento de audio, permite generar subtítulos en lenguas indoarias para contenido audiovisual, un nicho con poca oferta abierta de calidad.
- Atención al cliente en centros de llamadas multilingües: transcripción de conversaciones telefónicas en hindi, tamil, télugu o bengalí para análisis de calidad y búsqueda posterior sobre el texto transcrito.
- Documentación clínica dictada: transcripción de notas médicas dictadas en lenguas regionales para su incorporación a historiales electrónicos, con revisión humana posterior.
- Archivado y búsqueda de patrimonio oral: digitalización de grabaciones de lenguas de bajos recursos (sánscrito, santali, manipuri, bodo, dogri) para construir índices de texto consultables.
- Generación de corpus para entrenamiento de otros modelos: uso del ASR para transcribir audio no etiquetado y producir datos de texto en lenguas con escasez de recursos.
- Accesibilidad en dispositivos: despliegue en GPU de consumo (el repo ocupa 0,9 GB) para dictado por voz en aplicaciones locales en hindi u otras lenguas indoarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (0,9 GB) sugiere que los pesos en precisión de 16 bits ocupan del orden de 1 GB, por lo que la inferencia cabría con holgura en GPU de consumo, pero no se confirma el dato.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es razonable esperar que funcione en GPU de consumo tipo RTX 3060 o superior, aunque no hay confirmación en la información proporcionada.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, pero no confirmado.
- Opciones de despliegue: no disponible. El repositorio requiere `custom_code`, por lo que no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI; haría falta revisar el código de inferencia incluido en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| SraVaani-1.5 (ARTPARK-IISc) | ASR TDT, 25 idiomas indoarios | no disponible | no disponible | MIT | Gated en Hugging Face |
| SraVaani-1.0 (ARTPARK-IISc) | ASR, modelo base del anterior | no disponible | no disponible | no disponible en la información | no disponible |
| Alternativas ASR abiertas para lenguas indias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes sobre modelos comparables de la misma categoría (ASR multilingüe para lenguas indoarias) para establecer una comparativa cuantitativa fiable. La única referencia directa es SraVaani-1.0, del que SraVaani-1.5 es un ajuste fino, pero no se documentan sus especificaciones ni su rendimiento.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear pipelines automatizados.
- Requiere `custom_code`: la inferencia no es estándar y depende del código incluido en el repositorio; puede no funcionar directamente en frameworks de despliegue habituales sin adaptación.
- Sesgos conocidos: no documentados en la información disponible. Al entrenarse sobre corpus del subcontinente indio, es esperable un sesgo hacia variedades y acentos de esa región, pero no se confirma.
- Riesgo de alucinación: en ASR, el riesgo se traduce en transcripciones incorrectas o inventadas en audio con ruido, acentos no representados o lenguas de muy bajos recursos (santali, bodo, dogri, manipuri), donde la cobertura del corpus es probablemente menor.
- Limitaciones de contexto e idioma: no se documenta la duración máxima de audio soportada ni el rendimiento por idioma; la cobertura de 25 idiomas no implica calidad homogénea.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de un despliegue en producción.
- Caveats para producción: no hay benchmarks publicados, no se documentan requisitos de hardware ni latencia, y el número de descargas (89) y likes (10) es bajo, lo que indica una validación comunitaria limitada.
- El modelo está en fase temprana de adopción (creado en diciembre de 2026), por lo que la documentación y el soporte pueden ser escasos.

## Enlaces

- Hugging Face: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Dataset Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Dataset Vaani-transcription-part: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-transcription-part
- Paper (arXiv:2608.08235): https://arxiv.org/abs/2608.08235
