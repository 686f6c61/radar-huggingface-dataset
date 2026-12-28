# Ghost776/Qwen4-35B-A3B-Compact-Coder-192E

## Resumen

Qwen4-35B-A3B-Compact-Coder-192E es una derivada podada y comprimida en GGUF del modelo Qwen4-35B-A3B (arquitectura MoE de 35B parámetros con 3B activos), publicada por el usuario Ghost776 en Hugging Face. El modelo conserva 192 de los 256 expertos enrutados por capa (un recorte del 25 %) en los 41 bloques, incluido el bloque de borrador MTP, y mantiene el enrutado original de 8 expertos activos por token.

El objetivo es reducir el peso en disco y los requisitos de memoria manteniendo el rendimiento en código y comportamiento agéntico, sacrificando calidad en otros dominios como prosa, conversación no inglesa y traducción. Se construye a partir del build UD-Q4_K_S de Unsloth mediante corte estructural byte a byte de los expertos, sin reentrenamiento ni recuantización, y reutilizando las estadísticas de saliencia REAP publicadas para el modelo base.

Es relevante porque muestra una técnica práctica de poda de expertos aplicada a un MoE de código abierto con licencia Apache-2.0, con lista de expertos conservados publicada y verificable, lo que facilita la reproducibilidad y la evaluación frente a releases REAP más agresivos (50 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 40 capas principales × 256 expertos enrutados + 1 bloque MTP, 8 expertos activos por token |
| Parametros totales | 48.116.926.336 (metadatos del Hub, modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nombre Qwen4-35B-A3B; 8 expertos activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_S (tabla Engram en IQ4_NL) |
| Idiomas soportados | No disponible (el autor advierte de degradación en chat no inglés y traducción) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards: 17,66 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE del tipo Qwen4-35B-A3B: 40 capas principales con 256 expertos enrutados y 8 activos por token, más un bloque de borrador MTP (multi-token prediction) en la capa 40. Cada capa conserva 192 expertos enrutados tras la poda (25 % de recorte), y las filas del router (`ffn_gate_inp.weight`) se recortan en paralelo para reflejar el nuevo recuento. El modelo base no se reentrena: los pesos conservados son idénticos byte a byte a los del build `UD-Q4_K_S` de Unsloth.

La metodología de conservación usa las estadísticas de saliencia REAP publicadas por brijksharma, que combinan peso de enrutado y norma L2 de la salida del experto, acumuladas sobre 24.576 muestras deduplicadas de código y agentes SWE sobre `Qwen/Qwen4-35B-A3B-FP8`. En las capas 0–39 se conservan los top-176 expertos por puntuación REAP de código más un suelo de 16 expertos por capa seleccionados con la métrica `general_anchor`, garantizando representatividad general. En la capa 40 (MTP) se usan los top-192 expertos según la norma L2 de las filas del router. La tabla Engram de n-gramas (`per_layer_token_embd.weight`, cuantizada en IQ4_NL) se monta como shard final y se detecta automáticamente al cargar. La lista de expertos conservados está publicada en `expert-selection/keeplist.json`.

## Capacidades

- Generación de texto y código con foco específico en código y comportamiento agéntico.
- Enrutado MoE con 8 expertos activos por token, con opción de cambiar a 7 en tiempo de ejecución mediante `--override-kv qwen4exp.expert_used_count=int:7` en llama.cpp.
- Soporte de decodificación especulativa mediante el bloque MTP (capa 40), cargado solo cuando se habilita esta función.
- Tabla Engram de n-gramas integrada como shard final para memoria asociativa textual.
- Capacidades generales (razonamiento, matemáticas, multilingüismo) heredadas del base Qwen4-35B-A3B, aunque degradadas por la poda según el autor.
- Compatible con endpoints tipo OpenAI (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Asistentes de programación en local: el modelo ofrece 3B parámetros activos con ventana de pesos de ~29 GB cuantizados, adecuado para integrarse en IDE o CLI que llamen a un servidor llama.cpp bajo demanda.
- Agentes de ingeniería de software multi-paso: el recorte está sesgado a muestras de código y agentes SWE, por lo que tareas de edición de repositorios y resolución de issues se benefician de la capacidad conservada.
- Generación de parches y revisión de código en pipelines de CI: el comportamiento agéntico conservado y el formato GGUF permiten desplegar en entornos sin GPU de datacenter.
- Autocompletado y chat técnico en estaciones de trabajo: con ~29 GB en disco y cuantización Q4_K_S, es viable en GPUs de consumo de 24 GB con offload parcial.
- Generación de documentación técnica y explicaciones de código: aunque la poda degrada prosa general, los textos técnicos cortos y explicaciones de片段 de código son un uso razonable.
- Descarga y evaluación comparativa de técnicas de poda MoE: el keeplist público y los shards permiten reproducir y comparar contra releases REAP25 y el base sin podar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~27–30 GB para cargar los dos shards en Q4_K_S; el backbone es de 17,66 GB y la tabla Engram de 11,52 GB. Ajustando overhead, se requiere al menos 32 GB de memoria combinada GPU/RAM para carga completa.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX A6000 (48 GB), RTX 6000 Ada (48 GB). En GPUs de consumo de 24 GB (RTX 4090) es posible con offload parcial a RAM o contexto reducido.
- Cabe en consumer GPU: parcialmente en RTX 3090/4090 de 24 GB con offload; completa en GPUs profesionales de 48 GB.
- Opciones de despliegue: llama.cpp (el autor indica que se pase el primer shard y el resto se carga automáticamente), servidores compatibles con endpoints OpenAI. No se mencionan vLLM ni Ollama (el archivo es GGUF, por lo que llama.cpp es la ruta directa; Ollama podría importarlo pero no está verificado en la card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Compact-Coder-192E | ~48B totales, ~3B activos, 192/256 expertos | No disponible | Apache-2.0 | GGUF, 29,2 GB | Poda REAP del 25 % con suelo general |
| Qwen4-35B-A3B (base) | 35B-A3B | No disponible | Apache-2.0 | HF | Modelo base sin poda |
| Qwen4-35B-A3B-Coding-REAP25-GGUF (brijksharma) | Similar con poda REAP25 | No disponible | No disponible en la info | GGUF | Referencia de comparación; solapamiento 189–192 expertos por capa |
| Unsloth Qwen4-35B-A3B-GGUF (UD-Q4_K_S) | 35B-A3B, 256 expertos | No disponible | No disponible en la info | GGUF | Build de origen sin poda |

## Limitaciones y advertencias

- La poda de expertos prioriza código y agentes; el autor advierte de degradación medible en prosa, chat no inglés y traducción.
- No se incluye el proyector de visión (`mmproj`); el modelo no tiene capacidades de visión en este repo.
- Riesgo de alucinación inherente a modelos de código sin evaluación publicada específica.
- La lista de expertos conservados en las capas 0–39 combina saliencia de código con un suelo general de 16 expertos, lo que puede introducir sesgos hacia los dominios representados en las muestras de saliencia (código y SWE).
- La capa 40 (MTP) usa un criterio distinto (norma L2 del router) por falta de saliencia publicada, lo que puede afectar la calidad de la decodificación especulativa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria publicada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las restricciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/Ghost776/Qwen4-35B-A3B-Compact-Coder-192E
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Release REAP25 de referencia: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF
- Dataset de saliencia: dataset:brijksharma/Qwen4-35B-A3B-Coding-REAP-Saliency (revisión `eba1b06310bf9ef4ef4c358a4324589fb04d014a`)
