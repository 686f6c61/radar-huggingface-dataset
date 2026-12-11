# Lwei3341/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini Uncensored GGUF es una versión sin censura del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario Lwei3341 en formato GGUF para su uso con llama.cpp. El modelo base es un MoE de 26,4B parámetros totales con 3,4B activos y una arquitectura de núcleo con bucles (looped core) que acepta entrada de texto e imagen. Esta variante elimina los filtros de rechazo del modelo original mediante un adaptador LoRA, y se distribuye tanto como adaptador LoRA independiente como en archivos GGUF ya fusionados con la edición aplicada.

El modelo resulta relevante para desarrolladores que necesitan un modelo multimodal de tamaño medio ejecutable en hardware de consumo y sin restricciones de contenido en las respuestas. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales. El repositorio incluye cuantizaciones desde Q4_K hasta IQ2_M, con métricas de divergencia KL (KLD) frente al BF16 original, lo que facilita la elección de la cuantización según el equilibrio entre calidad y VRAM disponible.

La arquitectura de bucle del modelo requiere versiones específicas de llama.cpp (b12600 o superior) para funcionar correctamente, lo que supone una dependencia técnica importante a tener en cuenta antes del despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo en bucle (looped core), multimodal texto-imagen |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | 3,4B |
| Longitud de contexto | Hasta 185.000 tokens documentados en pruebas de despliegue; 32.768 tokens en el ejemplo de ejecución estándar |
| Tipos de cuantizacion | AD-Q4_K, AD-IQ3_S, AD-IQ2_M, AD-IQ4_XS, LoRA (BF16 a 1-bit), mmproj F16/BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), adaptador LoRA en GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 26,4B parámetros totales y 3,4B activos por token, organizada en torno a un núcleo con bucles (looped core). Esta estructura de bucle requiere soporte específico en llama.cpp, introducido en el PR #32694, y los archivos GGUF actualizados ya no dependen de la implementación anterior del PR #32695. El modelo acepta entrada de texto e imagen mediante un proyector de visión separado (mmproj) que se distribuye en F16 y BF16.

La variante Uncensored se construye mediante un adaptador LoRA que elimina los comportamientos de rechazo del modelo original. El repositorio incluye tanto el adaptador LoRA independiente (0,04 GB) para aplicar sobre cualquier GGUF del repositorio base AtomicChat/Inkling-2-Mini-GGUF, como archivos GGUF pre-fusionados con la edición incorporada. Las métricas de divergencia KL frente al BF16 original se midieron sobre un corpus neutral de 87 fragmentos de 4096 tokens: AD-Q4_K presenta KLD 0,0115 y top-1 del 95,6%, mientras que AD-IQ2_M sube a KLD 0,132 y baja al 85,7% de top-1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante proyector de visión.
- Razonamiento y generación de código en el modelo base.
- Soporte de decodificación especulativa mediante un drafter DSpark Q8_0 opcional (481 MiB), que requiere una compilación de llama.cpp del PR #32218.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Generación de contenido creativo sin restricciones: el adaptador LoRA elimina los rechazos del modelo original, lo que lo hace adecuado para escritura de ficción, guiones o narrativa que aborde temas sensibles sin bloqueos automáticos.
- Asistente multimodal local: con el proyector de visión mmproj, el modelo puede procesar imágenes junto con texto para tareas de descripción, análisis o respuesta a preguntas sobre capturas y fotografías, ejecutándose íntegramente en local.
- Despliegue en hardware de consumo: la cuantización AD-IQ2_M ocupa 8,67 GB en disco, lo que permite ejecutarlo en GPUs con 12 GB de VRAM o menos, con una degradación controlada (KLD 0,132, top-1 85,7%).
- Procesamiento de documentos largos: con contexto de hasta 185.000 tokens documentado en configuraciones de llama.cpp, el modelo puede analizar contratos, informes o expedientes extensos en una sola pasada.
- Investigación sobre alineación y censura: el adaptador LoRA independiente permite comparar el comportamiento del modelo con y sin la edición, útil para estudiar los efectos de los filtros de rechazo en modelos multimodales.
- Generación de código en local: el modelo base soporta generación de código, y la versión GGUF permite integrarlo en entornos de desarrollo sin conexión ni dependencia de APIs externas.
- Atención al cliente automatizada: la ventana de contexto amplia y el soporte conversacional permiten gestionar diálogos multi-turno con historial extenso, aunque la ausencia de documentación sobre tool calling limita la integración con sistemas de backend.

## Benchmarks y rendimiento

| Metrica | AD-Q4_K | AD-IQ3_S | AD-IQ2_M | Referencia base (Q4_K) |
|---|---|---|---|---|
| Tamano en disco (GB) | 16,53 | 13,34 | 8,67 | — |
| KLD vs BF16 original | 0,0115 | 0,0235 | 0,132 | 0,0080 |
| Top-1 vs BF16 original | 95,6% | 93,8% | 85,7% | 96,3% |

Rendimiento de decodificación en NVIDIA A10 con llama.cpp b12600, archivo AD-IQ4_XS, 2.048 tokens de entrada y 64 tokens generados:

| Ventana y microbatch | Colocación de expertos | VRAM pico (GiB) | Decodificación (tok/s) |
|---|---|---|---|
| `-c 32000 -ub 336` | Todos en GPU | 16,70 | 44,1 |
| `-c 32000 -ub 336` | Expertos FFN en CPU | 13,62 | 39,3 |
| `-c 185000 -ub 128` | Todos en GPU | 21,58 | 43,6 |
| `-c 185000 -ub 128` | Expertos FFN en CPU | 15,40 | 35,3 |

Con 180.000 tokens de entrada reales y la configuración de 185K con expertos en CPU, el procesamiento del prompt alcanzó 104,4 tok/s y la generación 19,2 tok/s en la A10.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: AD-IQ2_M requiere aproximadamente 9-10 GB; AD-IQ3_S en torno a 13-14 GB; AD-Q4_K alrededor de 16-17 GB; AD-IQ4_XS con expertos en CPU puede bajar a 13,62 GiB de pico en ventana de 32K.
- GPU recomendadas: NVIDIA A10 (probada), RTX 3060 (configuración compartida por el usuario rusinni), RTX 4090, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, con AD-IQ2_M en GPUs de 12 GB o más; AD-IQ3_S en GPUs de 16 GB; AD-Q4_K en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp b12600 o superior (obligatorio por la arquitectura de bucle), llama-server con `--jinja`, `-ngl 99` y `--mmproj` para visión. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: 44,1 tok/s de decodificación en A10 con AD-IQ4_XS y todos los expertos en GPU; 35,3 tok/s con expertos en CPU y ventana de 185K; 104,4 tok/s de procesamiento de prompt con 180.000 tokens de entrada.
- El drafter DSpark Q8_0 (481 MiB) para decodificación especulativa requiere una compilación de llama.cpp del PR #32218.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini Uncensored (este) | 26,07B | 3,4B | Hasta 185K documentado | Apache-2.0 | GGUF | Multimodal, sin censura, arquitectura de bucle |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | 3,4B | No disponible | Apache-2.0 | Safetensors/GGUF | Multimodal, con filtros de rechazo |
| AtomicChat/Inkling-2-Mini-GGUF | 26,4B | 3,4B | No disponible | Apache-2.0 | GGUF | Versión GGUF del base sin edición |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de censura puede producir respuestas inapropiadas, ofensivas o inseguras en contextos profesionales; se recomienda evaluar el comportamiento antes de desplegarlo en producción orientada al usuario final.
- Riesgo de alucinación inherente al modelo base; no se documentan medidas específicas de mitigación en esta variante.
- La arquitectura de bucle exige llama.cpp b12600 o superior; versiones anteriores no cargarán los archivos correctamente.
- El soporte de tool calling, agentes y modo de razonamiento no está confirmado en la documentación disponible, lo que limita su uso en pipelines automatizados complejos.
- No se especifican los idiomas soportados; el rendimiento en castellano no está verificado.
- La cuantización AD-IQ2_M presenta una degradación notable (top-1 85,7%, KLD 0,132); para tareas sensibles a la calidad se recomienda AD-Q4_K o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- El tamaño del repositorio (222,2 GB) implica una descarga considerable si se necesitan varias cuantizaciones.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lwei3341/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF base: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- Demo en AI/ML API: https://aimlapi.com/inkling-2-mini-uncensored
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- llama.cpp PR #32694 (arquitectura de bucle): https://github.com/ggml-org/llama.cpp/pull/32694
- llama.cpp PR #32695 (implementación anterior): https://github.com/ggml-org/llama.cpp/pull/32695
- llama.cpp PR #32218 (drafter DSpark): https://github.com/ggml-org/llama.cpp/pull/32218
- Discusión con configuraciones de VRAM: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/discussions/6
