# MinimaLabs/KLM-1.6-Chat

## Resumen
KLM 1.6-Chat es el modelo conversacional de la serie KLM 1.6, desarrollado por MinimaLabs y construido sobre el modelo base MinimaLabs/KLM-1.6. Se trata de un modelo pequeno de aproximadamente 99 millones de parametros que combina Gated DeltaNet-2 y atencion en una arquitectura hibrida, con soporte de tool calling y una ventana de contexto de 32K tokens.

La propuesta del modelo es competir en tareas de seguimiento de instrucciones frente a modelos conversacionales entre 2,3 y 17 veces mas grandes, con resultados superiores en IFEval y Multi-IF dentro de la comparativa publicada por el autor. Es relevante para desarrolladores que necesitan un modelo de chat ligero, desplegable en hardware modesto y con licencia permisiva Apache 2.0.

El modelo se distribuye en formato safetensors con pesos de aproximadamente 0,4 GB en el repositorio, esta anotado con idioma ingles y se ha entrenado con una pipeline de SFT sobre unos 45B tokens seguida de especialistas de RL y destilacion on-policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet-2 y atencion en proporcion 3:1, con Block Attention Residuals, 24 capas |
| Parametros totales | 98.975.308 (de los cuales 5.411.832 corresponden a la memoria de n-gramas) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |
| Tamano del repositorio | 0,4 GB |
| Hidden size | 512 |
| Feed-forward | SwiGLU con hidden size 1.408 |
| Vocabulario | 4.100 tokens, embeddings atados |
| Memoria de n-gramas | 125.000 bigramas y 38.000 trigramas, cada uno con su propio vector aprendido |

## Arquitectura y entrenamiento
La arquitectura es hibrida y combina capas de Gated DeltaNet-2 con capas de atencion en una proporcion de 3:1 a lo largo de 24 capas. El bloque de Gated DeltaNet-2 usa 4 cabezas de 128 dimensiones; el bloque de atencion emplea 8 cabezas de consulta y 4 de clave-valor con tamano de cabeza 64, YaRN RoPE, QK-norm y puerta de salida. Las residuales son Block Attention Residuals (arxiv:2603.15031) y el modelo incorpora una memoria de n-gramas con 125.000 bigramas y 38.000 trigramas, cada uno con un vector aprendido propio, que suma 5,41 millones de parametros al total.

El entrenamiento consta de una fase de extension de contexto sobre KLM 1.6, donde el decaimiento del learning rate se completo con 10B tokens de secuencias de 32K usando YaRN frente a la longitud de preentrenamiento original de 2K. Despues, un SFT de unos 45B tokens en ingles con datos de chat, seguimiento de instrucciones, tool use, razonamiento y conversaciones largas procedentes de Nemotron IF-Chat v2 y v3, SmolTalk2, UltraChat 200k, UltraData-SFT, Nemotron Agentic v4, Nemotron Math v4, Nemotron Long-Context Transduction, Nemotron BBQ y LongAlign-10k, entre otros. Sobre esa base se entrenaron seis especialistas de RL (uno por habilidad, con un comprobador de codigo o un modelo juez como recompensa) y se aplico destilacion on-policy para igualar la distribucion de siguiente token de cada especialista, anclando el function calling al modelo fine-tuneado. La ultima fase fue una pasada de identidad para ensenar al modelo su nombre y a respetar la persona fijada por un system prompt.

## Capacidades
- Generacion de texto conversacional en ingles con contexto de 32.768 tokens.
- Seguimiento de instrucciones, incluyendo instrucciones compuestas y multi-turno.
- Tool calling y function calling.
- Razonamiento agentico de varios pasos y uso de agentes.
- Razonamiento matematico y generacion de codigo basico.
- Capacidad multimodal: no disponible.
- Capacidad de audio: no disponible.
- Modo thinking: no disponible.
- Capacidad multilingue limitada: la model card declara exclusivamente ingles.

## Casos de uso
- Asistente conversacional embebido: sirve para atender conversaciones multi-turno en aplicaciones ligeras gracias a su ventana de 32K tokens y a un peso total de 0,4 GB, desplegable junto a otro servicio sin consumir GPU dedicada.
- Agente con herramientas en flujos de automatizacion: su soporte de function calling y datos de entrenamiento agenticos (Nemotron Agentic v4, UltraData-SFT-Agent) permiten integrarlo en pipelines que consulten APIs o ejecuten busquedas.
- Motor de chat en el navegador: la model card incluye una Space publica de demostracion, lo que indica que el modelo es lo bastante pequeno para ejecutarse en cliente con cuantizacion adecuada.
- Clasificacion o enrutamiento de prompts con instrucciones estrictas: el score de 66,9 en IFEval (prompt strict) lo hace util en sistemas que deben respetar formatos o restricciones concretas.
- Etiquetado y reescritura en ingles: el entrenamiento incluye datos de rewriting, summarizing y Table-GPT, aptos para tareas de limpieza documental o estructuracion tabular.
- Prototipado rapido de asistentes de soporte: la licencia Apache 2.0 permite evaluar comercialmente sin restricciones de uso derivadas de la licencia, y el peso reducido facilita iteraciones de infraestructura.
- Sistema de deteccion de loops y control de repeticiones: aunque la model card documenta problemas historicos de doom loops, la existencia de una fase especifica de mitigacion hace que el modelo sea util como referencia en estudios de control de repeticiones.

## Benchmarks y rendimiento

| Benchmark | KLM 1.6-Chat (99M) | LFM2.5-230M | Granite 4.0-H-350M | Qwen3.5-0.8B | SmolLM2-1.7B |
| :--- | :---: | :---: | :---: | :---: | :---: |
| IFEval (prompt strict) | 66,9 | 66,0 | 55,1 | 52,1 | 48,8 |
| IFBench (prompt loose) | 25,0 | 42,0 | 20,7 | 21,0 | 20,0 |
| Multi-IF (ingles, 3 turnos) | 63,2 | 60,4 | 41,7 | — | 43,3 |
| GSM8K | 26,5 | 33,1 | 32,4 | — | 40,0 |
| MMLU | 27,7 | 38,0 | 27,1 | — | 47,3 |

Todos los modelos se ejecutaron en el mismo arnes, zero-shot, con temperatura 0,7 y top-p 0,9, salvo Qwen3.5-0.8B, cuyos resultados proceden de su model card. El eje de cada panel empieza en la precision de adivinacion aleatoria (0% en tareas generativas y 25% en MMLU).

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. Con 98.975.308 parametros, el peso en Precision 32 necesita menos de 400 MB en FP32 (el repositorio ocupa 0,4 GB), y en cuantizaciones de 8 o 4 bits el consumo seria sensiblemente menor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Consumer GPU: por tamano (0,4 GB en el repositorio), cabe en la mayoria de GPU de consumo y es ejecutable incluso en CPU, aunque la informacion disponible no detalla pruebas concretas.
- Opciones de despliegue: transformers con custom_code (segun la model card, requiere cargar el codigo personalizado). No se mencionan soportes nativos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | IFEval (strict) | Multi-IF |
| :--- | :---: | :---: | :---: | :---: | :---: |
| KLM 1.6-Chat | 99M | 32.768 | Apache 2.0 | 66,9 | 63,2 |
| LFM2.5-230M | 230M | No disponible | No disponible | 66,0 | 60,4 |
| Granite 4.0-H-350M | 350M | No disponible | No disponible | 55,1 | 41,7 |
| Qwen3.5-0.8B | 800M | No disponible | No disponible | 52,1 | No disponible |
| SmolLM2-1.7B | 1,7B | No disponible | No disponible | 48,8 | 43,3 |

En la comparativa publicada por el autor, KLM 1.6-Chat lidera IFEval y Multi-IF pese a ser el modelo con menos parametros. LFM2.5-230M le supera en IFBench (42,0 frente a 25,0), y los modelos mayores obtienen mejores resultados en GSM8K y MMLU.

## Limitaciones y advertencias
- Sesgos: no disponibles en la informacion proporcionada; los datos de entrenamiento incluyen fuentes de origen variado (Nemotron, SmolTalk2, UltraChat) que pueden transmitir sesgos propios.
- Alucinacion: el modelo tiene menos conocimiento almacenado que alternativas mas grandes (MMLU 27,7 frente a 38,0 en LFM2.5-230M y 47,3 en SmolLM2-1.7B), lo que se traduce en mayor probabilidad de respuestas incorrectas en preguntas factuales.
- Doom loops: la model card documenta que, tras el fine-tuning, el 13% de las respuestas a prompts propensos a bucles caian en un bucle de repeticion. Un primer intento con final-token preference optimization de Liquid AI redujo los bucles al 0,5%, pero rompio el function calling; el compromiso final no se detalla completamente en la informacion disponible. Es un caveat importante en produccion con prompts abiertos.
- Idioma: solo ingles declarado; no hay garantia de calidad en castellano ni en otros idiomas.
- Contexto largo: la extension a 32K se hizo con YaRN tras un preentrenamiento de 2K, por lo que la calidad en el extremo superior de la ventana puede degradarse.
- Licencia: Apache 2.0 es permisiva para uso comercial, pero el modelo requiere custom_code al cargarse en transformers, lo que implica ejecutar codigo proporcionado por el autor.
- Ecosistema de despliegue: al no constar soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible, el despliegue queda ligado a transformers.
- Rendimiento en matematicas y conocimiento: GSM8K de 26,5 y MMLU de 27,7 son inferiores a los de modelos mas grandes; no debe usarse como base para tareas que dependan de conocimiento factual extenso.

## Enlaces
- Hugging Face: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- Modelo base KLM 1.6: https://huggingface.co/MinimaLabs/KLM-1.6
- Demo en la Space: https://huggingface.co/spaces/Eclipse-Senpai/KLM-1.6-Chat
- Paper Block Attention Residuals: https://arxiv.org/abs/2603.15031
- Repositorio antidoom de Liquid AI: https://github.com/Liquid4All/antidoom
- Nemotron IF-Chat v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v2
- Nemotron IF-Chat v3: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v3
- Nemotron Agentic v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Nemotron Math v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Nemotron Long-Context Transduction: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Long-Context-Transduction-v1
- Nemotron BBQ: https://huggingface.co/datasets/nvidia/Nemotron-SFT-BBQ-v1
- SmolTalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- UltraData-SFT: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- UltraData-SFT-Agent: https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
- LongAlign-10k: https://huggingface.co/datasets/zai-org/LongAlign-10k
