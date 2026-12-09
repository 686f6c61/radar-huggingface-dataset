# disillusioned/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es una conversión cuantizada del modelo Qwen4-35B-A3B-abliterated de orcarouter, empaquetada en formato `.basalt` por el usuario disillusioned para servir el modelo en una única GPU NVIDIA Blackwell (RTX 5090). Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, derivado de la familia Qwen4 de Alibaba. La variante "abliterated" elimina el comportamiento de rechazo del modelo original, de modo que responde a peticiones que la versión estándar declinaría.

La conversión aplica el recetario de Basalt para Qwen4-35B-A3B: los expertos enrutados se almacenan en NVFP4 (float de 4 bits con grupo de 16 y escalas FP8), las proyecciones densas y la cabeza de salida en int8, y las hiperconexiones en FP8. El resultado ocupa 19,1 GiB en la GPU y permite decodificación especulativa mediante cabezas drafter (la MTP de orcarouter y DFlash 2 de RadixArk), alcanzando velocidades de 650-680 tok/s en código y 330-335 tok/s en chat sobre una RTX 5090.

El modelo es relevante para quienes necesitan ejecutar un MoE de 35B con capacidades de razonamiento, código, agentes y visión en hardware de consumo, con una ventana de contexto de 262.144 tokens y una licencia Apache-2.0 permisiva. Su orientación a red teaming y su naturaleza sin censura lo sitúan en un nicho concreto de investigación en seguridad y evaluación de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con hiperconexiones y torre de visión |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, grupo 16, escalas FP8), int8 (proyecciones densas y cabeza de salida), IQ4_NL (tabla de embeddings n-gram por capa), FP8 (hiperconexiones) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor único con pesos, tokenizer, chat template, drafters y torre de visión) |
| Modelo base | orcarouter/Qwen4-35B-A3B-abliterated |
| Tamaño del repositorio | 34,4 GB |
| Peso en GPU | 19,1 GiB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de la familia Qwen4, con 35B de parámetros totales y 3B activos por token, lo que le confiere una relación capacidad/coste de inferencia favorable. Incorpora una torre de visión (pipeline image-text-to-text) y una tabla de embeddings n-gram por capa, además de hiperconexiones entre capas. La variante abliterated de orcarouter modifica los pesos para eliminar la dirección de rechazo, conservando la cabeza MTP original de Qwen con 3 de sus 31 tensores abliterados.

La conversión a Basalt se realizó desde el checkpoint BF16 siguiendo los pasos 2 a 5 del recetario Qwen4-35B-A3B. Los expertos enrutados se cuantizaron a NVFP4 sin la pasada opcional de estadísticas de expertos (no calibrada), porque el modelo BF16 no cabe en una tarjeta de 32 GB para ese proceso; según las mediciones de Basalt sobre el modelo estándar, esto supone aproximadamente 1 punto de acuerdo top-1 con BF16 (90,9 % frente a 91,9 %). Se conserva la cabeza MTP de orcarouter y se añade DFlash 2 de RadixArk como drafter por defecto para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y modo de pensamiento (thinking mode), con separación de la cadena de razonamiento en la API.
- Generación de código y tareas de programación, con velocidades de decodificación de 650-680 tok/s en código.
- Capacidades de agente y razonamiento multi-paso, con soporte de tool calling / function calling.
- Procesamiento de imagen y texto (image-text-to-text) mediante torre de visión.
- Decodificación especulativa con drafters MTP y DFlash 2 para acelerar la inferencia.
- Recuperación de información en contexto largo (needle recall 4/4 a 64k y 240k tokens).
- Comportamiento sin censura (abliterated): responde a peticiones que el modelo estándar rechaza.
- Orientación a red teaming y evaluación de seguridad (tag ai-red-team).

## Casos de uso

- Investigación en seguridad y red teaming: el modelo, al estar abliterated, permite evaluar respuestas a peticiones que los modelos alineados rechazan, útil para estudiar vectores de ataque y robustez de sistemas.
- Servicio de código en producción sobre GPU de consumo: con 650-680 tok/s en decodificación de código y soporte de tool calling, puede integrarse en pipelines de generación y revisión de código en una RTX 5090.
- Asistente conversacional de baja latencia: los 330-335 tok/s en chat y la ventana de 262.144 tokens permiten gestionar conversaciones multi-turno con historial extenso sin truncar contexto.
- Procesamiento de documentos con imagen y texto: la torre de visión y el pipeline image-text-to-text habilitan la extracción y el razonamiento sobre capturas, diagramas o documentos escaneados.
- Agentes autónomos multi-paso: el soporte de function calling y razonamiento multi-paso, junto con el needle recall 4/4 a 240k tokens, lo hace adecuado para tareas que requieren recuperar y encadenar información en contextos muy largos.
- Despliegue local con API compatible con OpenAI y Anthropic: el servidor Basalt expone `/v1/chat/completions` y la API de Anthropic Messages, lo que facilita sustituir proveedores en herramientas existentes.
- Análisis de código en contextos grandes: la ventana de 262.144 tokens permite cargar repositorios o módulos extensos para revisión, refactorización o detección de vulnerabilidades.
- Experimentación académica con MoE cuantizados: sirve para estudiar el impacto de la cuantización NVFP4 sin calibración en la calidad de un MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son de velocidad y recuperación en contexto, medidos sobre RTX 5090 con Basalt v0.7.1 y KV en int8:

| Métrica (RTX 5090, Basalt v0.7.1, int8 KV) | Valor |
|---|---|
| Decodificación, código / chat, una petición | 650-680 / 330-335 tok/s |
| Decodificación a 9k / 74k / 148k / 245k tokens de contexto | 354 / 354 / 350 / 338 tok/s |
| Prefill | 28-31k tok/s en todas las longitudes |
| 5 peticiones simultáneas | 250-440 tok/s cada una, ~1.200 tok/s total |
| Needle recall a 64k y 240k | 4/4, 4/4 |
| Pesos en GPU | 19,1 GiB |
| Acuerdo top-1 con BF16 (estimado por Basalt sobre el modelo estándar) | 90,9 % frente a 91,9 % |

## Requisitos de hardware

- VRAM estimada: 19,1 GiB de pesos en GPU; con KV cache int8 y contexto de 262.144 tokens, se requiere una GPU con al menos 32 GB para margen operativo.
- GPU recomendadas: NVIDIA RTX 5090 (sm_120, Blackwell), único hardware validado por Basalt. No hay soporte indicado para A100, H100 ni generaciones anteriores.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB). No se indica compatibilidad con RTX 4090 ni otras consumer por la dependencia de sm_120.
- Opciones de despliegue: exclusivamente Basalt v0.7.1 (MIT), mediante Docker o Podman con `--device nvidia.com/gpu=all`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato `.basalt`.
- Latencia y throughput: 650-680 tok/s en código y 330-335 tok/s en chat a una petición; ~1.200 tok/s agregados con 5 peticiones; prefill de 28-31k tok/s.
- Requisito de compilación: la imagen de Basalt debe construirse con la arquitectura de este modelo en `BASALT_MODELS=qwen4exp`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|---|
| disillusioned/Qwen4-35B-A3B-abliterated-Basalt | 35B | 3B | 262.144 | Apache-2.0 | `.basalt`, Basalt en RTX 5090 | Cuantizado NVFP4, sin censura, visión |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B | 3B | no disponible | Apache-2.0 | BF16 (Hugging Face) | Modelo base sin cuantizar, sin censura |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B | 3B | no disponible | no disponible | no disponible | Origen del drafter DFlash 2 |
| Qwen4-35B-A3B (estándar) | 35B | 3B | no disponible | no disponible | BF16 | Modelo original alineado, con rechazos |

No se dispone de datos de benchmarks que permitan comparar la calidad entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterated: elimina los rechazos del modelo original, por lo que puede generar contenido dañino, ofensivo o inseguro; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Cuantización sin calibrar: los expertos se redondearon sin la pasada de estadísticas, con una pérdida estimada de ~1 punto de acuerdo top-1 frente a BF16 (90,9 % frente a 91,9 %), lo que puede degradar tareas sensibles a la precisión.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la información disponible.
- Idiomas limitados: solo inglés y chino; el rendimiento en castellano no está documentado ni garantizado.
- Dependencia de hardware: requiere NVIDIA Blackwell (sm_120); no funciona en A100, H100 ni RTX 4090 según la documentación de Basalt.
- Dependencia de software: formato propietario `.basalt` y motor Basalt v0.7.1; no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- Cabeza MTP parcialmente abliterada: conserva la MTP pre-12-07 de Qwen con 3 de 31 tensores modificados; no se actualizó a los pesos MTP nuevos de Qwen para no revertir la abliteración.
- Licencia Apache-2.0: permite uso comercial, pero el aviso NOTICE debe conservarse por la cadena de atribución.
- Sin descargas ni validación comunitaria: el repositorio registra 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Recetario Qwen4-35B-A3B de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md
- OrcaRouter: https://www.orcarouter.ai
- OrcaPod: https://www.orcarouter.ai/pod
- OrcaCyber Zero 1.5: https://www.orcarouter.ai/models/orca/orcacyber-zero-1.5
