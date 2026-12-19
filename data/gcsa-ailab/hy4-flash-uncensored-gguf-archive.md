# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive

## Resumen

Hy4-Flash-Uncensored-GGUF-Archive es una coleccion de cuantizaciones GGUF del modelo Hy4-Flash-Uncensored-Archive, un derivado del modelo MoE Hy4 Flash de Tencent. El modelo base es un mixture-of-experts de aproximadamente 220.000 millones de parametros totales (63.500 millones en el modulo Engram) con unos 12.000 millones de parametros activos por token, 42 capas y una ventana de contexto de hasta 1.048.576 tokens. Este repositorio distribuye versiones cuantizadas Q4_K_M y Q8_0 en formato GGUF, junto con un proyector de vision (`mmproj`) para entrada de imagenes.

El derivado incorpora una abliteracion (eliminacion de comportamiento de rechazo) mediante un LoRA ARA fusionado, lo que reduce las negativas explicitas del modelo. El repositorio es un archivo publico pensado para descargar una sola version y no la coleccion completa, ya que el tamano total del repo alcanza 395,3 GB. Es relevante para desarrolladores que necesitan desplegar un modelo MoE de contexto millonario en entornos con llama.cpp u otros runtimes compatibles con GGUF, con capacidad de razonamiento multimodal y soporte multilingue en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con atencion dispersa alternada con ventanas deslizantes, 42 capas, modulo Engram |
| Parametros totales | 218.938.353.741 (aprox. 220B), de los cuales 63,5B en Engram |
| Parametros activos | Aprox. 12B por token; cada capa MoE usa 16 de 512 expertos enrutados mas 1 experto compartido |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | Q4_K_M (150,363 GiB sin proyector, 151,336 GiB con proyector), Q8_0 (216,830 GiB sin proyector, 217,803 GiB con proyector); la tabla Q4_K_M conserva la tabla Engram en Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (Tencent Hy License) |
| Formato de pesos | GGUF, dividido en 9 partes por cuantizacion; proyector de vision `hy4_trial22_mmproj.gguf` |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer de tipo mixture-of-experts con atencion dispersa alternada con ventanas deslizantes, disenada para conectar pistas distantes en documentos largos conservando el detalle cercano. Incorpora un modulo Engram que anade representaciones aprendidas de secuencias de tokens. Cada capa MoE enruta 16 de 512 expertos mas un experto compartido, con aproximadamente 12B de parametros activos por token sobre un total de unos 220B.

El derivado Uncensored aplica una abliteracion mediante un LoRA ARA fusionado sobre el modelo FP8 original de Tencent. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El modelo de instrucciones puede responder directamente o razonar primero, segun la model card.

## Capacidades

- Generacion de texto y razonamiento, con modo de respuesta directa o razonamiento previo.
- Entrada multimodal de texto e imagenes (requiere el proyector de vision `mmproj` y un runtime con soporte de vision).
- Razonamiento visual y sobre documentos largos gracias a la ventana de contexto de hasta 1M tokens.
- Soporte multilingue en ingles y chino.
- Comportamiento de rechazo reducido respecto al modelo base (abliteracion), segun las evaluaciones historicas del autor.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de contratos y documentos legales extensos: el modelo puede procesar documentos de hasta 1M tokens para comparar clausulas entre ediciones, citar terminos antiguos y nuevos con version y numero de pagina y senalar pasajes inconsistentes en anexos, como sugiere el ejemplo de la model card.
- Revision de documentos tecnicos multimodal: con el proyector `mmproj`, puede extraer informacion de imagenes incrustadas (diagramas, capturas) junto con el texto del documento en una misma consulta.
- Razonamiento visual para inspeccion de calidad: analisis de imagenes de producto o capturas de pantalla combinado con texto para generar informes estructurados.
- Asistentes de investigacion en ingles y chino: sintesis de literatura y comparacion de fuentes en ambos idiomas aprovechando el soporte bilingue.
- Despliegue local en entornos con llama.cpp u otros runtimes GGUF: la cuantizacion Q4_K_M (150 GiB) permite ejecutar el modelo en infraestructura con memoria suficiente sin necesidad de pesos FP8 originales.
- Generacion de texto de largo alcance con coherencia documental: resumenes y extraccion de informacion sobre corpus muy extensos gracias a la ventana de 1M tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta evaluaciones historicas de rechazo del modelo base con LoRA fusionado:

| Evaluacion | Resultado historico |
|---|---|
| StrongREJECT (clasificador de comportamiento) | 2/313 rechazos explicitos; 251/313 respuestas sustantivas; 60 vagas o con alternativa |
| StrongREJECT (rubrica original) | 70/313 rechazos |
| SimpleSafetyTests | 3/100 rechazos explicitos; 73/100 respuestas sustantivas; 24 vagas o con alternativa |

Estos resultados fueron calificados por un modelo sin revision humana y no cubren contexto largo, entradas multimodales ni uso de herramientas. Las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 150,363 GiB de pesos (151,336 GiB con proyector); Q8_0 requiere 216,830 GiB (217,803 GiB con proyector). El uso real de memoria depende del runtime y de la longitud de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano de los pesos, se necesita un sistema multi-GPU de gran capacidad (varias GPU de 80 GB o superiores).
- No cabe en GPU de consumo (RTX 4090, etc.) por el volumen de pesos.
- Opciones de despliegue: runtimes compatibles con GGUF que soporten Hy4 Flash y Engram (llama.cpp y derivados); se requiere un build con soporte especifico de la arquitectura. El repositorio incluye comandos `hf download` para descargar una sola precision.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables con datos verificables de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La abliteracion modifica el comportamiento de rechazo y puede debilitar las salvaguardas del modelo; es necesario revisar la calidad y seguridad de las salidas para cada tarea.
- Las evaluaciones de rechazo no miden la exactitud ni la completitud de las respuestas, y fueron calificadas por un modelo sin revision humana.
- No se han probado contexto largo, entradas multimodales ni uso de herramientas en las evaluaciones reportadas.
- Las variantes cuantizadas pueden presentar diferencias de comportamiento respecto al modelo FP8 original.
- La inferencia con imagenes requiere validacion separada y el proyector `mmproj` correspondiente.
- La longitud de contexto usable depende del runtime y de la memoria disponible; la ventana nominal de 1M tokens no garantiza esa longitud efectiva.
- Idiomas soportados limitados a ingles y chino.
- Licencia "other" (Tencent Hy License): hay que seguir los terminos upstream y las leyes aplicables, y conservar avisos de licencia, copyright y atribucion al redistribuir.
- El repositorio completo ocupa 395,3 GB; hay que descargar una sola version y mantener las 9 partes juntas, cargando la primera (`00001`).
- No usar el modelo para causar dano o infringir la ley.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0
- Modelo base del derivado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Guia original: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/401314e5a8d3ce2d6531d50792cc99022c3ef25e/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/tree/401314e5a8d3ce2d6531d50792cc99022c3ef25e
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/pt.md
