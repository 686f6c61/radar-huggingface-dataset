# IteraCompute/IteraCoder-0.8B-Adaptive-MXFP4

## Resumen

IteraCoder-0.8B-Adaptive-MXFP4 es una versión cuantizada en formato OCP MXFP4 del modelo IteraCoder-0.8B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo de 873 millones de parámetros (0,8B) construido sobre la arquitectura Qwen3.5, especializado en generación de código, uso de herramientas (tool calling) y razonamiento adaptativo con modo de pensamiento. Esta variante concreta aplica cuantización de precisión mixta MXFP4 (grupo de 32, escalas E8M0) mediante la librería compressed-tensors, reduciendo el peso de 1,63 GiB a 0,95 GiB (-41,8 %) y manteniendo intactos en BF16 nativo los subsistemas multimodales (ViT de 12 bloques), las compuertas recurrentes Gated-DeltaNet y las cabezas de decodificación especulativa (MTP).

El modelo es relevante porque combina un tamaño muy reducido (apto para GPUs de consumo y dispositivos edge) con capacidades multimodales (image-text-to-text), razonamiento adaptativo y soporte de agentes SWE. La cuantización MXFP4 está pensada para ser multiplataforma: funciona en GPUs NVIDIA Blackwell de forma nativa, en RTX 30/40 y Hopper mediante kernels Marlin, y en GPUs AMD vía ROCm, lo que lo diferencia de alternativas propietarias como NVFP4.

La ficha se centra en esta build cuantizada, pero gran parte de las capacidades y del comportamiento provienen del modelo base BF16 IteraCoder-0.8B-Adaptive, afinado sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.5, con atención y capas recurrentes Gated-DeltaNet, torre visual ViT de 12 bloques y cabezas MTP para decodificación especulativa |
| Parametros totales | 873.438.784 (0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0 MSE); pesos lineales cuantizados a FP4, resto en BF16 nativo |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 638 tensores |
| Tamano del repositorio | 1,0 GB (pesos 0,95 GiB / 1,02 GB) |
| SQNR medio | 18,917 dB |
| Huella cuantizada (lineales) | 0,25 GiB |
| Huella BF16 nativa | 0,70 GiB |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5, que combina capas de atención con capas recurrentes lineales del tipo Gated-DeltaNet, lo que reduce el coste computacional en secuencias largas frente a un transformer denso convencional. Incluye además una torre visual de 12 bloques para entrada image-text-to-text y cabezas MTP (multi-token prediction) orientadas a decodificación especulativa. Esta build MXFP4 cuantiza únicamente las capas lineales, dejando en BF16 nativo los 153 tensores de `model.visual.*`, los 15 tensores `mtp.*`, las compuertas recurrentes (`in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`), embeddings y normalizaciones, lo que preserva la fidelidad de los subsistemas más sensibles.

El afinamiento del modelo base se realizó sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, que combina supervisión (SFT) y optimización por preferencias (ORPO), orientado a comportamiento de agente y razonamiento adaptativo. El modelo incorpora un modo de pensamiento con etiquetas think que puede abrirse o cerrarse según la dificultad de la tarea. La cuantización se documenta con telemetría por capa en `quantization-run.json` y verificación SHA256; el proceso reporta un SQNR medio de 18,917 dB, inferior al de la variante NVFP4 (20,476 dB) por el uso de grupos más gruesos (32 frente a 16) y escalas E8M0 en lugar de FP8-E4M3.

## Capacidades

- Generación de texto y código en inglés y chino, con especial énfasis en tareas de programación y resolución de problemas tipo SWE.
- Razonamiento adaptativo: activa o desactiva el modo de pensamiento (etiquetas think) según la tarea, con cierre correcto de la etiqueta en el 61,1 % de los casos en tareas `fast` (frente al 33,3 % del modelo base).
- Uso de herramientas y function calling, orientado a flujos de agente.
- Razonamiento multi-paso y comportamiento de agente SWE (edición de código, ejecución de comandos en entornos de prueba).
- Capacidades multimodales de entrada image-text-to-text gracias a la torre visual ViT de 12 bloques conservada en BF16.
- Decodificación especulativa mediante cabezas MTP, que aceleran la generación.
- Soporte multilingüe limitado a inglés y chino.

## Casos de uso

- Asistente de código en IDE: el modelo puede autocompletar y refactorizar funciones en Python y otros lenguajes, con modo de pensamiento activable para tareas complejas y desactivable para autocompletado rápido, lo que reduce la latencia en el flujo de edición.
- Agente SWE en pipelines de CI/CD: integrado como agente que lee trazas de error, propone parches y ejecuta tests en un entorno aislado, aprovechando el soporte de tool calling y el entrenamiento específico en tareas SWE.
- Automatización de revisión de código: dado un diff y el contexto del repositorio, el modelo genera comentarios de revisión y detecta regresiones, con la ventaja de un peso de 0,95 GiB que permite desplegarlo en la misma máquina que el runner.
- Asistente de atención al cliente técnica: gestiona conversaciones multi-turno en inglés o chino sobre incidencias de software, con capacidad de invocar APIs internas mediante function calling.
- Procesamiento de documentación con capturas: al aceptar entrada image-text-to-text, puede extraer información de diagramas o capturas de pantalla junto con texto para generar documentación técnica o responder preguntas.
- Despliegue en dispositivos edge o portátiles: con 0,95 GiB de pesos, cabe en GPUs de 2-4 GB y en portátiles con NVIDIA Blackwell, lo que permite asistentes de código locales sin conexión.
- Generación de tests unitarios: a partir de una firma de función y su docstring, el modelo produce casos de prueba, tarea para la que el modo de razonamiento adaptativo resulta útil al ajustar el esfuerzo según la complejidad.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan la build cuantizada con el modelo base Qwen3.5-0.8B en una evaluación determinista de 36 tareas con `max_new_tokens=512` y métrica Pass@1.

| Metrica | IteraCoder-0.8B-Adaptive-MXFP4 | Qwen3.5-0.8B (base) | Diferencia |
|---|---|---|---|
| Pass@1 global (36 tareas) | 33,3 % | 30,6 % | +2,8 pp |
| Pass@1 Python/SWE | No disponible (solo se indica +16,7 pp) | No disponible | +16,7 pp |
| Eficiencia de tokens de pensamiento | -26,4 % global; -32,8 % en tareas `fast` | Referencia | Mejora |
| Cierre de etiqueta think (tareas `fast`) | 61,1 % | 33,3 % | +27,8 pp |
| Latencia relativa | 1,18× más rápida | Referencia | Mejora |
| SQNR medio de cuantización | 18,917 dB | Referencia BF16 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB para los pesos en MXFP4, más overhead de activaciones y caché KV; en la práctica, cabe en GPUs de 2-4 GB.
- GPU recomendadas: NVIDIA Blackwell (soporte nativo MXFP4), RTX 30/40 y Hopper mediante kernels Marlin, y GPUs AMD vía ROCm.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, RTX 3050, RTX 4060, RTX 4090) y en portátiles con Blackwell.
- Opciones de despliegue: vLLM (soporte documentado en la model card), con kernels Marlin para RTX 30/40 y Hopper; no se mencionan otras opciones como llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: la model card reporta una mejora de latencia de 1,18× frente al modelo base, atribuida a la reducción de tokens de pensamiento; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-0.8B-Adaptive-MXFP4 | 0,8B | No disponible | MXFP4 (0,95 GiB) | Apache 2.0 | Multiplataforma (NVIDIA + AMD), SQNR 18,917 dB |
| IteraCoder-0.8B-Adaptive-NVFP4 | 0,8B | No disponible | NVFP4 (0,96 GiB) | Apache 2.0 | Solo NVIDIA Blackwell, SQNR 20,476 dB |
| IteraCoder-0.8B-Adaptive (BF16) | 0,8B | No disponible | BF16 (1,63 GiB) | Apache 2.0 | Referencia de fidelidad, mayor huella |
| Qwen3.5-0.8B | 0,8B | No disponible | BF16 | No disponible | Base del afinamiento; Pass@1 30,6 % frente a 33,3 % |

No se dispone de datos de benchmarks ni de contexto para comparar con otras familias de modelos de código de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce una pérdida de fidelidad medible (SQNR 18,917 dB, 1,56 dB por debajo de la variante NVFP4); en tareas de razonamiento numérico o código de precisión puede degradar ligeramente los resultados frente al modelo BF16.
- El soporte de kernels está condicionado al hardware: en GPUs sin soporte MXFP4 nativo o Marlin puede requerir rutas de ejecución alternativas con menor rendimiento.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos de 0,8B, especialmente en tareas de razonamiento largo o con contexto extenso.
- El cierre correcto de las etiquetas think en tareas `fast` es del 61,1 %, por lo que en un 38,9 % de los casos el modo de pensamiento podría no cerrarse correctamente, lo que exige validación en producción.
- Sesgos conocidos: no se documentan en la información disponible, pero al entrenarse sobre datos de código y agentes puede heredar sesgos de esos corpus.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las licencias de los datos de entrenamiento del modelo base.
- El modelo tiene solo 39 descargas y 0 likes en el momento de la ficha, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-MXFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-NVFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
