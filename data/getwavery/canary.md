# getwavery/canary

## Resumen

Canary 1B v2 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA Corporation y redistribuido en formato GGUF por el usuario getwavery para su uso con transcribe.cpp, una implementación de inferencia en C++ orientada a transcripción local. El modelo base, nvidia/canary-1b-v2, contiene aproximadamente 980 millones de parámetros y está diseñado para transcribir audio en 25 idiomas europeos, incluyendo español, inglés, alemán, francés, italiano, portugués, ruso y ucraniano, entre otros.

Esta ficha describe la versión cuantizada a 8 bits (Q8_0) publicada en el repositorio getwavery/canary, que redistribuye sin modificaciones el archivo generado por el proyecto handy-computer. La cuantización reduce el tamaño del repositorio a 1,1 GB, lo que facilita su despliegue en equipos con recursos limitados mediante transcribe.cpp, sin necesidad de GPU de gama alta. Es relevante ahora porque permite ejecutar un modelo ASR multilingüe de calidad de producción en entornos locales, con licencia CC-BY-4.0 y sin dependencias de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de NVIDIA Canary 1B v2; detalles internos no incluidos en la información proporcionada) |
| Parametros totales | 980.046.848 |
| Parametros activos | no disponible (no es un MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk (25 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |
| Librería de inferencia | transcribe.cpp |
| Modelo base | nvidia/canary-1b-v2 |
| Tamaño del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base nvidia/canary-1b-v2 ni los datos de entrenamiento utilizados por NVIDIA (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se indica es que se trata de un modelo de reconocimiento automático del habla con aproximadamente 980 millones de parámetros, orientado a transcripción multilingüe en 25 idiomas europeos.

La versión publicada en este repositorio es una conversión a GGUF realizada por el proyecto handy-computer y cuantizada a 8 bits (Q8_0) para su uso con transcribe.cpp. Según la model card, los pesos no fueron reentrenados, por lo que el comportamiento de transcripción puede diferir respecto al modelo original de NVIDIA. El archivo incluido en getwavery/canary es una copia sin modificaciones del archivo fuente de handy-computer.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 25 idiomas europeos.
- Soporte multilingüe: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, eslovaco, esloveno, español, sueco, ruso y ucraniano.
- Ejecución local mediante transcribe.cpp, una implementación en C++ pensada para inferencia en CPU y GPU con modelos GGUF.
- No se dispone en la información proporcionada de detalles sobre tool calling, function calling, capacidades de agente, modo de razonamiento o soporte de visión.
- El pipeline declarado en Hugging Face es automatic-speech-recognition.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo puede convertir grabaciones de audio en texto en cualquiera de los 25 idiomas soportados, ejecutándose localmente con transcribe.cpp sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeo multilingüe: al cubrir 25 idiomas europeos, permite generar transcripciones para contenido audiovisual en distintos idiomas con un único modelo de 980 millones de parámetros y un archivo GGUF de aproximadamente 1 GB.
- Sistemas de dictado o entrada de voz en escritorio: la cuantización Q8_0 y el formato GGUF facilitan la integración en aplicaciones de escritorio que necesitan transcripción en tiempo real o diferida sin depender de la nube.
- Archivado y búsqueda de audio corporativo: transcripción de grandes volúmenes de grabaciones para indexar y buscar contenido por texto, aprovechando que el modelo puede ejecutarse en hardware modesto con transcribe.cpp.
- Atención al cliente con análisis de llamadas: conversión de grabaciones de llamadas a texto en español y otros idiomas europeos para su posterior análisis de calidad o cumplimiento normativo, manteniendo los datos dentro de la infraestructura propia.
- Investigación lingüística y sociolingüística: generación de corpus transcritos en múltiples idiomas europeos con licencia CC-BY-4.0, lo que permite redistribuir y adaptar los resultados con atribución.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en cualquiera de los 25 idiomas soportados, ejecutándose en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q8_0 ocupa aproximadamente 1,1 GB en disco; la inferencia puede ejecutarse en CPU o en GPU con un consumo de memoria del orden de 1-2 GB, aunque no se proporcionan cifras oficiales de VRAM en la información disponible.
- GPU recomendadas: no se especifican en la información proporcionada. Dado el tamaño del modelo (980 millones de parámetros en Q8_0), es previsible que quepa en GPUs de consumo como las de la gama RTX 3060 o superiores, pero esta afirmación es una estimación basada en el tamaño y no un dato publicado.
- Cabe en GPU de consumo: previsiblemente sí, por el tamaño del archivo (1,1 GB), aunque no se confirma en la documentación.
- Opciones de despliegue: transcribe.cpp (librería declarada en Hugging Face y única soportada explícitamente según la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/canary (esta ficha) | 980.046.848 | no disponible | CC-BY-4.0 | GGUF (Q8_0) | Hugging Face, transcribe.cpp |
| nvidia/canary-1b-v2 (modelo base) | no disponible en la información | no disponible | CC-BY-4.0 (según la model card) | no disponible en la información | Hugging Face |
| handy-computer/canary-1b-v2-gguf | no disponible en la información | no disponible | no disponible en la información | GGUF | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento ni de otros modelos ASR comparables con los que contrastar parámetros, contexto o benchmarks.

## Limitaciones y advertencias

- Los pesos fueron cuantizados a 8 bits (Q8_0) por handy-computer y no reentrenados; la model card advierte de que la transcripción puede diferir respecto al modelo original de NVIDIA.
- El archivo de getwavery/canary es una copia sin modificaciones del archivo de handy-computer; la responsabilidad de la conversión y cuantización recae en el proyecto original.
- No hay datos de benchmarks publicados en la información disponible, por lo que el rendimiento en precisión de transcripción (WER, etc.) no está verificado aquí.
- La licencia CC-BY-4.0 exige atribución a NVIDIA Corporation y a los autores de la conversión (handy-computer) al redistribuir o reutilizar el modelo.
- Los idiomas soportados se limitan a 25 idiomas europeos; no se indica cobertura de otros idiomas.
- No se detallan sesgos conocidos, riesgos de alucinación en transcripción ni limitaciones de contexto o duración de audio en la información disponible.
- No se especifican requisitos mínimos de hardware ni garantías de latencia para producción.

## Enlaces

- Hugging Face: https://huggingface.co/getwavery/canary
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Repositorio fuente GGUF: https://huggingface.co/handy-computer/canary-1b-v2-gguf/tree/692af661b140183b60e44f55ad03c59e1e77d078
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
