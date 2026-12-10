# avgrocketman/Nanbeige4.3-3B-FP8-temp

## Resumen

Nanbeige4.3-3B-FP8-temp es una cuantización en FP8 del modelo Nanbeige4.3-3B, desarrollado originalmente por el equipo Nanbeige. Este repositorio concreto lo publica el usuario avgrocketman y contiene los pesos en formato FP8 (E4M3) con cuantización por bloques de 128×128 y cuantización dinámica de activaciones, además de caché KV en `fp8_e4m3`. El objetivo es reducir el espacio en memoria y acelerar la inferencia en GPUs NVIDIA con Tensor Cores FP8 nativos (Hopper, Ada Lovelace y Blackwell) sin renunciar a la ventana de contexto del modelo base.

El modelo base es un transformer de aproximadamente 3.000 millones de parámetros no de embedding (4.169.800.704 parámetros totales según los safetensors) con una longitud de contexto de hasta 524.288 tokens (512K). Está orientado a generación de texto, razonamiento con modo thinking, uso de herramientas y tareas de agente, y soporta inglés y chino. La licencia es Apache 2.0.

La relevancia de esta ficha radica en que el checkpoint FP8 permite desplegar un modelo de contexto muy largo en una sola GPU con motores como SGLang o vLLM, usando parsers de razonamiento y de tool calling específicos de Nanbeige. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse una publicación reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); pesos cuantizados en FP8 E4M3 con bloques 128×128 y activaciones dinámicas |
| Parametros totales | 4.169.800.704 (según safetensors); 3B parámetros no de embedding según la model card |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | FP8 E4M3 (pesos por bloques 128×128, activaciones dinámicas); caché KV `fp8_e4m3`; existen variantes BF16, INT8, INT4, GGUF y DFlash2 del modelo base |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de 4,84 GiB); requiere `trust_remote_code` y código personalizado |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de aproximadamente 3B parámetros no de embedding con soporte de contexto de hasta 512K tokens. Esta publicación no entrena un modelo nuevo: aplica cuantización FP8 post-entrenamiento sobre los pesos del modelo base, con cuantización por bloques de 128×128 en pesos (formato E4M3) y cuantización dinámica de activaciones. Además, el checkpoint está preparado para usar caché KV en `fp8_e4m3`, lo que reduce el consumo de memoria durante la inferencia con contextos largos.

La model card del repositorio no detalla la composición del dataset de entrenamiento del modelo base, el número de tokens utilizados ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones arquitectónicas internas más allá de las funcionalidades expuestas en la plantilla de chat: modo thinking activable, preservación del razonamiento entre turnos y soporte de herramientas con formato XML o JSON. Cualquier dato sobre el proceso de entrenamiento original debe consultarse en la model card del modelo base Nanbeige/Nanbeige4.3-3B.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo thinking activable mediante `enable_thinking` (True por defecto) y modo rápido sin thinking (False).
- Preservación del razonamiento entre turnos con `preserve_thinking`, útil en conversaciones multi-turno y agentes.
- Tool calling / function calling mediante el parámetro `tools` y `tool_call_format`, con formatos XML (recomendado) y JSON.
- Tareas de agente y razonamiento multi-paso, con ajustes de muestreo específicos (temperatura 1.0, top_p 0.95, top_k 20, hasta 65.536 tokens nuevos).
- Manejo de contextos muy largos de hasta 512K tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Integración con SGLang y vLLM mediante parsers de razonamiento y tool calling (`nanbeige` en SGLang; `qwen3` y `qwen3_coder` en vLLM).
- No se mencionan capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus hasta 512K tokens de ventana, manteniendo el hilo gracias a `preserve_thinking` en escenarios de soporte prolongado.
- Agentes con uso de herramientas: con `tools` y `tool_call_format` en XML, se puede integrar en orquestadores que encadenen llamadas a APIs, consultas a bases de datos y acciones sobre sistemas externos.
- Análisis de documentos extensos: la ventana de 512K tokens permite procesar contratos, informes o expedientes completos en una sola pasada sin fragmentación agresiva.
- Generación y revisión de código en pipelines: el soporte de tool calling y los parsers de vLLM (`qwen3_coder`) permiten integrarlo en flujos de CI/CD para sugerencias, revisiones o generación de parches.
- Razonamiento matemático y analítico: el modo thinking con temperatura 0.6 y hasta 131.072 tokens nuevos está pensado para tareas de razonamiento y chat que requieren cadenas de deducción largas.
- Despliegue en una sola GPU con FP8: gracias al checkpoint de 4,84 GiB y la caché KV en `fp8_e4m3`, es adecuado para servir en GPUs Hopper, Ada Lovelace o Blackwell con SGLang o vLLM, reduciendo costes de infraestructura.
- Asistentes bilingües inglés-chino: útil para organizaciones que operan en ambos idiomas y necesitan un único modelo para soporte, documentación o atención interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 4,84 GiB; con caché KV en `fp8_e4m3` y overhead de runtime, se recomienda al menos 12-16 GB de VRAM para contextos moderados, y bastante más para aprovechar los 512K tokens de contexto.
- GPUs recomendadas: NVIDIA Hopper (H100, H800, H20), Ada Lovelace (L40S, RTX 4090) y Blackwell (SM89+), por sus Tensor Cores FP8 nativos.
- Cabe en GPU de consumo: sí, en RTX 4090 (Ada Lovelace) al ser compatible con FP8; en GPUs sin soporte FP8 nativo el checkpoint no es adecuado.
- Opciones de despliegue: SGLang y vLLM, ambos con `--trust-remote-code`; SGLang con `--kv-cache-dtype fp8_e4m3`, `--reasoning-parser nanbeige` y `--tool-call-parser nanbeige`; vLLM con `--kv-cache-dtype fp8`, `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`. También existe una variante GGUF del modelo base para otros entornos.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-FP8-temp (esta ficha) | 4.169.800.704 totales (3B no embedding) | 512K | FP8 E4M3, KV fp8_e4m3 | Apache 2.0 | Hugging Face (avgrocketman) |
| Nanbeige4.3-3B (base) | 3B no embedding | 512K | BF16 | Apache 2.0 | Hugging Face (Nanbeige) |
| Nanbeige4.3-3B-INT8 | 3B no embedding | 512K | INT8 | Apache 2.0 | Hugging Face (Nanbeige) |
| Nanbeige4.3-3B-GGUF | 3B no embedding | 512K | GGUF (varias) | Apache 2.0 | Hugging Face (Nanbeige) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otras familias con parámetros y contexto similares.

## Limitaciones y advertencias

- La cuantización FP8 puede introducir degradación en la calidad de las respuestas frente al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-10), por lo que carece de validación comunitaria.
- El autor del repositorio (avgrocketman) no es el equipo original de Nanbeige; conviene verificar la integridad de los pesos antes de usarlos en producción.
- Requiere GPUs con soporte FP8 nativo (Hopper, Ada Lovelace, Blackwell); en GPUs anteriores el checkpoint no es adecuado.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en tareas de razonamiento complejo o contextos muy largos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero debe respetarse la atribución correspondiente y verificar la licencia del modelo base.
- El despliegue requiere `--trust-remote-code` y código personalizado (`custom_code`), lo que implica ejecutar código del repositorio; audítese antes de usarlo en entornos sensibles.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/avgrocketman/Nanbeige4.3-3B-FP8-temp
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Variante INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Variante GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Variante DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Twitter/X de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
