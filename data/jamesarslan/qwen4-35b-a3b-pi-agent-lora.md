# jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA

## Resumen

Qwen4-35B-A3B-Pi-Agent-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario jamesarslan sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer con arquitectura MoE (mixture of experts) que combina atencion completa con bloques de atencion lineal Gated-DeltaNet. El adaptador esta disenado especificamente para el harness de agente de codigo `pi` en su version 1.5.2, con el objetivo de mejorar el rendimiento en ingenieria de software agéntica, tool calling y function calling multi-turno sin degradar las capacidades generales de codigo y matematicas del modelo base.

El modelo resuelve el problema de adaptar un LLM generalista a un harness concreto de agente de codigo (pi 1.5.2) manteniendo la estabilidad en tareas generales. Se distribuye en dos variantes complementarias: una "Flagship" orientada a maximizar la tasa de resolucion en tareas SWE y otra "KL-DPOP" orientada a eficiencia de tokens y reduccion de errores en el uso de herramientas. Ambas se ofrecen como pesos PEFT nativos y como LoRA GGUF fusionados de 44,4 MB en F16, lo que permite su carga en caliente sobre cualquier GGUF de Qwen4 en llama.cpp.

La relevancia actual del adaptador radica en que demuestra un flujo de trabajo completo de especializacion de un MoE de gran tamano (35B totales, 3B activos) para agentes de codigo, con evaluacion sobre 534 problemas en dos harnesses independientes y con tecnicas de alineacion como KL-DPO y DPO. El repositorio tiene un tamano de 1,4 GB y el adaptador declara 22.179.840 parametros entrenables en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con atencion hibrida: 10 bloques de atencion completa y 30 bloques Gated-DeltaNet de atencion lineal |
| Parametros totales | 22.179.840 (parametros del adaptador LoRA en safetensors); el modelo base Qwen4-35B-A3B declara 35B totales |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA en F16 (GGUF fusionado de 44,4 MB); el modelo base se distribuye en GGUF UD-Q4_K_XL y otras cuantizaciones en el repo complementario |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA fusionado F16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE que combina 10 bloques de atencion completa con 30 bloques de atencion lineal Gated-DeltaNet (con proyeccion fusionada `in_proj_qkvz` en GGUF), 40 MLPs de expertos compartidos, 256 expertos MoE enrutados y una tabla Engram de 20B (`per_layer_token_embd`). El adaptador LoRA usa rango r=16 y alpha=16, y se distribuye en dos variantes entrenadas de forma independiente: la Flagship (v2-frontier) y la KL-DPOP (v6-kl-dpo-ckpt15).

El entrenamiento emplea tecnicas de alineacion KL-DPO y DPO sobre el harness pi 1.5.2, con el objetivo de mejorar el uso de herramientas y el razonamiento multi-paso sin provocar olvido catastrofico. Una innovacion tecnica destacable es la fusion block-diagonal de las matrices LoRA en tensores `attn_qkv_gate.weight.lora_{a,b}` exactos, necesaria porque el conversor estandar `convert_lora_to_gguf.py` genera matrices separadas `in_proj_qkv` e `in_proj_z` que no se acoplan al tensor fusionado `attn_qkv_gate` de GGUF. Esto permite la carga en caliente sobre llama.cpp b12977 / b12992+ sin desajustes de claves. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento general sobre el modelo base Qwen4-35B-A3B.
- Ingenieria de software agéntica: resolucion de tareas SWE en Python, Rust, TypeScript, Java 17, AWS/Terraform y Git dentro del harness pi 1.5.2.
- Tool calling y function calling con esquemas estrictos de herramientas, incluyendo batching de multi-edicion y rechazo de irrelevancia.
- Razonamiento multi-turno con seguimiento de estado, esquemas anidados y casos limite de rechazo (BFCL-Pi15-Hard).
- Codigo: generacion y reparacion de codigo evaluada en HumanEval y MBPP-Sanitized.
- Matematicas: resolucion de problemas evaluada en GSM8K y MATH-500.
- Capacidades multilingues limitadas al ingles segun la model card.
- Dos modos de comportamiento segun variante: Flagship para maxima tasa de resolucion y KL-DPOP para eficiencia de tokens y reduccion de errores de herramienta.

## Casos de uso

- Agente de codigo autonomo en repositorios: el adaptador Flagship permite ejecutar el harness pi 1.5.2 sobre repositorios sandbox con suites de test ocultas, resolviendo tareas de multiples ficheros en Python, Rust, TypeScript, Java 17, AWS/Terraform y Git. Es adecuado porque fue entrenado y evaluado especificamente en ese harness.
- Depuracion multi-fichero: el modelo mantiene estado entre turnos y aplica ediciones por lotes, lo que lo hace util para localizar y corregir errores que afectan a varios ficheros de un proyecto.
- Integracion en pipelines de CI/CD: mediante tool calling y function calling puede invocarse desde un orquestador que exponga herramientas de compilacion, test y control de versiones, aprovechando el batching de multi-edicion.
- Asistente de refactorizacion con Terraform y AWS: el entrenamiento cubre infraestructura como codigo, por lo que puede generar y modificar configuraciones de Terraform y recursos AWS dentro de un flujo agéntico.
- Automatizacion de tareas de Git: el adaptador puede gestionar operaciones de control de versiones como parte de un agente que crea ramas, aplica cambios y prepara commits, gracias al soporte de tool calling.
- Razonamiento matematico asistido: la variante KL-DPOP conserva el rendimiento en GSM8K (99,0%) y MATH-500 (84,0%), lo que la hace adecuada para tareas de calculo y verificacion dentro de flujos agénticos.
- Despliegue en entornos con VRAM limitada: el LoRA GGUF de 44,4 MB en F16 se carga en caliente sobre GGUF del modelo base en llama.cpp, LM Studio u Ollama, permitiendo especializar el modelo sin duplicar los pesos completos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), sobre `unsloth/Qwen4-35B-A3B-GGUF` UD-Q4_K_XL y llama.cpp b12992:

| Modelo | Pi 1.5.2 SWE (20) | BFCL-Pi15 (30) | BFCL-Hard (20) | All Tools (50) | HumanEval (164) | MBPP (100) | GSM8K (100) | MATH-500 (100) | 514 publicos | 534 total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen4-35B-A3B | 95,0% (19/20) | 86,7% (26/30) | 75,0% (15/20) | 82,0% (41/50) | 92,1% (151/164) | 93,0% | 99,0% | 84,0% | 91,05% (468/514) | 91,20% (487/534) |
| Flagship LoRA (v2-frontier) | 100,0% (20/20) | no disponible | 90,0% (+15,0%) | 90,0% | 92,1% (+0,0%) | 92,0% | 98,0% | 83,0% | no disponible | no disponible |
| KL-DPOP LoRA (v6-kl-dpo-ckpt15) | no disponible | 93,3% (28/30, 187 tokens) | no disponible | 90,0% | no disponible | no disponible | 99,0% | 84,0% (+0,0%) | no disponible | no disponible |

Metricas adicionales declaradas en el model-index: Pass Rate 100 en Pi 1.5.2 SWE, 90 en BFCL-Pi15 Tool Schema + Irrelevance, 90 en BFCL-Pi15-Hard Multi-Turn, 90 en Combined Agentic Tools, 92,1 pass@1 en HumanEval, 92 pass@1 en MBPP-Sanitized, 98 en GSM8K y 83 en MATH-500. La variante Flagship declara ademas 489/534 en el total agregado, frente a 487/534 del modelo base. La variante KL-DPOP declara una media de 9,67 herramientas por tarea en Pi y 8/8 en tareas Deep, con 5 veces menos errores de herramienta.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 44,4 MB en F16 (GGUF fusionado) o un repo de 1,4 GB con pesos PEFT; el coste real de VRAM lo determina el modelo base Qwen4-35B-A3B.
- El modelo base se distribuye en GGUF UD-Q4_K_XL y otras cuantizaciones en el repo complementario `jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF`, orientado a entornos de 16 GB a 64 GB de VRAM/RAM.
- GPU recomendadas: no disponible de forma explicita; por el rango de VRAM declarado, el modelo base en Q4 puede ejecutarse en GPUs consumer de gama alta con 24 GB o mas (por ejemplo RTX 4090) y en GPUs de datacenter como A100 o H100 para cuantizaciones mayores.
- Cabe en GPU consumer con 16 GB o mas segun la guia de VRAM del repo complementario, dependiendo de la cuantizacion elegida.
- Opciones de despliegue: llama.cpp (b12977 / b12992+), LM Studio, Ollama, y pesos PEFT para frameworks compatibles con PEFT.
- Latencia y throughput: no disponible. La variante KL-DPOP declara un uso de 187 tokens en BFCL-Pi15 y una media de 9,67 herramientas por tarea en Pi, lo que indica un perfil de eficiencia de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-LoRA (Flagship) | 35B totales / 3B activos (base) + LoRA r=16 | no disponible | Agente de codigo pi 1.5.2, SWE y tool calling | apache-2.0 | Hugging Face, PEFT y GGUF LoRA |
| Qwen4-35B-A3B-Pi-Agent-LoRA (KL-DPOP) | 35B totales / 3B activos (base) + LoRA r=16 | no disponible | Eficiencia de tokens y reduccion de errores de herramienta | apache-2.0 | Hugging Face, PEFT y GGUF LoRA |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Modelo generalista MoE | apache-2.0 | Hugging Face y GGUF |
| Qwen4-35B-A3B-Pi-Agent-GGUF (repo complementario) | 35B totales / 3B activos | no disponible | GGUFs fusionados multi-cuantizacion sin LoRA en runtime | apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros desarrolladores de la misma categoria.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; no deben tratarse como mediciones independientes.
- El adaptador esta especializado en el harness pi 1.5.2; su rendimiento fuera de ese harness o con otros esquemas de herramientas no esta documentado.
- El soporte de idiomas declarado es unicamente ingles, lo que limita su uso en castellano u otros idiomas.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en el adaptador.
- No se detallan sesgos conocidos en la model card.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegarlo en produccion.
- El adaptador requiere la fusion block-diagonal especifica para GGUF; usar el conversor estandar puede provocar desajustes de claves al cargar el LoRA.
- Las metricas de la variante KL-DPOP y la Flagship no cubren exactamente el mismo conjunto de pruebas, por lo que no son directamente comparables entre si en todas las filas.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo complementario de GGUFs fusionados: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF
- GGUFs del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
