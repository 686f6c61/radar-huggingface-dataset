# luxfi/zen-guard-gen-8b

## Resumen

`luxfi/zen-guard-gen-8b` es un modelo generativo de seguridad de contenido y guardrail de políticas, publicado como edición "Lux Network" de un fine-tune sobre `zenlm/zen-guard-gen-8b`. El modelo original pertenece a la suite Zen Guard de Zen LM, desarrollada conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation. La edición Lux está orientada a nodos L0/L1 de Lux Network, con atestación post-cuántica e inferencia verificable on-chain.

El modelo tiene 8.190.735.360 parámetros, se distribuye en formato `safetensors` bajo licencia Apache-2.0 y se etiqueta con arquitectura `qwen3` en los metadatos del Hub. Su propósito es la moderación y el cumplimiento de políticas en pipelines de generación de texto: clasificar, filtrar o guiar contenido generado en inglés.

La relevancia actual radica en que ofrece pesos abiertos con licencia permisiva para funciones de guardrail, un ámbito tradicionalmente dominado por APIs cerradas. No obstante, la información pública disponible es muy limitada: el modelo no tiene descargas ni likes, no se publican benchmarks, no se detalla la cuantización y la única capacidad documentada explícitamente es la generación de texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (según tag `qwen3` del Hub; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (tamaño del repo: 16,4 GB) |

## Arquitectura y entrenamiento

El modelo se presenta como un transformer de decodificación basado en Qwen3, con 8,19 mil millones de parámetros. Se trata de un fine-tune del checkpoint canónico `zenlm/zen-guard-gen-8b`, según los metadatos `base_model:finetune`, reempaquetado para la red Lux. La edición Lux menciona atestación post-cuántica e inferencia verificable on-chain como características del entorno de despliegue, no necesariamente del grafo de cómputo del modelo.

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, si se emplearon técnicas de RLHF o DPO, ni sobre innovaciones arquitectónicas específicas (decodificación especulativa, atención lineal, etc.). La model card se limita a describir el propósito de guardrail y a proporcionar un ejemplo de carga con `AutoModelForCausalLM` y `AutoTokenizer` de `transformers`.

## Capacidades

- Generación de texto en inglés orientada a guardrails y moderación de contenido.
- Aplicación y seguimiento de políticas de seguridad (tags `safety`, `guardrail`, `moderation`).
- Generación de texto conversacional (tag `conversational`).
- Compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles.
- Capacidad de fine-tuning adicional, ya que el propio modelo es un fine-tune verificado del checkpoint base.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Moderación previa a producción de texto generado: el modelo puede clasificar o filtrar salidas de otro LLM en inglés antes de mostrarlas al usuario, integrándose como paso posterior en un pipeline de inferencia con `transformers` o TGI.
- Filtrado de comentarios y mensajes de usuario en plataformas UGC: se usaría como clasificador de seguridad en tiempo de petición, aprovechando su licencia Apache-2.0 para despliegue propio sin coste de API.
- Guardrail en sistemas de atención al cliente automatizada: el modelo actúa como segunda barrera para detectar respuestas que violan políticas antes de enviarlas al cliente.
- Generación de respuestas seguras en flujos conversacionales: en lugar de solo clasificar, puede producir texto alternativo que cumpla las políticas cuando se detecta una solicitud problemática.
- Auditoría de almacenes de texto: procesamiento por lotes de grandes volúmenes de documentos en inglés para etiquetar contenido sensible antes de su publicación o análisis.
- Integración en nodos descentralizados Lux Network: despliegue en nodos L0/L1 con atestación post-cuántica y verificación on-chain de la inferencia, si se opera dentro de esa red.
- Base para fine-tuning especializado: al ser Apache-2.0 y estar disponible en safetensors, puede reentrenarse para políticas de moderación propias de una organización o dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en FP16/BF16 para los 8,19 mil millones de parámetros, más overhead de KV cache y activaciones; en cuantización 4 bits podría reducirse a 5-6 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue en FP16/BF16 con lotes moderados; una RTX 4090 (24 GB) puede ejecutar el modelo en FP16/BF16 con margen reducido o en cuantización de 8 bits.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) en BF16/FP16; en GPUs de 12-16 GB requeriría cuantización, cuya disponibilidad no está documentada.
- Opciones de despliegue: `transformers` (documentado), `text-generation-inference` (tag oficial) y endpoints compatibles; se desconoce si hay GGUF publicado para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información pública no incluye benchmarks ni modelos comparables de la misma suite o tamaño con datos verificables.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su uso en otros idiomas no está validado y probablemente degrade la calidad del guardrail.
- No se publican benchmarks de precisión ni tasas de falsos positivos/negativos, lo que impide validar su eficacia como filtro de seguridad en producción sin evaluación propia.
- Riesgo de alucinación inherente a los modelos generativos: al ser un modelo de generación y no un clasificador dedicado, puede producir justificaciones o etiquetas inconsistentes.
- Sesgos potenciales no documentados: no hay información sobre el dataset de entrenamiento ni sobre cobertura equilibrada de temáticas sensibles.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas ni de documentos extensos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que sugiere validación externa limitada.
- Aunque la licencia es Apache-2.0, la model card y el `NOTICE` deben revisarse antes de uso comercial en productos que redistribuyan los pesos.
- Las menciones a Lux Network, atestación post-cuántica e inferencia on-chain describen el contexto de distribución; no están cubiertas por la licencia del modelo en sí.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-guard-gen-8b
- Modelo base: https://huggingface.co/zenlm/zen-guard-gen-8b
- Zen LM: https://zenlm.io
- Lux Network: https://lux.network
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
