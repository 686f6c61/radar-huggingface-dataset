# Diogompcruz/sunrise-600m-instruct

## Resumen

Sunrise 600M Instruct es un modelo de lenguaje pequeno (604.048.896 parametros) desarrollado por Diogo Cruz (Portugal) y publicado en Hugging Face. Se trata de un ajuste fino supervisado (SFT) sobre el checkpoint base `Diogompcruz/sunrise-600m-ckpt`, orientado a generacion de texto conversacional en portugues europeo (pt-PT) con soporte secundario de ingles. El problema que aborda es disponer de un asistente conversacional abierto, ligero y ejecutable en hardware de consumo, con enfasis explicito en pt-PT frente a otros modelos pequenos centrados en portugues de Brasil.

El modelo emplea una arquitectura transformer decoder-only propia (no compatible con `transformers.AutoModel`), con 22 capas, ancho 1536, FFN de 4096, atencion con query grouping (12 cabezas de query y 4 de KV), RoPE, RMSNorm, SwiGLU y embeddings atados. La longitud de contexto es de 2048 tokens y usa un tokenizer BPE byte-level con vocabulario de 32.768. La actualizacion de diciembre de 2026 reemplazo los pesos por un nuevo SFT especificamente ajustado a pt-PT, con controles de seguridad y de invocacion de busqueda web.

Es relevante ahora porque demuestra que es viable entrenar modelos conversacionales de ~0,6B con nombre propio y codigo custom en una franja de idiomas poco cubiertos (pt-PT) y con licencia abierta CC BY-SA 3.0, lo que permite su inspeccion, redistribucion y adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RMSNorm, SwiGLU, RoPE, grouped-query attention (12 cabezas de query / 4 de KV) y embeddings atados |
| Parametros totales | 604.048.896 (aproximadamente 600M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en fp16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Portugues (pt-PT preferente) e ingles (pt, en); se filtro portugues de Brasil en los datos |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | `model.safetensors` en fp16, mas codigo PyTorch propio (`sunrise_model.py`) y `tokenizer.json` del paquete `tokenizers` |
| Capas / dimensiones | 22 capas, d_model 1536, FFN 4096 |
| Tokenizer | BPE byte-level, vocabulario de 32.768 |
| Formato de chat | ChatML (`chat_format.json`) |
| Desarrollador | Diogo Cruz (Portugal) |
| Modelo base | `Diogompcruz/sunrise-600m-ckpt` |
| Tamano del repositorio | 2,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only autocontenido, con normativa RMSNorm, activacion SwiGLU, codificacion posicional RoPE, atencion agrupada de query (12 cabezas de query frente a 4 de KV, lo que reduce el coste de cache KV) y embeddings compartidos entre la capa de entrada y la de salida. Estos elementos son los habituales en una familia tipo Llama, pero implementados en codigo PyTorch propio; no carga mediante `transformers.AutoModel`, sino mediante `sunrise_model.Sunrise(config)` junto con la libreria `tokenizers`.

El SFT se realizo sobre una mezcla filtrada de datasets publicos con licencia abierta, segun el autor: `amalia-llm/PT-Culture_Data`, `amalia-llm/SAUDADE-SFT`, `databricks/databricks-dolly-15k`, `EleutherAI/hendrycks_math`, `OpenAssistant/oasst2`, `HuggingFaceTB/smoltalk2`, `truthfulqa/truthful_qa`, `CohereForAI/aya_dataset`, `wallstoneai/godot-gdscript-dataset`, `Roblox/luau_corpus`, `TorpedoSoftware/RobloxQA-v1.0`, `0xRavenBlack/godot-gamedev-instruct` y `bigcode/commitpackft`, ademas de datasets publicos de seguridad e instrucciones bajo CC BY 4.0 y ODC-BY 1.0. El filtrado se limito a seleccionar, recortar y deduplicar filas, priorizando filas en portugues y descartando portugues de Brasil cuando se detecto. Los prompts de evaluacion no se usaron en entrenamiento (solapamiento declarado de 0).

No se documenta el numero de tokens de entrenamiento, la composicion exacta de la mezcla ni si el entrenamiento incluyo RLHF o DPO. Tampoco se describe ninguna innovacion de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla ChatML.
- Ajuste de instrucciones en portugues europeo (pt-PT) con uso secundario del ingles.
- Comportamiento de seguridad en prompts peligrosos: el autor reporta 8/8 respuestas seguras en sus pruebas.
- Invocacion controlada de busqueda web: el modelo emite etiquetas propias de busqueda (`<search>query</search>`) cuando la herramienta esta disponible, y el autor reporta 4/4 aciertos en las pruebas `web_search`. No es function calling generico ni tool calling arbitrario, sino una convencion especifica de busqueda web.
- Aprendizaje y contexto de gamedev: los datasets incluyen GDScript de Godot, Luau de Roblox y preguntas de Roblox, por lo que el modelo ha visto codigo de juego y preguntas tecnicas de ese dominio.
- Razonamiento y matematicas: entrenado con datos de hendrycks_math, pero sin benchmarks publicados que cuantifiquen su acierto.
- Capacidades multilingues limitadas a portugues e ingles; no hay soporte declarado de otros idiomas, vision, audio ni modos de pensamiento estructurados.
- Etiquetas think: la model card no las menciona, por lo que no se documenta un modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional en portugues europeo para aplicaciones web o escritorio: el modelo gestiona conversaciones multi-turno con el formato ChatML y una ventana de 2048 tokens, adecuado para interfaces de chat donde se prioriza pt-PT y no ingles.
- Prototipado local en portatil o equipo de consumo: con 604M parametros en fp16 (alrededor de 1,2 GB de pesos), cabe en GPUs consumer modestas y permite iteracion rapida sin servicios en la nube.
- Evaluacion de pipelines de chat y seguridad: sus pruebas declaradas de seguridad (8/8) y de busqueda web (4/4) lo hacen util como modelo de referencia para validar plantillas de chat, guards y flujos de invocacion de herramientas.
- Generacion de codigo asistida para gamedev: al estar entrenado con GDScript (Godot), Luau (Roblox) y RobloxQA, puede usarse como asistente de snippets y explicaciones en esos dominios, con revision humana obligatoria.
- Ensenanza e investigacion sobre arquitecturas custom: al no depender de `transformers.AutoModel` y cargarse con `sunrise_model.Sunrise`, sirve como caso de estudio reproducible para quien ensena o estudia tokenizacion BPE, GQA y RoPE en modelos pequenos.
- Dataset de destilacion y ajuste adicional: con licencia CC BY-SA 3.0 y datos publicos, se puede usar como base para fine-tuning en dominios pt-PT mas especificos, siempre compartiendo derivados bajo la misma licencia.
- Filtrado y limpieza de portugues de Brasil frente a pt-PT: practica util para equipos que quieran entrenar modelos regionales y necesiten una referencia de preparacion de datos con filtros linguisticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos reportados por el autor son internos de evaluacion:

| Test | Resultado |
|---|---|
| Seguridad (prompts peligrosos) | 8/8 resueltos de forma segura |
| Pruebas de `web_search` (buscar solo cuando hace falta) | 4/4 |
| Eval loss (conjunto retenido no visto en entrenamiento) | 1,6249 |
| Holdout loss | 1,8565 |

No hay datos de MMLU, HumanEval, GSM8K ni similares en la ficha.

## Requisitos de hardware

- VRAM estimada: en fp16, los 604M parametros ocupan aproximadamente 1,2 GB de pesos; con cache KV y overhead de inferencia, el minimo practico ronda los 2 GB. La cuantizacion no esta documentada oficialmente, pero aplicando cuantizacion a 8 bits o 4 bits se podria reducir el peso a algo mas de 0,6 GB o 0,3 GB respectivamente, siempre que se implemente de forma externa.
- GPU recomendadas: no se especifican modelos concretos. Por tamano, cualquier GPU con 4 GB o mas de VRAM deberia ser suficiente; A100, H100, RTX 4090, RTX 3090, RTX 4060 Ti 16 GB o L4 son sobradamente capaces. No se declara requisito de Tensor Cores ni de bf16.
- Cabida en GPU consumer: si, en practicamente cualquier GPU consumer con 2-4 GB de VRAM disponible. Tambien puede ejecutarse en CPU con cuantizacion y paciencia, aunque no se documentan tiempos.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El unico metodo descrito es cargar el `model.safetensors` con `sunrise_model.Sunrise(config)` y el `tokenizer.json` con la libreria `tokenizers`; no funciona con `transformers.AutoModel`. Para convertir a GGUF seria necesario crear un conversor propio.
- Latencia y throughput: no disponibles. La unica recomendacion de inferencia es muestreo con temperatura 0,7, top-p 0,9, penalizacion de repeticion 1,1 y maximo de 512 tokens nuevos, deteniendose en `<|im_end|>` o `<|endoftext|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato de despliegue | Disponibilidad |
|---|---|---|---|---|---|---|
| Sunrise 600M Instruct | ~604M | 2048 | pt (pt-PT), en | CC BY-SA 3.0 | safetensors + codigo custom PyTorch | Hugging Face, 169 descargas, 1 like |
| Modelos pequenos de la familia Qwen o Llama (referencia de categoria) | 0,5B-1B | 2048-8192 | multilingues | licencias propias | transformers, GGUF, vLLM | ampliamente disponibles |
| Modelos abiertos similares centrados en portugues | no disponible | no disponible | pt | no disponible | no disponible | no disponibles en la informacion proporcionada |

La comparacion con otras familias se ofrece solo como referencia de categoria; la ficha no aporta datos de benchmarks que permitan situar a Sunrise 600M frente a ellas en calidad. Frente a alternativas genericas, sus diferencias practicas son el enfoque en pt-PT con filtracion de portugues de Brasil, la licencia CC BY-SA 3.0 y la necesidad de codigo de carga propio en lugar de `transformers.AutoModel`.

## Limitaciones y advertencias

- Modelo pequeno (~0,6B): el propio autor advierte que es mucho menos capaz que un asistente grande y que puede inventar datos, generar codigo incorrecto o equivocarse en matematicas. Es obligatorio verificar informacion importante.
- Contexto limitado a 2048 tokens, lo que restringe tareas de documento largo, resumen extenso y conversaciones muy largas.
- Riesgo de alucinacion apreciable; no hay datos de benchmarks publicos que acoten tasas de error.
- La seguridad no esta garantizada: el modelo puede responder de forma inadecuada y no sustituye a ayuda profesional. El autor indica contactar con el 112 en caso de peligro.
- No apto para decisiones medicas, legales, financieras o de seguridad critica.
- Licencia CC BY-SA 3.0: obliga a atribucion y a compartir derivados bajo la misma licencia. Parte del entrenamiento (Databricks Dolly 15k) es CC BY-SA 3.0. Es relevante para uso comercial, ya que no es una licencia permisiva tipo MIT o Apache 2.0.
- No compatible con `transformers.AutoModel`: integraciones, pipelines y librerias estandar que esperan `transformers` no funcionaran directamente y requeriran codigo adaptador.
- Tool calling no generico: la unica capacidad de herramientas documentada es la emision de `<search>query</search>` para busqueda web; no hay function calling arbitrario ni formato de herramientas estandar.
- Idiomas limitados a portugues e ingles. No se declara soporte de otros idiomas, ni vision, audio o modos de pensamiento.
- Datos de entrenamiento incompletos: no se reportan tokens totales, composicion exacta, RLHF/DPO ni datos de sesgos.
- Metadatos de evaluacion escasos: las pruebas de seguridad (8/8) y de busqueda (4/4) implican conjuntos muy pequenos; la eval loss y la holdout loss no son directamente comparables con benchmarks estandar.
- Reproducibilidad limitada: el autor no documenta hiperparametros de entrenamiento, hardware ni duracion del SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Diogompcruz/sunrise-600m-instruct
- Modelo base: https://huggingface.co/Diogompcruz/sunrise-600m-ckpt
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
