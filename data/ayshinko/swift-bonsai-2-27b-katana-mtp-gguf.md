# ayshinko/Swift-Bonsai-2-27B-Katana-MTP-GGUF

## Resumen

Swift Bonsai 2 27B — KATANA MTP GGUF es un empaquetado comunitario en formato GGUF del modelo Swift Bonsai 2, una variante afinada para eficiencia de razonamiento sobre Ternary Bonsai 2 27B de PrismML, que a su vez deriva de Qwen3.8-27B. Lo publica ayshinko como proyecto independiente de ingeniería y optimización GGUF, no como modelo fundacional propio. Su interés práctico radica en combinar una cuantización ternaria agresiva (PTQ1_0, 1,75 bits por peso) con una cabeza MTP de decodificación especulativa, logrando un único archivo de 6,4 GB que cabe en GPUs de consumo.

El modelo conserva la arquitectura híbrida del linaje Bonsai 2 (atención del familia Qwen2.5 más capas SSM Mamba2), identificada en llama.cpp con la clave `qwen35`, e incorpora capacidades multimodales de imagen a texto según el pipeline declarado. La integración KATANA añade la cabeza MTP para generar tokens especulativos y acelerar la inferencia local en hardware compatible, además de perfiles de ejecución preconfigurados.

Es relevante ahora porque demuestra una vía realista de ejecutar un modelo de 27.320.697.856 parámetros en una GPU de 12 GB (RTX 4070 SUPER) con contexto de 40.960 tokens, gracias a la compresión ternaria y a la decodificación especulativa. La licencia es comunitaria y personalizada (prism-bonsai-community), lo que exige revisión legal antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención Qwen2.5-family y capas SSM Mamba2; identificador GGUF `qwen35`; cabeza MTP integrada |
| Parámetros totales | 27.320.697.856 (dato real de safetensors) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 40.960 tokens (perfil recomendado por el autor) |
| Tipos de cuantización | PTQ1_0 ternaria a 1,75 bpw (tipo custom 143 de Prism, group size 128 con transformada de Hadamard); cabeza MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | prism-bonsai-community (licencia `other` con enlace a NOTICE.md) |
| Formato de pesos | GGUF (archivo único `Swift-Bonsai-2-27B-Katana-PTQ1_0-MTP-Q8_0.gguf`, 6.397.969.728 bytes) |

## Arquitectura y entrenamiento

El backbone es Swift Bonsai 2 de UkisAI, un ajuste fino orientado a eficiencia de razonamiento sobre Ternary Bonsai 2 27B de PrismML, derivado originalmente de Qwen3.8-27B. La estructura de capas es híbrida: combina atención del familia Qwen2.5 con capas de espacio de estados Mamba2, lo que reduce el coste de atención en contextos largos. El identificador de arquitectura en GGUF es `qwen35`, clave que llama.cpp usa para seleccionar los kernels correctos de esta estructura híbrida heredada del GGUF de PrismML.

La cuantización del backbone es PTQ1_0: ternaria a 1,75 bits por peso con group size 128 y transformada de Hadamard, aplicada a 402 tensores que cubren las matrices de pesos principales. Sobre esta base, la integración KATANA añade una cabeza MTP (Multi-Token Prediction) cuantizada en Q8_0 que actúa como mecanismo de decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el linaje original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 40.960 tokens.
- Razonamiento con cadena de pensamiento reducida respecto al Bonsai 2 original, gracias al ajuste de eficiencia de Swift Bonsai 2.
- Procesamiento multimodal de imagen a texto (pipeline `image-text-to-text`, soporte de proyector de visión `--mmproj` en llama.cpp).
- Decodificación especulativa mediante cabeza MTP, con modos `mtp` y `draft-mtp` y longitud de borrador configurable.
- Compatibilidad con la API OpenAI en el servidor de llama.cpp (`http://127.0.0.1:8080/v1`).
- Soporte de adaptadores LoRA externos con escala configurable, incluido un LoRA "uncensored" opcional de ORCARouter.
- Variante afinada sin censura (etiqueta `uncensored`), orientada a uso local sin filtros por defecto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el archivo de 6,4 GB con cuantización ternaria permite ejecutar un modelo de 27B en una RTX 4070 SUPER de 12 GB con 99 capas en GPU y contexto de 40.960 tokens, ideal para desarrolladores que quieren privacidad sin depender de la nube.
- Asistente conversacional de contexto largo: con 40.960 tokens de ventana se pueden mantener sesiones extensas o procesar documentos largos completos sin truncar, usando el servidor OpenAI-compatible de llama.cpp como backend.
- Análisis de imágenes en local: el pipeline image-text-to-text y el proyector de visión permiten describir, resumir o extraer información de capturas, diagramas y documentos escaneados sin enviar datos a terceros.
- Aceleración de prototipos con decodificación especulativa: la cabeza MTP con modo `draft-mtp` y longitud de borrador 1 o 2 reduce la latencia por token en hardware compatible, útil para demos interactivas y pruebas de latencia.
- Personalización mediante LoRA: el soporte de `--lora-scaled` con puntuación A/B permite adaptar el modelo a dominios concretos (estilo, jerga técnica, formato de salida) sin reentrenar el backbone ternario.
- Investigación sobre cuantización extrema: sirve como banco de pruebas para estudiar la pérdida de calidad de PTQ1_0 a 1,75 bpw frente a cuantizaciones de 4 y 8 bits en tareas de razonamiento y visión.
- Despliegue en estaciones Linux con NVIDIA: la integración con GGUFly (TUI de terminal) facilita la gestión de perfiles, el ciclo de vida del servidor y la monitorización de VRAM en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 6,4 GB; con KV cache en q8_0 para K y V, batch 2048 y contexto de 40.960 tokens, el perfil del autor está validado en una RTX 4070 SUPER de 12 GB.
- GPU recomendadas: RTX 4070 SUPER 12 GB como mínimo validado; GPUs con más VRAM (RTX 4090 24 GB, A100 40/80 GB, H100) permiten mayor contexto, batch o longitud de borrador MTP sin recortes.
- Cabe en GPU de consumo: sí, en la RTX 4070 SUPER de 12 GB con el perfil recomendado; en GPUs de 8 GB probablemente haya que reducir contexto o descargar capas a CPU.
- Opciones de despliegue: llama.cpp con el fork PrismML/Bonsai (obligatorio para PTQ1_0) y soporte CUDA; GGUFly como gestor recomendado en Linux x86_64; API OpenAI-compatible en el puerto 8080. Ollama, vLLM y TGI no están confirmados como compatibles con el tipo de cuantización PTQ1_0.
- Latencia y throughput: no disponibles de forma numérica; la cabeza MTP en modo `draft-mtp` con borrador 1 o 2 se describe como potencialmente más rápida, a costa de más VRAM.
- Requisitos de sistema: Bash 4.4+, `gum`, `curl`, `jq`, Python 3.8+ y driver NVIDIA R525+ para GGUFly.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Bonsai 2 27B KATANA MTP (este) | 27,3B | 40.960 | PTQ1_0 ternaria 1,75 bpw + MTP Q8_0 | prism-bonsai-community | GGUF en HF, 1.100 descargas |
| Ternary Bonsai 2 27B (PrismML) | 27B (linaje) | no disponible | Ternaria PTQ1_0 | prism-bonsai-community | GGUF en HF |
| Swift Bonsai 2 (UkisAI) | 27B (linaje) | no disponible | no disponible | no disponible | HF |
| Qwen3.8-27B (modelo base del linaje) | 27B (linaje) | no disponible | múltiples | no disponible | HF |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización ternaria a 1,75 bpw introduce pérdida de calidad frente al modelo en precisión completa; el autor afirma mantener "fuerte calidad de salida" sin aportar métricas que lo respalden.
- Requiere un fork específico de llama.cpp (PrismML/Bonsai) para el tipo PTQ1_0; las builds estándar de llama.cpp, Ollama o vLLM pueden no cargar el archivo.
- La licencia prism-bonsai-community es personalizada y remite a un NOTICE.md; es imprescindible revisar sus términos antes de cualquier uso comercial o redistribución.
- El modelo está etiquetado como `uncensored` y admite un LoRA sin censura opcional; esto implica mayor riesgo de generar contenido inapropiado y exige filtros o políticas de uso en producción.
- Riesgo de alucinación inherente a los modelos de 27B, agravado por la compresión ternaria; no se han publicado evaluaciones de fiabilidad.
- No hay información sobre idiomas soportados, sesgos conocidos ni evaluaciones de seguridad.
- El proyecto es una integración comunitaria independiente, no afiliada a PrismML ni a Mirai Labs, sin garantías de mantenimiento a largo plazo.
- El contexto de 40.960 tokens es un valor de perfil recomendado, no necesariamente el máximo arquitectónico; ampliarlo depende de la VRAM disponible.
- La fecha de creación del repositorio (2026-09-24) y la de actualización (2026-12-10) deben verificarse en la página de Hugging Face por si la información estuviera desactualizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayshinko/Swift-Bonsai-2-27B-Katana-MTP-GGUF
- Backbone Swift Bonsai 2 (UkisAI): https://huggingface.co/ukisai/Swift-Bonsai-2
- Ternary Bonsai 2 27B GGUF (PrismML): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Licencia prism-bonsai-community (NOTICE.md): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/main/NOTICE.md
- GGUFly (gestor de modelos GGUF): https://github.com/Ayshinko/ggufly
- GGUFly para Windows (versión temprana): https://github.com/Ayshinko/ggufly/releases/tag/windows-v0.1.0
- Perfil del autor: https://huggingface.co/ayshinko
