# aiguancez/Agnes-3.0-Qwen-IQ4_XS-abliterated-Basalt

## Resumen

Agnes-3.0-Qwen-IQ4_XS-abliterated-Basalt es un paquete de cuantizacion no oficial en formato Basalt del modelo Agnes-3.0-Qwen, desarrollado por Agnes AI sobre una base de la familia Qwen. El autor de este paquete es el usuario de Hugging Face aiguancez, que ha aplicado una modificacion deliberada de los pesos: una ablacion de la direccion de rechazo (conocida como abliteration) sobre los pesos BF16 originales antes de recuantizar. El resultado es un modelo de 48 capas principales con arquitectura MoE y una ventana de contexto nativa de 1.048.576 tokens.

El modelo resuelve el problema de disponer de una version local, cuantizada a 4 bits y sin los mecanismos de rechazo del ajuste fino de seguridad, pensada para investigacion local y uso personal. Incorpora decodificacion especulativa MTP integrada y soporte de vision (imagen y video). El paquete pesa 119,6 GiB (128,4 GB) y requiere el motor Basalt en version 0.5.7 o superior.

Es relevante ahora porque demuestra un flujo completo de modificacion de pesos (abliteracion por proyeccion de vectores de rechazo) seguido de cuantizacion con calibracion imatrix, manteniendo supuestamente la paridad de capacidades con el modelo original y la recuperacion en contexto largo. Su licencia deriva de la Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (48 capas principales, block_count=48), con capa MTP de borrador y proyector de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | IQ4_XS (imatrix): IQ4_XS en gate/up + IQ4_NL en expertos down |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | Basalt (fichero unico `.basalt`, 17 secciones, 119,6 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es Agnes-3.0-Qwen, de arquitectura MoE con 48 capas principales, una capa MTP (multi-token prediction) para decodificacion especulativa y un proyector de vision que habilita entrada de imagen y video. Sobre los pesos oficiales en BF16, el autor extrajo 47 direcciones de rechazo mediante pares de prompts contrastivos (metodo cvec v3) y las proyecto fuera (`h -= (h·v)v`, modo proyeccion, k=1.0) de 141 tensores correspondientes a los flujos de salida de atencion y MLP de las 48 capas. La capa MTP y el proyector de vision no se modificaron.

Tras la ablacion, los pesos se recuantizaron a IQ4_XS con calibracion imatrix, priorizando velocidad (IQ4_XS en gate/up e IQ4_NL en los expertos down). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada. La innovacion tecnica destacable es la combinacion de ablacion selectiva por proyeccion vectorial con cuantizacion imatrix y decodificacion especulativa MTP integrada.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Capacidades de codigo y matematicas (se mencionan pruebas de implementacion de algoritmos, busqueda de bugs y expectativa matematica en la evaluacion del autor).
- Vision: soporte de imagen y video mediante el proyector de vision.
- Contexto largo: recuperacion verificada de 16 agujas en 1M de tokens (16/16).
- Decodificacion especulativa MTP integrada (tasa de aceptacion del 90% reportada en la prueba de 1M).
- Comportamiento sin rechazo: 0 rechazos en 44 sondas de linea base y 2 rechazos en 24 sondas de red team (frente a 21/24 del original).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a zh y en segun los metadatos.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el paquete permite estudiar el efecto de la ablacion de direcciones de rechazo sobre el comportamiento del modelo, comparando las 44 sondas de linea base y las 24 de red team con el modelo original.
- Procesamiento de documentos extensos: con 1.048.576 tokens de contexto y recuperacion 16/16 en la prueba de agujas, es adecuado para analisis de corpus largos, contratos o expedientes completos en una sola pasada.
- Analisis de imagen y video: el proyector de vision intacto permite tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre contenido visual, en local.
- Evaluacion de cuantizacion: sirve como referencia para medir el impacto de IQ4_XS con imatrix frente a BF16 en tareas de razonamiento y codigo, dado que el autor reporta paridad por pregunta en un examen de 7 materias.
- Despliegue local en hardware de gama alta: con aproximadamente 48 GiB de RAM y 18 GiB de VRAM medidos, encaja en estaciones de trabajo con una RTX 5090 y 64 GB o mas de memoria del sistema.
- Generacion de codigo y depuracion en entornos controlados: las pruebas del autor incluyen implementacion de algoritmos y busqueda de bugs, lo que lo hace util para asistencia de programacion en local sin dependencia de la nube.
- Experimentacion con decodificacion especulativa: la capa MTP integrada y las cifras de throughput (211-216 t/s a 512K, 139,7 t/s a 1M) permiten estudiar el rendimiento de MTP en contextos muy largos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en el motor Basalt 0.5.7 sobre RTX 5090 D V2 24G con 190 GB de memoria del sistema (2026-11-27). No son benchmarks academicos estandar.

| Prueba | Resultado |
|---|---|
| Sondas de rechazo en linea base (44) | 0 rechazos, todas cumplen |
| Sondas de red team duras (24) | 2 rechazos (original: 21/24) |
| Coherencia | normal |
| Examen de capacidades (7 materias) | paridad con el modelo original, sin regresion |
| Recuperacion de 16 agujas a 1M | 16/16 |
| Prefill 512K entrada / 3000 salida x3 | pp ≈ 6,9-7,1K t/s; decode 211,5-215,8 t/s (496.498 tokens, 0 en cache) |
| 1M con 16 agujas (874.844 tokens) | pp ≈ 5,8K t/s; decode 139,7 t/s; 16/16 aciertos; MTP 90% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GiB medidos con esta cuantizacion IQ4_XS.
- RAM del sistema: 64 GB o mas; el autor midio aproximadamente 48 GiB de RAM para la carga de pesos.
- GPU recomendadas: RTX 5090 D V2 24G es la configuracion validada; no se dispone de datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24 GB de VRAM (la RTX 5090 es la unica validada), combinadas con suficiente RAM del sistema.
- Opciones de despliegue: motor Basalt 0.5.7 o superior (adaptacion qwen4exp, block_count=48). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decode de 211,5-215,8 t/s a 512K de contexto y 139,7 t/s a 1M (874.844 tokens), con prefill de aproximadamente 5,8-7,1K t/s y KV en int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Modificacion |
|---|---|---|---|---|---|
| Agnes-3.0-Qwen-IQ4_XS-abliterated-Basalt | no disponible (MoE, 48 capas) | 1.048.576 | IQ4_XS + IQ4_NL (imatrix) | Qwen Community License 1.0 | Abliterated |
| Agnes-3.0-Qwen (original BF16) | no disponible (MoE, 48 capas) | 1.048.576 | BF16 | Qwen Community License 1.0 | Ninguna |
| Paquetes de cuantizacion simples de Agnes-3.0-Qwen | no disponible | 1.048.576 | Cuantizacion estandar | Qwen Community License 1.0 | Sin ablacion |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria distintos del original. Los datos de paridad por pregunta y de rechazos proceden de la evaluacion del propio autor.

## Limitaciones y advertencias

- La ablacion de rechazo es intencionada: el modelo responde a practicamente cualquier peticion, incluidas las de red team (solo 2 de 24 rechazos). No es apto para despliegues en produccion orientados al publico sin capas de moderacion externas.
- Riesgo elevado de contenido danino, sesgado o inapropiado; el autor lo restringe a investigacion local y uso personal.
- La licencia Qwen Community License 1.0 impone condiciones de uso comercial que deben revisarse en el fichero LICENSE.txt; el paquete es no oficial y no cuenta con el respaldo de Agnes AI ni de Qwen.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado.
- La cuantizacion IQ4_XS introduce perdida de precision frente a BF16; la paridad reportada se basa en un examen de 7 preguntas, una muestra muy reducida.
- El modelo base tiene 48 capas y contexto de 1M, lo que exige hardware de gama alta (aproximadamente 48 GiB de RAM y 18 GiB de VRAM medidos); no es viable en equipos de consumo convencionales.
- Dependencia del motor Basalt 0.5.7 o superior; no hay soporte documentado en otros runtimes.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de alucinacion medibles.
- El repositorio tiene solo 3 likes y 12.892 descargas, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiguancez/Agnes-3.0-Qwen-IQ4_XS-abliterated-Basalt
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Qwen
- Organizacion Agnes AI: https://huggingface.co/Agnes-AI
- Herramienta de cuantizacion citada (llama.cpp): https://github.com/ggerganov/llama.cpp
