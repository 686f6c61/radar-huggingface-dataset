# Gabt123/Swift-Inkling-2-Mini-NInfer-V3

## Resumen

Swift-Inkling-2-Mini-NInfer-V3 es un artefacto de cuantización publicado por el usuario Gabt123 que empaqueta los pesos de ukisai/Swift-Inkling-2-Mini en el formato nativo `.ninfer` del motor de inferencia NInfer v3. No se trata de un modelo nuevo ni de un reentrenamiento: es un reempaquetado exacto (importación bit a bit de los expertos enrutados) sin recalibración de activaciones, por lo que la arquitectura, el tokenizador, la plantilla de chat y el comportamiento del modelo son idénticos a los del checkpoint original de UkisAI. El artefacto ocupa 18,89 GiB en un único fichero.

El modelo subyacente, Swift Inkling 2 Mini, es un derivado de razonamiento eficiente de Inkling 2 Mini (Thinking Machines Lab) desarrollado por UkisAI. Su propuesta es reducir un 58,6 % los tokens de pensamiento manteniendo una pérdida de rendimiento inferior al 1 %, lo que se traduce en aceleraciones de hasta 2,4 veces en varias tareas. Es un modelo multimodal (image-text-to-text) de arquitectura MoE, con soporte declarado únicamente para inglés.

La relevancia de este artefacto es fundamentalmente de despliegue: permite servir el modelo con el motor NInfer sobre hardware Blackwell usando formatos numéricos de baja precisión (NVFP4 y MXFP8), decodificación especulativa DSpark y contexto configurable hasta 131 072 tokens. Está pensado para entornos con GPUs Blackwell profesionales y no para consumidores generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text); receta de conversión `inkling2` de NInfer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publica el recuento) |
| Longitud de contexto | hasta 131 072 tokens (configurable en tiempo de ejecución con `--max-context`) |
| Tipos de cuantizacion | NVFP4 (`nvfp4_mul`, política A16Only), MXFP8 (AllowA8); rama hermana AllowA4 calibrada W4A4 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | artefacto `.ninfer` (NInfer v3); el repo fuente usa safetensors |
| Tamano del artefacto | 20 280 980 736 bytes (18,89 GiB) |
| SHA-256 | `9ae50dca46b7d5406e07d1a90af7de9b653e46e442a4464a8c2580aa43896879` |
| Revision del modelo base | `b4c962b25540c023f77ff688919ffd2e454fb62a` |
| Libreria de inferencia | `ninfer` |
| Hardware de conversion | RTX PRO 4500 Blackwell (SM120, 32 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso (MoE) multimodal que acepta entradas de imagen y texto. El artefacto NInfer conserva la arquitectura original sin modificaciones: el inspector reporta 892 objetos (886 tensores y 6 recursos), 1105 bindings y 670 usos, con un histograma de formatos de `bf16` 752, `fp32` 86, `nvfp4_mul` 40 y `mxfp8` 8, idéntico al del artefacto de referencia publicado para Inkling-2-Mini. Esto indica que la conversión preserva la estructura exacta del checkpoint y solo altera la representación numérica de determinados tensores.

En cuanto al entrenamiento del modelo fuente, UkisAI describe un enfoque de destilación on-policy contextual: primero identificaron los tokens asociados a "sobrepensamiento patológico" y los penalizaron sin recompensar directamente una longitud de razonamiento más corta; el modelo resultante se usó como profesor para destilar al modelo final, comprimiendo el uso de tokens con una pérdida de precisión inferior al 1 %. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable en el artefacto es la decodificación especulativa DSpark con cabeza de propuesta completa (`--proposal-head full`) y 7 tokens de borrador por defecto, que comparte el embedding de texto y la cabeza de salida.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento con modo de pensamiento comprimido: el modelo base reduce un 58,6 % los tokens de razonamiento respecto a Inkling 2 Mini.
- Entrada de imágenes junto con texto (pipeline image-text-to-text); se activa en el servidor con el flag `--vision`.
- Razonamiento multi-paso y resolución de problemas de código, según la model card del modelo fuente (demostración con una muestra de LiveCodeBench v6).
- Decodificación especulativa DSpark para acelerar la generación.
- Soporte de contexto largo de hasta 131 072 tokens, con KV cache en FP8 y SWA en BF16.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Servicio de chat multimodal en producción: el artefacto se sirve con `ninfer-serve` exponiendo un endpoint HTTP local; la ventana de 131 072 tokens permite conversaciones multi-turno con historial extenso e imágenes adjuntas.
- Asistentes sobre documentación técnica con imágenes: al aceptar entradas image-text-to-text, puede responder preguntas sobre capturas, diagramas o tablas escaneadas junto a texto de referencia en la misma petición.
- Razonamiento con presupuesto de tokens ajustado: gracias a la compresión de tokens de pensamiento del modelo base, encaja en pipelines donde el coste por consulta o la latencia importan, con aceleraciones de hasta 2,4 veces en tareas de razonamiento.
- Despliegue en infraestructura Blackwell profesional: el artefacto está validado en una RTX PRO 4500 (SM120, 32 GiB) y usa NVFP4/MXFP8, por lo que es adecuado para nodos con GPUs Blackwell de gama profesional o数据中心.
- Evaluación comparativa de cuantizaciones: al existir una rama hermana AllowA4 calibrada W4A4, permite comparar fidelidad y rendimiento entre A16Only y W4A4 sobre el mismo checkpoint.
- Integración en pipelines de generación aumentada por recuperación (RAG): el contexto largo y la modalidad de imagen permiten inyectar múltiples fragmentos recuperados, incluidos documentos con figuras, en una sola ventana.
- Inferencia local en estación de trabajo: con 18,89 GiB de artefacto y KV cache en FP8, cabe en GPUs de 32 GiB, lo que habilita prototipado en una única máquina sin clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del artefacto declara explícitamente que no se realiza ninguna afirmación de benchmark ni prueba de humo de inferencia para este reempaquetado. El modelo fuente cita una reducción del 58,6 % de tokens de pensamiento con menos del 1 % de pérdida y una aceleración de 2,4 veces, pero sin tabla numérica de benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 18,89 GiB; con overhead de runtime y KV cache en FP8 para contexto largo, se recomienda un mínimo de 32 GiB de VRAM.
- GPU recomendadas: RTX PRO 4500 Blackwell (SM120, 32 GiB), validada por el autor; otras GPUs Blackwell (serie RTX PRO 6000, B200) son compatibles con los formatos NVFP4/MXFP8.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer; los tags indican `blackwell` y el artefacto está marcado como A16Only, orientado a hardware profesional.
- Opciones de despliegue: motor NInfer (`ninfer-serve`) exclusivamente para este artefacto; para otros runtimes, usar el checkpoint fuente en safetensors o los GGUF publicados por UkisAI.
- Latencia y throughput: no disponibles; el autor no publica mediciones de rendimiento para este reempaquetado.
- Tiempo de conversión: 60,2 s en una RTX PRO 4500 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-NInfer-V3 (este) | no disponible (MoE) | 131 072 | `.ninfer` | Apache-2.0 | Reempaquetado exacto, solo motor NInfer, hardware Blackwell |
| ukisai/Swift-Inkling-2-Mini | no disponible (MoE) | no disponible | safetensors | Apache-2.0 | Checkpoint fuente; sirve con runtimes estándar; incluye `mtp.safetensors` |
| ukisai/Swift-Inkling-2-Mini-GGUF | no disponible (MoE) | no disponible | GGUF | Apache-2.0 | Variante para llama.cpp y ecosistema GGUF |
| thinkingmachines/Inkling-2-Mini | no disponible (MoE) | no disponible | safetensors | no disponible | Modelo base original; sin compresión de tokens de pensamiento |

## Limitaciones y advertencias

- Solo inglés: el modelo declara únicamente el idioma `en`; no hay soporte multilingüe confirmado.
- Dependencia de un motor propietario: el artefacto solo es utilizable con NInfer v3; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Restricción de hardware: los formatos NVFP4 y MXFP8 requieren GPUs Blackwell; no se garantiza funcionamiento en arquitecturas anteriores.
- Sin validación de inferencia: el autor no realizó prueba de humo ni benchmark; la validación se limita a la conversión bit a bit y a la comprobación del SHA-256.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan tasas de error ni evaluaciones de fidelidad.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo es obra derivada de Inkling 2 Mini (Thinking Machines Lab); deben respetarse las atribuciones del `NOTICE` del repositorio fuente.
- Adopción mínima: 2 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.
- Fecha de creación futura (2026-12-03): conviene verificar la vigencia y procedencia del artefacto antes de usarlo en producción.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/Gabt123/Swift-Inkling-2-Mini-NInfer-V3
- Rama AllowA4 (W4A4 calibrada): https://huggingface.co/Gabt123/Swift-Inkling-2-Mini-NInfer-V3/tree/AllowA4
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- GGUF del modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web de UkisAI: https://ukisai.com
- Página de producto Swift: https://ukisai.com/products/swift
