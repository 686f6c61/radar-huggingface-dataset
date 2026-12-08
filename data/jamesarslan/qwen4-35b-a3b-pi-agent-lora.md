# jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA

## Resumen
Qwen4-35B-A3B-Pi-Agent-LoRA es un adaptador LoRA (PEFT) publicado por el desarrollador independiente James Arslan sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de la familia Qwen 4. El adaptador está especializado en comportamiento de agente de código: tool calling, function calling, razonamiento multi-paso sobre repositorios y abstención calibrada cuando la herramienta solicitada no es relevante. Resuelve el problema de que un MoE grande, sin ajuste fino, rinde de forma mediocre en tareas de agente con esquemas de herramientas estrictos y tiende a invocar funciones de forma innecesaria.

La versión 3.0 incorpora un LoRA de rango 32 sobre 310 tensores siempre activos (atención completa, capas Gated-DeltaNet y el MLP del experto compartido), dejando intactos los 256 expertos enrutados, el router, la torre de visión y la cabeza MTP. El adaptador se ha fusionado en GGUFs dinámicos de 2 shards, de modo que el despliegue en llama.cpp no requiere cargar el adaptador en tiempo de ejecución. El repositorio LoRA en sí ocupa 1,8 GB y declara 22.179.840 parámetros en safetensors, aunque la model card indica 42,33 M parámetros entrenables en la configuración r=32, α=64.

Es relevante ahora porque demuestra un flujo completo de ajuste de agente sobre un MoE grande con verificación reproducible adjunta (logs JSON por ítem y artefactos de medición en `verification/`), y porque publica los GGUFs cuantizados listos para consumir en GPUs de consumo, algo poco habitual en adaptadores de agente de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; rank 32, alpha 64, 310 tensores objetivo |
| Parametros totales | 22.179.840 (safetensors del adaptador); 42,33 M entrenables segun model card |
| Parametros activos | no disponible (depende del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion usa 8.192 posiciones) |
| Tipos de cuantizacion | GGUFs dinamicos UD-IQ3_XXS a Q8_0, con mmproj-BF16.gguf; tensores ajustados preservados en Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (fusionado en 2 shards) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre un transformer MoE de la familia Qwen 4 con atención completa y capas Gated-DeltaNet (atención lineal con compuerta). El LoRA de rango 32 y alpha 64 cubre 310 tensores siempre activos: 40 bloques de atención completa (`self_attn.{q,k,v,o}_proj`), 150 tensores de Gated-DeltaNet (`linear_attn.{in_proj_qkv,in_proj_z,in_proj_b,in_proj_a,out_proj}`) y 120 tensores del MLP del experto compartido (`mlp.shared_expert.{gate,up,down}_proj`). Quedan sin tocar los 256 expertos enrutados, las compuertas del router, la torre de visión, la cabeza borrador MTP y `per_layer_token_embd.weight`.

El entrenamiento se organiza en dos etapas. La etapa 1 es un SFT de tool calling multi-turno, abstención calibrada e instrucciones, con 9.568 filas deduplicadas y anclaje explícito Forward Base-KL. La etapa 2 es RL on-policy con trayectorias recolectadas del agente Pi 1.8.0 sobre 40 repositorios multi-lenguaje estrictamente disjuntos, usando la recompensa de eficiencia de herramientas de TRL `async_grpo_harbor` (`1.0 + 0.3 * clip(1 - n_tools/15, 0, 1)`) y optimización con DPOP anclado a referencia más anclajes Base-KL. La model card reporta un desplazamiento de pesos del 78,92 % de elementos en la fusión BF16 sobre 310 tensores y una relación señal-ruido KL de 10,76 en la posición 8.192 comparando Q8_0 frente a IQ4_XS.

## Capacidades
- Generación de texto y razonamiento multi-paso orientado a tareas de agente.
- Tool calling y function calling con esquemas estrictos, incluyendo llamadas en paralelo y paralelas múltiples.
- Abstención calibrada: detecta cuándo una herramienta no es relevante y evita invocarla (splits `irrelevance` y `live_irrelevance` de BFCL v3).
- Agente de código (SWE-agent): resolución de tareas multi-archivo sobre repositorios, con flujo de pensamiento en modo "thinking med" según la model card.
- Seguimiento de instrucciones verificables (IFEval) en inglés.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- No se documentan capacidades de visión, audio ni modo thinking extendido más allá de lo citado.

## Casos de uso
- Automatización de atención al cliente con herramientas: el modelo puede encadenar consultas a APIs de pedidos, devoluciones y facturación en una misma conversación multi-turno, y abstenerse de llamar funciones cuando la petición del usuario no encaja con ninguna herramienta disponible.
- Agente de resolución de incidencias en CI/CD: integrado en un pipeline, recibe el fallo de build, inspecciona varios archivos del repositorio y propone o aplica el parche, aprovechando su entrenamiento en SWE multi-archivo.
- Asistente de operaciones con function calling en producción: expone un catálogo de funciones internas (consulta de estado, reinicio de servicios, escalado) y el modelo decide qué invocar y en qué orden, con la recompensa de eficiencia de herramientas favoreciendo trayectorias cortas.
- Generación de código asistida en IDE: completado y refactorización con llamadas a herramientas de análisis estático, tests y linters, beneficiándose de los GGUFs de 4 bits para despliegue local.
- Enrutado y orquestación de agentes: como capa de decisión que selecciona qué subagente o herramienta activar en un sistema multi-agente, gracias a los resultados en los splits de paralelismo de BFCL v3.
- Evaluación interna de guardarraíles: usar el modelo como clasificador de si una acción de herramienta es pertinente antes de ejecutarla, apoyándose en las 762 tareas de guardarraíles citadas en la certificación.
- Despliegue en estación de trabajo con GPU de consumo: los GGUFs UD-IQ4_XS fusionados permiten ejecutar el modelo completo en llama.cpp sin cargar el adaptador, útil para prototipado local de agentes de código.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false`). Evaluación sobre llama.cpp b13043 con temperatura 0,0 y graders deterministas, comparando el modelo base cuantizado UD-IQ4_XS frente al modelo fusionado v3.0 UD-IQ4_XS.

| Benchmark | N | Base UD-IQ4_XS | v3.0 UD-IQ4_XS | Delta |
|---|---:|---:|---:|---:|
| BFCL v3 live_simple | 258 | 71,32 % | 85,27 % | +13,95 |
| BFCL v3 live_parallel | 16 | 50,00 % | 87,50 % | +37,50 |
| BFCL v3 live_parallel_multiple | 24 | 58,33 % | 66,67 % | +8,33 |
| BFCL v3 parallel | 200 | 64,50 % | 93,00 % | +28,50 |
| BFCL v3 parallel_multiple | 200 | 77,00 % | 89,50 % | +12,50 |
| BFCL v3 irrelevance | 240 | 76,67 % | 90,42 % | +13,75 |
| BFCL v3 live_irrelevance | 882 | 77,55 % | 88,55 % | +11,00 |
| BFCL v3 total (7/7) | 1.820 | 74,56 % | 88,63 % | +14,07 |
| IFEval-541 prompt-strict | 541 | 77,82 % | 78,74 % | +0,92 |
| Combinado BFCL + IFEval | 2.361 | 75,31 % | 86,36 % | +11,05 |
| HumanEval+ pass@1 | 164 | no disponible | 88,41 % | no disponible |
| Total 3.123 tareas publicas | 3.123 | no disponible | 84,12 % | no disponible |
| Live Pi 1.8.0 SWE multi-archivo (8 repos) | 8 | no disponible | 100 % pass rate | no disponible |

Métricas adicionales declaradas: desplazamiento de pesos del 78,92 % de elementos en la fusión BF16 (310 tensores) y relación señal-ruido KL de 10,76 (Q8_0 frente a IQ4_XS a 8.192 posiciones).

## Requisitos de hardware
- El adaptador LoRA aislado ocupa 1,8 GB en disco y requiere cargar el modelo base Qwen4-35B-A3B completo para inferencia.
- Para el modelo fusionado en GGUF de 4 bits (UD-IQ4_XS), se estima un consumo de VRAM en el rango de 18 a 22 GB, dependiendo de la longitud de contexto y del tamaño de la caché KV; no se proporciona una cifra oficial en la información disponible.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para la variante de 4 bits. Para Q8_0 se necesita aproximadamente el doble de VRAM.
- Cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090) en cuantizaciones de 4 bits; en 16 GB solo con cuantizaciones más agresivas (UD-IQ3_XXS) y contexto reducido.
- Opciones de despliegue: llama.cpp (versión b13043 usada en la evaluación), Ollama, vLLM y TGI para la variante safetensors con el adaptador PEFT cargado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-LoRA | 42,33 M entrenables (adaptador) | no disponible | LoRA de agente de código sobre MoE | apache-2.0 | Hugging Face, GGUFs fusionados |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | MoE generalista | no disponible | Hugging Face |
| Adaptadores de agente sobre MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias
- Todos los resultados de benchmarks están marcados como `verified: false`; proceden del autor y no han sido replicados de forma independiente.
- El modelo está entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- La licencia apache-2.0 del adaptador no exime de comprobar la licencia del modelo base Qwen/Qwen4-35B-A3B, que puede imponer condiciones adicionales para uso comercial.
- La cifra de parámetros del safetensors (22.179.840) no coincide con los 42,33 M entrenables declarados en la model card; conviene verificar la configuración real antes de reentrenar o fusionar.
- El adaptador está especializado en comportamiento de agente; puede degradar el rendimiento en tareas generales de conversación o conocimiento enciclopédico respecto al modelo base.
- Riesgo de alucinación en la selección de herramientas y en la generación de parches de código; se recomienda validación determinista y sandboxing en producción.
- El modo "thinking med" y la integración con Pi 1.8.0 son específicos del flujo del autor; no hay garantía de que se reproduzcan con otros orquestadores.
- La fusión en GGUF de 4 bits preserva los 310 tensores ajustados en Q8_0, pero el resto de pesos sufre la pérdida habitual de la cuantización; el comportamiento puede diferir del adaptador en BF16.
- No se documentan sesgos específicos ni evaluaciones de seguridad más allá de las 762 tareas de guardarraíles citadas.

## Enlaces
- Repositorio del adaptador: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- GGUFs fusionados: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF
- Evidencia de verificación: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA/tree/main/verification
- Artículo técnico del autor: https://jamesarslan.com/qwen4-pi-agent
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
