# balllvin/LFM3-Omni-2B-abliterated

## Resumen

LFM3-Omni-2B-abliterated es una variante comunitaria del modelo multimodal LFM3-Omni-2B de LiquidAI, publicada por el usuario balllvin. Se trata de un modelo any-to-any (entrada de imagen y texto, salida de texto) de aproximadamente 2.166 millones de parametros, derivado mediante tecnicas de task arithmetic y abliteration a partir de LiquidAI/LFM3-Omni-2B y orcarouter/LFM3-1.7B-abliterated. La abliteration elimina o reduce las direcciones de rechazo en el espacio de activaciones, de modo que el modelo responde a peticiones que la version base tiende a declinar.

El modelo se publica en formato safetensors con precision bf16, requiere codigo personalizado (custom_code) en transformers y esta restringido por acceso gated en Hugging Face. Su relevancia radica en que ofrece capacidades multimodales image-text-to-text en un tamano de 2B parametros, adecuado para inferencia en GPU de consumo, aunque su naturaleza de merge comunitario y su licencia lfm1.0 introducen caveats importantes para uso en produccion.

No se dispone de informacion detallada sobre arquitectura interna, dataset de entrenamiento, contexto o resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_omni (transformers, custom_code); detalles internos no disponibles |
| Parametros totales | 2.166.928.384 (~2,17B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; cuantizacion posterior no documentada) |
| Idiomas soportados | en (segun tags); no disponibles en metadatos de idioma |
| Licencia | lfm1.0 (licencia "other") |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo se etiqueta con el tipo de arquitectura lfm3_omni, dentro de la familia LFM3 de LiquidAI, y se distribuye como modelo any-to-any con pipeline image-text-to-text. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones, mecanismo de atencion, uso de MoE o arquitectura hibrida, ni sobre el numero de tokens de entrenamiento o la composicion del dataset.

El proceso de creacion es comunitario: se parte de LiquidAI/LFM3-Omni-2B y de orcarouter/LFM3-1.7B-abliterated, y se aplica task arithmetic junto con abliteration para obtener una variante que reduce los comportamientos de rechazo. No se documentan en la informacion disponible si hubo RLHF, DPO u otras fases de ajuste, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): acepta imagenes y texto como entrada y produce texto.
- Pipeline any-to-any, orientado a tareas que combinan modalidades.
- Capacidad de seguir instrucciones en ingles (tag en).
- Al ser una variante abliterated, esta disenada para reducir rechazos ante peticiones que la version base declinaria.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo se declara ingles; no disponible informacion adicional.
- Capacidades especiales (modo thinking, audio, vision adicional): no disponible; se confirma modalidad imagen-texto.

## Casos de uso

- Descripcion y analisis de imagenes en ingles: el modelo puede recibir una imagen y generar descripciones o respuestas textuales, aprovechando su pipeline image-text-to-text en un tamano de 2B parametros apto para GPU de consumo.
- Prototipado de asistentes visuales: util para experimentar con interfaces conversacionales que combinan imagen y texto en entornos de investigacion, dado su formato safetensors y su integracion con transformers.
- Clasificacion y extraccion de informacion a partir de capturas o documentos escaneados: el modelo puede generar texto estructurado a partir de imagenes, aunque sin garantias de fiabilidad en produccion.
- Investigacion sobre abliteration y seguridad: el modelo sirve como objeto de estudio para analizar el efecto de la abliteration y el task arithmetic sobre el comportamiento de rechazo en modelos multimodales.
- Evaluacion comparativa de variantes comunitarias: permite comparar el rendimiento de la version abliterated frente a LiquidAI/LFM3-Omni-2B en tareas de vision-lenguaje.
- Generacion de anotaciones sinteticas en ingles: puede emplearse para producir descripciones de imagenes a escala en pipelines de datos, siempre que se revise la calidad y los sesgos de salida.
- Despliegue experimental en entornos con GPU unica: su tamano de ~2,17B en bf16 (repo de 4,5 GB) permite cargarlo en GPUs de consumo para pruebas, aunque el acceso gated y el custom_code anaden friccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16 (~4,3 GB de pesos), se estima un minimo de 6-8 GB de VRAM para cargar el modelo y generar texto; no disponible una cifra oficial.
- GPU recomendadas: no disponible informacion oficial; por tamano, GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 podrian alojar el modelo en bf16, y GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en consumer GPU: probablemente si, en GPUs con al menos 8 GB de VRAM en bf16; no confirmado por el autor.
- Opciones de despliegue: transformers con custom_code (requerido por el tag); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balllvin/LFM3-Omni-2B-abliterated | ~2,17B | no disponible | image-text-to-text (any-to-any) | lfm1.0 | Gated en Hugging Face |
| LiquidAI/LFM3-Omni-2B | no disponible | no disponible | image-text-to-text | lfm1.0 | Base oficial |
| orcarouter/LFM3-1.7B-abliterated | ~1,7B (segun nombre) | no disponible | texto (segun nombre) | no disponible | Comunitaria |

La comparativa se limita a los modelos referenciados en los metadatos; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o danino; no es recomendable su uso en produccion sin filtros adicionales.
- Riesgo de alucinacion: no hay datos de evaluacion; los modelos de 2B suelen presentar alucinaciones frecuentes en tareas de vision-lenguaje.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Licencia lfm1.0: es una licencia "other" con posibles restricciones para uso comercial; debe revisarse antes de desplegar.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que limita la distribucion automatizada.
- Requiere custom_code en transformers, lo que puede complicar la integracion en pipelines estandar.
- Modelo de merge comunitario sin documentacion de entrenamiento ni benchmarks; su fiabilidad en produccion no esta verificada.
- Longitud de contexto desconocida: no se puede planificar el uso en conversaciones largas o documentos extensos.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-Omni-2B-abliterated
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Modelo base abliterated: https://huggingface.co/orcarouter/LFM3-1.7B-abliterated
