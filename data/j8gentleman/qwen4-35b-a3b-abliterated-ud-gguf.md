# j8gentleman/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una versión "abliterated" (sin los mecanismos de rechazo) del modelo Qwen4-35B-A3B, publicado por el usuario j8gentleman (también referenciado como SC117 en la model card). El modelo base es un Mixture-of-Experts de 35B parámetros totales con aproximadamente 3B activos por token, desarrollado originalmente por Qwen, e incluye visión, predicción multi-token (MTP) y una capa de n-gram PLE de 20,5B. Esta variante aplica una técnica de "tensor transplant" sobre 78 proyecciones de escritura del residual stream en las capas L8–L33, manteniendo el resto de tensores byte-idénticos al original.

La relevancia de esta ficha es doble: por un lado documenta un modelo GGUF listo para llama.cpp con cuantización dinámica Unsloth; por otro, ilustra las técnicas de abliteration aplicadas a arquitecturas MoE modernas con visión. El pipeline declarado es image-text-to-text, por lo que conserva capacidades multimodales.

El repo ocupa 272,4 GB y contiene los 9 niveles de cuantización ("tiers") más una LoRA de rango 2. El número de parámetros reportado en safetensors (34.531.328) no es coherente con el nombre del modelo (35B); se indica el dato tal cual figura en la información disponible, advirtiendo de la discrepancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con visión, MTP y capa PLE de n-gram |
| Parametros totales | 35B (según nombre y model card); el campo safetensors reporta 34.531.328, dato inconsistente |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | no disponible (etiqueta "long-context", sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinámica Unsloth (9 tiers); tipos GGML por capa preservados del original |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con LoRA de rango 2 incluida |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parámetros totales y ~3B activos, que incorpora visión, predicción multi-token (MTP) y una capa de n-gram PLE de 20,5B parámetros por capa. Esta variante abliterated se genera mediante un "tensor transplant" directo: se modifican exactamente 78 proyecciones de escritura del residual stream en las capas L8–L33 (26 capas × 3 escritores) a partir de pesos BF16 sin pérdida, y se recuantizan con la imatrix oficial de Unsloth a los mismos tipos GGML por capa del original. Los otros 834 de 912 tensores permanecen byte-idénticos al modelo oficial.

La model card documenta una sincronización de pesos MTP oficial de Qwen4 (commit `e45bb952`): los 9 GGUFs de Shard-1 se sincronizaron sin pérdida con la actualización MTP oficial mediante injerto in-place de `blk.40.*` (30/30 MTP coincidentes, ±0 B). Los 78 tensores abliterated de L8–L33 y los 882/882 tensores no-MTP (incluida la PLE de Shard-2 sin tocar) permanecen byte-idénticos según auditoría blake2b. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento (etiqueta "reasoning").
- Procesamiento de imagen y texto (pipeline image-text-to-text, visión integrada).
- Capacidades multilingües limitadas a inglés y chino.
- Contexto largo (etiqueta "long-context", sin longitud concreta especificada).
- Predicción multi-token (MTP) para decodificación especulativa interna.
- Modo "uncensored"/abliterated: rechazo reducido por diseño para tareas de red-teaming.
- Soporte de tool calling y function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la etiqueta "reasoning" lo sugiere.
- Capacidad de ajuste fino mediante LoRA de rango 2 incluida en el repo.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo está diseñado explícitamente para probar robustez de filtros y estudiar comportamientos sin rechazo, gracias a su naturaleza abliterated y a la etiqueta "red-teaming".
- Investigación sobre abliteration en MoE: permite comparar el comportamiento del modelo oficial frente a la variante con 78 tensores modificados, manteniendo el resto byte-idéntico, lo que facilita estudios controlados.
- Despliegue local con llama.cpp: al distribuirse en GGUF con 9 tiers de cuantización, se puede ejecutar en estaciones de trabajo sin GPUs de datacenter, ajustando el tier al hardware disponible.
- Análisis multimodal de documentos: la capacidad image-text-to-text permite extraer y razonar sobre información de imágenes y texto combinados en un mismo contexto.
- Procesamiento de texto en inglés y chino: adecuado para pipelines bilingües que requieran generación y razonamiento en ambos idiomas.
- Experimentación con contexto largo: la etiqueta "long-context" lo hace candidato para tareas de resumen o QA sobre documentos extensos, previa verificación empírica de la ventana real.
- Ajuste fino ligero: la LoRA de rango 2 incluida permite adaptaciones específicas sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica. El repo ocupa 272,4 GB e incluye 9 tiers; el tier concreto determina el requisito. La model card menciona una variante GSQ-RCO de "12–16G" en un repo enlazado, no en este.
- GPU recomendadas: no disponible en la información. Por tamaño de modelo (35B totales, ~3B activos) los tiers bajos podrían caber en GPUs consumer de gama alta, pero no se confirma.
- ¿Cabe en GPU consumer?: probablemente en tiers bajos, sin dato confirmado.
- Opciones de despliegue: llama.cpp (librería declarada), y por extensión herramientas compatibles con GGUF como Ollama o LM Studio; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD (este) | 35B | ~3B | no disponible | Apache-2.0 | GGUF abliterated, visión, MTP |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B | ~3B | no disponible | Apache-2.0 | Sin abliteration, referencia de comparación |
| unsloth/Qwen4-35B-A3B-GGUF (base de cuantización) | 35B | ~3B | no disponible | Apache-2.0 | GGUF oficial de Unsloth, sin modificar |

No se dispone de datos de rendimiento comparado (benchmarks) en la información proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, sesgado o inapropiado; no es apto para producción orientada al usuario final sin filtros externos.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- La longitud de contexto no se especifica numéricamente, pese a la etiqueta "long-context".
- Discrepancia entre el nombre (35B) y el campo de parámetros safetensors (34.531.328), que conviene verificar antes de dimensionar infraestructura.
- El repo es de gran tamaño (272,4 GB) por incluir 9 tiers; la descarga completa puede ser costosa en almacenamiento y ancho de banda.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantías y los riesgos de contenido abliterated recaen sobre el desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/j8gentleman/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base de cuantización: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
