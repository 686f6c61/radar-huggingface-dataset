# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3

## Resumen

Inkling-2-Distill-Qwen3.5-2B-v3 es un ajuste fino experimental de Qwen/Qwen3.5-2B (2.274.069.824 parametros) orientado al enrutamiento de herramientas y a la busqueda multi-salto, publicado por el autor MoAusaf bajo licencia Apache 2.0. El modelo se entrena con dos etapas: un SFT con LoRA enmascarado (r=64, alpha=128 sobre las 186 matrices lineales) y un posterior GRPO on-policy (r=32), partiendo de 499 trayectorias verificadas muestreadas de Inkling-2-Mini de Thinking Machines Lab.

El checkpoint esta pensado para despliegues en el borde (edge-ai): el autor indica que los pesos en Q4_K_M GGUF ocupan 1,26 GB, lo que permite ejecutarlo en GPU de consumo o incluso dispositivos con recursos limitados. Su interes radica en que mejora el uso de function calling y la planificacion multi-paso respecto a la base sin modo de pensamiento, aunque a costa de regresiones notables en tareas de formato estricto y matematicas independientes.

La informacion disponible es escasa y procede casi integramente de la model card del autor, con cero descargas y cero likes en el momento de la consulta, por lo que debe considerarse un modelo de investigacion mas que un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B); tipo exacto no disponible |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa topes de 512 a 1.280 tokens por turno) |
| Tipos de cuantizacion | BF16 y Q4_K_M GGUF (companion weights) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2.274 millones de parametros, y aplica un ajuste en dos fases documentadas por el autor. La primera fase es un SFT con LoRA enmascarado (r=64, alpha=128) sobre las 186 matrices lineales, con `labels = -100` aplicado a los spans `<tools>...</tools>` y `<tool_response>...</tool_response>` de 339 trazas multi-turno de busqueda/abstencion y 160 trazas de irrelevancia verificadas con AST (APIGen + Hammer-2.1). La segunda fase es un GRPO on-policy con r=32, G=4 rollouts en vivo por paso y una referencia KL sin VRAM extra mediante `disable_adapter()`, tras lo cual ambas etapas LoRA se fusionan (rango 96) en BF16 y se exportan tambien a Q4_K_M GGUF.

El conjunto de entrenamiento proviene de 499 trayectorias verificadas muestreadas de Inkling-2-Mini (con DSpark), con cero solapamientos 13-gram entre train y test sobre 2.655 elementos, segun el autor. La innovacion tecnica destacable es el enmascaramiento de spans de herramientas durante el SFT, que evita que el modelo aprenda a generar contenido de tool responses como si fuera texto propio, y el uso de GRPO con rollouts en vivo para reforzar el enrutamiento y la abstencion. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de etiquetas think (modo de pensamiento).
- Function calling y tool use nativo: acepta JSON-Schema estilo OpenAI en `tools=[...]` a traves de `apply_chat_template` y en `llama-server` via `/v1/chat/completions`.
- Enrutamiento de herramientas y abstencion cuando la herramienta no es relevante (evaluado en BFCL v3 Irrelevance).
- Razonamiento multi-paso para planificacion de consultas y mapeo de argumentos, con pensamiento corto (aproximadamente 150 a 250 tokens) segun el autor.
- Busqueda multi-salto (Bamboogle, Google FRAMES).
- Capacidad declarada de image-text-to-text en los tags del Hub, aunque no se detalla el soporte real de vision en la model card.
- Multilingue: solo ingles declarado.
- No se documenta soporte de audio ni modo de agente autonomo completo.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el modelo puede decidir que funcion invocar y con que argumentos en un entorno de function calling OpenAI-compatible, gracias a su entrenamiento especifico en BFCL Live Simple (65,12% AST) y a que cabe en 1,26 GB en Q4_K_M.
- Busqueda multi-salto en dispositivos de borde: para consultas que requieren encadenar varias recuperaciones (el autor reporta 23,20% Sub-Span EM en Bamboogle frente a 12,80% de la base sin thinking), es adecuado cuando el presupuesto de tokens por turno es de 512 a 1.280.
- Orquestacion de agentes con abstencion: en pipelines donde el modelo debe rechazar herramientas irrelevantes, su 74,17% de abstencion en BFCL v3 Irrelevance lo hace util como filtro previo, aunque por debajo de la base sin thinking (90,42%).
- Prototipado de asistentes conversacionales en ingles sobre GPU de consumo: al caber en Q4_K_M y ejecutarse con llama.cpp o llama-server, sirve para demos locales con presupuesto de VRAM reducido.
- Recuperacion aumentada con planificacion de consultas: el pensamiento corto de 150 a 250 tokens ayuda a descomponer preguntas complejas en subconsultas antes de llamar a un motor de busqueda.
- Evaluacion comparativa de tecnicas de destilacion: como checkpoint experimental con trayectorias y logs publicados (12.112 logs de evaluacion), es util para reproducir estudios de SFT + GRPO sobre modelos de 2B.
- No es adecuado para tareas de formato estricto (IFEval 40,85% frente a 64,70% de la base sin thinking) ni para matematicas independientes (GSM8K 53,50% frente a 64,00%).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) con tope de 512 a 1.280 tokens por turno, temperatura 0,0 y Q4_K_M GGUF sobre una RTX PRO 4500 de 16 slots:

| Benchmark | 2B Default think | 2B No-Think (fair) | 2B-v3 | 2B-v3 vs No-Think |
|---|---|---|---|---|
| Bamboogle (N=125, Sub-Span EM) | 20,00% | 12,80% | 23,20% | +10,40 pts |
| Google FRAMES (N=150, SubEM) | 10,67% | 8,67% | 8,00% | -0,67 pts |
| Google FRAMES (N=150, Token F1) | 1,29% | 7,03% | 13,01% | +5,98 pts |
| BFCL v3 Live Simple (N=258, AST) | 65,50% | 56,59% | 65,12% | +8,53 pts |
| BFCL v3 Irrelevance (N=240, abstencion) | 80,00% | 90,42% | 74,17% | -16,25 pts |
| Google IFEval (N=541, Prompt Strict) | 1,29% | 64,70% | 40,85% | -23,85 pts |
| OpenAI GSM8K (N=200, Exact Match) | 13,00% | 64,00% | 53,50% | -10,50 pts |
| Media no ponderada de 6 benchmarks (N=1.514) | 31,74% | 49,53% | 44,14% | -5,39 pts |

Tiempo de pared en GPU del suite completo (1.514 items): 712,4 s con Default think, 447,3 s con No-Think y 759,9 s con 2B-v3.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,26 GB en Q4_K_M GGUF segun el autor; en BF16 el peso completo de 2,27B parametros ronda los 4,5 GB, coherente con el tamano del repo de 4,6 GB.
- GPU recomendadas: el autor evalua sobre una RTX PRO 4500 de 16 slots; por tamano, cabe en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 y GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo en cuantizacion Q4_K_M y, con margen, en BF16 en tarjetas de 8 GB o superiores.
- Opciones de despliegue: transformers, llama.cpp / llama-server (soporte `/v1/chat/completions`), y pesos GGUF publicados en el repo companion; vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo reporta tiempos totales de suite (447,3 s a 759,9 s para 1.514 items).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v3 | 2,27B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune experimental con SFT + GRPO |
| Qwen/Qwen3.5-2B (base) | 2,27B | no disponible | Apache 2.0 | Hugging Face | Base sin ajuste; mejor en IFEval (64,70%) y GSM8K (64,00%) con No-Think |
| Inkling-2-Distill-Qwen3.5-0.8B-v3 | no disponible | no disponible | Apache 2.0 | Hugging Face (mencionado en la card) | Variante 0,8B del mismo autor; media de 28,41% en el suite |
| Inkling-2-Mini (Thinking Machines Lab) | no disponible | no disponible | no disponible | Hugging Face | Modelo fuente de las trayectorias de destilacion |

## Limitaciones y advertencias

- Regresiones documentadas frente a la base sin thinking: IFEval cae 23,85 puntos, GSM8K 10,50 puntos y la abstencion en BFCL Irrelevance 16,25 puntos. El autor atribuye el deterioro a adaptar todas las capas lineales con lr=2,8e-4 sobre solo 499 ejemplos y sin replay de formato IFEval.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo esta entrenado para busqueda multi-salto, por lo que puede generar respuestas sin respaldo cuando no dispone de herramientas.
- Limitacion de idioma: solo ingles declarado; el rendimiento en castellano no esta medido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de Qwen/Qwen3.5-2B y de trayectorias de Inkling-2-Mini, cuyas condiciones deben verificarse antes de produccion.
- Caveat de produccion: checkpoint experimental con 0 descargas y 0 likes, sin benchmarks verificados (`verified: false` en todos los resultados). El autor recomienda usar la base Qwen/Qwen3.5-2B con `enable_thinking=False` para cargas dominadas por formato estricto.
- El soporte de vision aparece en los tags del Hub (image-text-to-text) pero no se detalla en la model card; no debe asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3
- Pesos GGUF companion: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo fuente de trayectorias: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
