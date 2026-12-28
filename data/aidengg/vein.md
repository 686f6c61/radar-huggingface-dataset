# AidenGG/vein

## Resumen

Vein es una redistribución cuantizada y empaquetada de CohereLabs/cohere-transcribe-2.0, un modelo de reconocimiento automático del habla (ASR) publicado por Cohere Labs. El paquete lo mantiene AidenGG y está pensado exclusivamente para Vein, un transcriptor para Apple Silicon Macs: los pesos se disponen en el diseño exacto que esperan los kernels GPU de Vein, por lo que ninguna otra herramienta puede leerlos directamente. La versión de partida es la revisión `e7a14c47621a0b2f905fe22e42f601ac0e218201` del modelo original, bajo licencia Apache 2.0.

El modelo base es un encoder-decoder de tipo transformer con dos cabezas de alineación temporal (pasos de 80 ms y refinado a 10 ms). Vein aplica cuantización post-entrenamiento: 8 bits con una escala por fila en la mayoría de matrices del encoder y 4 bits con escala y offset por cada 32 pesos en la mayoría de matrices del decoder, dejando el resto en fp16 o fp32. Además incluye las 45 primeras de las 48 capas del encoder como modelos Core ML de 8 bits para el Neural Engine de Apple. No se ha entrenado nada en el proceso.

Su relevancia es práctica: condensa un ASR multilingüe de 14 idiomas en un paquete de 4,2 GB con degradación mínima del error (por ejemplo, 4,39 % de WER en inglés fp32 frente a 4,46-4,48 % en Vein). La contrapartida es que solo es utilizable dentro de Vein; para cualquier otro entorno hay que acudir al modelo original de Cohere Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (heredada de CohereLabs/cohere-transcribe-2.0), con dos cabezas de alineacion temporal (80 ms y 10 ms; la de 10 ms se omite en Vein) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de evaluacion usa clips de hasta 35 s; el clip de referencia dura 9 minutos) |
| Tipos de cuantizacion | Encoder: int8 con escala por fila; decoder: int4 con escala y offset por 32 pesos; resto en fp16/fp32; Core ML int8 para Neural Engine (45 de 48 capas) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | Propietario de Vein: `model/weights.bin`, `index.json`, `vocab.json`, `alignment.bin`, `alignment.json` y modelos Core ML `encoder/model0` a `model4` |

## Arquitectura y entrenamiento

No se ha realizado entrenamiento: el paquete se deriva de la revisión indicada del checkpoint CohereLabs/cohere-transcribe-2.0 aplicando cuantización y reformateo. La arquitectura subyacente es un transformer encoder-decoder con 48 capas en el encoder. El modelo original dispone de dos cabezas que localizan cada palabra en el audio: una con resolución de 80 ms y otra que refina los tiempos a 10 ms; Vein conserva la primera (con etiquetas reformateadas) y deja fuera la segunda. También genera `alignment.bin`/`alignment.json` para marcar cuándo se pronuncia cada palabra.

El despliegue combina dos ruta de ejecución: la GPU (todo el grafo con pesos cuantizados int8/int4) y el Neural Engine, al que se delegan las 45 primeras capas del encoder convertidas a Core ML int8 (dos variantes: `encoder` para M4, M5 y A18 Pro, con la mitad de las matrices admitiendo entradas int8; y `encoder-fp16` para M1 a M3). Vein deja los clips de menos de 15 s a la GPU y descarga `model4` solo en chips con GPU pequeña. El paquete incluye un clip de 6 MB (9 minutos de coreano e inglés con texto de referencia, formado con frases de desarrollo de FLEURS de Google, CC BY 4.0) para validación y ajuste.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción de audio mixto, incluyendo código-switching entre coreano e inglés (según las evaluaciones HiKE).
- Marcado temporal a nivel de palabra mediante la cabeza de alineación de 80 ms incluida.
- Gestión de clips de diversa duración: clips cortos (menos de 15 s) en GPU y clips más largos que pueden usar Neural Engine y GPU; el clip de referencia demuestra manejo de grabaciones de 9 minutos.
- Ejecución acelerada en Apple Silicon mediante Core ML y el Neural Engine.
- No disponible: tool calling, modo de razonamiento, capacidades de visión o audio más allá de la transcripción, ni generación de texto libre.

## Casos de uso

- Transcripción local en Mac: el paquete está construido para Vein, que descarga los pesos automáticamente y transcribe ficheros desde línea de comandos (`vein transcribe FILE --model ../model`), aprovechando GPU y Neural Engine sin dependencias en la nube.
- Actas de reuniones y clases: el clip de referencia de 9 minutos y la evaluación con fragmentos de hasta 35 s indican viabilidad para grabaciones largas segmentadas, con marcas temporales de palabra para generar subtítulos o índices navegables.
- Subtitulado y alineación temporal: `alignment.bin` proporciona un instante por palabra, útil para subtítulos sincronizados y para resaltar texto en reproductores.
- Contenido audiovisual multilingüe: cubre 14 idiomas, incluidos japonés, coreano, árabe y chino, para transcribir material de distintos mercados con un único modelo.
- Audio con mezcla de idiomas: la evaluación HiKE (coreano con inglés) muestra que el modelo transcribe enunciados con code-switching, adecuado para entrevistas o grabaciones bilingües.
- Validación de calidad en pipelines de ASR: Vein incluye `eval.speech` para ejecutar `fleurs-ko-dev` y `fleurs-en-dev` y comprobar la salida tras la cuantización, útil como paso previo a producción.
- Investigación sobre cuantización: los datos comparativos fp32 frente a int8/int4 permiten estudiar el impacto de la cuantización en ASR (diferencias del orden de 0,01-0,1 puntos porcentuales en los casos publicados).

## Benchmarks y rendimiento

| Error rate (%) | Original (fp32) | Vein, GPU alone | Vein, Neural Engine and GPU |
|---|---|---|---|
| English, FLEURS test, 647 clips, words | 4.39 | 4.48 | 4.46 |
| Korean, FLEURS test, 382 clips, letters | 4.00 | 3.98 | 4.00 |
| Korean with English, HiKE, 1,121 clips, both mixed | 13.95 | 13.84 | 13.92 |
| Korean lectures, 177 parts of up to 35 s, letters | 20.19 | 20.11 | 20.18 |

Advertencia del autor: las transcripciones de las clases están editadas manualmente, por lo que esa fila compara columnas entre sí más que el error real del modelo. La última columna ejecutó 45 capas en Neural Engine en todos los clips; Vein delega en la GPU los clips de menos de 15 s.

## Requisitos de hardware

- Diseñado para Apple Silicon: GPU de las series M1 a M5 y A18 Pro para la ruta Neural Engine; M4, M5 y A18 Pro usan `encoder/` y M1 a M3 usan `encoder-fp16/`.
- Tamaño en disco del repositorio: 4,2 GB (2,2 GB de pesos GPU, 39 MB de alineación, 6 MB de clip de referencia y dos juegos de encoder Core ML de 1,8 GB cada uno; Vein solo descarga uno y `model4` únicamente en chips con GPU pequeña).
- Memoria/VRAM: no disponible explícitamente; el proceso de conversión requiere 5 GB de memoria libre y 13 GB de disco.
- Otras GPU: no soportadas por este paquete; los pesos no son legibles por vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: exclusivamente mediante Vein (`vein transcribe FILE --model ../model`, con `--layers 36 --neural ../encoder` para el Neural Engine).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Idiomas | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Vein (AidenGG/vein) | ASR, paquete para Vein en Apple Silicon | int8 encoder, int4 decoder, Core ML int8 | 14 | apache-2.0 | Solo Vein | WER 4,46-4,48 % inglés FLEURS (frente a 4,39 % fp32) |
| CohereLabs/cohere-transcribe-2.0 | ASR original | fp32 | 14 | apache-2.0 | Hugging Face, cualquier entorno compatible | WER 4,39 % inglés FLEURS |
| Otros ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de otros modelos ASR comparables en la información disponible.

## Limitaciones y advertencias

- Uso exclusivo dentro de Vein: el autor advierte explícitamente de que ningún otro programa lee estos pesos. Fuera de Vein hay que usar CohereLabs/cohere-transcribe-2.0.
- Plataforma restringida: Apple Silicon; no hay ruta documentada para CUDA, CPU genérica ni servidores Linux con GPU.
- La cabeza de alineación a 10 ms se ha omitido; solo está disponible la resolución de 80 ms.
- Error más alto en audio complejo: 13,95-13,92 % en coreano con inglés (HiKE) y 20,19-20,18 % en clases de coreano.
- Las métricas de clases proceden de transcripciones editadas, por lo que no son un WER absoluto comparable.
- Riesgo de alucinación y sesgos: no hay datos publicados en la información disponible; al ser una cuantización post-entrenamiento no se ha corregido ningún sesgo del modelo original.
- Licencia Apache 2.0 heredada del modelo base, compatible con uso comercial; el clip de referencia incorpora material de FLEURS distribuido bajo CC BY 4.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado el 24 de diciembre de 2026 y sin mantenimiento ni histórico de versiones todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AidenGG/vein
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de Vein: https://github.com/AidenGeunGeun/Vein
- Guía de compilación: https://github.com/AidenGeunGeun/Vein/blob/main/CONTRIBUTING.md#building
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
