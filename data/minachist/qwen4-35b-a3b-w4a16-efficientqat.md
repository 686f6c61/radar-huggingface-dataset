# Minachist/Qwen4-35B-A3B-W4A16-EfficientQAT

## Resumen

Qwen4-35B-A3B-W4A16-EfficientQAT es una versión cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Minachist. Se trata de un transformer de tipo mixture-of-experts (MoE) con 45.806 millones de parámetros totales que, tras la cuantización en precisión mixta W4A16 (pesos a 4 bits, activaciones a 16 bits, 4,61 bits por peso de media), ocupa 18,7 GiB de VRAM para los pesos y puede ejecutarse en una única GPU de 24 GB mediante vLLM.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamaño en hardware de consumo: mantiene el pipeline image-text-to-text del modelo base y añade decodificación especulativa mediante MTP (multi-token prediction) para acelerar la generación. La cuantización se entrenó con EfficientQAT, un esquema de quantización-aware training que combina Block-AP y entrenamiento de escalas de extremo a extremo sobre conversaciones generadas por el propio modelo.

Es relevante ahora porque demuestra que un MoE de ~46B parámetros con capacidades de visión y contexto de hasta 1.048.576 tokens puede servirse en una RTX 3090, con velocidades de decodificación de 244 tokens/s y prefill de 3.800 tokens/s a 1M de contexto, delegando la mayor parte del KV cache a RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) multimodal, 40 capas, router top-8 sobre 256 expertos |
| Parametros totales | 45.806.845.503 (≈45,8B) |
| Parametros activos | 8 de 256 expertos por token (dato exacto de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (texto); 229.376 tokens con imágenes a resolución completa |
| Tipos de cuantizacion | W4A16, precisión mixta, 4,61 bits por peso de media; escalas en fp16; tensores no cuantizados en formato original |
| Idiomas soportados | no disponible (la evaluación incluye dominio japonés, general, código y matemáticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors (int4) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 256 expertos y enrutamiento top-8 por token, con capacidades multimodales (image-text-to-text). La cuantización W4A16 se realizó con EfficientQAT en dos fases: primero Block-AP (block-wise approximate quantization) y después entrenamiento de escalas de extremo a extremo. El conjunto de calibración fueron conversaciones escritas por el propio modelo, con thinking activado, repartidas en cuatro dominios (japonés, general, matemáticas y código), sin solapamiento con el conjunto de test de 987 conversaciones.

La innovación técnica destacable es doble. Por un lado, el esquema EfficientQAT reduce la divergencia KL respecto al modelo BF16 un 35% frente a RTN (round-to-nearest) con el mismo ancho de bits: KL de 0,0421 frente a 0,0647 en el conjunto agregado, y mejora en 978 de las 987 conversaciones de test. Por otro, el modelo incluye decodificación especulativa MTP que redacta 3 tokens por paso y eleva la velocidad de decodificación de 156 a 244 tokens/s. El autor advierte que el router es muy sensible: los expertos 8.º y 9.º empatan en el 32% de los tokens incluso con logits en BF16, y ejecutar el router en BF16 en lugar de FP32 cambia la elección de experto en ~20% de tokens por capa, efectos que se acumulan en las 40 capas.

## Capacidades

- Generación de texto y razonamiento con modo thinking y esfuerzo de razonamiento configurable.
- Comprensión de imágenes (pipeline image-text-to-text), con soporte de imágenes hasta 2048x2048 por defecto y resolución completa con contexto reducido.
- Razonamiento matemático y generación de código, evaluados en los dominios de math y code del conjunto de test.
- Capacidades multilingües, con evaluación específica en japonés además de inglés/general.
- Decodificación especulativa integrada (MTP) para acelerar la inferencia.
- Contexto largo extremo: hasta 1.048.576 tokens en modo solo texto, con KV cache mayoritariamente en RAM del sistema.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto largo lo permiten.

## Casos de uso

- Despliegue de un MoE multimodal en una sola GPU de 24 GB: el modelo cabe en una RTX 3090 con 18,7 GiB de pesos y 49 GiB de RAM del sistema, lo que permite servir un modelo de ~46B en hardware de consumo o estaciones de trabajo modestas.
- Análisis de documentos largos con imágenes: con hasta 229.376 tokens de contexto en modo multimodal, se pueden procesar informes, contratos o expedientes con figuras y tablas en una sola pasada.
- Procesamiento de corpus masivos en una pasada: el contexto de 1.048.576 tokens en modo texto permite resumir, extraer entidades o responder preguntas sobre libros completos o bases de código sin trocear.
- Asistente conversacional multi-turno con prefix caching: el autor indica que con prefix caching activado cada nuevo turno solo preprocesa los tokens nuevos, lo que abarata conversaciones largas en producción.
- Generación de código y razonamiento matemático: el dominio code y math muestra las KL más bajas (0,0147 y 0,0120), lo que sugiere que la cuantización preserva bien estas capacidades; útil en pipelines de CI/CD y asistentes de programación.
- Evaluación científica y de razonamiento complejo: GPQA Diamond con 87,1 de precisión media en 4 ejecuciones, adecuado para asistencia en investigación técnica con modo thinking.
- Servicio de inferencia de alto throughput: 244 tokens/s de decodificación con MTP y 7.900 tokens/s de prefill hasta 32k permiten atender cargas interactivas en una sola GPU.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Qwen4-35B-A3B (BF16) |
|---|---|---|
| GPQA Diamond (media de 4 ejecuciones) | 87,1 (86,4 / 87,4 / 86,9 / 87,9) | 86,9 |
| GPQA Diamond, física | 94,2 | no disponible |
| GPQA Diamond, química | 84,4 | no disponible |
| GPQA Diamond, biología | 68,4 | no disponible |

Divergencia KL respecto al BF16 (menor es mejor, en nats, sobre 987 conversaciones):

| Modelo | Global | Japonés | General | Código | Matemáticas |
|---|---|---|---|---|---|
| Este modelo | 0,0421 | 0,0960 | 0,0456 | 0,0147 | 0,0120 |
| Solo Block-AP | 0,0456 | 0,1037 | 0,0504 | 0,0159 | 0,0125 |
| RTN mismo ancho de bits | 0,0647 | 0,1397 | 0,0699 | 0,0277 | 0,0214 |

Rendimiento medido en una RTX 3090 con 125 GiB de RAM:

| Métrica | Con MTP | Sin MTP |
|---|---|---|
| Decodificación, 1 petición | 244 tok/s | 156 tok/s |
| Decodificación tras prompt de 32k / 1M | 244 / 203 tok/s | 156 / 129 tok/s |
| Prefill 0-32k | 7.900 tok/s | - |
| Prefill 0-128k | 6.600 tok/s | - |
| Prefill 0-512k | 4.700 tok/s | - |
| Prefill 0-1M | 3.800 tok/s | - |

El autor advierte que las cifras KL solo sirven para comparar versiones cuantizadas de este mismo modelo y no deben compararse con KL de otros modelos, dado que la sensibilidad del router domina la métrica.

## Requisitos de hardware

- VRAM para pesos: 18,7 GiB (18,6 GiB en modo solo texto).
- VRAM total: una GPU de 24 GB es suficiente; el KV cache se reparte entre GPU y RAM del sistema (1.095.348 tokens de capacidad total).
- RAM del sistema: 49 GiB con configuración por defecto (tabla n-gram y KV cache en host), 47 GiB en solo texto, 31 GiB con imágenes a resolución completa.
- GPU recomendadas: RTX 3090 (medido), RTX 4090, A100, H100; cualquier GPU con ≥24 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 y equivalentes con 24 GB.
- Despliegue: vLLM con los parches incluidos en `vllm-patch/` (obligatorios); instrucciones de compilación y arranque en `vllm-patch/README.md`.
- Descarga: 58 GiB.
- Latencia y throughput: ver tabla de benchmarks (244 tok/s decodificación con MTP, 7.900 tok/s prefill a 32k).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (W4A16 EfficientQAT) | 45,8B totales, MoE top-8/256 | 1.048.576 (texto); 229.376 (imagen) | 87,1 | Apache 2.0 | Hugging Face, vLLM con parches |
| Qwen4-35B-A3B (BF16) | 45,8B totales, MoE top-8/256 | no disponible | 86,9 | Apache 2.0 | Hugging Face |
| Misma cuantización con RTN | 45,8B totales | no disponible | no disponible | Apache 2.0 | no disponible como artefacto |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la comparativa se limita al modelo base y a la variante RTN del mismo esquema de cuantización.

## Limitaciones y advertencias

- Sensibilidad del router: los expertos 8.º y 9.º empatan en el 32% de los tokens; pequeñas diferencias numéricas cambian la elección de experto en ~20% de tokens por capa, acumulándose en 40 capas. Dos implementaciones BF16 correctas difieren con KL 0,020 (0,052 en japonés).
- La métrica KL mide principalmente la sensibilidad del router, no la calidad; el autor recomienda evaluar con resultados de tareas reales.
- Requiere parches específicos de vLLM (`vllm-patch/`); no funciona con vLLM estándar sin ellos.
- El KV cache reside mayoritariamente en RAM del sistema, lo que exige ~49 GiB de RAM y añade latencia dependiente del ancho de banda de host.
- La cuantización W4A16 puede degradar capacidades no evaluadas; la evaluación se limita a cuatro dominios y a GPQA Diamond.
- Idiomas soportados no declarados oficialmente; la evaluación multilingüe se reduce a japonés.
- Riesgo de alucinación inherente a modelos generativos, no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B.
- El contexto máximo con imágenes a resolución completa se reduce a 229.376 tokens, muy por debajo del modo texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Minachist/Qwen4-35B-A3B-W4A16-EfficientQAT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parches de vLLM e instrucciones: `vllm-patch/README.md` (incluido en el repositorio del modelo)
