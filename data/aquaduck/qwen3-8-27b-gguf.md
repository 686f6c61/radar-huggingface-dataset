# aquaduck/Qwen3.8-27B-GGUF

## Resumen

`aquaduck/Qwen3.8-27B-GGUF` es una redistribución en formato GGUF del modelo Qwen3.8-27B de Qwen Team / Alibaba Cloud, cuantizado en Q4_K_M. El repositorio, mantenido por Aquaduck, no entrena ni recuantiza pesos: aloja el GGUF completo generado por Unsloth y añade paquetes de capas intermedios ("midpoint layer shards") para carga escalonada en un formato propio denominado `aqd layer-package-v1`.

El modelo subyacente es un transformer causal de aproximadamente 27,8B de parámetros, con arquitectura GQA (24 cabezas de query y 4 de key/value), 64 capas y dimensión oculta de 5120, con una ventana de contexto nativa de 262.144 tokens. Es relevante para desarrolladores que necesitan ejecutar un modelo de ~27B en local o en nodos con VRAM limitada, ya que la cuantización Q4_K_M reduce el peso a ~16,46 GB y los shards permiten repartir la carga por etapas (corte válido en la capa 32).

La licencia heredada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base. El repositorio ocupa 95,2 GB en total, con 1.614 descargas y 5 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.8-27B), GQA: 24 cabezas Q / 4 cabezas KV, 64 capas, hidden dim 5120 |
| Parametros totales | ~27,8B (metadatos del Hub: 13.447.996.672 pesos completos) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | Q4_K_M (unico incluido en este repo); el repo de origen unsloth/Qwen3.8-27B-GGUF puede ofrecer otras (no detallado aqui) |
| Idiomas soportados | Multilingue (mismos que el modelo base; lista concreta no disponible) |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3.8-27B) |
| Formato de pesos | GGUF (fichero completo y shards de capas en `aqd layer-package-v1`) |

Ficheros del repositorio:

| Fichero | Rol | Tamano aprox. |
|---|---|---|
| `Qwen3.8-27B-UD-Q4_K_M.gguf` | GGUF completo Q4_K_M | ~16,46 GB |
| `Qwen3.8-27B-UD-Q4_K_M-layers-0-32.gguf` | Shard (capas 0-31) | ~7,62 GB |
| `Qwen3.8-27B-UD-Q4_K_M-layers-32-64.gguf` | Shard (capas 32-63) | ~9,22 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3.8-27B: un transformer causal denso con 64 capas, dimensión oculta de 5120 y atención con 24 cabezas de query frente a 4 de key/value (GQA 6:1), lo que reduce el coste de memoria de la caché KV en contextos largos. La ventana de contexto nativa declarada es de 262.144 tokens.

Este repositorio no ha realizado entrenamiento ni fine-tuning (la model card indica explícitamente "No training"). Los pesos provienen de Qwen Team / Alibaba Cloud, la cuantización Q4_K_M de `unsloth/Qwen3.8-27B-GGUF` y Aquaduck actúa únicamente como host y empaquetador: genera shards contiguos a partir del GGUF completo, con un único punto de corte válido en la capa 32 (índices exclusivos, `layers-{start}-{endExclusive}`), y un máximo de 2 etapas (`maxStages: 2`). Los shards no son una nueva cuantización ni modifican los pesos más allá del empaquetado.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento del modelo base, número de tokens, proceso de alineación (RLHF/DPO) ni innovaciones técnicas adicionales del Qwen3.8-27B.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modos de razonamiento e instructivo del modelo base: la model card indica que deben usarse las etiquetas think documentadas en la model card de Qwen/Qwen3.8-27B y su plantilla de chat; otra plantilla no funciona correctamente.
- Capacidad multilingüe (equivalente al modelo base; idiomas concretos no disponibles).
- Contexto largo: hasta 262.144 tokens nativos, útil para documentos extensos y conversaciones de muchos turnos.
- Carga escalonada por etapas mediante shards de capas (`aqd layer-package-v1`), pensada para despliegues multi-nodo con el cliente Aquaduck CLI o la app de escritorio de Aquaduck.
- Tool calling, function calling, uso como agente, visión o audio: no disponible en la información proporcionada; depende de las capacidades del modelo base Qwen3.8-27B, que no se detallan en esta model card.

## Casos de uso

- Ejecución local en estación de trabajo con GPU de 24 GB: usar `Qwen3.8-27B-UD-Q4_K_M.gguf` directamente con llama.cpp, Ollama o clientes compatibles GGUF, aprovechando que el fichero pesa ~16,46 GB y deja margen para la caché KV en contextos moderados.
- Documentación técnica y análisis de repositorios extensos: la ventana de 262.144 tokens permite cargar manuales, ficheros de código o contratos completos en un único contexto sin trocear en exceso.
- Asistentes conversacionales multi-turno autoalojados: el formato Q4_K_M mantiene calidad razonable para diálogo y el modelo base aporta un tamaño de ~27,8B, adecuado para uso interno sin depender de API externa.
- Despliegue en clúster de dos nodos con VRAM repartida: cargar los shards `layers-0-32` (~7,62 GB) y `layers-32-64` (~9,22 GB) con el cliente Aquaduck y `maxStages: 2`, para entornos donde ningún nodo individual puede alojar el GGUF completo.
- Prototipado y evaluación de modelos grandes en investigación: el cliente Aquaduck puede comparar el Q4_K_M frente a otras cuantizaciones o al checkpoint base en tareas controladas (p. ej. resumen o generación de código) antes de comprometer recursos de despliegue.
- Integración en pipelines de generación de texto con endpoints compatibles: el tag `endpoints_compatible` sugiere uso con servidores HTTP de inferencia; útil para tareas por lotes como resumen de tickets o clasificación textual extensa.
- Base para fine-tuning ligero: al ser Apache 2.0 y GGUF, se puede usar como referencia o desplegar adaptadores compatibles en herramientas del ecosistema llama.cpp (el propio repo no incluye adaptadores).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No separate evals for the hosted GGUF or shards. See Qwen/Qwen3.8-27B." Las métricas del modelo base no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa ~16,46 GB, más la caché KV y overhead del runtime; para contextos largos (decenas de miles de tokens) la caché KV puede añadir varios GB, por lo que se recomienda prever 24 GB o más para uso cómodo.
- GPU recomendadas:
  - RTX 4090 (24 GB): cabe el GGUF completo en cuantización Q4_K_M, con margen variable según la longitud de contexto.
  - A6000 / RTX A6000 (48 GB), L40S (48 GB) o A100 / H100: holgadas, permiten contextos extensos y mayor throughput.
  - RTX 3090 (24 GB): igual que la 4090 en términos de VRAM, con menor velocidad base.
- GPUs de consumo: cabe en tarjetas de 24 GB; en tarjetas de 16 GB el GGUF completo no entra sin recurrir a offload a RAM o a cuantizaciones más agresivas (no disponibles en este repositorio). El repositorio de origen `unsloth/Qwen3.8-27B-GGUF` puede ofrecer variantes de menor precisión, pero no se detallan aquí.
- Despliegue:
  - llama.cpp (soporte GGUF citado por la model card).
  - Clientes Aquaduck CLI / Desktop App para carga normal o escalonada con los shards (formato `aqd layer-package-v1`).
  - Servidores compatibles HTTP indicados por el tag `endpoints_compatible`.
  - Los shards `*-layers-*.gguf` no funcionan como modelos completos en llama.cpp estándar; requieren el cargador Aquaduck con soporte `aqd layer-package-v1`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto nativo | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aquaduck/Qwen3.8-27B-GGUF` | ~27,8B | 262.144 tokens | Q4_K_M, GGUF + shards `aqd layer-package-v1` | apache-2.0 | Hugging Face (este repo), 1.614 descargas |
| `Qwen/Qwen3.8-27B` (modelo base) | ~27,8B | 262.144 tokens | safetensors (formato del base no detallado aqui) | apache-2.0 | Hugging Face |
| `unsloth/Qwen3.8-27B-GGUF` | ~27,8B | 262.144 tokens | GGUF, incluye Q4_K_M | apache-2.0 (heredada) | Hugging Face |

No hay en la información proporcionada datos de benchmarks que permitan comparar rendimiento numérico entre estas variantes ni con modelos de otras familias.

## Limitaciones y advertencias

- La cuantización Q4_K_M puede degradar la calidad frente a las versiones de mayor precisión del modelo base.
- Los sesgos, riesgos y limitaciones son los del modelo base Qwen/Qwen3.8-27B; esta model card no detalla sesgos concretos ("Same capabilities, biases, and risks as Qwen/Qwen3.8-27B").
- Riesgo de alucinación: no se aportan métricas específicas; aplicar las prácticas habituales de verificación en producción.
- Los shards de capas no son modelos completos y no funcionan en llama.cpp estándar; solo el cargador Aquaduck con `aqd layer-package-v1` los soporta.
- La plantilla de chat debe tomarse del modelo base (incluidos los modos thinking e instruct con etiquetas think); otras plantillas producen resultados incorrectos.
- Licencia Apache 2.0: permitida la redistribución y el uso comercial, siempre respetando también las indicaciones del modelo base.
- La lista exacta de idiomas soportados no está disponible en el repositorio.
- No se han dejado ficheros de evaluación ni métricas propias; cualquier decisión de despliegue debería basarse en pruebas propias o en la documentación de Qwen/Qwen3.8-27B.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/aquaduck/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Origen de la cuantización GGUF: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Cliente Aquaduck: https://aquaduck.ai/download
- Perfil del autor en Hugging Face: https://huggingface.co/aquaduck
- llama.cpp (soporte GGUF): https://github.com/ggml-org/llama.cpp
