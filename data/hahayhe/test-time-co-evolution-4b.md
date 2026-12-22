# hahayhe/test-time-co-evolution-4B

## Resumen

Test-Time Co-Evolution 4B es un checkpoint de ajuste fino supervisado (SFT) de pesos completos derivado de Qwen/Qwen3.5-4B, publicado por el usuario hahayhe en Hugging Face. El modelo conserva la arquitectura multimodal image-text-to-text del base (con torre de visión y proyector multimodal) y se distribuye en formato safetensors estándar, listo para cargarse directamente sin fusión de adaptadores.

El ajuste se realizó sobre 69.820 muestras de trayectorias paso a paso, supervisando únicamente la respuesta final del asistente (incluido el razonamiento y la respuesta). El objetivo declarado es reforzar capacidades de razonamiento, uso de herramientas y conversación multi-turno en un modelo de 4.539 millones de parámetros con licencia Apache-2.0.

Su relevancia es limitada pero concreta: es un ejemplo reproducible de SFT de pesos completos sobre Qwen3.5-4B con receta y configuración documentadas, útil para quien quiera evaluar el efecto del ajuste en tareas de razonamiento y tool use, o como punto de partida para experimentos propios. No se han publicado evaluaciones de capacidades ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, clase `Qwen3_5ForConditionalGeneration`), con torre de visión y proyector multimodal |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (cutoff de SFT; la configuración original del base se mantiene, pero no se ha validado más allá del cutoff) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), configuración de modelo y generación, tokenizador, plantilla de chat y ajustes de procesador de imagen/vídeo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text con torre de visión y proyector multimodal. El SFT se aplicó sobre los pesos del modelo de lenguaje, manteniendo congelados la torre de visión y el proyector multimodal. La inferencia de referencia se validó con PyTorch 2.8.0+cu128, Transformers 5.8.0, Accelerate 1.11.0, BF16 y atención SDPA sobre una NVIDIA A800; también se mencionan kernels opcionales de atención lineal (flash-linear-attention 0.4.2 y causal-conv1d 1.6.2.post1) para mejorar el throughput.

El entrenamiento usó 69.820 muestras de trayectorias paso a paso, con supervisión únicamente sobre la respuesta final del asistente (razonamiento y texto de respuesta), mientras los mensajes históricos actúan como contexto. Hiperparámetros: cutoff de 32.768 tokens, batch efectivo de 128, learning rate 1e-5, schedule coseno con 10% de warmup, 3 épocas y 1.638 pasos de optimizador. No se documenta composición del dataset, ni uso de RLHF/DPO, ni detalles sobre datos de entrenamiento (excluidos del repositorio).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat y modo de razonamiento activable (etiquetas think).
- Razonamiento paso a paso supervisado explícitamente durante el SFT.
- Uso de herramientas (tool use) y function calling, según las etiquetas del modelo y el objetivo del ajuste.
- Capacidad multimodal heredada del base (image-text-to-text), aunque el SFT se realizó solo con datos de texto y la calidad de imagen/vídeo tras el ajuste no se ha evaluado.
- Razonamiento aritmético básico verificado en pruebas de humo (por ejemplo, 17 × 23 = 391) y generación de funciones Python.
- Capacidades multilingües: no documentadas explícitamente; el ejemplo de la model card usa chino.

## Casos de uso

- Evaluación de recetas de SFT: reproducir el ajuste sobre Qwen3.5-4B con los hiperparámetros documentados (3 épocas, 1e-5, batch 128) para comparar el efecto del co-evolution a nivel de trayectoria frente al modelo base.
- Asistentes conversacionales con razonamiento explícito: usar el modo thinking para tareas de varios pasos donde interese inspeccionar la cadena de razonamiento antes de la respuesta final.
- Pipelines de tool calling: integrar el modelo en flujos donde el asistente deba invocar funciones o APIs, aprovechando la supervisión específica sobre trayectorias con uso de herramientas.
- Generación de código asistida: el modelo produce funciones Python válidas en pruebas de humo, por lo que puede emplearse en tareas de autocompletado o generación de utilidades dentro de un flujo de desarrollo.
- Investigación en razonamiento test-time: el nombre del checkpoint sugiere experimentos de co-evolución en tiempo de test; puede servir como base para comparar estrategias de decodificación o de búsqueda con un modelo de 4B.
- Despliegue en entornos con recursos moderados: con 4.539 millones de parámetros en BF16, cabe en GPUs de gama alta para consumo (por ejemplo, RTX 4090) y en GPUs de centro de datos (A800, A100, H100) mediante vLLM o Transformers.
- Prototipado multimodal: al conservar la torre de visión y el procesador de imagen/vídeo, puede usarse para pruebas exploratorias de entrada image-text-to-text, con la advertencia de que la calidad multimodal tras el SFT no está evaluada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe pruebas de humo (aritmética 17 × 23 = 391 y generación de funciones Python con logits finitos y tokens de fin normales) y aclara explícitamente que no son evaluaciones exhaustivas de capacidades. El rendimiento con vLLM no se ha medido para esta release.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,1 GB solo para pesos (4.539 millones de parámetros × 2 bytes); el consumo real crece con la longitud de contexto, el tamaño de batch y el motor de inferencia.
- GPU recomendadas: NVIDIA A800 (entorno de validación), A100, H100; también cabe en GPUs de consumo de gama alta como RTX 4090 (24 GB) en BF16 con contexto moderado.
- Opciones de despliegue: Transformers (probado con PyTorch 2.8.0+cu128, Transformers 5.8.0, Accelerate 1.11.0, SDPA), vLLM con soporte para Qwen3.5 (`vllm serve ... --dtype bfloat16 --max-model-len 32768`), y kernels opcionales flash-linear-attention 0.4.2 y causal-conv1d 1.6.2.post1 para mejorar throughput.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Test-Time Co-Evolution 4B | 4.539 M | 32.768 (cutoff SFT) | Sin benchmarks publicados | Apache-2.0 | Hugging Face (11 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4.000 M | Configuración original de Qwen3.5 (no detallada aquí) | Benchmarks del base no incluidos en la información disponible | Apache-2.0 | Hugging Face |
| Alternativas de 4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es frente a su modelo base Qwen/Qwen3.5-4B: mismo tamaño y licencia, con la diferencia de que este checkpoint añade SFT sobre trayectorias de razonamiento y tool use, a costa de no haber validado contextos superiores a 32.768 tokens ni la calidad multimodal tras el ajuste.

## Limitaciones y advertencias

- No hay benchmarks publicados: las únicas validaciones son pruebas de humo de aritmética y generación de código.
- La calidad multimodal (imagen/vídeo) tras el SFT no se ha evaluado, aunque los pesos de visión se conservan.
- El contexto más allá de 32.768 tokens no está validado, pese a mantener la configuración original del base.
- El modelo es un SFT de un autor individual con 11 descargas y 0 likes; no hay evidencia de evaluación independiente ni de uso en producción.
- Riesgo de alucinación y sesgos: no documentados; al ser un ajuste sobre datos de trayectorias no publicados, no se puede auditar la composición del dataset.
- Idiomas soportados no documentados; el ejemplo de la model card está en chino.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio y la licencia del modelo base.
- El rendimiento con vLLM no se ha medido; el entorno validado es Transformers con SDPA en BF16.
- Los archivos de datos de entrenamiento, trayectorias crudas, credenciales, shards de optimizador y estado RNG están excluidos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/hahayhe/test-time-co-evolution-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/hahayhe/test-time-co-evolution-4B/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hahayhe/test-time-co-evolution-4B/blob/main/NOTICE
