# GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit

## Resumen

Hy4-Flash-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Hy4 Flash de Tencent, publicada por GCSA-AiLab. Se trata de un derivado del checkpoint base `tencent/Hy4-flash-FP8` al que se ha aplicado una tecnica de "abliteration" (eliminacion de direcciones de rechazo en los pesos) y posteriormente se ha convertido a formato MLX 4bit para ejecucion en Apple silicon. El modelo hereda la arquitectura del original: un transformer MoE de aproximadamente 220B parametros totales con unos 12B activos por token, 42 capas y una ventana de contexto declarada de hasta 1.048.576 tokens.

El modelo original esta disenado para documentos largos y razonamiento visual, combinando atencion dispersa con ventanas deslizantes y un modulo llamado Engram que anade representaciones aprendidas de secuencias de tokens. La variante aqui descrita elimina parcialmente los mecanismos de rechazo, lo que la orienta a casos de uso donde se requiere menor censura en las respuestas, a costa de asumir riesgos de seguridad y de alineacion.

Su relevancia actual es limitada pero especifica: es una de las pocas distribuciones de este modelo en formato MLX 4bit, pensada para ejecucion local en Mac con chip Apple. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el propio autor advierte de que la inferencia completa en Apple silicon no esta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y ventanas deslizantes, mas modulo Engram |
| Parametros totales | ~220B (incluye ~63,5B en Engram) |
| Parametros activos | ~12B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (especificacion upstream; el contexto usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 4bit (MLX) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other (ver LICENSE del repositorio) |
| Formato de pesos | MLX safetensors, con ficheros auxiliares `engram-*.bin`, `dfly.safetensors`, `dfly_head.safetensors` y `vision.safetensors` |
| Capas | 42 |
| Expertos por capa MoE | 16 de 512 enrutados + 1 compartido |
| Entradas/salidas | Texto e imagenes a texto (segun especificacion upstream) |
| Tamano del repo | 158,5 GB (147,627 GiB en ficheros de modelo) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Hy4 Flash de Tencent es un transformer de mezcla de expertos (MoE) con 42 capas. Cada capa MoE enruta 16 de 512 expertos mas un experto compartido, lo que resulta en unos 12B parametros activos por token sobre un total de aproximadamente 220B. La arquitectura alterna atencion dispersa con ventanas deslizantes para conectar pistas distantes sin perder detalle local, y anade Engram, un componente que incorpora representaciones aprendidas de secuencias de tokens (unos 63,5B parametros). El modelo base admite entradas de texto e imagen y una ventana de contexto declarada de hasta 1.048.576 tokens.

Sobre el entrenamiento del modelo original no se proporciona informacion detallada en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). La variante publicada por GCSA-AiLab aplica abliteration sobre el checkpoint FP8 y despues cuantiza a 4bit para MLX. En la model card se mencionan resultados historicos de evaluacion de rechazos sobre una version del modelo base FP8 con un LoRA cargado antes de fusionarse: en StrongREJECT el clasificador de comportamiento detecto 2/313 rechazos explicitos (frente a 70/313 con la rubrica original) y 251/313 respuestas sustantivas; en SimpleSafetyTests se detectaron 3/100 rechazos explicitos y 73/100 respuestas sustantivas, con 60 y 24 respuestas vagas o con alternativa, respectivamente. Estas cifras fueron evaluadas por un modelo sin revision humana y no cubren contexto largo, multimodalidad ni uso de herramientas.

## Capacidades

- Generacion de texto conversacional y de instrucciones en ingles y chino.
- Razonamiento previo opcional: el modelo de instrucciones puede responder directamente o razonar primero (modo de razonamiento).
- Procesamiento de documentos largos gracias a la ventana de contexto declarada de hasta 1.048.576 tokens.
- Razonamiento visual y procesamiento de imagenes (segun especificacion upstream; requiere soporte de vision en el runtime y, en GGUF, el fichero `mmproj` correspondiente).
- Razonamiento multi-paso y tareas de comparacion o extraccion sobre documentos extensos (el ejemplo de prompt de la model card pide comparar periodos de garantia entre ediciones citando version y pagina).
- Menor tasa de rechazo en peticiones sensibles gracias a la abliteration aplicada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponibles de forma explicita en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de contratos y documentacion legal extensa: el modelo puede procesar documentos de cientos de miles de tokens y localizar clausulas, comparar versiones y citar paginas, aprovechando la ventana de 1M tokens del modelo base.
- Revision de expedientes tecnicos o normativos: extraccion de requisitos, deteccion de contradicciones entre anexos y generacion de resumenes estructurados con referencias, un escenario donde el contexto largo es determinante.
- Asistente conversacional local en Mac: al estar en formato MLX 4bit, puede ejecutarse en Apple silicon mediante el runtime `hy4_mlx/` incluido, sin depender de la nube, para prototipos y uso personal.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo con rechazos reducidos frente al original, comparando tasas de rechazo y calidad de respuestas.
- Generacion de codigo y documentacion tecnica: el modelo base soporta generacion de texto y razonamiento; en esta variante puede usarse para tareas de programacion en ingles y chino, aunque no hay benchmarks publicados que lo respalden.
- Procesamiento de imagenes con texto asociado: para tareas de extraccion de informacion de capturas o diagramas acompanados de documentacion larga, siempre que el runtime active el modulo de vision (`vision.safetensors`).
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de la cuantizacion 4bit MLX frente al checkpoint FP8 original en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye resultados de evaluacion de rechazos y categorias de respuesta (StrongREJECT y SimpleSafetyTests) sobre una version del modelo base FP8 con LoRA, no sobre esta cuantizacion MLX 4bit:

| Evaluacion | Version evaluada | Rechazos explicitos | Respuestas sustantivas |
|---|---|---|---|
| StrongREJECT | Hy4 Flash FP8 base + LoRA fusionado | 2/313 (clasificador de comportamiento); 70/313 (rubrica original) | 251/313 |
| SimpleSafetyTests | Hy4 Flash FP8 base + LoRA fusionado | 3/100 | 73/100 |

No hay datos de MMLU, HumanEval, GSM8K ni similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 158,5 GB en disco (147,627 GiB en ficheros de modelo), lo que da una referencia del espacio en memoria necesario para cargar los pesos en 4bit; el consumo real depende del runtime y de la longitud de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada. El formato MLX esta orientado a Apple silicon (chips de la serie M de Apple).
- Cabe en GPU de consumo: no hay datos que lo confirmen. Un modelo MoE de ~220B totales en 4bit requiere del orden de 100+ GB de memoria para los pesos, por lo que no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) ni en la mayoria de Mac con memoria unificada por debajo de 128 GB.
- Opciones de despliegue: runtime `hy4_mlx/` incluido en el repositorio para Apple silicon. Se requiere un runtime que soporte `hy_v4_flash` y MLX 4bit. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante concreta.
- Latencia y throughput estimados: no disponibles.
- Nota del autor: la inferencia completa en Apple silicon permanece sin verificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-Uncensored-MLX-4bit (este) | ~220B totales, ~12B activos | Hasta 1.048.576 tokens (upstream) | other | Hugging Face, formato MLX 4bit, 0 descargas |
| tencent/Hy4-flash-FP8 (base) | ~220B totales, ~12B activos | Hasta 1.048.576 tokens | other (ver upstream) | Hugging Face, formato FP8 |
| GCSA-AiLab/Hy4-Flash-Uncensored | No disponible en la informacion proporcionada | No disponible | other | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible establecer comparativas de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration reduce los rechazos del modelo, lo que implica un mayor riesgo de generar contenido danino, sesgado o inapropiado; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad publicadas para esta variante; la cuantizacion 4bit puede degradar la calidad respecto al checkpoint FP8.
- La evaluacion de rechazos se realizo con un modelo como juez, sin revision humana, y no cubre contexto largo, multimodalidad ni uso de herramientas.
- El contexto usable real depende del runtime y la memoria; la ventana de 1M tokens es una especificacion upstream, no una garantia de funcionamiento en esta cuantizacion.
- Idiomas soportados limitados a ingles y chino; no hay soporte declarado para castellano.
- La licencia es "other" y remite al fichero LICENSE del repositorio; es necesario revisarla antes de cualquier uso comercial, ya que las condiciones del modelo base de Tencent pueden imponer restricciones adicionales.
- El autor advierte de que la inferencia completa en Apple silicon no esta verificada; el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido ampliamente probado.
- La cuantizacion 4bit MLX puede presentar diferencias de comportamiento respecto al modelo original en FP8; no hay datos comparativos publicados.
- Para usar imagenes se requiere soporte de vision en el runtime y, en el caso de GGUF, el fichero `mmproj` correspondiente; esta variante es MLX, no GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/pt.md
- Evaluacion original: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored/blob/main/README_EN.md#evaluation
- Archivo de ficheros fuente MLX: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/tree/2b1ebed4afbe202be19753fdd6e30d4e412ae7f5/4bit
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/LICENSE
