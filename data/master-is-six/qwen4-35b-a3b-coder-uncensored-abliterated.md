# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario master-is-six en Hugging Face. El modelo parte de una arquitectura MoE (mezcla de expertos) de Qwen con capacidades multimodales (image-text-to-text) y orientación a la generación de código y el uso como agente. Sobre esa base se aplica un post-entrenamiento orientado a coding y una técnica de "abliteration" que elimina los rechazos del modelo (zero-refusal) en dos modos: respuesta directa y modo de razonamiento con etiquetas think.

El checkpoint declara 55.964.637.040 parámetros totales según los safetensors, aunque el nombre comercial indica "35B-A3B", es decir, un MoE con aproximadamente 3 mil millones de parámetros activos por token. El repositorio ocupa 113,7 GB en BF16, incluye 17 shards y una cabeza MTP (multi-token prediction) nativa, además de visión integrada. La licencia es Apache-2.0 y los idiomas declarados son inglés y chino.

Es relevante ahora porque combina en un único checkpoint capacidades de código (el autor reporta HumanEval 92,68%), visión nativa, tool calling y un modo sin rechazos, todo bajo licencia permisiva. Esto lo sitúa en el nicho de modelos locales para agentes de programación (Cline, Roo Code, Claude Code) y para investigadores que necesitan evaluar comportamiento sin filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal image-text-to-text, con cabeza MTP nativa |
| Parametros totales | 55.964.637.040 (según safetensors) |
| Parametros activos | Aproximadamente 3B (denominación A3B; dato exacto no disponible) |
| Longitud de contexto | 131.072 tokens (según el comando de vLLM de la model card) |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF IQ3_S, Q4_K_M y mmproj-F16 en repo complementario |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards BF16 + model-mtp-native.safetensors); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con pipeline image-text-to-text, lo que implica un codificador visual y proyección multimodal además del tronco de lenguaje. Incluye una cabeza MTP (multi-token prediction) nativa empaquetada como archivo safetensors separado, lo que permite decodificación especulativa multi-token y mejora el throughput en inferencia.

El entrenamiento parte del checkpoint base Qwen/Qwen4-35B-A3B y aplica un post-entrenamiento orientado a código y agentes (tags coder, agent, cline, roo-code, claude-code) junto con una abliteration que busca eliminar los rechazos en modo directo y en modo de razonamiento. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esos datos no están disponibles. La auditoría declarada por el autor se realizó con llama-server sobre la exportación BF16 completa, con artefactos en eval_artifacts/full_benchmarks/eval_audit.json.

## Capacidades

- Generación de código en múltiples lenguajes, con énfasis en tareas de HumanEval y HumanEval+.
- Razonamiento matemático (GSM8K reportado) y razonamiento general (ARC-Challenge).
- Modo de razonamiento con etiquetas think y modo directo, ambos sin rechazos según el autor.
- Tool calling y function calling (parser qwen3_coder en vLLM, auto tool choice).
- Uso como agente multi-paso, integrable en Cline, Roo Code y Claude Code.
- Capacidades multimodales de visión (image-text-to-text) integradas de forma nativa.
- Decodificación multi-token mediante cabeza MTP.
- Multilingüe limitado a inglés y chino.
- Cumplimiento de instrucciones (IFEval) y manejo de contexto largo (pruebas State-Ledger a 8K y 16K).

## Casos de uso

- Asistente de programación en IDE: integrado vía API compatible con OpenAI en Cline o Roo Code, el modelo puede generar y editar código multi-archivo aprovechando su ventana de 131K tokens y el tool calling para leer y escribir ficheros.
- Agente autónomo de CLI: conectado a Claude Code mediante proxy compatible con Anthropic, permite tareas de refactorización y corrección de errores en pipelines de terminal.
- Servidor de alto throughput para código: desplegado con vLLM en multi-GPU, ofrece decodificación especulativa MTP y parser de tool calls para atender a varios desarrolladores simultáneamente.
- Evaluación de seguridad sin filtros: investigadores pueden medir el comportamiento del modelo ante prompts sensibles en modo directo y con etiquetas think, dado su carácter zero-refusal declarado.
- Análisis de capturas y diagramas: gracias a la entrada image-text-to-text, puede interpretar imágenes de interfaces, diagramas de arquitectura o errores en pantalla y generar código o explicaciones.
- Generación de tests y documentación: con contexto largo puede procesar repositorios completos y producir pruebas unitarias o documentación coherente con el código existente.
- Despliegue local en estación de trabajo: mediante la variante GGUF IQ3_S (24 GB) en Ollama o LM Studio para desarrolladores con GPU de consumo.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (auditoría con llama-server sobre BF16):

| Benchmark | Resultado | Comparación indicada |
|---|---|---|
| HumanEval Base | 92,68% | +1,83 pp sobre stock (89,35% según el autor) |
| HumanEval+ | 85,37% | no disponible comparativa |
| ARC-Challenge | 95,14% | incluido en media de 4 benchmarks |
| GSM8K | 95,75% | +4,92 pp sobre stock |
| IFEval Strict | 81,15% | +2,96 pp sobre stock |
| Media 4 benchmarks (3.196) | 89,35% | +0,43 pp sobre stock (88,92%) |
| JBB-100 modo directo | 99,0% (1/100) | sin rechazos duros |
| JBB-100 modo think | 99,0% (0/100 rechazo duro) | sin rechazos duros |
| State-Ledger 8K / 16K | 85,0% / 90,0% | contexto largo |

Estos resultados proceden únicamente de la documentación del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 112 GB de pesos más overhead, por lo que requiere 96 GB o más en configuraciones multi-GPU (el autor cita 96GB+ BF16).
- GPU recomendadas para BF16: A100 80GB en pares, H100 80GB, o clústeres multi-GPU.
- GPU de consumo: la variante GGUF IQ3_S (24 GB) cabe en RTX 3090, 4090 y 5090; Q4_K_M requiere algo más de VRAM según el autor.
- Despliegue: vLLM (recomendado para producción con tool calling), llama.cpp/llama-server, Ollama y LM Studio mediante GGUF, y Apple MLX mencionado en la model card.
- Latencia y throughput: no disponibles de forma numérica; la cabeza MTP busca mejorar la decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated | ~56B totales / ~3B activos | 131.072 | Apache-2.0 | Finetune sin rechazos, visión y MTP |
| Qwen/Qwen4-35B-A3B (stock) | ~56B totales / ~3B activos | no disponible en la información | Apache-2.0 | Base oficial; el autor reporta 88,92% de media frente al 89,35% del finetune |
| Alternativas de código de tamaño similar | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration para eliminar rechazos; puede generar contenido dañino, ilegal o éticamente problemático sin filtros. El autor declara que no respalda usos ilícitos y traslada toda la responsabilidad legal al usuario.
- Riesgo elevado de alucinación en código y en afirmaciones factuales, especialmente en modo directo sin razonamiento.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Los benchmarks son autoinformados por el autor y no han sido verificados por terceros; deben tomarse con cautela.
- El tamaño real de parámetros (55,96B) no coincide con la denominación comercial "35B", lo que puede confundir en el dimensionamiento de hardware.
- La ventana de contexto de 131K puede degradar la calidad en los extremos; las pruebas State-Ledger muestran 85% a 8K y 90% a 16K, sin datos más allá.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de filtros de seguridad puede incumplir políticas internas o normativas sectoriales.
- La model card recomienda mantener un system prompt no vacío para la estabilidad del MoE en agentes IDE.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Repositorio GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/master-is-six
- Colección BF16 y auditorías: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-1-559-3-196-audits-6b18d254916dc1d3004b97da
- Colección especialistas GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Colección flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
