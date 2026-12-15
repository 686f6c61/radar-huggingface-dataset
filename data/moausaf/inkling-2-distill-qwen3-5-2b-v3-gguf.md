# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-2B-v3-GGUF es un ajuste fino experimental de Qwen/Qwen3.5-2B orientado al enrutamiento de herramientas y a la busqueda multi-salto, publicado por el usuario MoAusaf en formato GGUF. El modelo se ha entrenado mediante un proceso en dos etapas de LoRA SFT con mascara de perdida seguido de GRPO on-policy, usando 499 trayectorias verificadas destiladas de Inkling-2-Mini (Thinking Machines Lab) junto con datos de function calling de APIGen y Hammer-2.1.

Su relevancia radica en que demuestra que un modelo de 2B parametros, cuantizado en Q4_K_M (1,26 GB), puede mejorar sobre su base en tareas de busqueda multi-salto y llamada a funciones con esquema, dentro de un presupuesto de tokens propio de un dispositivo movil (512 a 1.280 tokens por turno). No obstante, el propio autor documenta regresiones claras en formato estricto, matematicas y abstencion ante herramientas irrelevantes, por lo que se trata de un checkpoint especializado y no de un sustituto generalista.

La ficha se centra en el repositorio GGUF; existe un repositorio hermano con los pesos completos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-2B); detalles internos de capas y atencion no disponibles |
| Parametros totales | 2B (segun el nombre del modelo y el modelo base Qwen3.5-2B); recuento exacto no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; se menciona Q4_K_M (1,26 GB) en la model card; no se enumeran otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de 1,5 GB); pesos companion en safetensors en el repo v3 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 2B parametros. El ajuste se realizo en dos fases. Primero, un SFT con LoRA enmascarado (r=64, alpha=128) aplicado a las 186 matrices lineales, con `labels = -100` sobre los spans de etiquetas think y de respuestas de herramienta, sobre 339 trazas multi-turno de busqueda/abstencion y 160 trazas de irrelevancia verificadas por AST procedentes de APIGen y Hammer-2.1. Despues, un GRPO on-policy con LoRA r=32 y G=4 rollouts en vivo por paso, usando `disable_adapter()` para obtener la referencia KL sin VRAM adicional. Finalmente se fusionaron ambas etapas LoRA (rank 96) en BF16 y se convirtio a GGUF Q4_K_M.

El conjunto de datos de entrenamiento y los 12.112 registros de evaluacion se publican en MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2, con 0 solapamientos 13-gram entre train y test sobre 2.655 n-gramas. Como innovacion practica, el modelo esta pensado para mantener etiquetas think cortas (aproximadamente 150 a 250 tokens) de modo que el planificador de consultas y el mapeo de argumentos quepan dentro de un presupuesto movil, a diferencia del base con thinking activado por defecto, que agota tokens a mitad de razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat compatible con OpenAI.
- Function calling nativo: acepta `tools=[...]` en JSON-Schema via `tokenizer.apply_chat_template` y en `llama-server` (`/v1/chat/completions`).
- Enrutamiento de herramientas y abstencion (decidir no llamar a una herramienta cuando la consulta es irrelevante), aunque con regresion respecto al base.
- Razonamiento multi-paso con etiquetas think acotadas para planificacion de consultas y mapeo de argumentos.
- Busqueda multi-salto sobre conocimiento tipo Wikipedia (Bamboogle, FRAMES).
- Generacion de llamadas a funciones verificables por AST (BFCL Live Simple).
- No se declaran capacidades de vision, audio ni otros dominios multimodales.

## Casos de uso

- Orquestador de herramientas en el borde (edge): el modelo cabe en 1,26 GB en Q4_K_M y puede ejecutarse en un dispositivo con poca VRAM o en CPU, gestionando el enrutamiento entre APIs locales sin salir del dispositivo. Es adecuado porque el ajuste se hizo explicitamente con presupuestos de 512 a 1.280 tokens por turno.
- Agente de busqueda multi-salto en un asistente de conocimiento: encadena consultas a un buscador o base documental para responder preguntas que requieren 2 a 4 saltos, con una mejora documentada de +10,40 puntos en Bamboogle frente al base sin thinking.
- Integracion en pipelines de function calling con esquema: genera argumentos JSON verificables por AST, con 65,12% en BFCL Live Simple, y puede servir como primer nivel de un sistema de agentes que delega en modelos mayores cuando la confianza es baja.
- Prototipado rapido de agentes en portatil o movil: el formato GGUF permite cargarlo en llama.cpp, Ollama o llama-server sin GPU dedicada, util para iterar sobre prompts y esquemas de herramientas antes de pasar a produccion.
- Filtro de relevancia de herramientas en un router: pese a la regresion (74,17% en BFCL Irrelevance frente al 90,42% del base), puede usarse como capa preliminar combinada con reglas o con un segundo modelo para reducir llamadas innecesarias.
- Investigacion sobre destilacion y RL para agentes pequenos: el repositorio publica trayectorias, logs de evaluacion y un runtime C11 en AusafMo/exp-edge-gpu-compute, lo que facilita reproducir el pipeline SFT+GRPO sobre un modelo de 2B.
- Evaluacion comparativa de checkpoints especializados: sirve como referencia para medir el coste en formato y matematicas de especializar un modelo pequeno en tool use, dado que el autor documenta tanto ganancias como perdidas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre Q4_K_M GGUF, temperature 0.0, RTX PRO 4500 con 16 slots. Se compara con el base Qwen3.5-2B en modo Default (thinking activado) y No-Think (control iso-presupuesto).

| Benchmark | 2B Default think | 2B No-Think | 2B-v3 | 2B-v3 vs No-Think |
|---|---|---|---|---|
| Bamboogle (N=125, SubEM) | 20,00% | 12,80% | 23,20% | +10,40 pts |
| Google FRAMES (N=150, SubEM) | 10,67% | 8,67% | 8,00% | -0,67 pts |
| Google FRAMES (N=150, Token F1) | 1,29% | 7,03% | 13,01% | +5,98 pts |
| BFCL v3 Live Simple (N=258, AST) | 65,50% | 56,59% | 65,12% | +8,53 pts |
| BFCL v3 Irrelevance (N=240, abstencion) | 80,00% | 90,42% | 74,17% | -16,25 pts |
| Google IFEval (N=541, Prompt Strict) | 1,29% | 64,70% | 40,85% | -23,85 pts |
| OpenAI GSM8K (N=200, Exact Match) | 13,00% | 64,00% | 53,50% | -10,50 pts |
| Media no ponderada 6 benchmarks (N=1.514) | 31,74% | 49,53% | 44,14% | -5,39 pts |

Tiempo de pared del suite GPU (1.514 items): 712,4 s en Default think, 447,3 s en No-Think y 759,9 s en 2B-v3. El autor tambien reporta resultados del checkpoint 0.8B-v3 (media 28,41% frente a 38,39% del 0.8B No-Think). La model card indica explicitamente que el checkpoint mejora la busqueda multi-salto y el function calling con esquema, pero empeora el formato estricto, las matematicas aisladas y la abstencion ante herramientas irrelevantes.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,26 GB para los pesos en Q4_K_M, mas overhead de contexto KV; el autor ejecuto la evaluacion en una RTX PRO 4500 con 16 slots concurrentes.
- GPU recomendadas: cualquiera con al menos 2 a 3 GB de VRAM libre para Q4_K_M; la RTX PRO 4500 es la referencia documentada. No se han publicado mediciones en A100, H100 o RTX 4090.
- GPU de consumo: cabe en tarjetas consumer con 4 GB o mas (por ejemplo GTX 1650, RTX 3050, RTX 4060) y en CPU via llama.cpp, dado el tamano del archivo.
- Despliegue: llama.cpp y llama-server (mencionado con endpoint `/v1/chat/completions`), Ollama y cualquier runtime compatible con GGUF. El autor publica un runtime C11 en AusafMo/exp-edge-gpu-compute. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles; solo se reporta el tiempo total del suite de evaluacion en la GPU de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 6 benchmarks) | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v3-GGUF | 2B | no disponible | 44,14% | apache-2.0 | GGUF |
| Qwen/Qwen3.5-2B (No-Think) | 2B | no disponible | 49,53% | no disponible en la informacion | safetensors |
| Qwen/Qwen3.5-2B (Default think) | 2B | no disponible | 31,74% | no disponible en la informacion | safetensors |
| Inkling-2-Distill-Qwen3.5-0.8B-v3 | 0,8B | no disponible | 28,41% | no disponible en la informacion | GGUF |

La comparativa se limita a los controles publicados por el propio autor; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion en IFEval (40,85% frente a 64,70% del base No-Think) y GSM8K (53,50% frente a 64,00%): no es adecuado para tareas de formato estricto o matematicas aisladas.
- Regresion en abstencion ante herramientas irrelevantes (74,17% frente a 90,42%): puede invocar herramientas cuando no deberia.
- Entrenado unicamente en ingles; no hay soporte multilingue declarado.
- Entrenado sobre 499 trayectorias, un volumen pequeno que favorece el sobreajuste al dominio de busqueda multi-salto y function calling.
- Riesgo de alucinacion en respuestas factuales fuera del dominio de entrenamiento; no se han publicado evaluaciones de factualidad general.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- El modelo se describe como experimental; no hay garantias de estabilidad para produccion.
- Licencia apache-2.0, permisiva para uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones adicionales que deben revisarse antes de desplegar.
- Longitud de contexto no documentada: no debe asumirse una ventana concreta sin consultar el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3-GGUF
- Pesos companion (safetensors): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo destilado de referencia: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de trayectorias y logs de evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
