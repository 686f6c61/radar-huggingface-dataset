# MarlzRana/Qwen3.8-27B-opencode-adapted-FP8

## Resumen

Qwen3.8-27B-opencode-adapted-FP8 es una versión cuantizada en FP8 del modelo harness-hub/Qwen3.8-27B-opencode-adapted, publicada por el usuario MarlzRana. Se trata de un checkpoint derivado que fusiona el adaptador de harness-hub sobre el modelo base Qwen/Qwen3.8-27B y posteriormente lo cuantiza con llm-compressor, aplicando la misma receta que la versión oficial Qwen/Qwen3.8-27B-FP8. El resultado es un modelo de 27.781.427.952 parámetros (unos 27,8 mil millones) con pesos en FP8 (e4m3) y escalas por bloques de 128x128.

El interés de esta publicación es fundamentalmente práctico: al conservar el mismo layout y el mismo `quantization_config` que la versión FP8 oficial de Qwen, el checkpoint es cargable en cualquier infraestructura que soporte aquel, incluidos SGLang y vLLM sobre GPUs sin soporte nativo de FP8 mediante el fallback weight-only Marlin. Esto permite desplegar el modelo adaptado con un consumo de memoria reducido respecto al BF16, manteniendo la compatibilidad con el ecosistema de inferencia existente.

La relevancia del modelo deriva de su doble naturaleza: por un lado, hereda las capacidades del Qwen3.8-27B (arquitectura qwen3_5, con torre de visión y módulos de atención lineal según se deduce de las proyecciones excluidas de la cuantización); por otro, incorpora el adaptador "opencode" de harness-hub, orientado presumiblemente a tareas de generación de código y uso en entornos de agente. La licencia Apache 2.0 facilita su uso comercial, aunque la información publicada sobre el mismo es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer; incluye torre de visión y módulos de atención lineal, según las proyecciones excluidas de la cuantización) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (e4m3) con escalas por bloques de 128x128; cuantización dinámica de activaciones por grupo de tokens; embeddings, `lm_head`, torre de visión, `linear_attn.in_proj_a/b` y `mtp.fc` permanecen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (61,8 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, de arquitectura qwen3_5. La model card del checkpoint cuantizado no detalla la composición del dataset de entrenamiento ni el número de tokens, ni si hubo fases de RLHF o DPO. Los tags y la descripción indican que el modelo base es un merge del adaptador harness-hub/Qwen3.8-27B-opencode-adapted sobre Qwen/Qwen3.8-27B, es decir, un ajuste fino orientado a un "harness" de código (opencode), sin que se especifiquen los datos de dicho ajuste.

La innovación técnica documentada es la cuantización: se aplica FP8 (e4m3) a los pesos con escalas de bloque 128x128 y cuantización dinámica de activaciones por grupo de tokens, siguiendo la receta de Qwen/Qwen3.8-27B-FP8. Se excluyen de la cuantización los embeddings, el `lm_head`, la torre de visión, las proyecciones `linear_attn.in_proj_a/b` y `mtp.fc`, que permanecen en BF16. La presencia de `mtp.fc` sugiere soporte de multi-token prediction (decodificación especulativa), y la de `linear_attn` apunta a capas de atención lineal híbridas, aunque la model card no lo desarrolla.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.8-27B, sin detalles adicionales publicados.
- Generación de código: el adaptador "opencode" y el tag `harness-adapter` indican un ajuste orientado a tareas de programación y entornos de agente de código.
- Visión: la arquitectura incluye una torre de visión (excluida de la cuantización), por lo que se infiere soporte de entrada multimodal, aunque no se documenta explícitamente.
- Tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información publicada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Multi-token prediction: la presencia del módulo `mtp.fc` en BF16 sugiere soporte de decodificación especulativa, sin confirmación explícita.

## Casos de uso

- Asistencia de código en IDE o CLI: el adaptador opencode sugiere un ajuste específico para flujos de trabajo de programación; el modelo puede integrarse en herramientas de autocompletado y generación de parches.
- Despliegue en GPUs sin soporte nativo de FP8: gracias al fallback weight-only Marlin de vLLM y SGLang, el checkpoint puede servirse en hardware Ampere o anterior manteniendo la compatibilidad con el layout oficial.
- Servicio de inferencia de bajo coste: la cuantización FP8 reduce la huella de memoria frente a BF16, lo que permite servir un modelo de 27,8B parámetros con menos GPUs o en GPUs de gama alta de consumo.
- Pipelines de agentes de código: si el adaptador conserva las capacidades de tool calling del base, podría emplearse en tareas de edición de repositorios y ejecución de comandos, aunque esto no está documentado.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir la degradación de FP8 frente a BF16 en un modelo ajustado a código.
- Prototipado multimodal: la torre de visión en BF16 permite experimentar con entradas de imagen sin cuantizar esa parte del modelo, aunque la capacidad no está confirmada en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos FP8 y 27,8B parámetros, el checkpoint ronda los 28 GB solo en pesos; los módulos en BF16 (embeddings, `lm_head`, torre de visión, `mtp.fc`) añaden varios GB. Se estima un mínimo de 32-40 GB de VRAM para inferencia, más caché KV según contexto.
- GPU recomendadas: H100, H200, L40S y A100 80 GB para FP8 nativo; A100 40 GB y GPUs Ampere sin FP8 nativo mediante el fallback Marlin de vLLM o SGLang.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin offloading; sería necesario cuantizar adicionalmente a 4 bits, lo que no se ofrece en este repositorio.
- Opciones de despliegue: vLLM y SGLang (compatibles con el layout y `quantization_config` de Qwen/Qwen3.8-27B-FP8); llama.cpp y Ollama no están confirmados para este formato FP8.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarlzRana/Qwen3.8-27B-opencode-adapted-FP8 | 27,8B | no disponible | FP8 (e4m3) | Apache 2.0 | Hugging Face (23 descargas) |
| harness-hub/Qwen3.8-27B-opencode-adapted | no disponible | no disponible | BF16 (presumible) | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 | no disponible | no disponible | FP8 (e4m3) | no disponible | Hugging Face (oficial) |
| Qwen/Qwen3.8-27B | no disponible | no disponible | BF16 | no disponible | Hugging Face (oficial) |

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta contexto, idiomas, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente al base.
- Modelo derivado de un adaptador de terceros: el ajuste "opencode" no está descrito; su comportamiento puede diferir del Qwen3.8-27B oficial y no ha pasado por una validación pública.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks no puede cuantificarse.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset del adaptador, desconocidos.
- Cuantización FP8: puede introducir degradación en tareas sensibles a la precisión numérica (matemáticas, código de precisión), no medida en esta publicación.
- Licencia Apache 2.0 declarada, pero la procedencia del adaptador harness-hub no está verificada; conviene comprobar la licencia del modelo base y del adaptador antes de uso comercial.
- Repositorio con 0 likes y 23 descargas: sin validación comunitaria; no se recomienda para producción sin evaluación propia.
- Compatibilidad: solo confirmada con vLLM y SGLang en el layout de Qwen FP8; otros runners pueden no cargar el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/MarlzRana/Qwen3.8-27B-opencode-adapted-FP8
- Modelo base (adaptador): https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión FP8 oficial de referencia: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Herramienta de cuantización: https://github.com/vllm-project/llm-compressor
