# AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP8-MTP

## Resumen

AX-Qwen4-35B-A3B-MLX-AXQ-MXFP8-MTP es una conversión cuantizada para Apple Silicon del modelo Qwen4-35B-A3B, desarrollada por AutomatosX. Se trata de un checkpoint en formato MLX (MXFP8) pensado para ejecutar un modelo multimodal de arquitectura MoE (mezcla de expertos) directamente en hardware de Apple, con soporte nativo de decodificación especulativa mediante MTP (multi-token prediction) y del motor DFlash2.

El modelo base es Qwen4-35B-A3B, un MoE con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B). La conversión incluye los tensores de visión en BF16, los 31 tensores MTP nativos y los pesos principales empaquetados en MXFP8 con una escala por cada 32 pesos, ocupando 62,5 GB en total. El pipeline declarado es image-text-to-text, por lo que cubre tanto generación de texto como comprensión de imágenes.

La relevancia de esta ficha es doble: por un lado, documenta una receta concreta de cuantización de un MoE grande para el ecosistema MLX; por otro, es una versión de desarrollo (development release) cuyas métricas de velocidad, precisión en tareas y calidad en contexto largo aún no se han medido. Es un artefacto orientado a experimentación en Mac con chip de la serie M, no a producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), con MTP nativo y soporte DFlash2 |
| Parametros totales | 55.964.637.075 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP8 (8,69 bits por parámetro en los pesos principales), 541 módulos empaquetados con una escala por 32 pesos; visión en BF16; MTP en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con parche de runtime AXQuant y sidecar MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos dispersa (MoE), en el que solo se activa una fracción de los parámetros por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamaño total. La conversión de AutomatosX preserva tres componentes: los pesos principales empaquetados en MXFP8, los 333 tensores de visión en BF16 (que coinciden con el origen tras la transformación de layout de MLX) y los 31 tensores MTP nativos, que coinciden byte a byte con el fuente. El modelo incluye además un sidecar MTP y un parche de runtime (`axquant_mxfp8_runtime.patch`) que acepta la cabeza BF16, el token embedding, los routers y los fragmentos protegidos de n-gramas.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación técnica destacable de esta conversión es la combinación de cuantización MXFP8 con decodificación especulativa: el motor AX Engine usa los embeddings y la cabeza de salida de este target MXFP8 junto con un drafter externo en BF16 (RadixArk Qwen4-35B-A3B-Dflash2), con una ruta greedy acotada a 512 tokens totales y 128 tokens generados. El verifier aceptó 34 de 39 propuestas comparadas en 9 rondas, y las tres pruebas cortas de texto produjeron IDs de token idénticos entre la generación directa y DFlash2.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text): el modelo identificó un 7 impreso en una imagen en las pruebas del autor.
- Razonamiento aritmético básico: respondió correctamente a una multiplicación simple (6 × 7 = 42).
- Modo thinking opcional, controlable mediante el parámetro `enable_thinking` en la plantilla de chat.
- Decodificación especulativa con MTP nativo y con el drafter externo DFlash2 (hasta 128 tokens generados por ruta greedy acotada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Prototipado local en Mac con chip de la serie M: el checkpoint está empaquetado en MLX y se carga con `mlx-vlm` en un entorno Python 3.12, lo que permite experimentar con un MoE multimodal sin GPU dedicada.
- Investigación en cuantización: sirve como referencia reproducible de conversión MXFP8 de un MoE con visión y MTP, con verificación byte a byte de los tensores MTP y de los tensores de visión.
- Evaluación de decodificación especulativa: el par target MXFP8 + drafter BF16 DFlash2 permite medir tasas de aceptación del verifier y comparar con generación directa en igualdad de condiciones.
- Pruebas de comprensión de imágenes en local: tareas de descripción, OCR simple o preguntas sobre capturas, usando el pipeline image-text-to-text con los tensores de visión en BF16.
- Asistente conversacional de escritorio: integrable en aplicaciones macOS mediante MLX, con modo thinking desactivable para respuestas rápidas.
- Docencia y formación: ejemplo práctico de despliegue de un MoE de gran tamaño en hardware de consumo Apple, con instrucciones de instalación y scripts de verificación incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo documenta comprobaciones cualitativas y de consistencia en Apple M2 Ultra:

| Comprobación | Observación |
|---|---|
| Generación directa con MLX-VLM | Respondió 42 a una multiplicación e identificó un 7 impreso en una imagen |
| AX Engine frente a MLX-VLM | 9/10 prompts teacher-forced dentro de una tolerancia de 0,5 nats |
| AX Engine directo frente a DFlash2 | Los tres prompts cortos produjeron IDs de token idénticos; el verifier aceptó 34 de 39 propuestas en 9 rondas |

El propio autor indica que la velocidad, la precisión en tareas, la calidad en contexto largo y la ejecución nativa de MTP siguen sin medirse.

## Requisitos de hardware

- Espacio en disco: 62,5 GB para el repositorio completo (pesos principales MXFP8 más sidecar MTP).
- Memoria unificada: al menos 64 GB recomendados para cargar el checkpoint completo en un Mac; el autor lo probó en un M2 Ultra.
- VRAM estimada en GPU no Apple: no disponible; el formato MLX está orientado a Apple Silicon y no se documenta su uso en CUDA.
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Max o superior según la memoria disponible); no se documentan requisitos para A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con memoria unificada suficiente; en GPUs de consumo NVIDIA no se ha validado.
- Opciones de despliegue: MLX-VLM (revisión fijada del fork de Neywa-Labs) y AX Engine con el binario `qwen4_35b_infer`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AX-Qwen4-35B-A3B-MLX-AXQ-MXFP8-MTP | 55,96B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face (MLX) | Cuantización MXFP8 con MTP y DFlash2 |
| Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | No disponible | Apache 2.0 | Hugging Face | Fuente BF16 oficial; sin cuantizar |
| RadixArk Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | Hugging Face | Drafter BF16 para decodificación especulativa |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una versión de desarrollo: el autor advierte explícitamente que la velocidad, la precisión en tareas, la calidad en contexto largo y la ejecución nativa de MTP no se han medido.
- Las comprobaciones se limitan a prompts cortos en un M2 Ultra; no hay evidencia de comportamiento en cargas largas o en otros chips.
- La longitud de contexto no se documenta, lo que impide planificar casos de uso con ventanas grandes.
- Los idiomas soportados no se detallan; no se puede asumir un rendimiento multilingüe homogéneo.
- El despliegue depende de revisiones fijadas de un fork de MLX-VLM y de un parche de runtime concreto, lo que añade fragilidad de mantenimiento.
- La ruta DFlash2 está acotada a 512 tokens totales y 128 generados, insuficiente para tareas de generación larga.
- Riesgo de alucinación inherente al modelo base: no se han publicado evaluaciones de fidelidad factual en esta conversión.
- Sesgos conocidos del modelo base: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de dependencias (fork de MLX-VLM, parche AX Engine, drafter externo) debe revisarse por separado antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP8-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revisión fijada 849378c8db0d4537b7c6731738147378729d8920)
- Instrucciones de compilación y launcher de AX Engine: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-DFlash2-Runtime/tree/5a3b337e86f8e59a123f918a98201a715a756f77
- Drafter externo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Fork de MLX-VLM usado en las pruebas: https://github.com/Neywa-Labs/mlx-vlm (commit f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d)
- Resultados DFlash2 por prompt: ./axquant_dflash2_check.json (incluido en el repositorio)
- Recibo de publicación: ./axquant_publication_smoke.json (incluido en el repositorio)
