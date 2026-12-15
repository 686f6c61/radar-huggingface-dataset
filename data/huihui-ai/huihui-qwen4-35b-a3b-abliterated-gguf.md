# huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una variante sin censura (mediante abliteration) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario huihui-ai. Se trata de una arquitectura MoE (Mixture of Experts) de tipo transformer con capacidad image-text-to-text, es decir, acepta tanto texto como imágenes como entrada y genera texto. El modelo base declara 35B de parámetros totales con 3B activos por token, aunque los metadatos del Hub reportan 19.105.054.720 parámetros de pesos completos.

La abliteration se aplicó únicamente a las capas 3–31 (indexadas desde 0), eliminando la dirección de rechazo del modelo base para reducir las negativas a responder. El repositorio distribuye cuantizaciones GGUF en múltiples variantes (unsloth, ISTA-DASLab con GSQ-RCO, ukisai-Swift) y ofrece un parche para convertir cuantizaciones existentes del modelo base sin re-descargar pesos. Con más de 1,3 millones de descargas y 418 likes, es relevante para quienes necesitan un modelo MoE multimodal eficiente en tokens, orientado a razonamiento, uso agéntico y terminal-bench, ejecutable en llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 35B (según nombre del modelo); 19.105.054.720 parámetros de pesos completos según metadatos del Hub |
| Parametros activos | 3B (según nombre del modelo, A3B) |
| Longitud de contexto | 262.144 tokens (según ejemplo de llama-cli con `-c 262144`) |
| Tipos de cuantizacion | GGUF en múltiples variantes: unsloth (UD-IQ1_S a BF16), ISTA-DASLab GSQ-RCO, ukisai-Swift GSQ-RCO, mixed-precision |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE dentro de un transformer multimodal con pipeline image-text-to-text. El modelo activa 3B parámetros por token sobre un total de 35B, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Los tags indican capacidades de razonamiento con "efficient-thinking" y "token-efficient", además de post-training orientado a uso agéntico y terminal-bench.

La variante abliterated se genera mediante la técnica de abliteration, que identifica y proyecta fuera la dirección de rechazo en los pesos. En este caso solo se ablacionaron las capas 3–31 (indexadas desde 0), lo que constituye una implementación de prueba de concepto sin TransformerLens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think) con enfoque en eficiencia de tokens.
- Capacidad multimodal image-text-to-text: procesa imágenes junto con texto.
- Razonamiento matemático y generación de código (inferido de los tags de reasoning y terminal-bench; no hay benchmarks publicados que lo confirmen).
- Soporte de uso agéntico y multi-step reasoning, con orientación a tareas de terminal.
- Compatible con tool calling y function calling (inferido del tag agentic; no confirmado explícitamente en la model card).
- Ejecución en llama.cpp y Ollama mediante cuantizaciones GGUF.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de terminal y automatización agéntica: el modelo está orientado a terminal-bench y uso agéntico, por lo que puede integrarse en flujos que ejecutan comandos y razonan paso a paso con 3B parámetros activos, manteniendo latencia baja.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en pipelines de extracción de información.
- Generación de código en entornos controlados: con contexto de hasta 262.144 tokens puede analizar repositorios completos y generar parches, aunque su uso en producción requiere revisión manual por la falta de filtrado de seguridad.
- Investigación sobre seguridad y alineación: la variante abliterated es útil para estudiar cómo la eliminación de la dirección de rechazo afecta al comportamiento, comparando con el modelo base.
- Evaluación de cuantizaciones GGUF: el repositorio ofrece variantes de múltiples proveedores (unsloth, ISTA-DASLab, ukisai-Swift) y un parche para reutilizar cuantizaciones existentes, lo que permite comparar calidad y tamaño en entornos con recursos limitados.
- Despliegue local en hardware de consumo: las cuantizaciones de baja precisión (UD-IQ1_S) permiten ejecutar el modelo en equipos con VRAM limitada mediante llama.cpp u Ollama.
- Chat multi-turno de contexto largo: la ventana de 262.144 tokens permite conversaciones extensas o análisis de corpus largos en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 19,1B parámetros de pesos, una cuantización de 1 bit (UD-IQ1_S) ocuparía aproximadamente 2,4 GB de pesos; una de 4 bits rondaría los 10–11 GB; BF16 requeriría unos 38 GB. Estas cifras son estimaciones basadas en el tamaño de pesos, no datos publicados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo con cuantizaciones bajas (por ejemplo, series RTX con 12–24 GB) y en GPUs de datacenter (A100, H100) para BF16.
- Cabe en consumer GPU: sí, con cuantizaciones GGUF de baja precisión; no disponible el detalle exacto por modelo de GPU.
- Opciones de despliegue: llama.cpp (ejemplo oficial con `-c 262144`), Ollama (`ollama run huihui_ai/Qwen4-abliterated`), y compatibilidad con endpoints (tag endpoints_compatible). vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos (19,1B pesos en Hub) | 262.144 tokens | apache-2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 (heredada) | GGUF en Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido por la abliteration: puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, menores ni aplicaciones que requieran alta seguridad.
- La model card recomienda uso en investigación, pruebas o entornos controlados, evitando producción o aplicaciones comerciales de cara al público.
- Se recomienda monitorización en tiempo real y revisión manual de las salidas.
- No hay garantías de seguridad por defecto; el autor declara no responsabilizarse de las consecuencias de su uso.
- La abliteration solo cubre las capas 3–31 (indexadas desde 0), por lo que el comportamiento en otras capas no está modificado.
- Riesgo de alucinación: no disponible en la información proporcionada, aunque es inherente a los modelos de lenguaje.
- Idiomas soportados: no disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero las advertencias de la model card desaconsejan su uso en producción pública.

## Enlaces

- Hugging Face: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de abliteration (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- Parche unsloth: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF/tree/main/patch-unsloth
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentación unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Cuantizaciones ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones ukisai-Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
