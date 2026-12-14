# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF es un repositorio de cuantizaciones GGUF en formato `IQ4_NL` (con protección de tensores de salida y embeddings en `Q8_0`) publicado por el usuario ggufvault a partir del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`. El modelo original pertenece a la línea derivada de `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`, un modelo de aproximadamente 9.41 mil millones de parámetros con arquitectura `Qwen3_5ForConditionalGeneration`, orientado a generación de texto y razonamiento.

La relevancia de esta publicación es práctica: ofrece un artefacto listo para ejecutar en local con llama.cpp, Ollama, LM Studio, Jan o KoboldCpp, con un único archivo de 6.39 GB que cabe en GPU de consumo con aproximadamente 7.8 GB de VRAM disponible. La model card documenta el formato de prompt ChatML, el esquema de tool calling y configuraciones de despliegue, pero no aporta datos sobre longitud de contexto nativa, composición del dataset de entrenamiento ni resultados de benchmarks.

La etiqueta "UNCENSORED" del nombre indica que el modelo base ha sido modificado para reducir los filtros de rechazo, lo que debe tenerse en cuenta en cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parametros totales | 9.41B (9.197.093.888 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan `-c 8192`) |
| Tipos de cuantizacion | IQ4_NL (iMatrix, ~4.50 bpw), con tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo principal: `DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic.i1-IQ4_NL.gguf`, 6.39 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un transformer de 9.41B parámetros. Los tags del repositorio indican que el modelo base se construyó mediante destilación (`distillation`), ajuste supervisado (`sft`), aprendizaje por refuerzo (`rl`) y `gspo`, además de incorporar `mtp` (multi-token prediction) y estar orientado a matemáticas (`math`). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación.

La cuantización se realizó con llama.cpp usando matrices de importancia (`imatrix`) y el esquema no lineal `IQ4_NL`, que según el autor rinde por encima de `Q4_K_S` con un tamaño similar. Los tensores de salida y de embedding se mantienen en `Q8_0` para preservar precisión. El prefijo `i1` identifica la edición iMatrix del autor ggufvault.

## Capacidades

- Generación de texto conversacional en formato ChatML.
- Razonamiento y matemáticas (tags `reasoning`, `math`), con posible modo de pensamiento mediante etiquetas think.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de nombre y argumentos, documentado en la model card.
- Capacidades multilingües declaradas para inglés, chino, coreano, japonés, español y ruso.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Compatibilidad con servidor OpenAI-compatible (`llama-server`) y con `--jinja` para tool calling nativo.
- Variante "UNCENSORED": el modelo base reduce los rechazos ante peticiones sensibles.

## Casos de uso

- Asistente local de programación: el modelo puede ejecutarse con `llama-server` y `--jinja` para exponer una API OpenAI-compatible y usarse desde editores o extensiones de IDE, aprovechando el soporte de tool calling para invocar herramientas del entorno.
- Atención al cliente en despliegue on-premise: con 6.39 GB de pesos y unos 7.8 GB de VRAM, puede alojarse en una estación de trabajo sin GPU de datacenter, gestionando conversaciones multi-turno en varios idiomas (en, zh, ko, ja, es, ru).
- Procesamiento de documentos en español: el modelo declara soporte de español, por lo que puede emplearse para resumen, extracción y reescritura de textos en ese idioma en entornos sin conexión.
- Razonamiento matemático asistido: los tags `math` y `reasoning` sugieren uso en resolución de problemas paso a paso, útil en herramientas educativas o de análisis técnico.
- Automatización de agentes con herramientas: el formato `<tool_call>` permite integrar el modelo en pipelines que consulten APIs externas, bases de datos o sistemas de archivos mediante function calling.
- Prototipado y evaluación de modelos en local: al ser un GGUF cuantizado con imatrix, es adecuado para pruebas rápidas en LM Studio u Ollama antes de decidir un despliegue mayor.
- Generación de contenido sin filtros en investigación: la variante UNCENSORED puede usarse en estudios sobre comportamiento de modelos o generación creativa, siempre con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7.8 GB mínimos para el archivo IQ4_NL de 6.39 GB, según la tabla de la model card (tamaño del archivo más 1-2 GB para KV-cache y overhead).
- GPU recomendadas: no especificadas en la información disponible; por el tamaño, cabría en GPU de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080) y en GPUs de datacenter como A100 o H100 con holgura.
- Cabe en GPU de consumo: sí, con al menos ~8 GB de VRAM disponibles; la model card recomienda offload completo (`-ngl 99`) y Flash Attention cuando esté soportado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y `llama-swap`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base pertenece a la familia Qwen3.5 de 9B parámetros, pero no se han facilitado cifras de rendimiento que permitan una comparación rigurosa con alternativas como Qwen3 8B, Llama 3.1 8B o Mistral 7B.

## Limitaciones y advertencias

- La variante UNCENSORED reduce los filtros de rechazo del modelo base, lo que puede producir contenido inapropiado o no seguro; requiere supervisión en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- La longitud de contexto nativa no está documentada; los ejemplos usan 8192 tokens, pero no se confirma si es el máximo soportado.
- El modelo está orientado a generación de texto; no se declaran capacidades de visión, audio ni multimodalidad.
- La licencia Apache 2.0 permite uso comercial, pero la modificación "UNCENSORED" puede implicar responsabilidades adicionales según el contexto de uso.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de estabilidad.
- La model card está truncada en la información proporcionada (la guía de memoria y la sección de K-Quant vs I-Quant aparecen incompletas), por lo que pueden faltar detalles operativos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
