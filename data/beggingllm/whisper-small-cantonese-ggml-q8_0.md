# beggingllm/whisper-small-cantonese-ggml-q8_0

## Resumen

`beggingllm/whisper-small-cantonese-ggml-q8_0` es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario beggingllm el 30 de diciembre de 2026, que por su nombre y formato corresponde a una conversión con Whisper small, la familia de modelos de transcripción de OpenAI, y cuantizada en formato GGML con precisión q8_0, orientada específicamente al cantonés. La única licencia declarada es Apache 2.0 y el repositorio, de aproximadamente 0,3 GB, no incluye model card técnica más allá de ese campo de licencia.

La relevancia de este tipo de publicación es práctica: Whisper small se consideraría un modelo de referencia en transcripción con etiquetas de datos mínimos, y su versión ggml q8_0 permite ejecutarlo en CPU y GPUs de consumo mediante herramientas de la comunidad. Sin embargo, la información pública disponible es muy limitada: el repositorio no proporciona métricas, detalles de arquitectura, conjunto de entrenamiento ni idiomas confirmados (la ficha de identidad declara "no disponibles"). La ficha se redacta con lo que se puede verificar y marca explícitamente "no disponible" todo lo que no consta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper small (codificador-decodificador transformer) — inferida del nombre; no confirmada en la model card |
| Parámetros totales | No disponible en la documentación del repo; por nombre, correspondería a Whisper small (~171M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; Whisper procesa ventanas de audio de 30 s |
| Tipos de cuantización | GGML q8_0 (según nombre de publicación) |
| Idiomas soportados | No disponibles (el nombre sugiere cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (`ggml-q8_0`) |
| Tamaño del repositorio | ~0,3 GB |
| Creado | 2026-12-30 |
| Última actualización | 2026-12-30 |

## Arquitectura y entrenamiento

El nombre del repositorio y el formato ggml q8_0 sugieren una conversión de Whisper small, familia desarrollada por OpenAI con arquitectura secuencia-secuencia encoder-decoder basada en transformers, diseñada para tarea de transcripción y traducción de voz. No obstante, la model card publicada no incluye descripción de arquitectura, técnica de conversión ni cuantización más allá del propio nombre del repositorio, por lo que esa identificación es una inferencia y no un dato confirmado por el autor.

No hay información sobre el conjunto de datos de entrenamiento, número de tokens de audio, composición del corpus, uso de datos de cantonés u otras variedades de chino, proceso de fine-tuning sobre el checkpoint base, ni métodos de alineación o ajuste. Tampoco consta que se haya aplicado decodificación especulativa, atención lineal u otra innovación. Todo ello se considera "no disponible".

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio: es la capacidad que se desprende del nombre del repositorio y de la familia Whisper.
- Transcripción en cantonés: indicada por el nombre (`cantonese`), no confirmada en la documentación.
- Posible soporte de los idiomas "multilingües" de Whisper small, pero no se declaran idiomas en el repositorio.
- Carga ligera en formato ggml q8_0, pensada para ejecución local.
- No consta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No consta capacidad de visión, audio de salida ni modo "thinking".
- No constan benchmarks, demos ni códigos de ejemplo.

## Casos de uso

- Transcripción local de reuniones en cantonés: el modelo estaría pensado para transcribir audio conversacional en una máquina sin GPU, aprovechando la cuantización q8_0 y el tamaño de ~0,3 GB del repositorio.
- Subtitulado de vídeos para plataformas: utilizable en un pipeline de audio a texto con segmentación de 30 s, formato natural de Whisper.
- Archivado de llamadas o entrevistas en cantonés: procesamiento por lotes en CPU mediante herramientas que lean pesos ggml.
- Accesibilidad: generación de transcripciones para personas con dificultades auditivas en contenidos hongkoneses.
- Evaluación rápida de calidad: el modelo puede servir como punto de partida para comparar transcripciones producidas por modelos de distintos tamaños antes de desplegar en producción.
- Filtrado y búsqueda sobre archivos de audio: transcribir y después indexar el texto en un motor de búsqueda; al ser una conversión GGML puede integrarse en scripts sin dependencias pesadas.
Caveat para cada caso: al no existir métricas publicadas en el repositorio, la adecuación real a estos escenarios no se puede garantizar y requeriría evaluación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye modelo de evaluación, WER para cantonés ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica en el repo. Para referencia orientativa de Whisper small en q8_0, el archivo suele situarse en el rango de cientos de megabytes (el repo completo es de 0,3 GB), lo que permite ejecutarlo en CPU y en GPUs de consumo.
- GPUs recomendadas: no disponible en la documentación. Dada la cuantización q8_0, no se requiere una GPU específica.
- ¿Cabe en GPU de consumo? La inferencia sobre un archivo de este tamaño es viable en CPU sin GPU; no hay datos publicados de prueba.
- Opciones de despliegue: no constan en el repo. El formato ggml sugiere herramientas que lo consuman, pero no hay instrucciones del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/audio | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| beggingllm/whisper-small-cantonese-ggml-q8_0 | No disponible (por nombre, Whisper small) | No disponible (Whisper: ventanas de 30 s) | Apache 2.0 | GGML q8_0 | Ninguna benchmark ni model card técnica publicada |
| openai/whisper-small | ~244M en la versión oficial de OpenAI (según documentación pública de Whisper; dato no verificado aquí) | 30 s por ventana | MIT | PyTorch / safetensors | Modelo base de referencia, multilingüe |
| Otras conversiones ggml de Whisper de la comunidad | Variable | Variables | MIT/Apache según conversor | GGML | Muy comunes; conviene verificar procedencia |

La comparativa completa no está disponible porque el repositorio no publica la procedencia del checkpoint base, el idioma evaluado ni métricas que permitan compararlo objetivamente con otros modelos.

## Limitaciones y advertencias

- Model card prácticamente vacía: solo contiene el campo `license: apache-2.0`; no hay descripción, métricas ni instrucciones de uso.
- Procedencia no verificada: no se confirma que el checkpoint sea un fine-tuning de Whisper small ni qué corpus se usó.
- Riesgo de alucinación en transcripción: es un riesgo general de los modelos de ASR tipo Whisper y no hay evaluaciones publicadas que lo cifren.
- Idiomas no declarados: aunque el nombre apunta a cantonés, no se documenta si otras variedades de chino o inglés funcionan correctamente.
- Sin datos de calidad: no se puede garantizar el rendimiento sobre audio real sin evaluar.
- Licencia Apache 2.0 declarada en el repo, pero el modelo base Whisper de OpenAI se publica bajo MIT; conviene revisar la compatibilidad y las condiciones de atribución antes de un uso comercial.
- Fecha de creación 2026-12-30: publicación muy reciente y sin actividad (0 descargas, 0 likes), por lo que no ha sido validada por la comunidad.
- Formato q8_0: la cuantización puede degradar ligeramente la precisión frente al modelo en coma flotante original; no hay comparación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/beggingllm/whisper-small-cantonese-ggml-q8_0
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- No constan otros enlaces (papers, blogs, demos) en la información disponible.
