# aangarita/QWEN4-35b-A3B-mxfp4-AB-QD-GGUF

## Resumen

QWEN4-35b-A3B-mxfp4-AB-QD-GGUF es una cuantizacion GGUF de precision mixta dinamica del modelo AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, una variante sin censura de la familia Qwen4 con arquitectura MoE hibrida. El autor, aangarita, aplica una receta de cuantizacion que combina MXFP4 para los expertos y Q8_0/Q6_K para el nucleo, logrando un archivo de aproximadamente 40 GB (5,98 bits por peso) frente a los 57 GB de una cuantizacion Q8_0 completa. El objetivo es reducir los requisitos de VRAM manteniendo la calidad en las capas mas sensibles.

El modelo subyacente emplea una arquitectura hibrida de 41 capas que combina 30 capas SSM/DeltaNet con 11 capas de atencion completa, 256 expertos con 8 activos mas un experto compartido, Hyper-Connections y Per-Layer Embeddings. Segun el dato real de safetensors, el modelo cuenta con 56.376.690.560 parametros totales, aunque la nomenclatura del repositorio lo etiqueta como 35B-A3B, lo que sugiere aproximadamente 3B de parametros activos por token.

Es relevante para desarrolladores que necesitan desplegar un modelo MoE de gran tamano en hardware mas modesto sin renunciar a la precision en embeddings, atencion y expertos compartidos. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "uncensored" del modelo base exige evaluacion adicional antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (30 capas SSM/DeltaNet + 11 capas de atencion completa) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos MoE), Q8_0 (embeddings, atencion completa, expertos compartidos), Q6_K (capas SSM, Hyper-Connections, Per-Layer Embeddings); 5,9758 BPW |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una transformer MoE hibrida con 41 capas en total: 30 capas SSM/DeltaNet y 11 capas de atencion completa. Cada capa MoE contiene 256 expertos, de los cuales 8 estan activos por token mas 1 experto compartido. Incorpora Hyper-Connections y Per-Layer Embeddings, tecnicas que mejoran el flujo de informacion entre capas y la representacion por capa respectivamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card del repositorio se limita a describir la receta de cuantizacion aplicada con llama.cpp (commit f10ff3b, flag --allow-requantize), no los detalles del entrenamiento. La innovacion tecnica destacable de esta publicacion es la cuantizacion de precision mixta dinamica: los tensores de expertos MoE (ffn_gate_exps, ffn_up_exps, ffn_down_exps) se cuantizan a MXFP4 reduciendo cada tensor de 272 MiB a 136 MiB, mientras que embeddings, atencion completa y expertos compartidos se mantienen en Q8_0, y las capas SSM, Hyper-Connections y Per-Layer Embeddings en Q6_K.

## Capacidades

- Generacion de texto conversacional y razonamiento general, segun los tags del repositorio (conversational).
- Soporte de arquitectura MoE con 8 expertos activos por token, lo que permite inferencia eficiente en terminos de computo por token.
- El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Variante sin censura (uncensored) del modelo base, orientada a usos donde se requiere menor filtrado de respuestas.

## Casos de uso

- Despliegue en hardware con VRAM limitada: la cuantizacion a aproximadamente 40 GB permite ejecutar un modelo MoE de 56B parametros totales en una sola GPU de 48 GB o en configuraciones multi-GPU consumer, algo inviable con el Q8_0 de 57 GB.
- Experimentacion e investigacion sobre arquitecturas hibridas SSM/atencion: el modelo permite estudiar el comportamiento de capas DeltaNet combinadas con atencion completa en tareas de lenguaje sin necesidad de infraestructura de centro de datos.
- Generacion de texto conversacional en entornos controlados: el tag conversational y la naturaleza uncensored lo hacen adecuado para prototipos de chatbots donde se necesita control total sobre el filtrado de respuestas.
- Fine-tuning o adaptacion posterior: al estar en formato GGUF y licencia Apache 2.0, puede servir como base para experimentos de ajuste o evaluacion comparativa de tecnicas de cuantizacion.
- Evaluacion de recetas de cuantizacion mixta: util para investigadores que quieran medir el impacto de MXFP4 en expertos frente a Q8_0 en el nucleo sobre la calidad final del modelo.
- Inferencia local con llama.cpp u Ollama: el formato GGUF y el tamano de 40 GB permiten su uso en estaciones de trabajo con GPUs de gama alta (por ejemplo, RTX 4090 en configuracion multi-GPU o A6000).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 GB para el archivo GGUF completo; se recomienda al menos 48 GB de VRAM para margen de contexto y cache KV.
- GPU recomendadas: A100 80 GB, H100, A6000 48 GB; en consumer, configuraciones multi-GPU con RTX 4090 (2x24 GB) o RTX 3090 (2x24 GB).
- No cabe en una unica GPU consumer de 24 GB sin offloading a RAM del sistema.
- Opciones de despliegue: llama.cpp (herramienta con la que se genero la cuantizacion), Ollama y otros runners compatibles con GGUF; compatibilidad con vLLM o TGI no confirmada para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| QWEN4-35b-A3B-mxfp4-AB-QD-GGUF (este) | 56,38B | no disponible | GGUF (5,98 BPW) | Apache 2.0 | Cuantizacion mixta MXFP4/Q8_0/Q6_K, ~40 GB |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | no disponible | no disponible | GGUF | Apache 2.0 | Modelo base sin cuantizacion mixta; tamano no disponible |
| Q8_0 del mismo modelo | 56,38B | no disponible | GGUF (8 BPW) | Apache 2.0 | ~57 GB, mayor calidad potencial, mayor requisito de VRAM |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La naturaleza "uncensored" del modelo base implica que puede generar contenido no filtrado; es responsabilidad del desplegador aplicar las salvaguardas adecuadas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- La cuantizacion MXFP4 en los expertos puede degradar la calidad respecto al modelo en precision completa; no hay benchmarks que cuantifiquen esta perdida.
- Longitud de contexto e idiomas soportados no estan documentados en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base en AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF antes de uso comercial.
- El dato de parametros totales (56,38B) no coincide con la nomenclatura 35B del nombre del repositorio; conviene validar la configuracion real antes de planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aangarita/QWEN4-35b-A3B-mxfp4-AB-QD-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
