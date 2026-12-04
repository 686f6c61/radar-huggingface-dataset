# kadiraltan/Ling-3.2-air-NVFP4

## Resumen

Ling-3.2-air-NVFP4 es una cuantización NVFP4 W4A4 del modelo multimodal inclusionAI/Ling-3.2-air, publicada por el usuario kadiraltan. El modelo base es un MoE híbrido de 124B parámetros totales con 5,5B activos por token, que combina 35 capas de atención lineal KDA con 7 capas de MLA con compuerta, además de una torre de visión de 27 capas. Esta versión cuantizada reduce el peso en disco de 129,3 GB (FP8) a 82,2 GB, lo que permite ejecutarlo en una única DGX Spark de 128 GB o en una tarjeta de 96 GB con contexto reducido.

La cuantización solo afecta a los expertos enrutados (512 por capa, 8 activos más 1 compartido), que representan el 97% de los pesos y se almacenan en FP4 E2M1 con escalas FP8 E4M3 por cada 16 valores y una escala global FP32 por tensor. Las activaciones que entran en esos expertos se cuantizan dinámicamente a NVFP4 en tiempo de ejecución. El resto de componentes (atención, expertos compartidos, capa MTP, torre de visión, embeddings y routers) se mantienen en BF16 para preservar la estabilidad de la recurrencia y la aceptación del decodificado especulativo.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización FP4 nativa para GPUs Blackwell (B200/B300/GB300, RTX PRO 6000, RTX 50xx y DGX Spark GB10); por otro, demuestra que un MoE multimodal de 124B puede caber en hardware de escritorio profesional con una degradación de perplejidad muy contenida (+0,039 nats/token en wikitext-2 y −0,019 en chat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3VLForConditionalGeneration: 42 capas decodificadoras (35 KDA lineal + 7 MLA con compuerta), 2 capas densas + 40 MoE, 1 capa MTP, ViT de 27 capas |
| Parametros totales | 127.920.654.544 (124B) |
| Parametros activos | 5,5B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos estáticos, grupo de 16; activaciones dinámicas por 16 con escala global estática); resto en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con compressed-tensors, esquema nvfp4-pack-quantized (weight_packed uint8, weight_scale FP8, weight_global_scale / input_global_scale FP32) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE híbrida con dos mecanismos de atención combinados: 35 capas de atención lineal KDA (Kimi Delta Attention) y 7 capas de MLA con compuerta. De las 42 capas decodificadoras, las dos primeras son densas y las 40 restantes son MoE con 512 expertos enrutados, 8 activos por token y 1 experto compartido. Incluye además una capa MTP (multi-token prediction) para decodificación especulativa y una torre de visión de 27 capas que habilita la entrada image-text-to-text.

El proceso de cuantización es secuencial por capas, ya que el modelo completo en BF16 ocuparía unos 255 GB y no cabría en una máquina de 128 GB. Para cada capa se construye el esqueleto en meta device, se carga desde el checkpoint FP8 y se desconvierte a BF16 al vuelo. Después se ejecuta una pasada de calibración en BF16 que registra, por experto, el abs-max de las entradas a gate/up y a down sobre los tokens realmente enrutados a ese experto. La cuantización de pesos usa una escala global por tensor derivada del abs-max, con gate_proj y up_proj compartiendo escala para satisfacer el kernel fusionado w13. Finalmente, una pasada de propagación con W4A4 simulado recalibra las capas posteriores sobre entradas realistas; el error relativo de salida por capa frente a BF16 quedó entre el 3,0% y el 6,1%, con una media del 4,8%.

Los datos de calibración son 512 secuencias de 2.048 tokens formateadas con la plantilla de chat y thinking habilitado: 256 de HuggingFaceH4/ultrachat_200k, 128 de open-r1/OpenR1-Math-220k y 128 de ise-uiuc/Magicoder-Evol-Instruct-110K. El stack software empleado fue torch 2.11.0+cu130, transformers 4.56.2, compressed-tensors 0.16.0 y flash-linear-attention 0.5.2, con un tiempo de conversión de 2,4 horas en una DGX Spark GB10.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento con modo thinking (la calibración se hizo con thinking habilitado y se mencionan etiquetas think en la model card).
- Generación y comprensión de código, incluyendo trazas de razonamiento sobre problemas de programación.
- Razonamiento matemático, calibrado con trazas de OpenR1-Math-220k.
- Procesamiento multimodal image-text-to-text mediante torre ViT de 27 capas.
- Soporte de tool calling y function calling (mencionado en la evaluación como benchmark de tool use).
- Capacidades de agente y razonamiento multi-paso, apoyadas por la capa MTP y el decodificado especulativo.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana puede mantener conversaciones multi-turno con documentos extensos adjuntos sin truncar, algo útil en atención al cliente técnica o soporte interno.
- Análisis de documentos técnicos con imágenes: al ser image-text-to-text, puede procesar manuales, diagramas o capturas junto al texto, adecuado para soporte de ingeniería y documentación.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y su entrenamiento con datos de código permiten integrarlo en flujos de revisión automática, generación de tests o corrección de parches.
- Razonamiento matemático asistido: útil para tutores automáticos, verificación de demostraciones o resolución de problemas paso a paso con trazas de razonamiento.
- Despliegue en hardware de borde profesional: con 82,2 GB en disco cabe en una DGX Spark de 128 GB, lo que habilita prototipos de agentes multimodales en entornos con espacio y consumo limitados.
- Evaluación de cuantizaciones FP4: sirve como referencia práctica para investigadores que quieran medir el impacto de NVFP4 W4A4 frente a FP8 en modelos MoE multimodales.
- Servicio de inferencia con vLLM: al publicarse con library_name vllm y formato compressed-tensors, se integra directamente en despliegues con esa pila para servir peticiones image-text-to-text.

## Benchmarks y rendimiento

Los datos disponibles son de evaluación de cuantización, no de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). La model card indica que los benchmarks de tarea (matemáticas, código y tool use) están pendientes o no se incluyen.

| Conjunto | Tokens | PPL FP8 | PPL NVFP4 | ΔNLL (nats/token) | KL(FP8‖NVFP4) por token | Acuerdo top-1 |
|---|---|---|---|---|---|---|
| wikitext-2 test (64 × 2048) | 131.008 | 5,613 | 5,836 | +0,039 | 0,140 | 86,4% |
| ultrachat_200k test_sft (32 × 2048) | 65.504 | 7,452 | 7,313 | −0,019 | 0,129 | 89,7% |

Además, la model card reporta 21,7 tok/s en un único stream con vLLM sobre una DGX Spark GB10.

## Requisitos de hardware

- VRAM estimada: 82,2 GB de pesos en disco; en inferencia se necesita margen adicional para caché KV y activaciones, por lo que una tarjeta de 96 GB funciona con contexto reducido y una de 128 GB (DGX Spark) permite contexto más amplio.
- GPU recomendadas: NVIDIA Blackwell con tensor cores FP4 nativos, es decir B200, B300, GB300, RTX PRO 6000, RTX 50xx y DGX Spark GB10.
- Cabe en GPU de consumo: sí, en RTX 50xx de gama alta con suficiente VRAM; no en GPUs de 24 GB o menos sin reducir contexto drásticamente.
- Opciones de despliegue: vLLM es la opción soportada de forma nativa (library_name vllm, formato compressed-tensors). Otras pilas como llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput: 21,7 tok/s en single stream medido en DGX Spark GB10 con vLLM; no hay datos de throughput agregado ni de latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-NVFP4 (esta ficha) | 124B totales / 5,5B activos | 262.144 | NVFP4 W4A4 (solo expertos) | MIT | Hugging Face, vLLM |
| inclusionAI/Ling-3.2-air (FP8) | 124B totales / 5,5B activos | 262.144 | FP8 E4M3, bloques 128×128 | MIT | Hugging Face |
| Alternativas MoE multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE multimodales de ~100B); los datos de rendimiento frente al modelo base FP8 se limitan a perplejidad y acuerdo top-1.

## Limitaciones y advertencias

- La cuantización solo cubre los expertos enrutados; el resto se mantiene en BF16, por lo que el ahorro de memoria es de 129,3 GB a 82,2 GB y no mayor.
- La perplejidad en texto enciclopédico sube un 4% frente a FP8; en chat se mantiene dentro del ruido.
- El acuerdo top-1 con FP8 es del 86,4% en wikitext-2 y del 89,7% en chat, lo que implica divergencias de token no despreciables en generación libre.
- Requiere GPUs Blackwell con soporte FP4 nativo; en hardware anterior el rendimiento o la compatibilidad pueden verse comprometidos.
- La model card no reporta benchmarks de tareas (matemáticas, código, tool use) para esta cuantización, por lo que el impacto en capacidades específicas no está cuantificado.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de calibración.
- El repo tiene 26 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicación reciente y poco validada por la comunidad.
- El contexto de 262.144 tokens en hardware de 96 GB requerirá reducir la ventana efectiva; no se especifica el máximo alcanzable en esa configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kadiraltan/Ling-3.2-air-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Dataset de calibración chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de calibración matemáticas: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de calibración código: https://huggingface.co/datasets/ise-uiuc/Magicoder-Evol-Instruct-110K
