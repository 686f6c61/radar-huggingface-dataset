# mmarreir/Muse-Glimmer-1.5-30B-Uncensored-Basalt-Ampere

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Basalt-Ampere es un pack autocontenido en formato `.basalt` de 22,3 GiB que empaqueta la cuantización Q4_K_M sin censura del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada originalmente por AtomicChat en GGUF y reempaquetada por el usuario mmarreir para el motor de inferencia Basalt. El pack integra en un único fichero los pesos, el tokenizador y protocolo de chat, la torre de visión (mmproj) y un drafter de bloques DFlash 2 para decodificación especulativa. Está orientado a GPUs Ampere (sm_86, por ejemplo una RTX 3090) y arquitecturas posteriores.

El modelo resuelve el problema de servir un modelo multimodal de 30B con contexto muy largo (400.000 tokens verificados) y visión en hardware de consumo con 24 GB de VRAM, gracias a la cuantización Q4_K_M y a la compresión de caché KV a int8. La relevancia actual radica en que combina tres piezas poco habituales en un solo artefacto: ablación de la dirección de rechazo ("uncensored"), torre de visión embebida y decodificación especulativa nativa del servidor, con API compatible con OpenAI y Anthropic.

La información pública disponible del pack es limitada: no se detallan parámetros activos, idiomas soportados ni benchmarks. Esta ficha refleja únicamente lo declarado por el autor y marca como no disponible todo lo no documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `museglimmer` (Muse Glimmer 1.5 30B de Meta, multimodal texto/imagen/video) |
| Parametros totales | 30.000 millones (según el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 400.000 tokens verificados; el GGUF de origen declara 1.048.576 (no probado aquí) |
| Tipos de cuantizacion | Q4_K_M para los pesos; mmproj en BF16; drafter DFlash 2 en Q8_0; caché KV en int8 (configuración de servicio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (repack de GGUF Q4_K_M), fichero único de 22,3 GiB |

Otros datos del repositorio: tamaño total del repo 23,9 GB, pipeline `image-text-to-text`, librería `basalt`, 144 descargas y 1 like en el momento de la consulta. SHA-256 del fichero `Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M.basalt`: `DD0AD37BFBEC1A25A0415FE9DB95CC0E184756E35C8FAFC8936923E6409ED830`.

## Arquitectura y entrenamiento

El pack parte del modelo base `meta-models/Muse-Glimmer-1.5-30B`, una arquitectura identificada en el pack como `museglimmer` que procesa texto, imagen y vídeo. No se documenta en la model card si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de tokens de entrenamiento, la composición del dataset o si hubo RLHF o DPO. Tampoco se describen innovaciones de atención más allá de la referencia a una torre de visión separada (mmproj) y a la decodificación especulativa mediante un drafter DFlash 2.

La modificación respecto al base es una ablación de dirección de rechazo de rango 1 aplicada por AtomicChat con fuerza 1,1 sobre 105 sitios, horneada en los pesos GGUF. El reempaquetado lo hizo mmarreir con el convertidor de Basalt en modo GGUF, usando solo numpy (sin torch ni ModelOpt), adjuntando drafter y mmproj. Los componentes de origen son `Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M.gguf` (15,8 GiB), `dflash-Muse-Glimmer-1.5-30B-Q8_0.gguf` (2,8 GiB) y `mmproj-Muse-Glimmer-1.5-30B-Uncensored-BF16.gguf` (3,6 GiB). No se realizó una nueva cuantización: los bloques Q4_K_M se conservan tal cual.

## Capacidades

- Generación de texto con contexto muy largo (400.000 tokens verificados).
- Comprensión de imagen y vídeo mediante la torre de visión embebida (pipeline `image-text-to-text`).
- Razonamiento y matemáticas básicas (la prueba de humo del autor resuelve "17 + 25" con respuesta 42).
- Decodificación especulativa integrada mediante drafter DFlash 2, configurable con el parámetro `spec` (valor de ejemplo 16).
- Servicio HTTP con API compatible con OpenAI (`/v1/chat/completions`) y con Anthropic, a través del servidor de Basalt.
- Comportamiento "uncensored": la ablación de dirección de rechazo reduce la tasa de negativas a peticiones sensibles.
- Soporte de tool calling, agentes o razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Servicio local de chat multimodal en una RTX 3090: el pack cabe en 24 GB con caché KV int8 (uso en vivo de 18.826 MiB según el autor) y expone una API compatible con OpenAI, por lo que puede sustituir a una API en la nube en prototipos y pruebas.
- Análisis de vídeo e imagen con contexto largo: la combinación de torre de visión y 400.000 tokens permite pasar transcripciones, capturas y descripciones en una misma conversación, útil para revisión de material audiovisual o documentación técnica extensa.
- Procesamiento de documentos largos (informes, expedientes, bases de código): 400.000 tokens permiten incluir ficheros completos sin troceado agresivo, con menos pérdida de contexto entre fragmentos.
- Investigación sobre seguridad y alineamiento: al tratarse de una versión con ablación de rechazo, sirve para estudiar el efecto de la dirección de rechazo en modelos de 30B y comparar respuestas frente al modelo base.
- Evaluación de motores de inferencia alternativos: el formato `.basalt` con drafter y mmproj integrados es un banco de pruebas para medir throughput de decodificación especulativa y soporte de visión en Basalt frente a llama.cpp u otros.
- Despliegue en estaciones de trabajo con GPU Ampere (RTX 3090, A6000) para tareas internas sin salida a internet, aprovechando que todo el artefacto es un único fichero verificable por SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento declarados son operativos: conversión completada con código de salida 0, `test_museglimmer_gguf.py` superado, plan de GPU con veredicto `fits` a 400k de contexto y KV int8 (pesos 19,09 GB, KV completo 2,99 GB, usado 20,07 GB) y uso real de 18.826 MiB en una RTX 3090. No se reportan latencias, tokens por segundo ni métricas de calidad.

## Requisitos de hardware

- VRAM estimada: alrededor de 20 GB con contexto de 400k y caché KV int8 (pesos 19,09 GB + KV 2,99 GB según el plan de GPU del autor); el uso real medido fue de 18.826 MiB.
- GPU recomendadas: NVIDIA Ampere (sm_86) o posteriores. El autor verificó en una RTX 3090 (GPU 1).
- Compatibilidad con GPU de consumo: sí, en tarjetas de 24 GB como la RTX 3090, usando una build de Basalt con soporte Ampere, por ejemplo el fork Basalt-Ampere.
- Opciones de despliegue: servidor Basalt (`basalt serve --config ...`) con API compatible con OpenAI y Anthropic en el puerto 8080. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Lanzador opcional: basalt-launcher (repositorio de MarcelodeFreitas) para cambiar entre modelos y configuraciones.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa con `spec: 16` está pensada para acelerar la generación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Basalt-Ampere (este pack) | 30B | 400k verificado (1.048.576 declarado) | Si (mmproj BF16) | Apache-2.0 | Fichero `.basalt` en Hugging Face, 144 descargas |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | Si | no disponible en esta ficha | Modelo base referenciado por el autor |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B | no disponible | Si | Apache-2.0 | GGUF Q4_K_M (15,8 GiB) + drafter + mmproj por separado |
| Otros modelos de 30B de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las tres variantes del mismo linaje documentadas en la model card; no se han facilitado datos de modelos competidores de 30B con visión y contexto de 400k, por lo que no es posible ofrecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni de alucinación; al ser un modelo de 30B con contexto muy largo, el riesgo de deterioro de calidad en posiciones lejanas del contexto no está medido.
- Idiomas: no se declara ningún listado de idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ha auditado los bytes del GGUF ni ha verificado que la ablación sea la única diferencia respecto al modelo base.
- Procedencia y seguridad: el pack proviene de una cuantización de terceros (AtomicChat) y ha sido reempaquetado por otro usuario; el propio autor recomienda revisar los ficheros, comprobar el SHA-256 y ejecutar en un entorno de confianza.
- Modelo "uncensored": la ablación de rechazo a fuerza 1,1 sobre 105 sitios puede degradar la seguridad y la fiabilidad en tareas sensibles; no es apto para producción en aplicaciones orientadas al público sin filtros adicionales.
- El contexto de 1.048.576 declarado por el GGUF de origen no se ha probado; el valor validado es 400.000.
- Soporte de hardware restringido a Ampere (sm_86) y posteriores en Basalt; las GPUs anteriores y los ecosistemas que no leen `.basalt` (llama.cpp, Ollama) no son compatibles sin conversión adicional.
- Estado de verificación: solo hay una prueba de humo aritmética; no hay benchmarks de calidad ni de multimodalidad publicados.
- Procedencia del formato: `.basalt` es un formato de un proyecto de terceros (jesdga95/basalt) y su disponibilidad depende de que el proyecto se mantenga.

## Enlaces

- Hugging Face: https://huggingface.co/mmarreir/Muse-Glimmer-1.5-30B-Uncensored-Basalt-Ampere
- Repositorio del modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado, URL no proporcionada)
- Fuente GGUF: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Fork Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- Lanzador opcional: https://github.com/MarcelodeFreitas/basalt-launcher
