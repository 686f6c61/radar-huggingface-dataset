# Nanthasit/sakthai-context-0.5b-merged-v8

## Resumen

SakThai Context 0.5B — Merged v8 es un modelo de generacion de texto de 0,5 mil millones de parametros desarrollado por Nanthasit, obtenido mediante la fusion de pesos completos de Qwen/Qwen2.5-0.5B-Instruct con el adaptador LoRA Nanthasit/sakthai-context-0.5b-tools-sft-v8 (rango 16, 2 epocas, entrenado con datos simple x3 y parallel x3). Su proposito es especializar un modelo base pequeno en capacidades de tool calling, function calling y comportamiento de agente, con enfasis en evitar fugas de contexto (etiqueta "zero-leak" en los metadatos).

El modelo se enmarca en el ecosistema propio del autor, denominado House of Sak o Sak 6-Stage Growth Cycle, con un leaderboard y un dataset canonico asociados. Al tratarse de una fusion de pesos de un modelo de 0,5B, su relevancia practica radica en ofrecer capacidades de llamada a herramientas en un tamano que cabe en GPUs de consumo y en entornos con recursos muy limitados, aunque con las limitaciones inherentes a un modelo de este tamano.

La informacion publicada del modelo es escasa: no se detallan datos de entrenamiento, composicion del dataset ni hiperparametros mas alla de la referencia al adaptador LoRA. La model card incluye resultados de dos benchmarks propios y de BFCL v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag qwen2 y base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors en BF16/FP16 presumiblemente; no se especifica) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 durante 2 epocas, entrenado con datos de tipo "simple x3" y "parallel x3" (terminologia del autor que sugiere ejemplos de llamada a herramientas simple y en paralelo, aunque no se detalla la composicion exacta). Posteriormente se realizo una fusion de pesos completos (full-weight merge) entre el modelo base y el adaptador, dando lugar a esta version v8.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El dataset canonico referenciado, sakthai-cycle-suite-v1 (v1.4.0), podria contener esa informacion, pero no se detalla en la model card. La innovacion destacable es el enfoque en tool calling y function calling con una propiedad denominada "zero-leak", orientada a evitar que el modelo filtre informacion de contexto no deseada; no se explica tecnicamente en que consiste dicho mecanismo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling, segun los tags y los benchmarks reportados (BFCL v3).
- Comportamiento de agente y razonamiento multi-paso, segun los tags "agent" y "parallel" en el entrenamiento.
- Capacidad de llamada a herramientas en paralelo (entrenamiento "parallel x3").
- Modo conversacional (tag "conversational").
- No se reportan capacidades de vision, audio, matematicas avanzadas ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Agentes ligeros de llamada a herramientas en entornos con recursos limitados: el modelo puede gestionar peticiones de function calling en aplicaciones donde no es viable desplegar un modelo de mayor tamano, gracias a sus 494 millones de parametros y a su entrenamiento especifico en tool calling.
- Asistentes conversacionales en ingles de bajo coste: adecuado para chatbots simples que requieran invocar APIs o funciones externas, con la ventaja de caber en GPU de consumo.
- Orquestacion de llamadas en paralelo: el entrenamiento en "parallel x3" lo hace util para escenarios donde el agente debe invocar varias herramientas simultaneamente y combinar resultados.
- Prototipado rapido de pipelines de agentes: su tamano permite iterar y desplegar en entornos de desarrollo o CI sin infraestructura de GPU dedicada.
- Evaluacion de tecnicas de fusion de LoRA: al ser una fusion de pesos completa de un adaptador r16, sirve como caso de estudio para investigar el impacto de merges en modelos pequenos.
- Filtrado o enrutamiento de consultas en ingles: con un contexto conversacional y comportamiento "zero-leak", puede emplearse como primera capa para decidir si una peticion requiere llamada a herramienta o respuesta directa.
- Despliegue en edge o entornos con VRAM reducida: al ser un modelo de 0,5B, es candidato para inferencia en CPU o GPU integrada, aunque no se reportan metricas de latencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| bench-v2 (500) | seleccion | 84,4 % |
| bench-v2 (500) | strict | 32,0 % |
| bench-v2 (500) | partial | 42,7 % |
| bench-v2 (500) | held-out | 78,0 % |
| bench-v2 (500) | degeneracion | 0 |
| BFCL v3 (non-live AST + irrelevance, n=1240) | sel_macro | 77,69 % |
| BFCL v3 (non-live AST + irrelevance, n=1240) | ast_macro | 47,56 % |
| BFCL v3 (non-live AST + irrelevance, n=1240) | overall_sel | 75,24 % |
| BFCL v3 (non-live AST + irrelevance, n=1240) | overall_ast | 50,73 % |

Los resultados de BFCL v3 se obtuvieron en 287,2 segundos sobre una Kaggle T4. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de 494 millones de parametros, en BF16 rondaria aproximadamente 1 GB de pesos mas overhead de activaciones y KV cache, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; el autor reporta evaluacion sobre una Kaggle T4.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,5B, aunque no se confirma con datos del autor.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), endpoints compatibles (tag endpoints_compatible). No se confirma soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles; solo se conoce el tiempo total de evaluacion de BFCL v3 (287,2 s en T4, n=1240).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Merged v8 | 494 M | No disponible | Tool calling / agentes en ingles | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | No disponible en la informacion | Instrucciones generales multilingues | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | No disponible en la informacion | Instrucciones generales multilingues | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a una variante de mayor tamano de la misma familia, ya que no se dispone de datos de benchmarks de SakThai frente a terceros en la informacion proporcionada. No hay resultados de MMLU, HumanEval ni GSM8K para establecer comparaciones de rendimiento general.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Qwen2.5-0.5B-Instruct, hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion: no se cuantifica; los modelos de 0,5B tienen mayor propension a errores factuales que modelos mayores, aunque no hay datos del autor al respecto.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada, por lo que no se puede garantizar el rendimiento en conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5-0.5B-Instruct, que tambien es Apache 2.0.
- Caveats para produccion: los resultados de BFCL v3 muestran un AST macro de 47,56 %, lo que indica una tasa de acierto moderada en la generacion exacta de llamadas a herramientas; el benchmark bench-v2 strict es de 32,0 %, lo que sugiere que la precision estricta en tareas del benchmark propio es baja. La evaluacion se realizo en una T4, sin datos de latencia en produccion. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la informacion de entrenamiento es muy limitada, lo que dificulta auditar su comportamiento.
- El termino "zero-leak" no se define tecnicamente en la model card, por lo que no puede verificarse su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Adaptador LoRA de origen: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Leaderboard del autor: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset canonico: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
