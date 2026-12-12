# McSwampy/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una conversión al formato GGUF del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una modificación del modelo Qwen4-35B-A3B de Alibaba Qwen. La publica McSwampy como artefacto de investigación, no como una release cualificada para producción. El modelo base es un transformer con arquitectura MoE (Mezcla de Expertos) de 35B parámetros nominales, aunque el repositorio declara 55.518.065.792 parámetros reales en safetensors, lo que sugiere que la nomenclatura "35B-A3B" no refleja el conteo efectivo del checkpoint modificado.

La modificación "OBLITERATED" aplicada por OBLITERATUS altera el comportamiento de rechazo del modelo original, reduciendo las negativas a responder. Esto convierte al modelo en un artefacto de interés para investigación sobre alineamiento y seguridad, pero también en un riesgo operativo: la model card advierte explícitamente de que los guardrails a nivel de aplicación son responsabilidad del operador.

El artefacto disponible es una cuantización Q4_K_M mixta, distribuida en tres shards GGUF que suman 32,9 GB. Solo se ha validado la estructura del archivo, los checksums, la carga del tokenizer y una generación de chat en CPU con 4.096 tokens de contexto. No hay validación en GPU, ni de contexto largo, ni de retención de calidad o seguridad tras la cuantización. La visión y el MTP (multi-token prediction) no están incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (derivada de Qwen4-35B-A3B); número de bloques: 40 |
| Parametros totales | 55.518.065.792 (según safetensors del repo); nombre comercial "35B-A3B" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; smoke test realizado a 4.096 tokens |
| Tipos de cuantizacion | Q4_K_M mixta (IQ4_NL en embeddings, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32); sin imatrix |
| Idiomas soportados | no disponible |
| Licencia | other (enlaza a la licencia de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (3 shards, 32.897.838.880 bytes en total); origen BF16 safetensors (3 shards, 111.929.471.344 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con capas de mezcla de expertos según la nomenclatura "A3B" (aproximadamente 3B parámetros activos por token, aunque este dato no se confirma en la información disponible). El checkpoint fuente fue modificado por OBLITERATUS para reducir el comportamiento de rechazo, y posteriormente convertido a GGUF con `--outtype bf16 --no-mtp` usando llama.cpp PR #33626, para después cuantizarse a Q4_K_M desde el maestro BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo original. La modificación OBLITERATED tampoco documenta su metodología en la información proporcionada. El perfil de conversión es solo texto: no incluye visión ni tensores MTP (el modelo fuente modificado carece de ellos). Se conservan los archivos de compatibilidad de tokenizer de la revisión fijada de Qwen4 base.

## Capacidades

- Generación de texto conversacional en formato chat, validada en CPU con plantilla de tokenizer.
- Razonamiento y generación de código: capacidades heredadas del Qwen4-35B-A3B base, aunque no verificadas tras la modificación ni la cuantización.
- Comportamiento de rechazo reducido: el modelo fuente declara menos negativas a responder, lo que cambia el perfil de uso.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles.
- Visión: no incluida.
- MTP (multi-token prediction): no incluido.
- Modo thinking: no disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo una modificación de rechazo afecta al comportamiento en dominios sensibles, comparándolo con el Qwen4 base en condiciones controladas.
- Evaluación de cuantización: sirve para medir la degradación de calidad de una receta Q4_K_M mixta frente al checkpoint BF16 de origen en tareas de texto acotadas.
- Despliegue local en CPU: el smoke test con `-ngl 0 -t 32 -c 4096` demuestra que el artefacto arranca y genera en CPU, útil para entornos sin GPU.
- Pruebas de pipelines llama.cpp: permite validar versiones de llama.cpp con soporte Qwen4 (PR #33626 o posteriores) antes de adoptarlas en producción.
- Generación de texto con guardrails externos: en escenarios donde el operador impone system prompts explícitos y pasarelas de política, el modelo puede usarse para tareas creativas o de análisis que el modelo original rechazaría.
- Auditoría de artefactos: los ficheros `SHA256SUMS` y `GGUF-MANIFEST.json` permiten verificar la cadena de procedencia en flujos de cumplimiento.
- No recomendado como servicio de atención al cliente ni en producción sin cualificación completa de calidad y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras del modelo fuente son reportadas por el autor y no constituyen afirmaciones sobre este GGUF. No hay datos de latencia ni throughput medidos más allá de la generación de smoke test en CPU.

## Requisitos de hardware

- VRAM estimada: el artefacto Q4_K_M ocupa 32,9 GB en disco; en GPU requiere al menos ~33-35 GB de VRAM para cargar todos los tensores, dependiendo del backend y del offload parcial.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos GPU de 24 GB en paralelo; no hay validación en GPU publicada.
- GPU de consumo: una RTX 4090 (24 GB) no cabe entera; sería necesario offload parcial a RAM o usar cuantizaciones menores no publicadas en este repo.
- Opciones de despliegue: llama.cpp (versión con soporte Qwen4, PR #33626 o posterior validada); el formato GGUF es compatible con Ollama y otros runners basados en llama.cpp, aunque no se ha probado.
- Configuración probada: CPU con `-ngl 0 -t 32 -c 4096`, 128 tokens de salida, temperatura 0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 55,5B reales | no disponible | other | GGUF Q4_K_M | Research preview, sin cualificar |
| Qwen4-35B-A3B (original) | ~35B nominales | no disponible | ver licencia Qwen | safetensors | Modelo base de referencia |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 55,5B reales | no disponible | other | BF16 safetensors | Checkpoint fuente modificado |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: no es una release cualificada; calidad, seguridad, GPU y contexto largo no están evaluados.
- Comportamiento de rechazo reducido: el modelo fuente declara menos negativas; requiere system prompts explícitos, pasarelas de política y registro de auditoría por parte del operador.
- Sin validación en GPU: solo se ha probado inferencia en CPU.
- Contexto largo no probado: el smoke test usa 4.096 tokens; no hay garantía de comportamiento más allá.
- Sin visión ni MTP: no apto para tareas multimodales.
- Riesgo de alucinación: no evaluado tras la cuantización.
- Sesgos: no documentados en la información disponible.
- Idiomas: no especificados; no se puede garantizar cobertura multilingüe.
- Licencia "other" con enlace a la licencia de Qwen4: revisar términos de uso aceptable y comercial antes de redistribuir o desplegar.
- Cuantización mixta sin imatrix: la receta Q4_K_M mezcla IQ4_NL, Q8_0, Q4_K, BF16 y F32, lo que puede producir degradación no uniforme entre capas.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/McSwampy/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo fuente modificado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- llama.cpp PR #33626: https://github.com/ggml-org/llama.cpp/pull/33626
