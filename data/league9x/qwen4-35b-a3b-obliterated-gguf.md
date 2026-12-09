# League9x/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una conversión al formato GGUF del checkpoint Qwen4-35B-A3B-OBLITERATED, un derivado del modelo base Qwen/Qwen4-35B-A3B. El autor de la conversión es League9x (con manitroc como autor del artefacto), mientras que el checkpoint fuente lo publica OBLITERATUS. El modelo base original pertenece a la familia Qwen4 de Alibaba, con una arquitectura Mixture of Experts (MoE) de 35B parámetros nominales y aproximadamente 3B activos por token, según indica el sufijo A3B del nombre.

El propósito de esta variante OBLITERATED es, según la model card del modelo fuente, reducir el comportamiento de rechazo (refusal) del modelo original. Esta conversión GGUF concreta se publica como research preview en texto únicamente: no incluye visión ni MTP (multi-token prediction), y solo el artefacto Q4_K_M ha pasado comprobaciones estructurales, de checksum, de tokenizer y de inferencia básica en CPU.

Es relevante ahora porque permite ejecutar un modelo MoE de gran tamaño en hardware modesto mediante llama.cpp, aunque con importantes advertencias: no hay cualificación de calidad, seguridad ni contexto largo, y la licencia es "other" con remisión a los términos upstream de Qwen4. No es un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B (40 bloques, 882 tensores en GGUF) |
| Parametros totales | 55.518.065.792 (~55,5B en safetensors del modelo fuente) |
| Parametros activos | ~3B (según el sufijo A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | No disponible (la prueba de humo se hizo a 4.096 tokens; contexto nativo no especificado) |
| Tipos de cuantizacion | Q4_K_M mixta: embedding IQ4_NL, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32; sin imatrix |
| Idiomas soportados | No disponible |
| Licencia | other (remite a la licencia de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (3 shards, 32.897.838.880 bytes en total); fuente original en BF16 safetensors (111.929.471.344 bytes, 3 shards) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), heredada del modelo Qwen4-35B-A3B. El GGUF contiene 40 bloques y 882 tensores, con metadatos de split para los tres shards. La conversión se realizó con llama.cpp PR #33626 (commit c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06), usando `--outtype bf16 --no-mtp` y cuantizando después desde el maestro BF16. La fuente tiene 55.518.065.792 parámetros en safetensors, aunque el nombre comercial del modelo base es 35B-A3B.

El checkpoint fuente es un derivado BT6-modificado de Qwen4-35B-A3B, orientado a reducir el comportamiento de rechazo. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO en el modelo original ni en la modificación. La model card indica que la modificación no incluye tensores MTP, por lo que esta conversión carece de decodificación multi-token predictiva. Tampoco se incluye el encoder de visión.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de tokenizer compatible con Qwen4.
- Razonamiento y respuesta a instrucciones en formato de sistema/usuario (verificado en prueba de humo en CPU).
- Comportamiento de rechazo reducido respecto al modelo original, según reporta la model card fuente.
- No incluye visión (encoder no incluido).
- No incluye MTP (multi-token prediction no disponible en la fuente modificada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y refusal: el modelo permite estudiar cómo se comporta un checkpoint con rechazo reducido en entornos controlados, con system prompts explícitos y registro de auditoría, tal como recomienda el autor.
- Inferencia local en CPU: con `-ngl 0` y cuantización Q4_K_M, puede ejecutarse en equipos sin GPU para pruebas de integración y validación de pipelines llama.cpp.
- Evaluación de cuantización: sirve para comparar la retención de calidad de Q4_K_M frente al BF16 fuente, aunque el autor advierte que esta evaluación no se ha realizado.
- Prototipado de asistentes conversacionales: útil para probar plantillas de chat y flujos multi-turno en un entorno de investigación, no para producción.
- Pruebas de compatibilidad de llama.cpp: el artefacto incluye SHA256SUMS y GGUF-MANIFEST.json, lo que facilita verificar la integridad en pipelines de CI.
- Estudio de derivados comunitarios: permite analizar la cadena de procedencia (Qwen4 base → OBLITERATED → GGUF) y las implicaciones de licencia de modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card fuente reporta cifras de benchmark, pero el autor de esta conversión indica explícitamente que no son afirmaciones sobre este GGUF y que la retención de calidad y seguridad tras la cuantización no se ha evaluado.

## Requisitos de hardware

- VRAM estimada: el artefacto Q4_K_M ocupa 32,9 GB en disco; en GPU requeriría al menos ~33 GB de VRAM para cargar todos los tensores, más overhead de contexto.
- GPU recomendadas: no probado en GPU. Por tamaño, encajaría en A100 40/80 GB, H100, o configuraciones multi-GPU. No cabe en RTX 4090 (24 GB) sin offload parcial.
- Consumer GPU: no cabe completo en GPUs de 24 GB o menos; requeriría offload a RAM/CPU con `-ngl` parcial.
- Despliegue: llama.cpp (versión validada con soporte Qwen4); el autor probó CPU con `-ngl 0 -t 32 -c 4096`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se verificó una generación de 128 tokens con temperatura 0 en CPU como prueba de humo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | ~55,5B totales / ~3B activos | No disponible | other | GGUF Q4_K_M | Research preview, sin visión ni MTP, sin cualificación de calidad |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (fuente) | ~55,5B totales / ~3B activos | No disponible | other | BF16 safetensors | Checkpoint fuente BT6-modificado, con visión y MTP según su card |
| Qwen/Qwen4-35B-A3B (base) | ~55,5B totales / ~3B activos | No disponible | Licencia Qwen4 | safetensors | Modelo original sin modificación de refusal |

No se dispone de datos de rendimiento comparativo ni de contexto nativo para completar la comparación con cifras.

## Limitaciones y advertencias

- Research preview: no está cualificado para producción; calidad, seguridad, GPU y contexto largo no están evaluados.
- Sin visión ni MTP: funcionalidades presentes en el modelo base quedan fuera de esta conversión.
- Comportamiento de rechazo reducido: requiere system prompts explícitos, pasarelas de política y registro de auditoría; las barreras de seguridad de aplicación son responsabilidad del operador.
- Riesgo de alucinación: no evaluado tras la cuantización; no se ha medido la retención de calidad.
- Contexto: solo se probó a 4.096 tokens; el rendimiento más allá no está verificado.
- Licencia "other": hay que revisar los términos del derivado fuente y de Qwen4 upstream antes de uso o redistribución; el uso comercial no está confirmado.
- Idiomas: no disponible; no se puede garantizar cobertura multilingüe.
- Integridad: se verificaron SHA-256 de origen y salida, pero la paridad token a token con encoder/Jinja nativo no se evaluó.
- Requiere una versión concreta de llama.cpp (PR #33626 o superior validada con Qwen4); versiones antiguas pueden no cargar el modelo.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/League9x/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo fuente: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- llama.cpp PR #33626: https://github.com/ggml-org/llama.cpp/pull/33626
