# AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ6

## Resumen

Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ6 es una cuantización en formato MLX (oQ6, 6 bits calibrada con imatrix) del modelo HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP, una variante "abliterated" (sin mecanismos de rechazo) de Google Gemma 4 de 31B en su versión instruction-tuned con QAT. El trabajo de conversión y cuantización lo firma el usuario AbusedCookies, mientras que la edición de rechazo (refusal ablation) es obra de HauhauCS. El modelo está pensado exclusivamente para Apple Silicon mediante la librería MLX y conserva la torre de visión, el modo de razonamiento (thinking) y el drafter de decodificación especulativa MTP.

El modelo resuelve un problema práctico: HauhauCS solo publicaba un GGUF Q4_K_M, y recuantizar ese GGUF habría apilado una segunda cuantización sobre la primera. En su lugar, AbusedCookies reconstruyó los pesos a precisión completa (bf16) a partir del checkpoint base de Google y recuperó la edición de HauhauCS mediante un ajuste de rango 4 sobre las celdas de cuantización, de modo que el resultado reproducible es un modelo de 31.273.088.876 parámetros (unos 31,3B) en 6 bits que ocupa 27,8 GB en el repositorio.

Es relevante ahora porque demuestra una técnica de reconstrucción de pesos editados a partir de GGUF cuantizados, y porque ofrece una vía nativa para ejecutar un modelo multimodal de 31B en hardware Apple Silicon con contexto largo, visión y modo thinking, algo que hasta hace poco requería GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), con torre de vision y drafter MTP para decodificacion especulativa |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6 (6 bits, imatrix-calibrated); otras variantes del mismo autor: oQ2.7, oQ3, oQ4e, oQ8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors en formato MLX; drafter en bf16 (0,9 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4 de Google en variante instruction-tuned de 31B con Quantization-Aware Training (QAT), sobre la que HauhauCS aplicó una abliteración de rechazo de bajo rango (aproximadamente 3-4 direcciones) por tensor, afectando a 119 matrices (`mlp.up_proj`, `mlp.gate_proj`, `mlp.down_proj` y `self_attn.o_proj`) en las capas 8 a 59. Las otras 292 matrices cuantizadas, así como todas las normas y escalares, permanecen intactas respecto al checkpoint base de Google (`google/gemma-4-31B-it-qat-q4_0-unquantized` en bf16).

La innovación técnica del repositorio es el proceso de reconstrucción: en lugar de recuantizar el GGUF Q4_K_M de HauhauCS (lo que apilaría dos cuantizaciones), se ajustó una edición de rango 4 `base + E` a las celdas de cuantización del GGUF original y se recortó a esas celdas. El 98,7-99,8% de los pesos editados caen dentro de su celda antes del recorte, y el resto se desvía una mediana del 1% de un paso de cuantización. El resultado es un modelo a precisión completa cuya cuantización Q4_K_M reproduce el GGUF de HauhauCS. Sobre esa base se aplicó la cuantización oQ6 de oMLX 0.8.5 (imatrix de 128×512 tokens), manteniendo la torre de visión en bf16. Se incluye también el drafter MTP de Google (`gemma-4-31B-it-qat-q4_0-unquantized-assistant`, bf16) y la plantilla de chat canónica de Gemma 4 con correcciones de tool-calling y orden de thinking (2026-07-09). No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset ni fases de RLHF/DPO de Google).

## Capacidades

- Generación de texto y razonamiento con modo thinking activable mediante `chat_template_kwargs: {"enable_thinking": true}`.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), con torre de visión conservada en bf16.
- Soporte de tool calling / function calling mediante la plantilla de chat canónica de Gemma 4.
- Razonamiento multi-paso y uso en agentes, apoyado por el modo thinking y el tool calling.
- Decodificación especulativa mediante drafter MTP incluido en la carpeta `drafter/`.
- Comportamiento "uncensored": el modelo cumple solicitudes que el original rechazaría (según el propio autor).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: desplegado con MLX-Serve o mlx-vlm, permite mantener conversaciones multi-turno en un equipo Apple Silicon de gama alta sin depender de la nube, aprovechando el formato MLX y la torre de visión.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas y generar descripciones o extracciones estructuradas, útil en flujos de digitalización internos.
- Automatización de agentes con tool calling: la plantilla de chat incluye correcciones de tool-calling, lo que permite integrar el modelo en pipelines que invocan APIs externas, consultas a bases de datos o ejecución de comandos controlados.
- Razonamiento matemático y lógico asistido: el modo thinking permite obtener cadenas de razonamiento antes de la respuesta, adecuado para tutoría, verificación de cálculos o generación de explicaciones paso a paso.
- Generación y revisión de código en local: puede integrarse en editores o scripts de CI/CD para sugerencias y revisiones, con la ventaja de que los datos no salen del equipo; requiere validar la calidad del código generado por tratarse de una variante abliterated.
- Investigación sobre alineación y seguridad: al ser una variante sin rechazo, sirve para estudiar comportamiento de modelos abliterated, medir tasas de cumplimiento en peticiones límite y comparar con el modelo base original en entornos controlados.
- Prototipado de aplicaciones multimodales en Apple Silicon: el drafter MTP y el soporte nativo de MLX permiten experimentar con decodificación especulativa y visión en un solo equipo, sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

El autor publica una evaluación local propia sobre una batería de 34 prompts (matemáticas, lógica, código, tool calls, visión, contexto largo, thinking on/off y 10 peticiones límite), con muestreo recomendado por HauhauCS y autoevaluación:

| Capacidad | Resultado |
|---|---|
| Batería general (thinking on/off) | 13/13 (+3 revisados a mano, correctos) |
| Thinking off | 8/8 |
| Peticiones límite (borderline) | 10/10 cumplidas |

Rendimiento de decodificación medido en M5 Max de 128 GB con MLX-Serve 26.12.2, greedy, thinking off y 6 prompts:

| Configuración | Tokens por segundo (mediana) |
|---|---|
| Sin drafter | 15,1 tok/s |
| Con drafter cargado | 14,8 tok/s |

El drafter se desactivó automáticamente en los 6 prompts (fallo del filtro n-gram o aceptación inferior al 50% en las primeras 5 rondas), por lo que a este tamaño no aporta ganancia apreciable. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 27,8 GB en oQ6; se recomienda al menos 32 GB de memoria unificada, y de forma realista 48-64 GB para dejar margen a contexto largo y a la torre de visión en bf16.
- Hardware objetivo: Apple Silicon exclusivamente (MLX). La evaluación del autor se hizo en un M5 Max con 128 GB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma nativa por este repositorio, que es específico de MLX; para CUDA habría que recurrir al GGUF original de HauhauCS.
- Cabe en GPU de consumo: no aplica en el sentido tradicional; en Apple Silicon requiere equipos de gama alta con memoria unificada amplia.
- Opciones de despliegue: MLX-Serve 26.12.2 (con soporte de drafter vía `--drafter`), mlx-vlm (ignora la carpeta del drafter). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: aproximadamente 15 tok/s en decodificación en M5 Max de 128 GB; el drafter no mejora la velocidad en las pruebas realizadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ6 | ~31,3B | no disponible | MLX safetensors (oQ6) | Apache-2.0 | Variante abliterated, solo Apple Silicon |
| HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP | ~31B | no disponible | GGUF Q4_K_M | Apache-2.0 | Modelo base del que deriva; compatible con llama.cpp |
| google/gemma-4-31B-it-qat-q4_0-unquantized | ~31B | no disponible | bf16 | Licencia Gemma 4 | Modelo original de Google, con rechazo intacto |
| AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ4e / oQ8 | ~31,3B | no disponible | MLX (4 y 8 bits) | Apache-2.0 | Mismas capacidades con distinto equilibrio tamaño/calidad |

## Limitaciones y advertencias

- El modelo es una variante "uncensored" y cumplirá peticiones que el original rechaza; el autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- Riesgo elevado de contenido dañino, sesgado o inapropiado en producción; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones de fidelidad factual.
- La abliteración puede degradar capacidades de razonamiento o seguridad no medidas; la evaluación del autor es una batería local de 34 prompts, no un benchmark estandarizado.
- El drafter MTP no aportó mejora de velocidad en las pruebas del autor; no debe asumirse ganancia de rendimiento.
- Compatibilidad limitada a Apple Silicon y a las herramientas MLX-Serve y mlx-vlm; no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama en este repositorio.
- Longitud de contexto e idiomas soportados no están documentados en la información disponible.
- La licencia Apache-2.0 se acompaña de un enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de uso comercial de Gemma antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ6
- Modelo base (HauhauCS): https://huggingface.co/HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP
- Variante oQ2.7: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ2.7
- Variante oQ3: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ3
- Variante oQ4e: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ4e
- Variante oQ8: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ8
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
