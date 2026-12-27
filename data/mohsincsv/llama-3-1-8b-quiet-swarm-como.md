# mohsincsv/llama-3.1-8b-quiet-swarm-como

## Resumen

`mohsincsv/llama-3.1-8b-quiet-swarm-como` es un adaptador LoRA (PEFT) sobre `NousResearch/Meta-Llama-3.1-8B-Instruct` entrenado con GRPO y la variante leave-one-out de CoMO (*Counterfactual Message Optimization*), junto con el protocolo estricto de silencio `<SILENT/>` del proyecto quiet-swarm. Su objetivo no es el chat generalista, sino la comunicacion eficiente entre agentes en un tablero compartido: cada agente ve un unico fragmento privado de contexto distribuido y debe publicar hechos concisos y literales cuando su fragmento es relevante, o permanecer callado cuando no lo es.

El adaptador se entrena exclusivamente sobre MuSiQue y GraphWalks con 8 agentes por enjambre, pero se evalua zero-shot en LongMemEval-S y BABILong con enjambres de hasta 128 agentes. Segun la model card, alcanza 0.444 de F1 all-agent en LongMemEval-S, silencia el 96.2 % de los fragmentos distractores y reduce los tokens del tablero de 4,989 a 126 en ese benchmark. Es relevante porque aborda un cuello de botella real de los sistemas multiagente: la contaminacion del contexto compartido por mensajes irrelevantes.

El repositorio ocupa 0.2 GB, contiene solo los pesos del adaptador en safetensors (no el modelo base) y esta etiquetado como `text-generation` en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base Llama-3.1-8B; LoRA r=16 sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) |
| Parametros activos | No aplica (no es MoE); el adaptador LoRA anade una fraccion pequena sobre 8B |
| Longitud de contexto | No disponible (heredada del base Llama 3.1, hasta 128K tokens segun el base; el adaptador no la amplia) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (al ser LoRA, la cuantizacion aplica al base: 4/8-bit via bitsandbytes, GGUF en llama.cpp) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con GRPO sobre el modelo base `NousResearch/Meta-Llama-3.1-8B-Instruct`, aplicando una recompensa CoMO con credito entre pares leave-one-out (`omega=1.0`, correccion de escala finita N) y el protocolo `<SILENT/>`: los agentes irrelevantes emiten la etiqueta de silencio, que se elimina a cero bytes del tablero antes de que los demas agentes lo lean. La configuracion LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0.0` y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La optimizacion consta de 48 pasos, 4 rollouts por pregunta, tasa de aprendizaje `2e-5`, coeficiente KL `0.02`, epsilon de clipping `0.2`, temperatura de muestreo `0.9` en la ronda 1 y `0.2` en la ronda 2 de respuesta. El entrenamiento se ejecuto en una unica NVIDIA H100 con vLLM y PyTorch PEFT colocalizados.

Los datos de entrenamiento son versiones fragmentadas (sharded) de MuSiQue (QA multi-salto con respuesta) y GraphWalks (recorrido de grafos), con 8 agentes por enjambre. La idea central es que el modelo aprenda a distinguir cuando un fragmento aporta una pista util y a publicarla de forma concisa, frente a cuando debe callar, optimizando la senal de recompensa a nivel de enjambre en lugar de solo a nivel de agente.

## Capacidades

- Generacion de texto y respuesta QA en formato de conversacion de chat, restringida al protocolo de enjambre con tablero fragmentado.
- Protocolo de silencio: emision de la etiqueta `<SILENT/>` cuando el fragmento privado es irrelevante o distractor.
- Extraccion de hechos concisos y literales (menos de 96 tokens por intervencion cuando el fragmento es relevante).
- Comunicacion colaborativa entre agentes: cada agente comparte pistas directas o de puente para responder una pregunta global.
- Razonamiento multi-salto con soporte de multiples rondas (T >= 2) para tareas con entidades de puente no mencionadas en la pregunta.
- Reduccion del ruido en el tablero compartido: descarte de fragmentos distractores antes de que los pares los consuman.
- No es un checkpoint de chat generalista: no esta pensado para conversacion unica fuera del protocolo de enjambre.
- No hay soporte declarado de vision, audio ni tool calling.

## Casos de uso

- Orquestacion multiagente con contexto fragmentado: el adaptador permite que N agentes vean fragmentos privados de un mismo documento y solo publiquen pistas relevantes, reduciendo la contaminacion del tablero compartido (segun la card, de 4,989 a 126 tokens en LongMemEval-S con G=64).
- Recuperacion aumentada (RAG) con documentos largos: dividir el corpus en fragmentos, asignarlos a agentes y usar el adaptador para filtrar solo los pasajes relevantes con hechos literales antes de la sintesis final.
- QA multi-salto (MuSiQue-style): preguntas que requieren combinar entidades de varios fragmentos, donde el modelo actua como agente de puente que publica hechos verbatim relevantes.
- Recorrido y consulta sobre grafos (GraphWalks-style): agentes que trabajan sobre subgrafos y publican hechos relevantes para consultas de traversal.
- Sistemas de memoria a largo plazo y enjambres con muchos agentes (hasta 128 segun la card): escenarios de sumarizacion o QA sobre memoria distribuida donde el silencio de los distractores reduce el coste de inferencia.
- Investigacion sobre RL multiagente (GRPO + CoMO): referencia reproducible para estudiar credit assignment entre agentes y efectos del coste de chatter en tableros compartidos.
- Reduccion de coste en pipelines de inferencia distribuidos: menos tokens en el tablero implica menos llamadas y menor factura por token en despliegues con enjambres grandes.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy (T = 0.0), metrica F1 all-agent ponderado por item, sobre splits held-out y benchmarks no vistos (LongMemEval-S, BABILong), con enjambres de hasta 128 agentes.

| Benchmark | Held-Out N | Broadcast | Prompt Silence | Este adaptador (CoMO) | AODR LoRA (colapsado) | Max-G Board Tokens (Broadcast -> CoMO) |
|---|---:|---:|---:|---:|---:|---|
| MuSiQue | 96 | 0.161 | 0.138 | **0.175** | 0.086 | 5,021 -> 722 (G=64) |
| GraphWalks (T=2) | 72 | 0.283 | 0.305 | **0.347** | 0.294 | 2,048 -> 436 (G=32) |
| LongMemEval-S (no visto) | 72 | 0.272 | 0.354 | **0.444** | 0.225 | 4,989 -> 126 (G=64) |
| BABILong (no visto) | 54 | 0.070 | 0.067 | **0.104** | 0.036 | 8,344 -> 746 (G=128) |

Ninguno de estos resultados corresponde a benchmarks generalistas (MMLU, HumanEval, GSM8K), que no se han publicado en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: una unica NVIDIA H100 con vLLM y PyTorch PEFT colocalizados (segun la model card).
- Inferencia: adaptador LoRA sobre Llama-3.1-8B-Instruct. El modelo base en bfloat16 ocupa aproximadamente 16 GB de VRAM; con cuantizacion 4-bit (bitsandbytes o GGUF Q4) baja a alrededor de 5-6 GB, aunque no es un dato publicado en la card.
- GPU recomendadas: H100 o A100 para el caso de entrenamiento; A100 40/80 GB, L40S o RTX 4090 (24 GB) para inferencia en bf16 del base; consumer GPU con cuantizacion 4-bit.
- Cabe en GPU consumer con cuantizacion: si (RTX 4090, RTX 3090, y con Q4 incluso GPUs de 8-12 GB), dependiendo de la ventana de contexto.
- Opciones de despliegue: PEFT + Transformers, vLLM (usada durante el entrenamiento), llama.cpp/Ollama con el base en GGUF combinado con el adaptador LoRA, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. En un despliegue multiagente el coste dominante no es la generacion individual sino el numero de agentes por ronda; la card reporta reduccion de tokens de tablero como proxy de coste.

## Comparativa con modelos similares

| Modelo | Tamano / formato | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mohsincsv/llama-3.1-8b-quiet-swarm-como` | Adaptador LoRA sobre Llama-3.1-8B | Heredado del base | Multiagente con protocolo `<SILENT/>` | Llama 3.1 Community | Hugging Face |
| `NousResearch/Meta-Llama-3.1-8B-Instruct` | 8B completo | 128K (base) | Chat generalista | Llama 3.1 Community | Hugging Face |
| Prompt Silence (linea base en la card) | Llama-3.1-8B sin adaptador | Heredado del base | Silencio via prompt | Llama 3.1 Community | No es un modelo publicado |
| AODR LoRA (linea base en la card) | Adaptador LoRA alternativo | Heredado del base | Multiagente | No disponible | No disponible como artefacto publico |

No se dispone de datos de modelos comparables fuera de las lineas base internas del estudio (Broadcast, Prompt Silence, AODR LoRA), que la model card reporta como referencia.

## Limitaciones y advertencias

- Fuga de chatter en tareas dificiles: si bien logra un 96.2 % de silencio de distractores en LongMemEval-S (126 tokens de tablero con G=64), el CoMO sin penalizacion de coste aun filtra mucho ruido en MuSiQue (722 tokens con G=64), BABILong (746 tokens con G=128) y GraphWalks (1.3 % de silencio real).
- Techo de dos saltos en una unica ronda: en tareas BABILong de 2 saltos (qa2) con T=1, los fragmentos de puente cuyos nombres de entidad no aparecen en la pregunta permanecen silenciosos; los casos con entidades de puente no mencionadas requieren T >= 2 rondas.
- Dependencia estricta del formato de prompt: entrenado para comunicacion en tablero multiagente fragmentado con `<SILENT/>`; no es un checkpoint de chat generalista y no se espera un rendimiento fiable fuera de este protocolo.
- Unico idioma soportado: ingles (`en`).
- Licencia heredada: Llama 3.1 Community License, con sus restricciones para uso comercial y redistribucion (incluido el requisito de atribucion y aceptacion de terminos por parte del usuario final).
- Riesgo de alucinacion: el modelo puede publicar hechos no presentes en su fragmento; la model card pide intervenciones verbatim y recomienda no adivinar, pero no se reporta una tasa de alucinacion medida.
- Sin benchmarks generalistas (MMLU, HumanEval, GSM8K) ni evaluacion de sesgo publicada.
- Repo pequeno (0.2 GB) con 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsincsv/llama-3.1-8b-quiet-swarm-como
- Codigo del proyecto quiet-swarm: https://github.com/mohsincsv/quiet-swarm
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Dataset MuSiQue: https://huggingface.co/datasets/bdsaglam/musique
- Dataset GraphWalks: https://huggingface.co/datasets/openai/graphwalks
- Paper CoMO (Wang & Yue, 2026): referencia citada en la model card, no se han encontrado datos adicionales en la informacion disponible
- Licencia Llama 3.1 Community: https://llama.meta.com/llama3_1/license/
