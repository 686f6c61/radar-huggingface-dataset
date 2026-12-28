# EMD123/SmartiLM-Nano-176M-GGUF

## Resumen

SmartiLM-Nano-176M-GGUF es un modelo de lenguaje de 176 millones de parametros publicado por EMD123 en formato GGUF, pensado para ejecutarse en local con llama.cpp, LM Studio u otros runners compatibles con este formato. Deriva de un ajuste fino sobre google/gemma-3-270m, un modelo base de Google de la familia Gemma 3 disenado originalmente para dispositivos con recursos limitados.

El modelo esta orientado a conversacion en hebreo e ingles, con enfasis en inferencia offline y en dispositivo, segun las etiquetas de la model card. Su tamano reducido (176,4 millones de parametros y un repositorio de 1,1 GB) lo situa en la categoria de modelos "nano" que caben en memoria de GPU de consumo e incluso en CPU.

La relevancia actual radica en que los modelos cuantizados de menos de 300 millones de parametros permiten desplegar asistentes conversacionales privados sin conexion, algo especialmente util para usuarios de habla hebrea, un idioma poco cubierto en modelos abiertos de este tamano. El acceso al repositorio es restringido y requiere aceptar las condiciones de la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-3-270m; detalles no disponibles) |
| Parametros totales | 176.372.352 (~176M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no disponibles) |
| Idiomas soportados | Hebreo (he), ingles (en) |
| Licencia | Gemma (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

SmartiLM-Nano-176M-GGUF es un ajuste fino del modelo base google/gemma-3-270m de Google. La familia Gemma 3 emplea una arquitectura transformer con mecanismos modernos de atencion, pero la model card disponible no detalla las variantes especificas de la arquitectura derivada ni la configuracion exacta de capas y cabezas de atencion.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset de ajuste fino, ni sobre el uso de tecnicas como RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). Los datos que acompanan al modelo se limitan a los metadatos del Hub y las etiquetas de la model card, que lo describen como un modelo conversacional orientado a hebreo e ingles para uso en dispositivo y offline.

## Capacidades

- Generacion de texto conversacional en hebreo e ingles.
- Conversacion multi-turno (etiqueta "conversational").
- Ejecucion offline y on-device mediante el formato GGUF.
- Compatible con endpoints de la API de Hugging Face (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional offline en hebreo: el modelo puede integrarse en aplicaciones locales (móvil, escritorio) con LM Studio o llama.cpp para mantener conversaciones privadas sin conexion a internet, gracias a su tamano de 176M de parametros y su licencia de ejecucion en dispositivo.
- Traduccion y asistencia basica ingles-hebreo: un modelo bilingue pequeno resulta adecuado para tareas de apoyo textual en entornos sin conexion donde no se requiere calidad de modelos de mayor escala.
- Prototipado de chatbots educativos: desarrolladores que quieran experimentar con asistentes conversacionales en hebreo pueden desplegar el modelo en una GPU de consumo o en CPU con cuantizacion GGUF.
- Aplicaciones de privacidad por diseno: el procesamiento local sin envio de datos a la nube encaja con casos de uso sanitarios, legales o personales sensibles, aunque la calidad del modelo es limitada por su tamano.
- Integracion en pipelines con la API de Hugging Face: la etiqueta "endpoints_compatible" sugiere que puede servirse a traves de infraestructura de endpoints, util para pruebas de integracion de sistemas conversacionales.
- Pruebas de cuantizacion y benchmarking de modelos nano: el modelo sirve como caso de prueba para desarrolladores que investigan el rendimiento de modelos de menos de 200M en GGUF y su comportamiento en entornos con memoria restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Con 176M de parametros, la inferencia en FP16 requiere aproximadamente 0,4 GB de VRAM (solo pesos) mas memoria para KV cache y overhead del runtime; con cuantizacion GGUF de 4-8 bits, el modelo puede ocupar menos de 0,2 GB en pesos.
- Cabe con holgura en GPU de consumo: RTX 4090, RTX 3090, RTX 3060 e incluso GPU integradas; tambien se ejecuta en CPU.
- Opciones de despliegue: llama.cpp, LM Studio y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible indica compatibilidad con infraestructura de endpoints de Hugging Face.
- No se dispone de datos de latencia ni throughput concretos, si bien por el tamano del modelo se esperan tiempos de generacion muy bajos en hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmartiLM-Nano-176M-GGUF | 176M | No disponible | Gemma (gated) | Hugging Face (acceso restringido) | Bilingue hebreo/ingles, GGUF |
| google/gemma-3-270m | ~270M | No disponible | Gemma | Hugging Face | Modelo base del que deriva |
| No disponible | — | — | — | — | No se identifican otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos: al ser un ajuste fino sobre Gemma 3 sin documentacion del dataset de entrenamiento, se desconocen los sesgos especificos introducidos; los modelos base de la familia Gemma presentan sesgos conocidos en datos web y de idiomas dominantes.
- Riesgo de alucinacion: alto en un modelo de 176M de parametros, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto y idioma: la longitud de contexto no esta documentada; el soporte se restringe a hebreo e ingles y la calidad en hebreo no ha sido evaluada publicamente.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial y requiere aceptar los terminos en el Hub; el repositorio es de acceso restringido (gated).
- Caveats para produccion: sin benchmarks publicados, sin documentacion de cuantizaciones disponibles ni de arquitectura detallada; el modelo tiene 0 descargas y 0 "likes" en el momento de la consulta, y fue creado y actualizado el 27-28 de diciembre de 2026, por lo que no existe validacion comunitaria.
- Nombre y tamano: el nombre del modelo indica 176M pero el base es de 270M; no se documenta el proceso de poda o ajuste que explica la diferencia.

## Enlaces

- Hugging Face: https://huggingface.co/EMD123/SmartiLM-Nano-176M-GGUF
- Modelo base: google/gemma-3-270m (referenciado en los metadatos del Hub)
