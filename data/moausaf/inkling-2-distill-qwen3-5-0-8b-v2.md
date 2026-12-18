# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2

## Resumen

Inkling-2-Distill-Qwen3.5-0.8B-v2 es un ajuste fino experimental de Qwen/Qwen3.5-0.8B orientado a tool calling y busqueda multi-salto, desarrollado por MoAusaf. El modelo parte de la arquitectura Qwen3.5 (transformer hibrido con Gated DeltaNet) y se entrena en dos fases: SFT con LoRA enmascarado por segmentos y RL on-policy con GRPO, con una fusion posterior 50/50 WiSE-FT (0.5 * W_base + 0.5 * W_ft) para conservar las capacidades de seguimiento de instrucciones del modelo base.

Con 873.438.784 parametros y un peso de 522 MB en cuantizacion Q4_K_M GGUF, el modelo esta disenado para edge AI y despliegue en hardware limitado. Su objetivo es dotar a un modelo sub-1000M de capacidades de function calling, abstencion ante herramientas irrelevantes y razonamiento multi-paso con herramientas externas de busqueda y calculo.

Es relevante ahora porque demuestra que un modelo inferior a 1B puede alcanzar mejoras notables en BFCL v3 Live Simple (de 35,66% en el base a 60,08% en v2) mediante tecnicas de destilacion y RL verificable, aunque con perdidas en otras tareas como IFEval o abstencion. El autor ya ha publicado una version v4 que unifica el formato nativo de herramientas OpenAI y mejora el promedio macro de 44,63% a 49,71% con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 con Gated DeltaNet (recurrente) y atencion |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M disponible, 522 MB); safetensors sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-0.8B, un transformer hibrido que incorpora capas recurrentes Gated DeltaNet junto con atencion clasica. El ajuste se realizo con LoRA en dos etapas: primero SFT con enmascarado por segmentos (segment-delta masked SFT) para aprender el formato de llamadas a herramientas, y despues RL on-policy con GRPO usando 7 verificadores RLVR deterministas (verificacion de formato, exactitud aritmetica, abstenccion, etc.). Segun la model card de v4, el entrenamiento usa datos adaptados de MuSiQue (CC-BY-4.0), APIGen (CC-BY-4.0), OASST2 (Apache-2.0), Tulu-3 (ODC-BY) y GSM8K (MIT), ademas de trayectorias de profesor de Inkling-2-Mini.

La innovacion principal es la fusion WiSE-FT con alpha 0.5 (0.5 * W_base + 0.5 * W_ft), que interpola los pesos del modelo ajustado con los del base para mitigar el olvido catastrofico en instrucciones generales. La version v2 usa LoRA con rango r=16 en SFT (1,2 epocas, lr=4e-5) y r=8 en GRPO (24 actualizaciones activas, lr=6e-6), congelando las proyecciones de compuerta del Gated DeltaNet recurrente. El repositorio incluye tanto el artefacto WiSE-FT 0.5 como el LoRA completo (alpha 1.0).

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling con formato nativo de herramientas (etiquetas tools).
- Razonamiento multi-paso con busqueda web (tool web_search) y calculo (tool calc).
- Abstencion ante herramientas irrelevantes: el modelo aprende a rechazar llamadas cuando ninguna herramienta aplica.
- Razonamiento aritmetico asistido por herramienta de calculo racional.
- Modo think opcional (etiquetas think) en la version v4; en v2 el comportamiento de razonamiento esta integrado en el flujo de herramientas.
- Capacidad de vision declarada por el tag image-text-to-text, aunque el pipeline principal es text-generation.
- Soporte de agentes multi-turno con orquestacion de herramientas externas.
- No dispone de capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Agentes de busqueda multi-salto en edge: el modelo puede encadenar varias llamadas a web_search para responder preguntas que requieren sintetizar informacion de multiples fuentes, con un peso de solo 522 MB en Q4_K_M apto para dispositivos con poca memoria.
- Asistentes de function calling en produccion: al soportar el formato nativo de herramientas, se integra en pipelines de agentes que necesitan decidir entre invocar APIs o responder directamente, con una tasa de abstencion del 63,33% en BFCL v3 Irrelevance.
- Automatizacion de calculo aritmetico verificable: combinado con la herramienta calc (implementada en C con aritmetica racional), el modelo resuelve problemas tipo GSM8K delegando el calculo exacto a la herramienta en lugar de confiar en la generacion del LLM.
- Orquestador de agentes en dispositivos moviles o embebidos: por su tamano y su entrenamiento especifico en tool use, es adecuado para asistentes locales que coordinan busquedas, consultas a APIs y calculos sin depender de la nube.
- Evaluacion de pipelines de RLVR: el modelo y sus logs por item (dataset Inkling-2-Edge-Orchestrator-MultiTurn-v2) sirven como referencia para investigar destilacion y RL verificable en modelos pequenos.
- Prototipado rapido de agentes conversacionales multi-turno: al estar disponible en GGUF y safetensors, permite iterar en local con llama.cpp o transformers antes de escalar a modelos mayores.
- Filtrado de llamadas a herramientas en sistemas de enrutamiento: la capacidad de abstencion (71,67% en BFCL v3 Irrelevance segun el model-index) lo hace util como clasificador previo que decide si una consulta requiere herramienta o no.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados). La model card de v2 no incluye la tabla completa de comparacion con controles base; los valores siguientes son los publicados en el model-index de este checkpoint:

| Benchmark | Metrica | Valor |
|---|---|---|
| Bamboogle (Multi-Hop Search) | Sub-Span EM | 12,8 |
| Google FRAMES | Accuracy | 3,33 |
| BFCL v3 Irrelevance | Abstention Accuracy | 71,67 |
| BFCL v3 Live Simple | AST Accuracy | 22,48 |
| IFEval | Prompt-Level Strict Accuracy | 21,44 |
| GSM8K | Exact Match | 25,5 |

La model card de v4 (checkpoint posterior) reporta para el 0.8B-v4 un promedio macro de 39,86% con etiquetas think y 38,39% sin ellas, frente a 28,73% de v3 y 40,19% del base No-Think en un harness de 1.514 items. Esos datos corresponden a v4, no a v2, y se mencionan solo como contexto de la evolucion de la familia.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,6-1,0 GB en Q4_K_M GGUF; ~1,8 GB en fp16/bf16 (safetensors).
- GPU recomendadas: cualquier GPU consumer con >=2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien apto para CPU con llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en Raspberry Pi 5 o dispositivos ARM con 2 GB de RAM usando Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (via GGUF), transformers con safetensors, vLLM (compatible con endpoints_compatible segun tags), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card de v4 advierte que las mediciones de tiempo en el harness no son fiables por discrepancias de cache de busqueda no fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-0.8B-v2 | 873M | no disponible | Tool calling, multi-hop search | Apache-2.0 | Hugging Face (253 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-0.8B-v4 | ~0,8B | no disponible | Tool calling con formato OpenAI nativo | Apache-2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-2B (variante) | ~2B | no disponible | Tool calling, multi-hop search | Apache-2.0 | Hugging Face |

Frente al base Qwen3.5-0.8B, v2 mejora el function calling (BFCL Live Simple 22,48% en model-index frente a 35,66% del base en el harness de v4, aunque las metricas no son directamente comparables por diferencias de harness). Frente a v4, v2 es un checkpoint anterior con menor rendimiento agregado (44,63% vs 49,71% macro en 2B; el autor recomienda v4 para nuevos despliegues). Frente a la variante 2B, el 0.8B es mas ligero pero con menor rendimiento en Bamboogle y FRAMES.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo en ingles, el rendimiento en otros idiomas no esta garantizado ni evaluado. Los datos de entrenamiento provienen de MuSiQue, APIGen, OASST2, Tulu-3 y GSM8K, con posibles sesgos heredados de esas fuentes.
- Riesgo de alucinacion: en tareas de busqueda multi-salto, los resultados declarados son bajos (Bamboogle SubEM 12,8%, FRAMES accuracy 3,33%), lo que indica alta probabilidad de respuestas incorrectas o incompletas en razonamiento multi-paso.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no especificada, lo que complica planificar despliegues con ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo se declara experimental y el autor recomienda migrar a v4.
- Caveats para produccion: los benchmarks del model-index estan marcados como verified: false; la model card de v4 advierte de inconsistencias en las mediciones de tiempo del harness; el checkpoint v2 es anterior a la unificacion del formato de herramientas OpenAI que introduce v4, por lo que la integracion con APIs estandar puede requerir adaptadores.
- El modelo tiene pocas descargas (253) y 0 likes, lo que sugiere poca validacion comunitaria independiente.
- La capacidad image-text-to-text aparece en los tags pero no hay documentacion de evaluacion multimodal en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2
- Checkpoint posterior v4: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4
- Pesos GGUF: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v2-GGUF
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
