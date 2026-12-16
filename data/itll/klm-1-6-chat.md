# ITLL/KLM-1.6-Chat

## Resumen

KLM 1.6-Chat es un modelo de lenguaje conversacional de 99 millones de parametros (98.975.308, de los cuales 5.411.832 corresponden a una memoria de n-gramas) desarrollado por ITLL como ajuste fino del modelo base MinimaLabs/KLM-1.6. Emplea una arquitectura hibrida que combina capas Gated DeltaNet-2 con capas de atencion en proporcion 3:1, con una ventana de contexto de 32.768 tokens y un vocabulario reducido de 4.100 tokens con embeddings atados. El modelo esta orientado a generacion de texto en ingles, con capacidades declaradas de razonamiento, uso de herramientas (tool calling) y conversacion multi-turno.

Su relevancia radica en que, con solo 99M de parametros, compite en tareas de seguimiento de instrucciones con modelos entre 2,3 y 17 veces mas grandes: obtiene 66,9 en IFEval y 63,2 en Multi-IF, por delante de LFM2.5-230M, Granite 4.0-H-350M, Qwen3.5-0.8B y SmolLM2-1.7B en esas dos metricas. El post-entrenamiento combina SFT sobre aproximadamente 45B de tokens de datos en ingles, seis especialistas de RL por habilidad y destilacion on-policy, lo que lo convierte en un caso interesante de modelo pequeno con pipeline de alineacion elaborado.

La licencia Apache 2.0 y el tamano reducido facilitan su despliegue en entornos con recursos limitados, si bien sus puntuaciones en GSM8K (26,5) y MMLU (27,7) quedan por debajo de alternativas mas grandes, lo que acota su uso a tareas de instruccion y conversacion mas que a razonamiento aritmetico o conocimiento enciclopedico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet-2 y atencion en proporcion 3:1, 24 capas, residuales de tipo Block Attention Residuals |
| Parametros totales | 98.975.308 (5.411.832 corresponden a la memoria de n-gramas) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |
| Tamano del repositorio | 0,4 GB |
| Dimension oculta | 512 |
| Cabezas Gated DeltaNet-2 | 4 cabezas x 128 |
| Cabezas de atencion | 8 query heads, 4 KV heads, head size 64, YaRN RoPE, QK-norm, output gate |
| Memoria de n-gramas | 125.000 bigramas y 38.000 trigramas, cada uno con su propio vector aprendido |
| Feed-forward | SwiGLU, dimension oculta 1.408 |
| Vocabulario | 4.100 tokens, embeddings atados |
| Modelo base | MinimaLabs/KLM-1.6 |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 24 capas que intercala bloques Gated DeltaNet-2 (un mecanismo de atencion lineal con estado recurrente) y bloques de atencion estandar en proporcion 3:1. Las capas de atencion usan 8 cabezas de consulta y 4 de clave-valor con head size 64, YaRN RoPE, QK-norm y una puerta de salida. Los residuales emplean Block Attention Residuals (arxiv:2603.15031). El feed-forward es SwiGLU con dimension oculta 1.408 y la dimension oculta global es 512. Ademas, el modelo incorpora una memoria de n-gramas de 5,4M de parametros con 125.000 bigramas y 38.000 trigramas, cada uno con un vector aprendido, lo que anade un mecanismo de recuperacion lexica explicita.

El post-entrenamiento se estructuro en cinco fases: (1) extension de contexto, finalizando el decaimiento de learning rate del modelo base sobre 10B de tokens en secuencias de 32K con YaRN, partiendo de una longitud de preentrenamiento de 2K; (2) SFT con aproximadamente 45B de tokens en ingles de chat, seguimiento de instrucciones, uso de herramientas, razonamiento y conversaciones largas, con fuentes como Nemotron IF-Chat v2/v3, SmolTalk2, UltraChat 200k, UltraData-SFT, Nemotron Agentic v4, Nemotron Math v4, Nemotron Long-Context Transduction, Nemotron BBQ y LongAlign-10k; (3) seis especialistas de RL, uno por habilidad, con un verificador de codigo o un modelo juez como recompensa; (4) destilacion on-policy del modelo ajustado a partir de los seis especialistas, anclando el function calling al modelo SFT; y (5) una pasada de identidad para ensenar al modelo su nombre y respetar personas definidas por system prompt.

Un detalle tecnico relevante es el tratamiento de los bucles degenerados ("doom loops"): tras el ajuste fino, el 13% de las respuestas a prompts propensos a bucles entraban en uno. La primera solucion probada, la optimizacion de preferencia sobre el token final de Liquid AI, redujo los bucles al 0,5% pero rompio el function calling, por lo que se descarto o modifico.

## Capacidades

- Generacion de texto conversacional en ingles con ventana de 32.768 tokens.
- Seguimiento de instrucciones, con 66,9 en IFEval (prompt strict) y 63,2 en Multi-IF en ingles a 3 turnos.
- Uso de herramientas y function calling, con datos de entrenamiento especificos de agentes (Nemotron Agentic v4, UltraData-SFT-Agent, xLAM, Hermes function calling, trazas de smolagents).
- Razonamiento de multiples pasos y modo de pensamiento, segun los tags de la model card (reasoning, tool-use).
- Capacidades matematicas y de codigo basicas, entrenadas con Nemotron Math v4, UltraData-SFT y OpenThoughts3, aunque con rendimiento limitado (GSM8K 26,5).
- Manejo de entradas largas, con datos de LongAlign-10k y Nemotron Long-Context Transduction.
- Personalizacion mediante system prompt (pasada de identidad para mantener personas).
- No dispone de vision, audio ni otras modalidades; el pipeline es text-generation.

## Casos de uso

- Asistente conversacional en el navegador o en dispositivos con recursos limitados: con 99M de parametros y pesos de 0,4 GB en safetensors, el modelo cabe en CPU o en GPU de gama baja y puede servir respuestas multi-turno en ingles con 32K de contexto, como demuestra su Space publico.
- Clasificacion y enrutado de intenciones con function calling: el modelo puede emitir llamadas a funciones estructuradas para decidir a que herramienta o endpoint derivar una peticion, aprovechando los datos de entrenamiento agentico y su bajo coste de inferencia.
- Agentes simples de un solo paso o cadenas cortas: para tareas como rellenar formularios, consultar una API o ejecutar una busqueda y resumir el resultado, donde no se requiere conocimiento enciclopedico sino seguir el formato y las instrucciones.
- Extraccion y reescritura de informacion en documentos largos: con 32K de contexto y datos de LongAlign y Nemotron Long-Context Transduction, puede resumir, reescribir o extraer campos de conversaciones o documentos extensos en ingles.
- Filtrado y moderacion de conversaciones: su buen rendimiento en IFEval y Multi-IF permite usarlo como clasificador de cumplimiento de instrucciones o de politicas en pipelines de atencion al cliente, con coste muy bajo por peticion.
- Prototipado rapido de asistentes con persona: la pasada de identidad y el soporte de system prompt permiten definir un personaje o rol concreto y mantenerlo en conversaciones multi-turno, util para demos y entornos de prueba.
- Evaluacion comparativa de tecnicas de alineacion: al publicar el pipeline completo (SFT, seis especialistas RL, destilacion on-policy y pasada de identidad) y los datos de doom loops, sirve como referencia reproducible para investigacion en modelos pequenos.

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron con el mismo harness, en zero-shot, con temperatura 0,7 y top-p 0,9, salvo Qwen3.5-0.8B, cuyas puntuaciones proceden de su propia model card.

| Benchmark | KLM 1.6-Chat (99M) | LFM2.5-230M | Granite 4.0-H-350M | Qwen3.5-0.8B | SmolLM2-1.7B |
|---|---:|---:|---:|---:|---:|
| IFEval (prompt strict) | **66,9** | 66,0 | 55,1 | 52,1 | 48,8 |
| IFBench (prompt loose) | 25,0 | **42,0** | 20,7 | 21,0 | 20,0 |
| Multi-IF (ingles, 3 turnos) | **63,2** | 60,4 | 41,7 | — | 43,3 |
| GSM8K | 26,5 | 33,1 | 32,4 | — | **40,0** |
| MMLU | 27,7 | 38,0 | 27,1 | — | **47,3** |

El modelo lidera IFEval y Multi-IF frente a rivales de 2,3 a 17 veces su tamano, pero queda por detras en IFBench (LFM2.5-230M lo supera con 42,0 frente a 25,0), GSM8K y MMLU, donde los modelos mas grandes obtienen ventaja. No se han publicado resultados de benchmarks adicionales (HumanEval, BBH, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 99M de parametros, en fp16/bf16 los pesos ocupan aproximadamente 0,2 GB; en int8, unos 0,1 GB; en int4, unos 0,05 GB. La memoria adicional para KV cache con 32K de contexto es reducida gracias a las capas Gated DeltaNet-2, aunque no se publican medidas exactas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU. Para lotes grandes o servicio de alto throughput, A100 o H100 estan sobredimensionadas pero permiten batching amplio.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en Raspberry Pi o moviles con cuantizacion.
- Opciones de despliegue: transformers con custom_code (requisito del repo), vLLM y TGI si soportan la arquitectura hibrida Gated DeltaNet-2 (no confirmado en la informacion disponible), llama.cpp/Ollama solo si existe conversion a GGUF (no documentada). El Space publico sugiere despliegue en Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | Multi-IF | GSM8K | MMLU | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| KLM 1.6-Chat | 99M | 32K | 66,9 | 63,2 | 26,5 | 27,7 | Apache 2.0 |
| LFM2.5-230M | 230M | no disponible | 66,0 | 60,4 | 33,1 | 38,0 | no disponible |
| Granite 4.0-H-350M | 350M | no disponible | 55,1 | 41,7 | 32,4 | 27,1 | no disponible |
| Qwen3.5-0.8B | 800M | no disponible | 52,1 | — | — | — | no disponible |
| SmolLM2-1.7B | 1,7B | no disponible | 48,8 | 43,3 | 40,0 | 47,3 | no disponible |

KLM 1.6-Chat es el mas pequeno de la comparativa y el que mejor rinde en seguimiento de instrucciones (IFEval y Multi-IF), pero el peor en conocimiento (MMLU) y aritmetica (GSM8K). Frente a LFM2.5-230M, que es su rival mas cercano en tamano, gana en IFEval y Multi-IF pero pierde claramente en IFBench, GSM8K y MMLU. Los datos de contexto y licencia de los modelos comparados no estaban en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion elevado en conocimiento factual: MMLU de 27,7, muy por debajo de modelos mas grandes.
- Razonamiento aritmetico y matematico limitado: GSM8K de 26,5, inferior a LFM2.5-230M, Granite 4.0-H-350M y SmolLM2-1.7B.
- Tendencia a bucles degenerados ("doom loops"): el 13% de las respuestas a prompts propensos a bucles entraban en uno tras el ajuste fino; la mitigacion inicial redujo los bucles al 0,5% pero rompio el function calling, por lo que el estado final de esa mitigacion no esta documentado en la informacion disponible.
- Rendimiento inferior en IFBench (25,0 frente a 42,0 de LFM2.5-230M), lo que sugiere menor robustez ante instrucciones con formato laxo.
- Requiere custom_code en transformers, lo que puede complicar la integracion con frameworks de inferencia que no soporten la arquitectura hibrida Gated DeltaNet-2.
- Vocabulario muy reducido (4.100 tokens), lo que puede penalizar la eficiencia en tokens para texto en ingles y limitar la cobertura de dominios tecnicos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (Nemotron, SmolTalk2, UltraData, LongAlign-10k) por si imponen restricciones adicionales.
- El modelo se publico en diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITLL/KLM-1.6-Chat
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
- Space de demostracion: https://huggingface.co/spaces/Eclipse-Senpai/KLM-1.6-Chat
- Paper de Block Attention Residuals: https://arxiv.org/abs/2603.15031
- Repositorio de antidoom (Liquid AI): https://github.com/Liquid4All/antidoom
- Dataset Nemotron IF-Chat v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v2
- Dataset Nemotron IF-Chat v3: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v3
- Dataset Nemotron Agentic v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Dataset Nemotron Math v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset Nemotron Long-Context Transduction: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Long-Context-Transduction-v1
- Dataset Nemotron BBQ: https://huggingface.co/datasets/nvidia/Nemotron-SFT-BBQ-v1
- Dataset SmolTalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset UltraData-SFT: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Dataset UltraData-SFT-Agent: https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
- Dataset LongAlign-10k: https://huggingface.co/datasets/zai-org/LongAlign-10k
