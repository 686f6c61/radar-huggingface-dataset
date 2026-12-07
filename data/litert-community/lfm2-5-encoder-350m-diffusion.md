# litert-community/LFM2.5-Encoder-350M-Diffusion

## Resumen

LFM2.5-Encoder-350M-Diffusion es un modelo de lenguaje encoder bidireccional de 350 millones de parámetros especializado en *masked diffusion* (difusión enmascarada) para tareas de relleno de huecos (*fill-mask*) e inferencia iterativa con desenmascarado paralelo guiado por confianza. Lo desarrolla LiquidAI como parte de su familia LFM2.5, y esta versión concreta la publica el colectivo `litert-community` como paquete empaquetado en formato LiteRT (`.tflite`) para despliegue en dispositivos de borde.

El paquete incluye variantes precompiladas para CPU (XNNPACK), NPU Qualcomm Snapdragon SM8850 Hexagon HTP v81, TPU Google Tensor G6 y CPU Samsung Exynos 2600, todas con un grafo dividido en dos etapas: un embedder INT8 y un backbone bidireccional con I/O en float. El modelo base es `LiquidAI/LFM2.5-Encoder-350M-Diffusion`, del que este repositorio es una cuantización/exportación.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de difusión enmascarada con vocabulario de 65.536 tokens íntegramente en aceleradores móviles (NPU/TPU) con offload del 100% en una sola partición, algo poco habitual en modelos de este tipo. La longitud de secuencia es estática (`seq_len=128`), lo que lo orienta a tareas cortas de relleno y clasificación, no a generación larga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm2BidirectionalModel` (encoder bidireccional, 10 capas short-conv + 6 capas GQA completas) |
| Parametros totales | 350M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (secuencia estática) |
| Tipos de cuantizacion | INT8 (embedder), weight-only wi8_afp32 (núcleo CPU), fp16 truncation (Tensor G6) |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | TFLite (`.tflite`), con `config.json`, `tokenizer.json` y `special_tokens_map.json` |

## Arquitectura y entrenamiento

El modelo base es un encoder bidireccional de 16 capas y dimensión oculta 1024, con 10 capas de convolución corta bidireccional y 6 capas de atención GQA completa. Está entrenado como modelo de difusión enmascarada: en lugar de generar tokens de izquierda a derecha, parte de una secuencia con posiciones enmascaradas y las va desenmascarando de forma iterativa y paralela según una puntuación de confianza por posición. La cabeza de tarea produce logits `float32[1, 128, 65536]` sobre todo el vocabulario en cada paso de denoising.

La exportación a LiteRT introduce varias decisiones técnicas destacables: el embedder se separa en un grafo de 4 operaciones con tabla de búsqueda INT8 directa (sin `DEQUANTIZE`), mientras que el núcleo ejecuta el backbone bidireccional con I/O en float puro, `PlainRMSNorm`, reescalado de punto seguro para fp16 (`<= 16.602 << 65.504`), suelo de máscara de atención de `-3e4` y ausencia de operaciones personalizadas o compuestas. La máscara de atención marca `1.0` para prompt y span enmascarado y `0.0` para padding. No se dispone de información sobre el volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Relleno de huecos (*fill-mask*) e inferencia iterativa de tokens enmascarados con desenmascarado paralelo guiado por confianza.
- Razonamiento breve y respuesta a preguntas cortas (ejemplo de la model card: "What is 6 multiplied by 7? Reply briefly.").
- Modelo instruction-tuned según la model card, orientado a tareas de respuesta corta.
- Ejecución en aceleradores de borde: NPU Qualcomm Hexagon HTP v81, TPU Google Tensor G6, CPU XNNPACK y CPU Samsung Exynos 2600.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales: difusión enmascarada bidireccional, offload del 100% en una sola partición en NPU/TPU.

## Casos de uso

- Autocompletado y relleno de plantillas en aplicaciones móviles: el modelo puede completar huecos en formularios o textos cortos (hasta 128 tokens) ejecutándose en la NPU del dispositivo sin conexión, gracias a su empaquetado LiteRT y al offload total en Snapdragon SM8850 o Tensor G6.
- Clasificación y extracción de entidades en texto corto: la cabeza de logits sobre 65.536 tokens permite puntuar posiciones enmascaradas y usarse para tareas tipo *fill-mask* en pipelines de preprocesado en el dispositivo.
- Respuesta a preguntas breves en asistentes de borde: el ejemplo de la model card (pregunta aritmética corta con respuesta enmascarada) ilustra su uso en asistentes ligeros que necesitan latencia baja y privacidad local.
- Corrección ortográfica y de estilo en teclados inteligentes: el desenmascarado iterativo puede proponer sustituciones de tokens enmascarados en función del contexto bidireccional, adecuado para integración en IMEs Android.
- Prototipado de investigación en difusión enmascarada: el paquete incluye scripts de exportación/compilación y un runner C++ Android (`litert_encoder_runner.cc`) que facilitan reproducir y extender el pipeline en entornos de investigación de borde.
- Despliegue en dispositivos con NPU Qualcomm o TPU Google: útil para equipos que quieran validar flujos de inferencia con offload del 100% en aceleradores móviles sin escribir kernels personalizados (cero operaciones custom/composite).
- Evaluación comparativa de cuantización en borde: las variantes INT8, wi8_afp32 y fp16 truncation permiten medir el impacto de cada esquema en precisión y latencia sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional de GPU; el modelo está pensado para ejecución en dispositivos de borde. Los ficheros ocupan entre 67,9 MB (embedder) y 398,9 MB (variante Qualcomm), con un total de repo de 1,2 GB.
- GPU recomendadas: no disponible; el paquete no incluye variantes para GPU de escritorio.
- ¿Cabe en GPU consumer? No está orientado a GPU de escritorio; está empaquetado para CPU, NPU Qualcomm Hexagon HTP v81 (Snapdragon SM8850), TPU Google Tensor G6 y CPU Samsung Exynos 2600.
- Opciones de despliegue: LiteRT (`ai-edge-litert-nightly`) con intérprete XNNPACK en Python (Linux, macOS, Android Termux) y runner C++ Android (`litert_encoder_runner.cc`, `CMakeLists.txt` incluidos en `recipe/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-Encoder-350M-Diffusion (este) | 350M | 128 | lfm1.0 | TFLite | Hugging Face (`litert-community`) |
| LiquidAI/LFM2.5-Encoder-350M-Diffusion (base) | 350M | no disponible | lfm1.0 | safetensors (presumible, no confirmado) | Hugging Face (`LiquidAI`) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de difusión enmascarada para borde en la documentación proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy limitada: `seq_len=128` estático, lo que restringe su uso a tareas cortas y descarta generación de texto largo o conversaciones multi-turno extensas.
- Solo inglés: no soporta otros idiomas, lo que limita su uso en aplicaciones en castellano u otras lenguas.
- Modelo encoder de difusión enmascarada, no un modelo generativo autoregresivo: no debe esperarse de él generación libre de texto larga ni capacidades de chat general.
- Riesgo de alucinación: como todo modelo de lenguaje, puede producir tokens plausibles pero incorrectos en posiciones enmascaradas; la model card no documenta evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la información proporcionada; al ser un modelo entrenado principalmente en inglés, es previsible que herede sesgos del corpus de entrenamiento.
- Restricciones de licencia: LFM Open License v1.0 (`lfm1.0`); es necesario revisar el fichero `LICENSE` para conocer los términos exactos de uso comercial, que la model card no detalla.
- Dependencia de hardware específico: las variantes precompiladas para NPU Qualcomm SM8850 y TPU Tensor G6 solo funcionan en esos aceleradores; fuera de ellos hay que usar la variante CPU INT8.
- Requiere `ai-edge-litert-nightly` y una versión concreta de tokenizer de Transformers; posibles incompatibilidades de versión en producción.
- Fecha de creación del repositorio: 2026-12-07, con 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Diffusion
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Diffusion
- Licencia LFM Open License v1.0: fichero `LICENSE` en el repositorio
- Scripts de exportación/compilación y runner C++ Android: carpeta `recipe/` del repositorio
- Documentación de LiteRT: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
