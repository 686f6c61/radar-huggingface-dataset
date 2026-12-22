# Nanthasit/sakthai-context-7b-128k

## Resumen

SakThai Context 7B 128K es un ajuste fino de Qwen2.5-7B-Instruct desarrollado por el usuario Nanthasit, orientado a generacion de texto conversacional, razonamiento y, sobre todo, tool calling y function calling en el contexto de agentes. El modelo se entrena con QLoRA y posteriormente se fusiona a pesos completos, y se distribuye bajo licencia Apache 2.0. La model card lo presenta como el miembro de mayor capacidad de la familia SakThai, con enfasis en calidad de razonamiento y uso de herramientas.

La ficha corresponde al repositorio `sakthai-context-7b-128k`, que la propia model card describe como un espacio de receta y scripts de adaptacion YaRN para extender el contexto a 128K, y no como un repositorio con pesos completos. Para ejecutar el modelo de 7B se remite al repositorio hermano `sakthai-context-7b-merged`. Esta distincion es importante: el nombre del repositorio sugiere 128K, pero la model card indica que la adaptacion a 128K esta en progreso y que el modelo operativo tiene 32K de contexto.

El modelo esta pensado para entornos con recursos limitados: la model card afirma que cabe en una unica GPU T4 de nivel gratuito con unos 5,6 GB de VRAM en BF16, lo que lo hace atractivo para prototipado de agentes y pipelines de tool calling en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), con adaptacion YaRN para contexto extendido |
| Parametros totales | 7,6B (segun badge de la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K en el modelo operativo; 128K en receta YaRN en progreso |
| Tipos de cuantizacion | BF16 en la model card; GGUF disponible en el repositorio hermano `sakthai-context-7b-merged` |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio hermano); este repositorio contiene scripts de configuracion y adaptacion, no shards de pesos completos |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7,6B parametros. El ajuste se realiza con QLoRA sobre el modelo base y despues se fusiona a pesos completos, lo que permite inferencia estandar sin adaptadores. Los datasets declarados en la metadata son `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement`; no se detalla el numero de tokens ni la composicion exacta de esos conjuntos.

La innovacion tecnica declarada es la extension de contexto mediante YaRN hasta 128K, acompanada de configuraciones de tokenizer y benchmarks de evaluacion. Sin embargo, la model card indica explicitamente que esa receta esta en progreso y que el modelo actual opera con 32K. El entrenamiento se orienta a tool calling estructurado, con salidas delimitadas por etiquetas `tools` y `function_call`, y a la gestion de prompts irrelevantes o fuera de dominio mediante el dataset de suplemento de irrelevancia.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat.
- Razonamiento y respuesta a instrucciones en formato instruct.
- Tool calling y function calling con salida estructurada mediante etiquetas `tools` y `function_call`.
- Soporte de agentes y razonamiento multi-paso encadenado a llamadas a funciones.
- Gestion de prompts irrelevantes o fuera de dominio (dataset de suplemento de irrelevancia).
- Contexto largo: 32K operativo y receta YaRN para 128K en desarrollo.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes de tool calling en produccion: el modelo emite llamadas estructuradas con etiquetas `tools` y `function_call`, lo que facilita el parseo y la integracion en orquestadores de agentes que ejecutan funciones externas.
- Atencion al cliente automatizada: con 32K de contexto operativo puede mantener conversaciones multi-turno con historial extenso y decidir cuando invocar herramientas como consulta de pedidos o estado de cuenta.
- Asistentes con acceso a APIs: integrado en un pipeline que expone funciones de clima, calendario o busqueda, el modelo selecciona la herramienta adecuada y genera los argumentos.
- Prototipado en infraestructura modesta: al caber en una T4 con unos 5,6 GB en BF16, es adecuado para pruebas y demos en entornos gratuitos o de bajo presupuesto.
- Pipelines de evaluacion de agentes: util como modelo de referencia en bancos internos de seleccion de herramientas y comprobaciones funcionales, como el workbench declarado por el autor.
- Generacion de codigo asistida por herramientas: puede combinarse con funciones de ejecucion o analisis estatico para tareas de desarrollo, aunque no se declaran benchmarks de codigo.
- Clasificacion y filtrado de consultas: el entrenamiento con suplemento de irrelevancia permite descartar peticiones fuera de dominio antes de invocar herramientas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Verificado |
|---|---|---|---|
| SakThai Bench v2 (Tool Calling) | Selection Accuracy (internal) | 57,0 | No |
| Functional Workbench | Checks passed (8/8, Tesla T4, 2026-07-07) | 8,0 | Si |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son declarados por el autor del modelo y no proceden de evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada: unos 5,6 GB en BF16 segun la model card; con cuantizacion GGUF de 4 bits se reduciria a aproximadamente 4-5 GB, aunque no se publican cifras exactas.
- GPU recomendadas: Tesla T4 (verificada por el autor), y por extension cualquier GPU con al menos 6-8 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; en tarjetas de 8 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (ruta indicada en la model card); GGUF disponible en el repositorio hermano `sakthai-context-7b-merged`, lo que habilita llama.cpp y Ollama; no se declara soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 7B | 7,6B | 32K (128K en receta) | Si, estructurado | Apache 2.0 | Pesos en repo hermano |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Si | Apache 2.0 | Pesos completos |
| SakThai Context 3B Merged v6 | 3B | no disponible | Si (BFCL v3 AST 77,3%) | Apache 2.0 | Pesos completos y GGUF |
| SakThai 1.5B Tools SFT v7 | 1,5B | no disponible | Si (BFCL v3 AST 65,6%) | Apache 2.0 | Adaptador LoRA |

El modelo base Qwen2.5-7B-Instruct ofrece 128K de contexto nativo y pesos completos, mientras que esta variante se centra en tool calling y en un contexto operativo de 32K. Los modelos 3B y 1,5B de la misma familia tienen mejores resultados declarados en BFCL v3 AST, aunque con menor capacidad de razonamiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos completos: aloja configuracion YaRN y scripts de adaptacion; para inferencia hay que usar `sakthai-context-7b-merged`.
- La extension a 128K esta en progreso; el contexto operativo real es de 32K.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta evaluado.
- Los benchmarks son internos y no verificados (57,0 de precision en seleccion de herramientas); no hay evaluaciones independientes.
- Riesgo de alucinacion en llamadas a herramientas: una precision de seleccion del 57% implica errores frecuentes en la eleccion de funcion.
- Sesgos: no se documentan analisis de sesgo; al derivar de Qwen2.5-7B-Instruct hereda los sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5.
- El formato de salida con etiquetas `tools` y `function_call` requiere un parser especifico en produccion.
- No se declaran benchmarks de codigo, matematicas ni razonamiento general, por lo que su calidad en esas tareas no esta cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-128k
- Repositorio con pesos completos: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Perfil del autor: https://huggingface.co/Nanthasit
- Coleccion de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- GitHub: https://github.com/beer-sakthai
- House of Sak: https://house-of-sak.vercel.app
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de referencia (arXiv 2412.15115): https://arxiv.org/abs/2412.15115
- Dataset combinado v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset combinado v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de suplemento de irrelevancia: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Benchmark interno: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
