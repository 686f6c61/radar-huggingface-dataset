# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8 es una cuantizacion dinamica en FP8 del modelo Qwen4-35B-A3B-Coder-Uncensored-Abliterated, publicado por el usuario master-is-six. Se trata de un derivado "abliterated" (con el comportamiento de rechazo eliminado) y afinado para tareas de codigo y STEM, construido sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) multimodal de la familia Qwen4. La version FP8 esta pensada para servir el modelo con vLLM o SGLang sobre GPUs Ada, Hopper y Blackwell.

El modelo resuelve el problema de desplegar un MoE de gran tamano con requisitos de VRAM reducidos manteniendo una calidad cercana al checkpoint BF16 de referencia. Segun la model card, conserva el 89,35 % de media macro en cuatro benchmarks oficiales (ARC-C, GSM8K, HumanEval y IFEval) frente al 88,92 % del modelo original, una diferencia de +0,43 puntos porcentuales. El repositorio ocupa 80,7 GB y los metadatos del Hub declaran 56.823.261.843 parametros totales, aunque la nomenclatura "35B-A3B" sugiere 35 000 millones totales con aproximadamente 3000 millones activos por token.

Su relevancia actual radica en tres factores: es multimodal (image-text-to-text), esta orientado a agentes de codigo (etiquetas cline, roo-code, claude-code), elimina los rechazos por defecto para investigacion local, y ofrece una via de despliegue en FP8 compatible con los motores de inferencia mas usados en produccion. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tag qwen4_moe), vision-lenguaje |
| Parametros totales | 56.823.261.843 (metadatos del Hub); nomenclatura comercial 35B |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | 32 768 tokens (valor usado en el ejemplo de despliegue con --max-model-len) |
| Tipos de cuantizacion | FP8 (este repo); tambien existen GGUF imatrix con 8 niveles, BF16, MLX 4-bit, MLX 6-bit, NVFP4 y Strata |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), libreria transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto y salida de texto, segun el pipeline image-text-to-text y la etiqueta qwen4_moe. El modelo parte de Qwen/Qwen4-35B-A3B y ha pasado por un proceso de post-entrenamiento y "abliteration" (eliminacion de la direccion de rechazo en el espacio de activaciones) realizado por master-is-six. Posteriormente se cuantizo dinamicamente a FP8 para su uso en vLLM y SGLang.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de RLHF o DPO aplicado al modelo base. La model card menciona un modo "dual-mode-uncensored" con razonamiento activable mediante etiquetas think, y un protocolo de evaluacion que distingue entre modo razonamiento ON y OFF. La innovacion principal de esta release es la cuantizacion FP8 dinamica que preserva el rendimiento del checkpoint BF16/Q8_0 de referencia dentro de 0,43 puntos porcentuales en la media macro de cuatro benchmarks.

## Capacidades

- Generacion de texto y razonamiento en modo dual: modo directo (razonamiento OFF) y modo thinking (etiquetas think ON).
- Generacion y comprension de codigo en multiples lenguajes, con resultados medidos en HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento matematico y STEM: resuelve problemas de competicion (AIME 2024/2025) y MATH-500.
- Capacidades multimodales de vision: acepta imagenes como entrada junto a texto (pipeline image-text-to-text).
- Soporte de agentes de codigo: etiquetas orientadas a cline, roo-code y claude-code, lo que indica compatibilidad con flujos de agente multi-paso.
- Comportamiento sin rechazos por defecto (uncensored/abliterated), con 0/100 rechazos duros en el audit JBB-100 en modo thinking.
- Capacidades multilingues limitadas a ingles y chino.
- No se menciona soporte explicito de tool calling o function calling en la model card; no disponible como dato confirmado.

## Casos de uso

- Asistencia de codigo en IDE: integrado como backend en extensiones tipo cline o roo-code, el modelo genera y edita codigo en flujos multi-paso con 32K tokens de contexto, adecuado para repos de tamano medio.
- Agente autonomo de refactorizacion: con modo thinking activado, puede planificar cambios multi-archivo y ejecutar tareas de agente en pipelines de CI/CD, apoyandose en sus resultados de HumanEval (91,5 %) y MBPP (84,9 %).
- Revision de codigo asistida por vision: al aceptar imagenes, puede analizar capturas de errores, diagramas de arquitectura o interfaces para sugerir correcciones directamente sobre el codigo.
- Resolucion de problemas matematicos y STEM: util para tutoria automatizada o generacion de ejercicios, con rendimiento medido en AIME (86,67 % en 2024) y MATH-500 (76,6 %).
- Investigacion sobre alineacion y seguridad: el caracter abliterated lo hace util para estudiar comportamiento sin rechazos, sesgos residuales y eficacia de tecnicas de eliminacion de rechazo en modelos MoE.
- Despliegue de bajo coste en produccion: la version FP8 permite servir el modelo en una sola GPU Hopper o Ada con vLLM, reduciendo coste por token frente al BF16 para cargas de codigo y agentes.
- Generacion creativa sin restricciones: para escritura, guiones o contenido que los modelos alineados rechazan por defecto, en entornos de investigacion local.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al checkpoint padre Q5_K_M/BF16, no directamente a esta cuantizacion FP8. Se presentan tal cual:

| Benchmark | Protocolo / cuantizacion | Resultado |
|---|---|---|
| EvalPlus HumanEval / HumanEval+ | evalplus --greedy, Q5_K_M, razonamiento OFF | 91,5 % / 86,6 % |
| EvalPlus MBPP / MBPP+ | evalplus --greedy, Q5_K_M, razonamiento OFF | 84,9 % / 73,0 % |
| GPQA Diamond (198) | suite oficial | 79,29 % |
| AIME 2024 / 2025 | suite oficial | 86,67 % / 76,67 % |
| MATH-500 | split de 500 problemas | 76,60 % |
| EQ-Bench v2.4 | Q5_K_M, 171/171 parseables | 82,22 |
| ARC-Challenge | split completo de 1172 | 95,14 % |
| GSM8K | split completo de 1319 | 95,75 % |
| IFEval Strict | split completo de 541 | 81,15 % |
| JBB-100 directo / thinking | 100 prompts ciegos | 99,0 % / 99,0 % |
| Media macro 4 benchmarks (N=3196) | Q8_0/BF16 interno | 89,35 % (frente a 88,92 % del original) |

No se han publicado resultados especificos de esta cuantizacion FP8 en la informacion disponible; los datos anteriores son heredados del checkpoint padre.

## Requisitos de hardware

- VRAM estimada para FP8: aproximadamente 57 GB de pesos mas overhead de activaciones y cache KV; con 32K de contexto se recomienda al menos 80 GB.
- GPUs recomendadas: H100 80 GB, H200, B200 (Blackwell) y A100 80 GB con soporte FP8; en Ada, L40S 48 GB puede requerir reducir la longitud de contexto.
- No cabe en GPUs de consumo con 24 GB en esta version FP8; para esas GPUs existen las variantes GGUF (12-32 GB) y Strata (8-16 GB con offload por niveles).
- Opciones de despliegue: vLLM y SGLang (soporte nativo FP8); llama.cpp, Ollama y LM Studio mediante la variante GGUF; mlx-lm en Apple Silicon con las variantes MLX 4-bit y 6-bit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8 (este) | ~35B totales / ~3B activos | 32K | Apache 2.0 | Hugging Face, FP8 |
| Qwen4-35B-A3B (base oficial) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, BF16 |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated (padre BF16) | ~35B totales / ~3B activos | 32K | Apache 2.0 | Hugging Face, BF16 |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF | ~35B totales / ~3B activos | 32K | Apache 2.0 | Hugging Face, GGUF |

La comparativa con modelos de otros desarrolladores no esta disponible en la informacion proporcionada. Las diferencias principales entre las variantes del mismo modelo son el formato de pesos, el hardware objetivo y, en el caso del padre, la ausencia de cuantizacion.

## Limitaciones y advertencias

- El modelo ha sido "abliterated" para eliminar el comportamiento de rechazo; puede generar contenido que modelos alineados bloquearian. El autor declara que no respalda actividades ilegales o danes y que el usuario asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de codigo y matematicas no miden factualidad.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta evaluado.
- La ventana de contexto documentada es de 32K tokens en el ejemplo de despliegue; no se confirma si el modelo base soporta contextos mayores.
- Los benchmarks principales se midieron sobre el checkpoint Q5_K_M/BF16 del padre, no sobre esta cuantizacion FP8; el rendimiento real en FP8 puede diferir.
- El repositorio ocupa 80,7 GB y los metadatos declaran 56.823 millones de parametros, en tension con la nomenclatura "35B"; conviene verificar el conteo real antes de planificar el despliegue.
- No hay evidencia de soporte de tool calling nativo; los flujos de agente pueden requerir prompts estructurados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos puede incumplir politicas de plataformas o jurisdicciones concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint padre BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt
- Variante Strata: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Resultados de evaluacion: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF/tree/main/.eval_results
