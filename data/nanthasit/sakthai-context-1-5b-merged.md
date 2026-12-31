# Nanthasit/sakthai-context-1.5b-merged

## Resumen

SakThai Context 1.5B Merged es un modelo de generacion de texto de 1.543.714.304 parametros (~1,5B) obtenido mediante el fusionado (merge) de pesos de un fine-tuning sobre la base Qwen/Qwen2.5-1.5B-Instruct. Lo desarrolla el autor de Hugging Face Nanthasit, dentro de la familia "SakThai" (House of Sak), y su objetivo declarado es el entrenamiento de capacidades de tool calling, function calling, comportamiento de asistente conversacional y descarte de llamadas irrelevantes.

El modelo se publica en formato safetensors con arquitectura Qwen2 y licencia Apache 2.0, con un repositorio de 4,1 GB. La model card lo marca explicitamente como obsoleto ("Deprecated") para uso en produccion: en las verificaciones de diciembre de 2026 en BF16 obtuvo un 0,0% de precision estricta en sakthai-bench-v2 y un 0,2% de precision AST en BFCL v3 Non-Live, mientras que la precision de seleccion se queda en el 41,8%. El autor redirige a versiones posteriores de la familia (3B merged v8.1, 1.5B tools-sft v7, 0.5B merged v8).

Su relevancia actual es, por tanto, principalmente documental y comparativa: sirve como referencia historica de una linea de fine-tuning de tool calling sobre Qwen2.5-1.5B y como caso de estudio de un modelo que publica sus propias metricas de evaluacion y las reporta como fallidas. Para despliegues reales de agentes o function calling, las versiones recomendadas por el propio autor son las indicadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (etiqueta del modelo: qwen2, qwen2.5); transformer decoder-only; detalles internos de capas y cabezas no disponibles |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible (no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible en la model card; se sugiere compatibilidad con llama.cpp y Ollama mediante ficheros GGUF, aunque no se listan cuantizaciones concretas |
| Idiomas soportados | Ingles (campo `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); se menciona soporte/compatibilidad con llama.cpp y Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, derivado directamente de Qwen/Qwen2.5-1.5B-Instruct mediante fine-tuning y posterior fusionado de pesos (tipo "merged"). La model card no desglosa la arquitectura interna (numero de capas, dimensiones, cabezas de atencion ni mecanismo de atencion), por lo que hay que remitirse a la ficha de Qwen2.5-1.5B-Instruct para esos datos. La configuracion de inferencia recomendada en la card es temperature 0,3, max_new_tokens 128 y top_p 0,9.

El entrenamiento se basa en tres conjuntos de datos del propio autor: Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement (este ultimo orientado a que el modelo no invoque herramientas cuando no procede). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la mezcla exacta del dataset, la metodologia de fusion (por ejemplo SLERP, DARE o linear merging) ni si se emplearon tecnicas de RLHF, DPO o SFT puro, aunque las etiquetas del repositorio indican "finetuned", "merged" e "instruct".

El resultado de tool calling se formatea con etiquetas `tool_call` que envuelven un objeto JSON con las claves `name` y `arguments`. La model card incluye un ejemplo de widget con la consulta "What's the weather in Tokyo?" y la salida correspondiente a `get_weather`. Pese a que el modelo se base en Qwen2.5-1.5B-Instruct, una base con capacidad multiidioma, la ficha declara unicamente ingles como idioma soportado.

## Capacidades

- Generacion de texto conversacional en formato instruct, orientada a rol de asistente.
- Tool calling y function calling mediante salida estructurada en JSON con etiquetas `tool_call` (nombre de funcion y argumentos).
- Seleccion de herramienta: el modelo produce una llamada de funcion cuando la peticion lo requiere (precision de seleccion del 41,8% en sakthai-bench-v2 segun el autor).
- Manejo de preguntas sin llamada a herramienta, gracias al dataset de suplemento de irrelevancia (sakthai-irrelevance-supplement), aunque no se reportan metricas especificas de esta capacidad para esta version.
- Capacidad de agente de un paso (generacion de la llamada a herramienta); no se documenta razonamiento multi-paso explicito ni planificacion de agentes.
- Idiomas: ingles unicamente segun la metadata del modelo.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni generacion de codigo como competencia evaluada.

## Casos de uso

- Prototipado de asistentes con function calling en entornos de investigacion: el modelo permite experimentar con el formato de llamadas a herramientas (nombre y argumentos en JSON) sobre un backbone de 1,5B sin necesidad de GPUs grandes, siempre teniendo en cuenta que las metricas publicadas de precision estricta son practicamente nulas.
- Evaluacion de pipelines de tool calling: util como caso de comparacion en estudios que midan como degradan las metricas al pasar de un modelo base (Qwen2.5-1.5B-Instruct) a una version fine-tuned y fusionada, con las cifras 41,8% de seleccion y 0,0% estricto publicadas por el autor.
- Generacion de datos de entrenamiento y validacion de esquemas JSON: el formato de etiquetas `tool_call` con las claves `name` y `arguments` sirve como especificacion para construir parsers y validadores antes de migrar a los modelos recomendados de la familia.
- Investigacion sobre fusion de pesos (model merging): al tratarse de un artefacto "merged" con origen en un fine-tuning, permite reproducir experimentos sobre el efecto de la fusion en modelos de 1,5B y comparar con el adapter de origen.
- Pruebas de despliegue en local con llama.cpp u Ollama en equipos de consumo: con 1,5B de parametros, el modelo es susceptible de ejecutarse en CPU y GPU modestas en formato cuantizado, util para validar cadenas de inferencia y formato de servicio.
- Educacion y demostraciones tecnicas: adecuado para ilustrar la diferencia entre precision de seleccion (elegir la funcion correcta) y precision estricta (generar la llamada exacta), un punto importante al leer evaluates de agentes.
- Uso como baseline historico en comparativas de la familia SakThai: la model card publica una tabla con mas de una veintena de variantes de 0,5B, 1,5B y 3B, y este modelo ocupa una posicion temprana y deprecated.

## Benchmarks y rendimiento

Los siguientes datos provienen del model-index de la model card del autor. El campo "verified" figura como `false` en los metadatos del Hub extraidos y como `true` en el texto del README; se muestran tal cual.

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Tool-Calling | SakThai Bench v2 (Nanthasit/sakthai-bench-v2) | Selection Accuracy (%) | 41,8 | false / true segun la fuente |
| Tool-Calling | SakThai Bench v2 (Nanthasit/sakthai-bench-v2) | Strict Accuracy (%) | 0,0 | false / true segun la fuente |
| Tool-Calling | BFCL v3 Non-Live AST (gorilla-llm/Berkeley-Function-Calling-Leaderboard, 1.240 filas) | AST Accuracy (%) | 0,2 | false / true segun la fuente |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, GSM8K, HumanEval u otros). No se han publicado resultados de benchmarks en la informacion disponible para esas categorias.

La propia model card advierte de que estas cifras estan "colapsadas" y recomienda no usar esta version en produccion para tool calling, ofreciendo como alternativas las variantes posteriores de la familia con metricas sensiblemente superiores: 3b-merged-v8.1 (86,5% BFCL v3 AST, 86,0% bench-v2 seleccion), 1.5b-tools-sft-v7 (65,6% AST, 90,6% seleccion) y 0.5b-merged-v8 (47,6% AST, 84,4% seleccion).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en BF16 por el peso de 1.543.714.304 parametros; en cuantizacion de 8 bits se reduce en torno a 1,6 GB y en 4 bits alrededor de 0,8-1,0 GB (estimacion por tamano de parametros, no verificada por el autor).
- GPU recomendadas: no hay recomendaciones publicadas por el autor; para BF16 cabe en cualquier GPU con 4 GB o mas, como RTX 3050/4060, RTX A2000 o superiores. Para despliegues de servidor se puede usar A100, H100 o L4, aunque la escala del modelo no exige ese hardware.
- Cabe en GPU de consumo: si, con holgura tras cuantizar a 8 o 4 bits; en BF16 tambien en tarjetas de 6-8 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), llama.cpp y Ollama (etiquetas en la model card, sin enlaces a GGUF concretos del autor).
- Latencia y throughput estimados: no disponible. No se publican cifras de tok/s ni de latencia en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (BFCL v3 AST) | sakthai-bench-v2 seleccion | Licencia | Estado |
|---|---|---|---|---|---|---|
| SakThai Context 1.5B Merged (este modelo) | 1,5B | No disponible | 0,2% | 41,8% | Apache 2.0 | Deprecated |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en la informacion proporcionada | No disponible | No disponible | Apache 2.0 | Activo |
| Nanthasit/sakthai-context-1.5b-tools-sft-v7 | 1,5B (LoRA) | No disponible | 65,6% | 90,6% | Apache 2.0 | Recomendado por el autor |
| Nanthasit/sakthai-context-3b-merged-v8.1 | 3B | No disponible | 86,5% | 86,0% | Apache 2.0 | Flagship de la familia |
| Nanthasit/sakthai-context-0.5b-merged-v8 | 0,5B | No disponible | 47,6% | 84,4% | Apache 2.0 | Version compacta |

La comparativa se limita a la familia SakThai y a la base Qwen2.5-1.5B-Instruct porque la informacion disponible no incluye cifras de BFCL ni equivalentes del autorespeLatin para otros modelos de 1,5B. No estan disponibles datos de benchmark de terceros para esta tarea en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo declarado obsoleto por su propio autor: la model card indica explicitamente "Do not use for production tool calling" por el colapso de las metricas (0,0% de precision estricta en sakthai-bench-v2 y 0,2% en BFCL v3 AST sobre 1.240 filas).
- Alta probabilidad de invocar herramientas de forma incorrecta o con argumentos mal formados en produccion; la precision de seleccion del 41,8% implica que mas de la mitad de las peticiones no eligen la funcion adecuada.
- Idioma: declarado en ingles unicamente, tanto en la metadata como en el campo `language`. No se garantiza el soporte multiidioma de la base Qwen2.5-1.5B-Instruct tras el fine-tuning.
- Longitud de contexto: no documentada. No debe asumirse el contexto de la base sin verificar en la configuracion del repositorio.
- No se han publicado evaluaciones de sesgo, toxicidad, alucinacion ni pruebas de red teaming. Al tratarse de un fine-tuning sobre datos propios del autor (sakthai-combined-v6/v7 e irrelevancia), no hay informacion sobre la composicion y procedencia de dichos datos ni sobre filtrado de calidad.
- Riesgo de alucinacion en argumentos de llamadas a herramienta: no hay validacion de esquema documentada por parte del autor.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y conservacion de avisos, pero la calidad del artefacto impide usarlo en produccion conforme al aviso del autor.
- Etiquetas `text-generation-inference` y `endpoints_compatible` presentes, pero sin garantia de que los endpoints de la familia funcionen con el formato `tool_call` mas alla de lo documentado en el widget.
- Las metricas del model-index figuran con `verified: false` en los metadatos del Hub y `verified: true` en el README: existe ambiguedad sobre el estado de verificacion de los resultados.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de suplemento de irrelevancia: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Berkeley Function-Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Dataset de la generacion recomendada (cycle-suite-v1): https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Mejor 1.5B (LoRA): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Version compacta 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Paper referenciado en tags (arXiv 2412.15115): https://arxiv.org/abs/2412.15115
