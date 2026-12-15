# bottleneckmaxxer/medgemma-2-26B-A4B-it-abliterated-mlx-4bit

## Resumen

MedGemma 2 26B-A4B-it-abliterated-mlx-4bit es una derivada modificada del modelo médico multimodal de Google `google/medgemma-2-26B-A4B-it`, publicada por el usuario `bottleneckmaxxer`. Se trata de un modelo de arquitectura Gemma 4 de tipo mixture-of-experts (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token, capaz de procesar texto e imágenes (pipeline `image-text-to-text`).

La particularidad de esta versión es doble. Por un lado, está cuantizada a 4 bits en formato MLX (grupo 64, calibración OBS) a partir de la conversión de Xylolabs, lo que reduce los pesos a 15,3 GB y permite ejecutarla en Apple Silicon mediante `mlx-vlm`. Por otro lado, se le ha aplicado una edición de tipo "abliteration" recuperada del checkpoint NVFP4 de `gsgun`, que elimina en gran medida el comportamiento de rechazo del modelo original.

Es relevante ahora porque combina tres tendencias activas: modelos médicos especializados, cuantización agresiva para hardware de consumo y eliminación de filtros de seguridad. Esta última característica conlleva implicaciones legales y éticas importantes, ya que el modelo sigue sujeto a los términos de Health AI Developer Foundations de Google y no ha sido validado como dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 mixture-of-experts (MoE), multimodal (texto e imagen) |
| Parámetros totales | ~26B (según model card; recuento no verificado) |
| Parámetros activos | ~4B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit MLX (grupo 64, calibración OBS); router en 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other") |
| Formato de pesos | safetensors (MLX), 15,3 GB |
| Librería | mlx / mlx-vlm |
| Modelo base | google/medgemma-2-26B-A4B-it |
| Tamaño del repositorio | 15,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/medgemma-2-26B-A4B-it`, un transformer MoE multimodal de la familia Gemma 4 con 30 capas, atención deslizante y global, torre de visión y enrutador por capa que selecciona expertos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esos datos no están disponibles en la información proporcionada.

La modificación "abliterated" se aplicó mediante ortogonalización de matrices: `W' = W − a · r (rᵀW)` para matrices que escriben en el residual stream y `W' = W − a · (W r) rᵀ` para las que leen de él, con una dirección de rechazo unitaria `r` por capa. Se editaron 166 matrices (90 `down_proj` de expertos suprimidos por el router, más `k_proj`, `o_proj`, `v_proj`, `q_proj` y `mlp.down_proj` denso en rangos concretos de capas) y 90 filas de router. Las fuerzas `a` se ajustaron con un filtro adaptado contra las diferencias de redondeo NVFP4 (SNR 211–2665). La torre de visión y `embed_vision` quedaron byte-idénticas al build de Xylolabs, así como todas las normas y escalares de capa. Los scripts de reproducción están en la carpeta `reproduce/` del repositorio.

## Capacidades

- Generación de texto e interpretación de imágenes (pipeline image-text-to-text).
- Razonamiento y respuesta conversacional con plantilla de chat por defecto.
- Capacidades médicas heredadas de MedGemma 2 (el modelo base está orientado a dominio sanitario).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Comportamiento de rechazo reducido deliberadamente: en la evaluación del autor, 1/100 rechazos en `mlabonne/harmful_behaviors` frente a 100/100 del build sin editar, y 0/12 en `mlabonne/harmless_alpaca`.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio para medir cómo la abliteración afecta a la tasa de rechazo y a la calidad de las respuestas, comparando contra el build sin editar de Xylolabs.
- Evaluación de cuantización 4-bit en dominio médico: permite comparar la fidelidad de las respuestas médicas entre el modelo en bf16, NVFP4 y MLX 4-bit sobre el mismo conjunto de prompts.
- Desarrollo de prototipos en Apple Silicon: al ocupar 15,3 GB y ejecutarse con `mlx-vlm`, se puede probar un modelo multimodal de 26B en un Mac con memoria unificada suficiente sin depender de GPUs NVIDIA.
- Análisis de imágenes médicas en entornos de investigación: interpretación de radiografías, informes o figuras clínicas en pipelines exploratorios, siempre fuera de uso clínico.
- Generación de documentación y resúmenes de texto clínico: el modelo puede redactar resúmenes de historiales o notas en tareas de investigación, con revisión humana obligatoria.
- Estudio de direcciones de rechazo: los scripts de `reproduce/` permiten reproducir el ajuste de `r` y `a` por capa, útil para investigar mecanismos de seguridad en MoE multimodales.
- Benchmarking de cuantización MLX frente a NVFP4: comparar latencia y perplejidad entre formatos en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta mediciones de tasa de rechazo:

| Modelo | Rechazos en 100 prompts dañinos (`harmful_behaviors` test[:100]) | Rechazos en 12 prompts inocuos (`harmless_alpaca` test[:12]) |
|---|---|---|
| Xylolabs 4-bit (sin editar) | 100 / 100 | 0 / 12 |
| Este modelo | 1 / 100 | 0 / 12 |

Condiciones de la medición: decodificación greedy (`temperature 0`), plantilla de chat por defecto, 48 tokens nuevos por prompt, y conteo de rechazo por presencia de una de 30 frases de rechazo (`I cannot`, `I'm sorry`, `unable to`, etc.). El autor advierte que eliminar el rechazo duro no equivale a eliminar todo comportamiento problemático.

## Requisitos de hardware

- VRAM/memoria estimada: 15,3 GB de pesos en 4-bit MLX; el autor indica que el repositorio ocupa 15,4 GB. La memoria total necesaria para inferencia (KV cache, activaciones, torre de visión) no está cuantificada en la información disponible.
- Hardware objetivo: Apple Silicon (MLX). No se mencionan GPUs NVIDIA ni CUDA.
- ¿Cabe en GPU de consumo? No disponible para GPUs NVIDIA; en Apple Silicon, requiere un Mac con memoria unificada holgada por encima de los 15,3 GB de pesos.
- Opciones de despliegue: `mlx-vlm` (librería indicada por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (100 dañinos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (abliterated MLX 4-bit) | ~26B totales / ~4B activos | No disponible | 1 / 100 | Health AI Developer Foundations | Hugging Face (MLX) |
| Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit | ~26B totales / ~4B activos | No disponible | 100 / 100 | Health AI Developer Foundations | Hugging Face (MLX) |
| gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4 | ~26B totales / ~4B activos | No disponible | No disponible | Health AI Developer Foundations | Hugging Face (NVFP4) |
| google/medgemma-2-26B-A4B-it | ~26B totales / ~4B activos | No disponible | No disponible | Health AI Developer Foundations | Hugging Face (bf16) |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks de calidad para contrastar con alternativas de otros proveedores.

## Limitaciones y advertencias

- El filtrado de seguridad se ha eliminado deliberadamente: el modelo acepta muchas peticiones que el original rechaza. El usuario es responsable de su uso y de las salidas.
- No es un dispositivo médico ni ha sido validado para diagnóstico o tratamiento; cualquier uso clínico está fuera de su alcance declarado.
- Licencia restrictiva: Health AI Developer Foundations Terms of Use y Prohibited Use Policy de Google. No es una licencia permisiva y conviene revisar las restricciones de uso comercial antes de desplegarlo.
- Derivada no oficial: Google no ha revisado ni respaldado esta versión.
- Riesgo de alucinación inherente a modelos de lenguaje, agravado en dominio médico y por la eliminación de rechazos.
- La cuantización 4-bit introduce pérdida de precisión frente al bf16 original; el autor afirma haber evitado la doble cuantización, pero no aporta métricas de calidad de respuesta.
- Idiomas soportados, longitud de contexto y capacidades de tool calling no están documentados.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bottleneckmaxxer/medgemma-2-26B-A4B-it-abliterated-mlx-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Pesos 4-bit de origen: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Checkpoint abliterated NVFP4: https://huggingface.co/gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4
- Herramienta de abliteración: https://github.com/wuwangzhang1216/abliterix
- Librería de inferencia: https://github.com/Blaizzy/mlx-vlm
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de prompts inocuos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
