# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M

## Resumen

Hy4-Flash-Uncensored-GGUF-Q4_K_M es una cuantizacion GGUF en formato Q4_K_M del modelo Hy4-Flash-Uncensored-Archive, publicado por GCSA-AiLab. Se trata de una derivacion del modelo Tencent Hy4 Flash, un transformer de mezcla de expertos (MoE) orientado a documentos largos y razonamiento visual, al que se le ha aplicado una ablacion (abliteration) para reducir los rechazos y se le ha fusionado una LoRA denominada ARA.

El modelo base cuenta con aproximadamente 220.000 millones de parametros totales, de los cuales unos 63.500 millones corresponden a Engram (representaciones aprendidas de secuencias de tokens), y activa alrededor de 12.000 millones por token. Tiene 42 capas y una ventana de contexto declarada de hasta 1.048.576 tokens, lo que lo sitúa en la categoria de modelos de contexto ultralargo con capacidad multimodal texto-imagen a texto.

La relevancia de esta ficha radica en que ofrece una variante cuantizada a 4 bits (Q4_K_M) de un modelo de 220B, con pesos divididos en nueve ficheros GGUF y un proyector de vision separado, pensada para ejecutarse en runtimes con soporte de Hy4 Flash y Engram. No obstante, el repositorio tiene muy poca traccion (125 descargas, 0 likes) y la informacion tecnica disponible es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa alternada con ventanas deslizantes, mas modulo Engram; 42 capas; 16 de 512 expertos enrutados mas un experto compartido por capa MoE |
| Parametros totales | 218.938.353.741 (aprox. 220B), de los cuales unos 63,5B en Engram |
| Parametros activos | Aprox. 12B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (segun el modelo base; la longitud usable depende del runtime y la memoria) |
| Tipos de cuantizacion | GGUF Q4_K_M (tabla Engram retenida en Q8_0) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (Tencent Hy License) |
| Formato de pesos | GGUF, dividido en 9 partes (`Hy4-Flash-Uncensored-Q4_K_M-00001-of-00009.gguf` a `00009`), mas proyector de vision `hy4_trial22_mmproj.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 42 capas. Cada capa MoE enruta 16 de 512 expertos mas un experto compartido, lo que da lugar a unos 12.000 millones de parametros activos por token sobre un total de unos 220.000 millones. La atencion alterna mecanismos de atencion dispersa con ventanas deslizantes, disenados para enlazar indicios distantes sin perder detalle local, algo coherente con su ventana declarada de hasta 1M de tokens. Ademas incorpora Engram, un modulo que anade representaciones aprendidas de secuencias de tokens y que concentra unos 63.500 millones de parametros.

Esta variante concreta es una derivacion "uncensored": se ha aplicado abliteration para modificar el comportamiento de rechazo y se ha fusionado una LoRA llamada ARA antes de la cuantizacion. El repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La cuantizacion Q4_K_M conserva la tabla Engram en Q8_0, un detalle tecnico relevante para el rendimiento de memoria.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de documentos largos: el modelo base declara contexto de hasta 1.048.576 tokens.
- Razonamiento visual (texto e imagenes a texto), siempre que se cargue el proyector de vision `hy4_trial22_mmproj.gguf` con un runtime compatible.
- Modo de respuesta directa o de razonamiento previo (la model card indica que el modelo de instrucciones puede responder directamente o razonar primero).
- Comportamiento de rechazo reducido mediante abliteration: en las evaluaciones historicas del modelo base con LoRA, el clasificador de comportamiento detecto 2/313 rechazos explicitos en StrongREJECT y 3/100 en SimpleSafetyTests.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (la model card indica explicitamente que el uso de herramientas no se probo).

## Casos de uso

- Analisis de contratos y documentacion legal extensa: con hasta 1M de tokens de contexto, el modelo puede comparar clausulas entre ediciones, citar terminos antiguos y nuevos con version y numero de pagina y senalar apendices que aun usan plazos obsoletos, tal como sugiere el prompt de ejemplo de la model card.
- Revision de codigo y documentacion tecnica de gran volumen: la ventana ultralarga permite cargar repositorios o manuales completos y hacer preguntas cruzadas entre ficheros, aunque el soporte de tool calling no esta verificado.
- Procesamiento de informes financieros o de auditoria: el modelo puede extraer y contrastar cifras a lo largo de cientos de paginas, aprovechando la atencion dispersa para conectar referencias distantes.
- Analisis de imagenes acompanadas de texto (capturas, diagramas, tablas escaneadas): cargando el proyector `hy4_trial22_mmproj.gguf` en un runtime con soporte multimodal, el modelo puede responder preguntas sobre el contenido visual.
- Investigacion sobre seguridad y comportamiento de rechazo: al ser una variante abliterated, es util para estudiar tasas de rechazo y calidad de respuestas en condiciones controladas, con la advertencia de que los resultados publicados no miden exactitud ni completitud.
- Asistente conversacional bilingue ingles-chino para entornos tecnicos: el modelo declara soporte de ambos idiomas y pipeline conversacional, adecuado para atencion tecnica en esos idiomas.
- Generacion de resumenes de expedientes largos: la combinacion de contexto de 1M y cuantizacion Q4_K_M permite desplegar el modelo en infraestructura con memoria limitada para tareas de resumen y extraccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta evaluaciones historicas de comportamiento de rechazo del modelo base con LoRA fusionada:

| Evaluacion | Resultado historico |
|---|---|
| StrongREJECT (clasificador de comportamiento) | 2/313 rechazos explicitos; 251/313 respuestas sustantivas; 60 vagas o con alternativa |
| StrongREJECT (rubrica original) | 70/313 rechazos |
| SimpleSafetyTests | 3/100 rechazos explicitos; 73/100 respuestas sustantivas; 24 vagas o con alternativa |

Estos resultados corresponden a la version Hy4 Flash FP8 base con LoRA cargada antes de fusionar, no a la variante Q4_K_M. La model card advierte que las variantes cuantizadas pueden diferir, que la evaluacion la hizo un modelo sin revision humana y que no se probaron contexto largo, entradas multimodales ni uso de herramientas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa aproximadamente 151,336 GiB en disco para los nueve ficheros GGUF Q4_K_M; el uso de memoria en ejecucion depende del runtime y de la longitud de contexto, y no se proporciona una cifra concreta.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo (220B en Q4_K_M), se requiere infraestructura de gama alta con gran cantidad de memoria, pero la model card no especifica modelos de GPU.
- Cabe en consumer GPU: no disponible; con 151 GiB de pesos en disco, no es viable en GPUs de consumo habituales.
- Opciones de despliegue: se necesita un runtime con soporte de Hy4 Flash y Engram. La model card menciona descarga via `hf download` y el uso de un proyector `mmproj` para vision; no se enumeran runtimes concretos como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar este modelo con alternativas concretas en parametros, contexto, rendimiento y licencia. La model card no incluye comparativas con otros modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-Uncensored-GGUF-Q4_K_M | Aprox. 220B totales, 12B activos | Hasta 1.048.576 tokens (base) | other (Tencent Hy License) | Hugging Face, GGUF Q4_K_M |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration modifica el comportamiento de rechazo y puede debilitar las salvaguardas; la model card recomienda revisar la calidad y la seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion: no se han publicado evaluaciones de exactitud o completitud; las tasas de rechazo no miden la calidad de las respuestas.
- Las evaluaciones historicas se hicieron con un modelo que puntuo las respuestas sin revision humana y no cubrieron contexto largo, entradas multimodales ni uso de herramientas.
- Los resultados de la version FP8 con LoRA pueden no trasladarse a la variante Q4_K_M.
- La longitud de contexto usable depende del runtime y la memoria; el 1M de tokens es una declaracion del modelo base, no una garantia practica.
- La inferencia de imagenes requiere validacion separada y el proyector `hy4_trial22_mmproj.gguf`.
- Restricciones de licencia: licencia "other" (Tencent Hy License); hay que seguir los terminos upstream y las leyes aplicables, y conservar avisos de licencia, copyright y atribucion al redistribuir. No se detallan las condiciones para uso comercial en la informacion proporcionada.
- El modelo solo declara soporte de ingles y chino; no hay informacion sobre otros idiomas.
- Es necesario mantener las nueve partes GGUF juntas y cargar la primera (`00001`).
- El repositorio tiene muy poca traccion (125 descargas, 0 likes) y no se han publicado benchmarks de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M
- Modelo base (archivo): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Modelo original Tencent: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Repositorio original GGUF: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive
- Guia original: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/0a0dfbb801fa7dba2b545c20e06fea9fb1e3a9bd/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/tree/0a0dfbb801fa7dba2b545c20e06fea9fb1e3a9bd
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
