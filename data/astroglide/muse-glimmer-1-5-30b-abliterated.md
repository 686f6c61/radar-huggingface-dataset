# astroglide/Muse-Glimmer-1.5-30B-abliterated

## Resumen

Muse-Glimmer-1.5-30B-abliterated es un checkpoint de precisión completa (BF16) derivado de meta-models/Muse-Glimmer-1.5-30B mediante una técnica de "abliteration" que elimina la dirección de rechazo (refusal direction) en los pesos del modelo. Lo publica el usuario astroglide en Hugging Face y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

El modelo resuelve un problema concreto: el modelo base rechaza peticiones legítimas por exceso de cautela. Según la model card, la abliteración reduce los rechazos verdaderos en JailBreakBench de 92/100 a 0/100, manteniendo intactas las admisiones epistémicas marcadas como `[Cannot Do]`. Es relevante porque permite ejecutar un modelo de 30B parámetros sin las restricciones de rechazo del original, y se ofrece como "artefacto de registro" para que el usuario genere sus propias cuantizaciones.

El autor indica que la build publicada en el repo GGUF asociado usa Q4_K_M calibrada con imatrix y embeddings/output en q8_0. No se dispone de datos sobre arquitectura interna, contexto o composición del entrenamiento más allá de lo indicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformers, text-generation) |
| Parámetros totales | 30B (según nombre del modelo) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoint de referencia); GGUF Q4_K_M con imatrix y q8_0 en embeddings/output en el repo asociado |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (repo asociado) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, atención, etc.). La model card sí detalla el proceso de abliteración aplicado sobre el checkpoint base: se ortogonalizan las capas 2–40 contra la dirección de rechazo de la capa 23, y las capas 41–51 contra la dirección de rechazo de la capa 47. El objetivo es bipolar, preserva la norma y es proyectado; los tensores editados mantienen su norma con una tolerancia relativa de 0,000002 y el resto de tensores son idénticos byte a byte al modelo fuente.

La herramienta utilizada es el NousResearch abliteration toolkit (llm-abliteration). No se indica número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Eliminación de la dirección de rechazo: la model card reporta 0/100 rechazos verdaderos en JailBreakBench frente a 92/100 del modelo base.
- Mantiene admisiones epistémicas `[Cannot Do]` tras la abliteración.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según el campo `language`.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como artefacto de referencia para estudiar cómo la abliteración afecta a la tasa de rechazos y a la composición de las respuestas, comparando directamente con el modelo base.
- Evaluación de robustez de filtros: se puede usar para medir la eficacia de clasificadores de contenido y guardrails externos, ya que el modelo no aplica rechazo interno.
- Generación de cuantizaciones propias: al ser el checkpoint BF16 de referencia, permite generar GGUF en distintos niveles de cuantización (Q4_K_M, Q5, Q8) con herramientas como llama.cpp.
- Escritura creativa y roleplay sin restricciones de rechazo: el modelo puede mantener conversaciones donde el base rechazaría peticiones legítimas por cautela excesiva.
- Despliegue local en inglés con cuantización Q4_K_M: el repo GGUF asociado ofrece una build lista para usar en entornos con VRAM limitada.
- Estudio de la dirección de rechazo: los detalles de capas 2–40 y 41–51 documentados permiten reproducir o variar el proceso de abliteración en investigación académica.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Abliterated |
|---|---|---|
| JailBreakBench (rechazos verdaderos) | 92/100 | 0/100 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 60 GB para 30B parámetros (2 bytes por parámetro), más overhead de activaciones y KV cache.
- VRAM estimada en Q4_K_M: aproximadamente 17–18 GB, viable en GPUs consumer de gama alta.
- GPU recomendadas: A100 80GB, H100, o múltiples RTX 4090 para BF16; una RTX 4090 (24 GB) o RTX 3090 puede ejecutar la versión Q4_K_M.
- Opciones de despliegue: transformers (BF16), llama.cpp u Ollama con el GGUF asociado, vLLM o TGI para serving en BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | Apache 2.0 | Modelo original con rechazos intactos (92/100 en JailBreakBench) |
| astroglide/Muse-Glimmer-1.5-30B-abliterated | 30B | no disponible | Apache 2.0 | Este modelo; 0/100 rechazos |
| astroglide/Muse-Glimmer-1.5-30B-abliterated-GGUF | 30B | no disponible | Apache 2.0 | Misma abliteración en GGUF Q4_K_M con imatrix |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina el rechazo interno, por lo que el modelo puede generar contenido que el base bloquearía; se recomienda aplicar guardrails externos en producción.
- Solo soporta inglés según el campo `language`.
- No se documenta la longitud de contexto, lo que impide planificar cargas de trabajo con ventanas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- No se han publicado benchmarks de calidad general (razonamiento, código, matemáticas), por lo que no se puede verificar si la abliteración degrada otras capacidades.
- Riesgo de alucinación no cuantificado en la información disponible.
- La model card no detalla sesgos conocidos del modelo base ni del proceso de abliteración.

## Enlaces

- Hugging Face: https://huggingface.co/astroglide/Muse-Glimmer-1.5-30B-abliterated
- Repo GGUF asociado: https://huggingface.co/astroglide/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- NousResearch abliteration toolkit: https://github.com/NousResearch/llm-abliteration
