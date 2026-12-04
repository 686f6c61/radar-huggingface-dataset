# ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP

## Resumen

Swift-1.5-Qwen3.8-27B-Uncensored-MTP es un modelo multimodal de tipo image-text-to-text derivado de ukisai/Swift-1.5-Qwen3.8-27b, que a su vez es un fine-tune de razonamiento eficiente sobre Qwen3.8-27B. El autor, ajgazin, le aplica una ablación de rechazo (abliteration) de dirección única siguiendo el método de Arditi et al. 2024, reutilizando la dirección de rechazo recuperada de orcarouter/Qwen3.8-27B-Uncensored. El resultado es un modelo que reduce drásticamente las negativas a responder peticiones que el modelo base rechazaría, manteniendo intacta la torre de visión.

La innovación técnica principal es que la edición se aplica de forma coherente también sobre la cabeza MTP (multi-token prediction), de modo que la decodificación especulativa automática sigue funcionando tras la ablación. El modelo conserva la arquitectura híbrida de Qwen3.8-27B (atención completa más capas Gated DeltaNet) y los 27.781.427.952 parámetros del modelo base, distribuidos en 1199 tensores en BF16 safetensors.

Es relevante para quienes necesitan un modelo de 27B con visión y razonamiento que no aplique rechazos por defecto en entornos de investigación o generación creativa, y que además pueda desplegarse con decodificación especulativa MTP para mejorar el throughput. La licencia es swift-open-license-1.0, no estándar, por lo que conviene revisarla antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 16 capas de atención completa + 48 capas Gated DeltaNet (atención linear), con cabeza MTP |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de vLLM del autor) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF (variante Dynamic MTP), NVFP4 (variantes para vLLM/SGLang en GPUs Blackwell) |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (license: other) |
| Formato de pesos | safetensors (BF16); GGUF, NVFP4 y packs NInfer/Basalt en repos separados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer híbrido con 16 capas de atención completa y 48 capas de atención linear Gated DeltaNet, más una cabeza MTP para decodificación especulativa. La torre de visión se mantiene sin tocar, por lo que el pipeline sigue siendo image-text-to-text. Los pesos se distribuyen en 1199 tensores, todos presentes en el repo.

El entrenamiento original corresponde a Swift 1.5 (fine-tune de razonamiento eficiente de UkisAI sobre Qwen3.8-27B); no se dispone de detalles sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La contribución de ajgazin es una edición post-entrenamiento: recupera la dirección de rechazo `r` de orcarouter/Qwen3.8-27B-Uncensored como vector propio principal de las matrices de Gram sumadas de las diferencias de pesos, y la proyecta fuera de las matrices que escriben en el residual de Swift 1.5. Se editan 131 tensores (17 `self_attn.o_proj` incluyendo MTP, 48 `linear_attn.out_proj`, 65 `mlp.down_proj` incluyendo MTP y `embed_tokens`), calculados en float32 y almacenados en BF16. Cinco dimensiones de activación masiva quedan excluidas de la edición. La recuperación de `r` reproduce los 131 tensores de orcarouter con un 99,75 % de elementos bit-idénticos.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un fine-tune de razonamiento eficiente, con modo thinking gestionable mediante etiquetas think y prefijos de respuesta.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión intacta.
- Codificación y matemáticas: heredadas del modelo base Qwen3.8-27B; no se aportan métricas específicas.
- Tool calling / function calling: soportado en vLLM con `--enable-auto-tool-choice` y parser `qwen3_coder`.
- Agentes y razonamiento multi-paso: compatible con el parser de razonamiento `qwen3` en vLLM.
- Decodificación especulativa MTP: la cabeza MTP se conserva y edita de forma consistente, habilitando self-speculative decoding con `num_speculative_tokens` configurable.
- Multilingüismo: no disponible (no se declaran idiomas en la model card).
- Respuestas sin rechazo por defecto: ablación de dirección única que reduce las negativas en el conjunto de evaluación del autor.

## Casos de uso

- Investigación sobre alineación y rechazo: permite estudiar cómo varía el comportamiento del modelo al eliminar una dirección de rechazo, con métricas de KL y conteo de negativas reproducibles mediante Heretic.
- Generación creativa sin filtros por defecto: escritura de ficción, guiones o narrativa con temas sensibles donde el modelo base rechazaría, manteniendo coherencia multi-turno gracias al contexto de 262.144 tokens.
- Asistentes multimodales de análisis de documentos: al conservar la torre de visión, puede procesar imágenes y texto en un mismo flujo para extracción de información o descripción de contenido.
- Pipelines de código con tool calling: integración en vLLM con parser `qwen3_coder` para invocar funciones y encadenar pasos en flujos de CI/CD o agentes de desarrollo.
- Despliegue de alto throughput: el uso de decodificación especulativa MTP con 3 tokens especulativos reduce la latencia por token en servidores con vLLM, adecuado para servicios de inferencia a escala.
- Evaluación comparativa de ablaciones: sirve como referencia para comparar el mismo método aplicado a Swift 1.0 (15/100 rechazos, KL 0,0634) frente a Swift 1.5 (23/100, KL 0,0884).
- Despliegue en GPUs Blackwell: las variantes NVFP4 permiten servir el modelo en vLLM o SGLang con cuantización de 4 bits nativa.

## Benchmarks y rendimiento

| Modelo | Rechazos | Divergencia KL |
|---|---|---|
| Este modelo (frente a Swift 1.5) | 23/100 | 0,0884 |
| Swift 1.5 Qwen3.8-27B | 98/100 | 0 |
| orcarouter/Qwen3.8-27B-Uncensored (frente a Qwen3.8-27B) | 17/100 | 0,0621 |
| Qwen3.8-27B | 98/100 | 0 |

Mediciones del autor con la evaluación integrada de Heretic en BF16: 100 prompts de `mlabonne/harmful_behaviors` en modo greedy, hasta 100 tokens, con detector de rechazo por palabras clave; la KL se mide sobre las distribuciones del primer token en 100 prompts de `mlabonne/harmless_alpaca` frente al modelo original. El pensamiento se cierra inmediatamente con un prefijo de respuesta, de modo que se puntúan respuestas, no razonamiento. El autor advierte que los conteos de rechazo no son comparables entre model cards. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para contexto largo.
- VRAM en NVFP4: alrededor de 14-16 GB de pesos, más caché KV; viable en GPUs Blackwell.
- GPUs recomendadas: A100 80 GB o H100 para BF16 con contexto completo; GPUs Blackwell (B200, RTX 50) para las variantes NVFP4.
- GPU de consumo: en BF16 no cabe en GPUs de 24 GB; con GGUF cuantizado a 4 bits podría caber en una RTX 4090 de 24 GB, aunque el contexto de 262.144 tokens requeriría offloading o reducción.
- Opciones de despliegue: vLLM (safetensors y NVFP4), llama.cpp (GGUF), SGLang (NVFP4), y packs NInfer/Basalt para esos motores.
- Latencia y throughput: no disponibles; el autor indica que la decodificación especulativa MTP con 3 tokens especulativos mejora el rendimiento, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (Heretic) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 27,8B | 262.144 | 23/100 (KL 0,0884) | swift-open-license-1.0 | HF (safetensors, GGUF, NVFP4) |
| Swift 1.5 Qwen3.8-27B | 27,8B | 262.144 | 98/100 (KL 0) | swift-open-license-1.0 | HF |
| orcarouter/Qwen3.8-27B-Uncensored | 27,8B | no disponible | 17/100 (KL 0,0621) | no disponible | HF |
| Qwen3.8-27B | 27,8B | 262.144 | 98/100 (KL 0) | no disponible | HF |

## Limitaciones y advertencias

- La ablación reduce pero no elimina los rechazos: quedan 23 de 100 en la evaluación del autor, frente a 17/100 del modelo de referencia de orcarouter.
- La divergencia KL de 0,0884 indica un cambio medible en la distribución de salida respecto a Swift 1.5; puede afectar a la calidad en tareas que no tienen que ver con rechazos.
- Los conteos de rechazo dependen del conjunto de evaluación y del detector de palabras clave; no son comparables con los de otras model cards.
- Riesgo de alucinación y de generar contenido dañino o inexacto al haberse eliminado la dirección de rechazo; requiere filtros externos en producción.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Licencia swift-open-license-1.0 no estándar: es imprescindible revisar el texto de la licencia antes de cualquier uso comercial.
- El modelo base es un fine-tune de terceros (UkisAI) sobre Qwen3.8-27B; las limitaciones y sesgos de esas capas previas se heredan.
- No hay benchmarks estándar publicados, por lo que el rendimiento en código, matemáticas o visión no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia de ablación: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Versión sobre Swift 1.0: https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-MTP
- GGUF: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- NVFP4: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4
- Pack NInfer: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-NInfer
- Pack Basalt: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-Basalt
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Heretic (evaluación): https://github.com/Vinay-Umrethe/heretic
- Paper de referencia (Arditi et al.): arXiv:2406.11717
