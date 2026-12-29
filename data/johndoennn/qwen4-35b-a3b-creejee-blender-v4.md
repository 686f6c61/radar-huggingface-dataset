# JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v4

## Resumen
`JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v4` es un adaptador LoRA (con pesos derivados en GGUF y safetensors) sobre una base de la familia Qwen4-35B-A3B, orientado a la generacion de codigo de Blender via la API `bpy`. Lo publica el usuario JohnDOeNNN como experimento de ajuste fino y esta etiquetado por el propio autor como *negative result*: la v4 no supera a la v2 del mismo proyecto.

El experimento v4 evalua una variante concreta: adaptar unicamente el FFN de expertos compartidos (`mlp.shared_expert.gate_proj`, `up_proj`, `down_proj`, 3x40 modulos) en lugar de las proyecciones de atencion/SSM que usaba la v2, durante 998 pasos con r=32 y alpha=64. Los resultados en Blender empeoran respecto a la v2 (44% frente a 71% en el primer paso, 0.885 frente a 0.973 en puntuacion final), por lo que el autor recomienda v2.

La relevancia es principalmente metodologica: documenta un resultado negativo reproducible sobre que capas adaptar al especializar un modelo MoE/Hibrido para una herramienta concreta. El repositorio ocupa 36,5 GB e incluye GGUF, LoRA, adaptador, logs y scripts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Base de la familia Qwen4 (MoE con expertos compartidos y proyecciones de atencion/SSM, segun la model card); ajuste mediante LoRA sobre `mlp.shared_expert.*` |
| Parametros totales | No disponible (el autor indica 35B-A3B en el nombre, sin verificar; no se infieren del recuento) |
| Parametros activos | No disponible (el nombre sugiere A3B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (imatrix, segun tags); cuantizaciones concretas no disponibles |
| Idiomas soportados | No disponibles (etiqueta conversational en metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`creejee-blender-v4.gguf`, 37,57 GB), LoRA GGUF (`lora/q4-blender-v4-lora.gguf`), adaptador (`adapter/`), safetensors (tag) |

## Arquitectura y entrenamiento
El modelo parte de una arquitectura Qwen4 de tipo MoE con expertos compartidos, tal como se deduce de las rutas de modulos adaptados (`mlp.shared_expert.gate_proj/up_proj/down_proj`, 3x40 modulos). La v4 aplica LoRA exclusivamente sobre esos modulos FFN compartidos, frente a la v2 que adaptaba proyecciones de atencion/SSM. Hiperparametros indicados: 998 pasos, rango r=32, alpha=64, condiciones de entrenamiento heredadas de v2.

No se especifica el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO. Si se publican perdidas de validacion: train val_loss 0,5145 global, desglosada en propio 0,4945, matematicas 0,4659, razonamiento 0,7203, chat 0,2771 y agentico 0,3333. Las evaluaciones se hicieron con llama.cpp b13747 en modo greedy y con el modo de razonamiento desactivado (etiquetas think desactivadas).

## Capacidades
- Generacion de codigo para Blender mediante la API `bpy`, con evaluacion especifica en tareas de creacion de escenas.
- Generacion de texto conversacional (etiqueta conversational en metadatos).
- Razonamiento matematico y resolucion de problemas, evidenciado por GSM8K.
- Conocimiento general evaluado en MMLU.
- Seguridad en ciberseguridad evaluada en SecBench EN.
- Capacidad agentica limitada y evaluada por perdidas de validacion (dominio agentico 0,3333).
- Multilingue: no disponible.
- Soporte de tool calling / function calling: no disponible de forma explicita.
- Vision o audio: no disponible.

## Casos de uso
- Generacion automatizada de scripts `bpy` para Blender: el adaptador se entrena para producir codigo que se ejecuta en Blender; util para prototipar escenas y objetos por texto.
- Asistentes de modelado procedural: integrar el modelo en un plugin o pipeline que traduzca ordenes en lenguaje natural a operaciones `bpy`, con validacion manual.
- Investigacion sobre ajuste fino de MoE: reproducir el experimento negativo (adaptar solo expertos compartidos frente a proyecciones de atencion/SSM) y usar los scripts y logs incluidos para analisis comparativo.
- Evaluacion de trade-offs de LoRA: los logs y el adaptador permiten estudiar el impacto en dominios no objetivo (caida en GSM8K de 94,01% a 89,39%).
- Benchmarking local con llama.cpp: el GGUF permite ejecutar inferencia cuantizada para medir rendimiento en dominios Blender, matematicas y seguridad.
- Base para seguir iterando con v2 recomendada: util como punto de partida para experimentos de LoRA sobre capas especificas, comparando contra v2.

## Benchmarks y rendimiento

Resultados publicados en la model card (llama.cpp b13747, greedy, thinking off):

| Benchmark | Base | v2 | v4 |
|---|---:|---:|---:|
| GSM8K test full (1319) | 94,01% | 90,83% | 89,39% |
| GSM8K test (100) | 98% | 93% | 93% |
| SecBench EN (200) | 77,5% | 82,0% | 80,5% |
| MMLU (200) | 83,5% | 85,0% | 85,0% |
| Blender r1 pass | 53% | 71% | 44% |
| Blender final pass | 80% | 89% | 76% |
| Blender final score | 0,929 | 0,973 | 0,885 |

No se publican resultados adicionales ni comparaciones con modelos externos.

## Requisitos de hardware
- VRAM estimada: no disponible de forma fiable; el GGUF publicado pesa 37,57 GB, lo que implica decenas de GB de memoria segun cuantizacion y la arquitectura base no verificada.
- GPU recomendadas: no disponibles; por el tamano del artefacto, se requeririan GPUs de gama alta (por ejemplo, A100 o H100) o configuraciones multi-GPU para una ejecucion holgada, sin datos de latencia.
- Cabe en consumer GPU: no disponible; los 37,57 GB del GGUF exceden la VRAM de GPUs domesticas habituales.
- Despliegue: llama.cpp (b13747 probado por el autor); vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Blender final score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B CreeJee + Blender v4 | No disponible (nombre 35B-A3B) | No disponible | 0,885 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B CreeJee + Blender v2 | No disponible (nombre 35B-A3B) | No disponible | 0,973 | Apache-2.0 | Hugging Face |
| Base Qwen4-35B-A3B | No disponible (nombre 35B-A3B) | No disponible | 0,929 | Apache-2.0 (heredada) | Hugging Face |

No hay mas alternativas comparables en la informacion disponible.

## Limitaciones y advertencias
- Resultado negativo declarado por el autor: v4 es peor que v2 en Blender y matematicas; recomienda v2.
- Caida frente a base en GSM8K (94,01% a 89,39%), lo que sugiere interferencia de dominio.
- No se especifica tokenizador, idiomas, contexto ni datos de entrenamiento.
- Riesgo de alucinacion en codigo `bpy`: la tasa de acierto en Blender final es del 76%, con un 44% en el primer intento.
- Sin garantias de soporte de tool calling ni de modo de razonamiento (evaluado con thinking off).
- Repositorio grande (36,5 GB) con artefactos experimentales (logs, experiments, scripts).
- Licencia Apache-2.0 permite uso comercial, pero el estado no verificado del recuento de parametros y la base subyacente deben comprobarse antes de produccion.
- Descargas y likes: 0; modelo sin validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v4
- Version recomendada: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v2
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la busqueda web.
