# KNFI8/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una conversión al formato GGUF del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una modificación del modelo base Qwen/Qwen4-35B-A3B. El autor de la conversión es KNFI8 y el autor del derivado original es manitroc. El modelo pertenece a la familia Qwen4, con arquitectura Mixture of Experts (MoE) de 35B parámetros totales y 3B activos por token, según se deduce de la nomenclatura A3B del checkpoint base.

La característica diferencial de esta variante es que el checkpoint de origen ha sido modificado para reducir el comportamiento de rechazo (refusal), lo que el autor denomina "OBLITERATED". Se distribuye únicamente en cuantización Q4_K_M dentro de un único conjunto de tres shards GGUF, con un total de 32,9 GB. Se trata de una research preview de solo texto, sin visión ni MTP, no cualificada para producción.

Es relevante ahora porque permite ejecutar un modelo MoE de gran tamaño en hardware modesto mediante llama.cpp, aunque con importantes advertencias: no se han evaluado calidad ni seguridad tras la cuantización, y el comportamiento reducido de rechazo exige guardarraíles a nivel de aplicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parámetros totales | 55.518.065.792 (según safetensors del repo); el nombre indica 35B, discrepancia no aclarada en la información |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (la prueba de humo se hizo a 4.096 tokens; el contexto nativo no se especifica) |
| Tipos de cuantización | Q4_K_M (receta mixta: IQ4_NL en embedding, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32; sin imatrix) |
| Idiomas soportados | No disponible |
| Licencia | other (enlaza a la licencia de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (3 shards, 882 tensores, 40 bloques) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture of Experts, identificado por la nomenclatura Qwen4-35B-A3B: 35B parámetros totales y 3B activos por token. La conversión a GGUF se realizó con ggml-org/llama.cpp PR #33626 (commit c1ba741), usando `--outtype bf16 --no-mtp` y cuantizando posteriormente desde el maestro BF16. El checkpoint fuente en BF16 safetensors consta de tres shards con 111.929.471.344 bytes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La modificación "OBLITERATED" del derivado original consiste, según la model card, en una reducción del comportamiento de rechazo, pero no se detalla la metodología de esa modificación. La conversión GGUF no incluye visión ni MTP (el fuente modificado carece de tensores MTP). No se usó imatrix en la cuantización.

## Capacidades

- Generación de texto conversacional en modo chat, validada mediante prueba de humo en CPU con llama.cpp.
- Razonamiento y generación de texto general, heredados del modelo base Qwen4-35B-A3B (no verificados tras la cuantización).
- Comportamiento de rechazo reducido respecto al modelo original, según reporta la model card del fuente.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Visión: no incluida.
- MTP (multi-token prediction): no incluido.
- Modo thinking: no disponible en la información.

## Casos de uso

- Investigación sobre comportamiento de rechazo: el modelo permite estudiar cómo varía la tasa de negativas ante peticiones sensibles en un MoE de gran tamaño, comparándolo con el checkpoint original sin modificar.
- Inferencia local en CPU: con `-ngl 0` y 32 hilos, el Q4_K_M de 32,9 GB puede ejecutarse en equipos con suficiente RAM, útil para entornos sin GPU o para pruebas de despliegue en hardware modesto.
- Evaluación de cuantización: sirve como artefacto para medir la retención de calidad de una receta Q4_K_M mixta sin imatrix frente al BF16 fuente, aunque esa evaluación aún no se ha realizado.
- Prototipado de asistentes conversacionales: para experimentar con diálogo multi-turno en llama.cpp antes de comprometerse con un modelo cualificado para producción.
- Reproducibilidad de conversiones GGUF: los SHA-256 y el manifiesto incluidos permiten verificar pipelines de conversión y cuantización en investigación de tooling.
- Pruebas de guardarraíles: dado el rechazo reducido, sirve para validar capas de política, system prompts explícitos y auditoría a nivel de aplicación antes de desplegar variantes similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras de benchmark del modelo fuente son reportadas por el autor original y no constituyen afirmaciones sobre este GGUF. Tampoco se ha evaluado la retención de calidad ni de seguridad tras la cuantización.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa 32,9 GB; se necesita al menos esa cantidad de memoria más overhead para cargar el modelo.
- Configuración probada: CPU con `-ngl 0 -t 32 -c 4096`, sin warmup.
- GPU: no probado. No hay datos de VRAM ni de GPUs recomendadas en la información.
- Consumer GPU: no confirmado; 32,9 GB excede la VRAM de GPUs de consumo típicas (24 GB en RTX 4090), por lo que requeriría offload parcial o RAM del sistema.
- Opciones de despliegue: llama.cpp (PR #33626 o release validada posterior con soporte Qwen4). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 35B (3B activos) | No disponible | other | GGUF Q4_K_M | Research preview, sin visión ni MTP, rechazo reducido |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B (3B activos) | No disponible | other | BF16 safetensors | Fuente directa de esta conversión |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | No disponible | Licencia Qwen4 | No disponible | Modelo base original sin modificar |

No se dispone de datos de rendimiento comparado ni de otros modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Research preview no cualificada para producción: calidad, seguridad, GPU y contexto largo no están evaluados.
- Comportamiento de rechazo reducido: exige system prompts explícitos de operador, pasarelas de política y registro de auditoría; los guardarraíles son responsabilidad del operador.
- Sin visión ni MTP: el perfil es solo texto.
- Contexto largo no probado: la única prueba se hizo a 4.096 tokens.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Discrepancia de tamaño: el nombre indica 35B pero el recuento de safetensors reporta 55.518.065.792 parámetros; no aclarado.
- Licencia "other": debe revisarse la licencia del derivado y la de Qwen4 upstream antes de uso o redistribución.
- Idiomas soportados no especificados.
- Sin imatrix en la cuantización, lo que puede afectar a la calidad frente a recetas con imatrix.

## Enlaces

- Hugging Face: https://huggingface.co/KNFI8/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo fuente: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- llama.cpp PR #33626: https://github.com/ggml-org/llama.cpp/pull/33626
