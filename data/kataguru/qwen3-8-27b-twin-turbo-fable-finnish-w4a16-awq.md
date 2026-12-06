# kataguru/Qwen3.8-27B-TWIN-TURBO-Fable-Finnish-W4A16-AWQ

## Resumen

Qwen3.8-27B-TWIN-TURBO-Fable-Finnish-W4A16-AWQ es una cuantización AWQ de 4 bits (W4A16, formato compressed-tensors) del modelo DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored, un derivado comunitario de la familia Qwen 3.5 con 27.781.427.952 parámetros. El autor de la cuantización es kataguru, que la ha calibrado específicamente con un corpus multidisciplinar en finlandés (256 muestras multirronda que cubren narrativa, prosa técnica, IT/Linux, filosofía y ficción erótica sin censura) para corregir la degradación de calidad que produce una calibración puramente anglófona en una lengua aglutinante como el finés.

El modelo resuelve un problema muy concreto: obtener una versión de 4 bits que mantenga morfología y casos fineses naturales, soporte bilingüe finlandés-inglés y conserve intactas las capas de Multi-Token Prediction (MTP) en BF16 para habilitar decodificación especulativa en vLLM. El resultado es un checkpoint de 19,6 GB que cabe en dos GPU de consumo y que, según el autor, supera los 145 tokens por segundo con tensor parallelism 2 y reduce el time-to-first-token a unos 0,27 s.

La relevancia actual es doble: por un lado, demuestra que la calibración lingüística específica importa en cuantizaciones de 4 bits para lenguas de morfología rica; por otro, es uno de los pocos checkpoints públicos que documenta una receta completa de despliegue con MTP especulativo, parser de razonamiento y tool calling sobre vLLM. La licencia declarada es Apache 2.0 y los idiomas soportados oficialmente son finlandés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen 3.5, con capas de atención lineal GDN y cabezas MTP (multi-token prediction); pipeline image-text-to-text |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 262.144 tokens (configurado en la receta vLLM con `--max-model-len 262144`) |
| Tipos de cuantizacion | AWQ W4A16, pesos Int4 con grupo de tamaño 128; `lm_head`, `in_proj` de atención lineal GDN y capas `mtp.*` se conservan en BF16 |
| Idiomas soportados | finlandés (fi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), más `model-nonquant.safetensors` para las capas no cuantizadas |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27,8 mil millones de parámetros perteneciente a la familia Qwen 3.5, con atención lineal GDN (gated delta network) en parte de sus capas y un bloque de predicción multi-token (MTP) que permite decodificación especulativa nativa. El pipeline declarado es image-text-to-text, lo que indica que el checkpoint conserva capacidad multimodal de entrada de imagen, aunque la model card no detalla el codificador visual ni la resolución de entrada. El contexto declarado alcanza los 262.144 tokens.

La cuantización se realizó con `llm-compressor` directamente desde los pesos BF16 del modelo base, aplicando AWQ W4A16 con grupo de 128 y excluyendo de la cuantización el `lm_head`, la proyección de entrada de la atención lineal GDN y todas las capas `mtp.*`, que permanecen en BF16. La calibración usó 256 muestras multirronda en finlandés seleccionadas por el autor, con mezcla de literatura, prosa factual, contenido técnico de IT/Linux, filosofía y narrativa erótica sin censura. No se documentan en la información disponible el número de tokens de preentrenamiento del modelo base, la composición del dataset original ni si hubo fases de RLHF o DPO.

La innovación destacable es la conservación de las capas MTP en BF16 dentro de un checkpoint cuantizado, lo que permite activar decodificación especulativa con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'` en vLLM. El autor también describe una plantilla de chat propia (Kataguru Master Chat Template v1.0) con niveles de razonamiento activables mediante prefijos `{REASON:low}`, `{REASON:medium}`, `{REASON:xhigh}`, `{REASON:spoon}` y `{REASON:einstein}`, y menciona técnicas de ortogonalización de activaciones (SOMA/ARA) para eliminar moralización corporativa sin degradar razonamiento factual, aunque no se aportan detalles técnicos verificables de estas técnicas.

## Capacidades

- Generación de texto bilingüe finlandés-inglés con morfología aglutinante nativa: casos, compostaje y sintaxis compleja sin calcos del inglés.
- Razonamiento con modos explícitos de profundidad mediante prefijos `{REASON:...}`, desde respuesta directa rápida hasta protocolos multiexperto de siete fases (`spoon`) y lluvia de ideas creativa (`einstein`).
- Modo de razonamiento autónomo con etiquetas think integrado en la plantilla de chat del autor.
- Tool calling y function calling: la receta de vLLM incluye `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento `qwen3` en vLLM.
- Entrada de imagen (pipeline image-text-to-text), con límite configurable de imágenes por prompt (`--limit-mm-per-prompt '{"image":99}'`).
- Decodificación especulativa nativa vía MTP con tres tokens especulativos.
- Modo sin censura: el autor declara ausencia de advertencias, sermones y metacomentarios al final de las respuestas.
- Capacidades de código y matemáticas heredadas del modelo base Qwen 3.5, aunque no se aportan benchmarks específicos.

## Casos de uso

- Atención al cliente en finlandés: el modelo maneja conversaciones multi-turno con contexto de hasta 262.144 tokens y morfología finesa correcta, lo que evita respuestas con calcos anglófonos en casos como partitivo, genitivo o casos locativos, habituales en modelos calibrados solo en inglés.
- Generación de documentación técnica bilingüe: suitable para producir manuales y guías en finlandés e inglés a partir de la misma fuente, con coherencia terminológica en dominios de IT y Linux gracias a la calibración específica en ese material.
- Asistente de código en pipelines de CI/CD: el soporte de tool calling con parser `qwen3_coder` y de agentes multi-paso permite integrarlo en flujos de revisión de código, generación de tests y automatización de tareas de desarrollo.
- Análisis de documentos largos con imágenes: al aceptar entrada image-text-to-text y contexto de 262.144 tokens, puede procesar informes escaneados, capturas de pantalla o diagramas junto con texto extenso en una sola pasada.
- Investigación asistida con modo `{REASON:spoon}`: el protocolo de siete fases con panel virtual de expertos es adecuado para descomponer problemas complejos, validar supuestos y producir informes estructurados en finlandés o inglés.
- Generación creativa y narrativa sin restricciones: el modo sin censura y la calibración con ficción erótica permiten usarlo en escritura creativa para adultos sin las advertencias y moralizaciones que introducen los modelos alineados convencionales.
- Despliegue en hardware de consumo: con 19,6 GB de pesos cuantizados y MTP especulativo, es viable en configuraciones de dos GPU de gama alta (por ejemplo, 2x RTX 5090) con tensor parallelism 2, lo que facilita prototipado local sin clústeres dedicados.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son medidas de velocidad del autor, no benchmarks de calidad académica. Se obtuvieron en un sistema con 2x RTX 5090, tensor parallelism 2, KV-cache FP8 y vLLM 0.29.0 o superior:

| Tarea | Velocidad (tok/s) | Latencia media |
|---|---|---|
| Respuesta factual corta (TTFT) | no disponible | 0,27 s |
| Texto creativo de longitud media | ~88 | 0,89 s |
| Prosa larga o ensayo | 146 | 2,97 s (375 tokens) |
| Ficción erótica | 110 | 2,72 s (300 tokens) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan 19,6 GB; con KV-cache FP8 y contexto largo, se recomienda un mínimo de 24 GB por GPU en configuraciones de dos GPU, y más margen si se usan contextos cercanos a 262.144 tokens.
- GPU recomendadas: el autor valida 2x RTX 5090 con tensor parallelism 2. También son adecuadas A100 80 GB, H100 80 GB o L40S en configuraciones de una o dos GPU según el contexto.
- Cabe en GPU de consumo: sí, en dos GPU de gama alta con al menos 24 GB cada una (RTX 5090, RTX 4090); en una sola GPU de 24 GB el contexto útil queda muy reducido y probablemente no quepa con KV-cache para secuencias largas.
- Opciones de despliegue: vLLM es el motor documentado y el único que aprovecha el MTP especulativo con la receta del autor. No se documentan recetas para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: TTFT de 0,27 s, 146 tok/s en prosa larga y 88 tok/s en texto creativo medio con la configuración de referencia (2x RTX 5090, TP=2, KV-cache FP8, tres tokens especulativos MTP).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TWIN-TURBO-Fable-Finnish-W4A16-AWQ | 27,8 B | 262.144 | Apache 2.0 | AWQ W4A16 | Hugging Face (90 descargas) |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored (modelo base) | 27,8 B | no disponible | Apache 2.0 según el derivado | BF16 original | Hugging Face |
| Qwen 3.5 base de 27 B (familia de referencia) | ~27 B | no disponible en la información | no disponible en la información | múltiples | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento de calidad con alternativas de la misma categoría. La comparación se limita a parámetros, contexto, licencia y formato de pesos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; la calibración con ficción erótica sin censura puede amplificar sesgos de contenido adulto y reducir filtros de seguridad en dominios sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el modo sin censura elimina advertencias y descargos, lo que incrementa el riesgo de que afirmaciones incorrectas se presenten con seguridad.
- Limitaciones de idioma: solo finlandés e inglés están declarados; el rendimiento en castellano u otras lenguas no está evaluado y probablemente sea inferior al de modelos multilingües nativos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es un derivado comunitario de Qwen 3.5 y conviene verificar la licencia original de la familia Qwen antes de un despliegue en producción.
- Dependencia de vLLM: la receta documentada y el aprovechamiento del MTP especulativo están ligados a vLLM 0.29.0 o superior; otros motores no están soportados oficialmente.
- Prefijos de razonamiento propietarios: los modos `{REASON:...}` dependen de la plantilla de chat del autor y no son estándar, lo que complica la portabilidad a otros frameworks.
- Contexto largo y memoria: usar los 262.144 tokens requiere hardware con margen suficiente; en configuraciones de consumo el contexto práctico será mucho menor.
- Madurez del checkpoint: 90 descargas y 0 likes en el momento de la consulta indican poca validación por parte de la comunidad; conviene evaluar en el dominio propio antes de adoptarlo.
- Técnicas no verificables: las referencias a ortogonalización SOMA/ARA y a la plantilla Kataguru Master Chat Template v1.0 no incluyen documentación técnica reproducible en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen3.8-27B-TWIN-TURBO-Fable-Finnish-W4A16-AWQ
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored
- Repositorio de vLLM (motor documentado): https://github.com/vllm-project/vllm
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
