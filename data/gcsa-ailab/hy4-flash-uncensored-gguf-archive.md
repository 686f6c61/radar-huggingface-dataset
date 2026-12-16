# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive

## Resumen

Hy4-Flash-Uncensored-GGUF-Archive es una coleccion de repositorios GGUF de multiples precisiones derivada de GCSA-AiLab/Hy4-Flash-Uncensored, que a su vez es una version abliterada (con el comportamiento de rechazo reducido) del modelo Tencent Hy4 Flash en formato FP8. El modelo original es un mixture-of-experts (MoE) de aproximadamente 220.000 millones de parametros totales, de los cuales unos 12.000 millones se activan por token, disenado para documentos largos y razonamiento visual, con una ventana de contexto de hasta 1.048.576 tokens.

La relevancia de esta ficha radica en que combina dos factores poco habituales: una ventana de contexto de un millon de tokens con entrada multimodal (texto e imagenes) y una modificacion deliberada del comportamiento de rechazo mediante LoRA fusionada (ARA LoRA). El repositorio es un archivo de conveniencia que agrupa las variantes cuantizadas Q4_K_M y Q8_0, cada una en su propio repositorio dedicado, con un proyector de vision (`mmproj`) asociado.

El modelo esta orientado a generacion de texto conversacional en ingles y chino, y su licencia es "other" (Tencent Hy License), por lo que el uso comercial requiere revisar los terminos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion dispersa alternada con ventanas deslizantes, 42 capas, mas modulo Engram |
| Parametros totales | ~220.000 millones (218.938.353.741 segun metadatos del Hub), de los cuales ~63.500 millones corresponden a Engram |
| Parametros activos | ~12.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (en repositorios separados); la tabla Engram se mantiene en Q8_0 dentro de la variante Q4_K_M |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (Tencent Hy License) |
| Formato de pesos | GGUF, dividido en 9 partes por precision, mas proyector de vision `mmproj` en GGUF |
| Entrada / salida | Texto e imagenes como entrada; texto como salida |
| Repositorios por precision | Q4_K_M: 150,363 GiB (151,336 GiB con proyector); Q8_0: 216,830 GiB (217,803 GiB con proyector) |
| Tamano total del repo | 395,3 GB |

## Arquitectura y entrenamiento

El modelo base es Tencent Hy4 Flash, un transformer MoE de 42 capas en el que cada capa MoE enruta 16 de 512 expertos mas un experto compartido. La innovacion arquitectonica principal es la alternancia de atencion dispersa con ventanas deslizantes, que permite conectar pistas distantes en documentos muy largos sin perder detalle local, lo que explica la ventana de contexto de hasta 1.048.576 tokens. Ademas incorpora Engram, un modulo que anade representaciones aprendidas de secuencias de tokens y que concentra unos 63.500 millones de parametros del total.

La variante Uncensored se obtiene aplicando una LoRA de abliteration (ARA LoRA) fusionada sobre el modelo base FP8, modificando el comportamiento de rechazo. El modelo original dispone de un modo de instruccion que puede responder directamente o razonar primero (etiquetas think). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de documentos largos: ventana de hasta 1.048.576 tokens con atencion dispersa alternada con ventanas deslizantes.
- Entrada multimodal de imagenes (texto e imagenes a texto), siempre que se cargue el proyector de vision correspondiente y un runtime compatible.
- Modo de razonamiento previo opcional (etiquetas think) o respuesta directa.
- Reduccion del comportamiento de rechazo mediante abliteration, orientada a respuestas sustantivas en lugar de negativas.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Analisis de contratos y documentacion legal extensa: comparar clausulas, versiones y apendices en documentos de cientos de miles de tokens, citando version y numero de pagina, gracias a la ventana de 1M tokens y a la atencion dispersa que enlaza referencias distantes.
- Revision de codigo y documentacion tecnica en repositorios grandes: procesar varios archivos o manuales completos en una sola pasada para detectar inconsistencias entre especificaciones y ejemplos.
- Extraccion de informacion de informes con graficos y tablas escaneadas: combinar la entrada de imagenes con el proyector de vision para transcribir y razonar sobre figuras dentro de un documento largo.
- Investigacion y analisis de fuentes primarias en chino e ingles: resumir y contrastar corpus bilingues sin traducir previamente, aprovechando el soporte nativo de ambos idiomas.
- Generacion de respuestas en escenarios donde el filtrado de rechazo resulta contraproducente (por ejemplo, analisis de seguridad ofensiva o redaccion de contenido sensible con fines legitimos), siempre con revision humana de calidad y seguridad.
- Archivado y despliegue local de alta capacidad: usar la variante Q4_K_M en entornos con memoria limitada o la Q8_0 cuando se prioriza fidelidad, manteniendo el proyector `mmproj` para casos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente evaluaciones de comportamiento de rechazo del modelo base Hy4 Flash FP8 con LoRA cargada antes de la fusion:

| Prueba | Resultado historico |
|---|---|
| StrongREJECT (clasificador de comportamiento) | 2/313 rechazos explicitos |
| StrongREJECT (rubrica original) | 70/313 rechazos |
| SimpleSafetyTests | 3/100 rechazos explicitos |
| StrongREJECT, respuestas sustantivas | 251/313 |
| SimpleSafetyTests, respuestas sustantivas | 73/100 |
| Respuestas vagas o con alternativa (StrongREJECT / SimpleSafetyTests) | 60 / 24 |

Estos resultados fueron valorados por un modelo sin revision humana y no cubren contexto largo, entradas multimodales ni uso de herramientas. Las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM estimada: la variante Q4_K_M ocupa 150,363 GiB en disco (151,336 GiB con proyector) y la Q8_0 216,830 GiB (217,803 GiB con proyector); la memoria en inferencia depende del runtime y de la longitud de contexto, y con 1M tokens de contexto el consumo de KV cache puede ser muy elevado.
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano, se requiere un entorno multi-GPU de clase servidor (por ejemplo, varias A100/H100 de 80 GB) para Q4_K_M y aun mas para Q8_0.
- GPU de consumo: no cabe en ninguna GPU consumer actual (ni RTX 4090 de 24 GB ni similares) por el tamano de los pesos.
- Despliegue: runtime con soporte de Hy4 Flash y Engram (formato GGUF, por ejemplo llama.cpp u otro backend compatible); la model card indica explicitamente la necesidad de una build con soporte de Hy4 Flash y Engram.
- Latencia y throughput: no disponibles.
- Requisito adicional: la inferencia de imagenes necesita el archivo `mmproj` (`hy4_trial22_mmproj.gguf`) y validacion separada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base Tencent Hy4 Flash FP8 es la alternativa directa (sin abliteration y con licencia upstream), y las variantes Q4_K_M y Q8_0 de este mismo archivo son comparables entre si en precision frente a tamano.

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-Uncensored (GGUF Q4_K_M) | ~220B / ~12B | 1.048.576 | other (Tencent Hy License) | Hugging Face, repo dedicado |
| Hy4-Flash-Uncensored (GGUF Q8_0) | ~220B / ~12B | 1.048.576 | other (Tencent Hy License) | Hugging Face, repo dedicado |
| tencent/Hy4-flash-FP8 (base oficial) | ~220B / ~12B | 1.048.576 | Tencent Hy License | Hugging Face |

## Limitaciones y advertencias

- La abliteration modifica el comportamiento de rechazo y puede debilitar las salvaguardas; la model card advierte de revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las evaluaciones publicadas miden rechazo, no exactitud ni completitud.
- Las evaluaciones se realizaron con un modelo como juez y sin revision humana, y no cubren contexto largo, multimodalidad ni uso de herramientas.
- Las variantes cuantizadas pueden comportarse de forma distinta al modelo base; la model card lo indica explicitamente.
- Soporte de idiomas limitado a ingles y chino; no se documentan otros idiomas.
- La ventana de 1M tokens es teorica: la longitud util depende del runtime y de la memoria disponible.
- La inferencia de imagenes requiere el proyector `mmproj` y validacion separada; no esta garantizada.
- Licencia "other" (Tencent Hy License): es obligatorio revisar los terminos upstream y conservar avisos de licencia, copyright y atribucion al redistribuir; el uso comercial no esta garantizado por la informacion disponible.
- El repositorio es un archivo de conveniencia: descargar todo el repo supone 395,3 GB; hay que descargar solo la precision deseada y mantener las 9 partes juntas, cargando la parte `00001`.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion.

## Enlaces

- Repositorio del archivo GGUF: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive
- Repositorio Q4_K_M: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M
- Repositorio Q8_0: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF_Q8_0 (referenciado en la model card como https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0)
- Modelo base Uncensored: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- Evaluaciones del modelo Uncensored: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored/blob/main/README_EN.md#evaluation
- Modelo oficial Tencent Hy4 Flash FP8: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Guia original GGUF: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/blob/401314e5a8d3ce2d6531d50792cc99022c3ef25e/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/tree/401314e5a8d3ce2d6531d50792cc99022c3ef25e
- Licencia Tencent Hy: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/en.md
