# cserb/Qwen3-4B-Instruct-2507-Mixed-3-4bit

## Resumen

Qwen3-4B-Instruct-2507-Mixed-3-4bit es una conversion cuantizada del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario cserb en Hugging Face. Se trata de una cuantizacion mixta de 3 y 4 bits (3,857 bits por peso, con group_size=64) realizada mediante Distilled Weight Quantization (DWQ) y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base pertenece a la familia Qwen3 de Alibaba, con 4.000 millones de parametros y disenado para generacion de texto conversacional.

La relevancia de esta variante radica en que reduce el peso del modelo a un repositorio de 2,0 GB, lo que permite ejecutar un modelo de 4B en equipos con memoria unificada limitada (Mac con Apple Silicon) manteniendo una asignacion de precision selectiva: las capas mas sensibles (embeddings, atencion y capas de proyeccion down en los extremos de la red) se mantienen en 4 bits, mientras que las proyecciones feed-forward del MLP se cuantizan a 3 bits con calibracion DWQ.

Es una ficha de un modelo derivado de terceros, no oficial de Qwen, orientada a despliegue local en macOS con la libreria MLX. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (modelo base); cuantizacion mixta de 3,857 bits por peso |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Mixta 3/4 bits (group_size=64); 4 bits en embed_tokens, lm_head, 36 bloques self_attn y capas down_proj 0, 1, 34, 35; 3 bits DWQ en gate_proj, up_proj y down_proj interiores del MLP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 36 capas (se infiere por la mencion de 36 bloques self_attn en la model card) con 4.000 millones de parametros. Esta variante no reentrena el modelo: aplica una cuantizacion post-entrenamiento mixta mediante DWQ (Distilled Weight Quantization), una tecnica que calibra los pesos cuantizados para minimizar la perdida de calidad respecto al modelo original. La asignacion de precision es selectiva: se preserva mayor precision (4 bits) en las capas de mayor impacto (embeddings, atencion y proyecciones down de las capas de borde) y se comprime mas (3 bits) el cuerpo de las proyecciones feed-forward del MLP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base empleo RLHF o DPO. La cuantizacion se realizo con group_size=64 y un promedio de 3,857 bits por peso, lo que explica el tamano de 2,0 GB del repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas exactos no disponibles en la informacion).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Instruct.
- Generacion de codigo y matematicas (capacidades propias de la familia Qwen3, no verificadas en esta variante).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ejecucion en Apple Silicon mediante MLX, con memoria unificada compartida entre CPU y GPU.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionarse en un Mac con Apple Silicon (por ejemplo, M1/M2/M3 con 8-16 GB de memoria unificada) gracias a su tamano de 2,0 GB en formato MLX, ofreciendo respuestas en tiempo real sin conexion a la nube.
- Prototipado rapido de aplicaciones de texto generativo: desarrolladores que trabajan en macOS pueden integrar el modelo con la libreria MLX para iterar sobre prompts y flujos conversacionales sin depender de infraestructura GPU externa.
- Generacion de codigo en entornos de desarrollo local: el modelo base Qwen3-4B-Instruct-2507 esta orientado a tareas de codigo; esta variante permite ejecutarlo en portatiles Apple para autocompletado o explicacion de fragmentos de codigo.
- Educacion y experimentacion con cuantizacion: util como caso de estudio de cuantizacion mixta DWQ, permitiendo a investigadores comparar la calidad de esta variante frente al modelo base en tareas controladas.
- Procesamiento de texto en el borde (edge computing): despliegue en dispositivos Apple sin acceso a red, por ejemplo para resumen o clasificacion de documentos confidenciales que no deben salir del dispositivo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la degradacion de calidad de una cuantizacion 3/4 bits frente a alternativas de 4 bits o 8 bits en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2,0 GB para los pesos cuantizados, mas overhead de contexto y activaciones (estimacion orientativa; no verificada en la informacion).
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en consumer GPU: si, en Mac con Apple Silicon; no aplica a GPU dedicadas NVIDIA/AMD en este formato.
- Opciones de despliegue: libreria MLX (mlx-lm) en macOS; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Mixed-3-4bit (este) | 4B (cuantizado 3,857 bits/peso) | no disponible | Apache-2.0 | safetensors MLX | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Apache-2.0 | safetensors | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 4B | no disponible | Apache-2.0 | GGUF / safetensors | Hugging Face (no verificado en esta busqueda) |

El modelo base Qwen/Qwen3-4B-Instruct-2507 es la referencia directa; esta variante sacrifica precision (3/4 bits) a cambio de un tamano de 2,0 GB y compatibilidad con Apple Silicon via MLX. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits en las proyecciones MLP puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Riesgo de alucinacion inherente a modelos de 4B, potencialmente acentuado por la cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; heredados del modelo base.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3-4B-Instruct-2507.
- Es un modelo derivado de terceros (autor cserb), no oficial de Qwen; no cuenta con descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que reduce la evidencia de validacion comunitaria.
- Solo es ejecutable en Apple Silicon con MLX; no es directamente compatible con stacks de inferencia GPU estandar como vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/cserb/Qwen3-4B-Instruct-2507-Mixed-3-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
