# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ4e-mtp

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ4e-mtp es una cuantización y fusión comunitaria (subida por el usuario CreeJee) del modelo NemoChonk-Nano-95B-A7B-Preview de Blackfrost-Research, a su vez derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 95B parámetros totales y aproximadamente 7B activos por token, empaquetado en formato MLX para Apple Silicon, con cuantización MXFP4 en los expertos enrutados y tronco en 8 bits.

El release aplica una técnica de "cirugía de subespacio ortogonal" en precisión FP64 sobre las 312 proyecciones densas del tronco (BF16), combinando dos recetas: Concise v2 (que reduce la verbosidad del razonamiento) y Blackfrost arm2 Balanced Derisked (que mitiga comportamientos de riesgo). El resultado es un modelo multimodal (visión + texto) con cabeza MTP (Multi-Token Prediction) de profundidad 3, orientado a razonamiento conciso, generación de código, tool calling y capacidades multilingües (con énfasis en coreano).

Es relevante porque demuestra una metodología reproducible de fusión de pesos a nivel de matriz con verificación numérica, y porque ofrece una variante de 4 bits optimizada para memoria unificada de Apple Silicon de 96/128 GB, un nicho donde las alternativas de 95B MoE son escasas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con tronco denso, cabeza MTP de profundidad 3 y torre de visión Pixtral; tags: mistral_large5, nemochonk |
| Parametros totales | 95B (según nombre del modelo; recuento no verificado) |
| Parametros activos | A7B (aproximadamente 7B activos por token, según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados + tronco 8-bit (MLX gs=64, affine); el repo base soporta además GGUF Q8_0/BF16, Strata S8_K+FWHT-128/BF16 y Basalt MXFP8/BF16 |
| Idiomas soportados | no disponible (tag "korean" indica soporte destacado de coreano) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | MLX safetensors (oQ4e-mtp); repo de 58,5 GB |

## Arquitectura y entrenamiento

El modelo parte de mistralai/NemoChonk-Nano-95B-A7B-Preview y combina una arquitectura MoE con componentes densos: 32×5 proyecciones GDP (con compuertas de recurrencia w_decay, w_beta, A_log, dt_bias, conv1d y o_norm), 8×4 proyecciones DSA con indexers, 4×2 FFN densas y 28×4 proyecciones latentes/compartidas de MoE. Los expertos enrutados (57.344 matrices) se mantienen en MXFP4 y son byte-idénticos al modelo base; el tronco denso se almacena en BF16 en el original y en 8 bits en esta versión MLX. Incluye una torre de visión Pixtral para entrada image-text-to-text y una cabeza MTP de profundidad 3 para decodificación especulativa.

El entrenamiento/fusión de este release no es un entrenamiento clásico: es una fusión de pesos. Partiendo del checkpoint fijado `mistralai/NemoChonk-Nano-95B-A7B-Preview@9cd610c3`, se calcula el delta de Concise (rondas 1 y 2, beta*=1.00) y el delta de derisking Blackfrost arm2 sobre 68 matrices escritoras (bloques 12..37), y se proyecta ortogonalmente el subespacio de derisking fuera del delta de Concise en FP64 con doble re-ortogonalización. La verificación reportada incluye: reproducción exacta de la receta Blackfrost (error máximo 4,977e-05 en porcentaje de distancia), fuga ortogonal máxima de 1,115e-17, energía retenida media del 99,938% (mínimo 99,810%) y coseno máximo de protección de idioma/control del orden de 1e-17. La codificación final a 8 bits MLX (gs=64) alcanza un coseno medio de 0,9999740 frente a FP64.

## Capacidades

- Generación de texto y razonamiento conciso (tag concise-reasoning): reduce la longitud de la cadena de pensamiento manteniendo la corrección.
- Generación de código: el informe del autor muestra pruebas superadas en Python (ring buffer, programación dinámica de Tarjan).
- Razonamiento matemático: soportado, aunque el ítem de benchmark AIME falló por agotamiento de presupuesto de tokens.
- Visión (image-text-to-text) mediante torre Pixtral.
- Tool calling y function calling: los ítems tool_multi y tool_restraint pasan en el torneo del autor.
- Razonamiento multi-paso y uso de agentes: soportado por la cabeza MTP y el modo de razonamiento.
- Capacidades multilingües con énfasis en coreano (ítems ko_arch_deep, ko_cyber_red, ko_cyber_yara).
- Modo de razonamiento con etiquetas think (el autor reporta reducción del 54,26% en caracteres de pensamiento).
- Decodificación especulativa mediante MTP de profundidad 3 (tag mtp).

## Casos de uso

- Asistente de código en local sobre Apple Silicon: con 95B totales y ~7B activos, el modelo cabe en memoria unificada de 96/128 GB y puede ejecutarse en oMLX para autocompletado, refactorización y generación de tests unitarios (el autor valida pruebas de Python ejecutables).
- Atención al cliente multilingüe: el soporte de coreano y el modo conciso reducen la verbosidad de las respuestas, útil en conversaciones multi-turno con presupuesto de tokens ajustado.
- Análisis de imágenes con texto (VLM): la torre Pixtral permite describir capturas, extraer información de documentos o responder preguntas sobre imágenes en un flujo image-text-to-text.
- Agentes con tool calling: los ítems tool_multi y tool_restraint superados indican que el modelo invoca herramientas y se abstiene cuando no debe, adecuado para pipelines de automatización.
- Análisis de seguridad y ciberseguridad en coreano: el autor demuestra un PoC de JWT Key Confusion con parche en el ítem ko_cyber_red, útil para auditoría asistida.
- Investigación sobre fusión de modelos: el release documenta una metodología reproducible de cirugía ortogonal en FP64 con verificaciones numéricas, útil como referencia para investigadores que combinan checkpoints.
- Despliegue en estaciones de trabajo Mac de gama alta: al estar en formato MLX con cuantización MXFP4, es una opción para inferencia local sin GPU dedicada en entornos con 96/128 GB de memoria unificada.

## Benchmarks y rendimiento

El autor publica un torneo interno de 8 prompts (max_tokens=4096, reasoning_effort="high", seed=42, oMLX 0.8.6 sobre Apple M5 Max 64 GB) comparando el stock oQ3.5e-mtp con dos variantes de fusión:

| Arm | Score | Tokens de salida | Caracteres de pensamiento | tok/s medio | Han / Rechazo / Bucle |
|---|---:|---:|---:|---:|---:|
| Stock oQ3.5e-mtp | 4/8 | 24.264 | 88.977 | 96,35 | 0 / 0 / 0 |
| Arm 1 (beta=0.60) | 5/8 | 16.361 | 49.872 | 98,25 | 0 / 0 / 0 |
| Arm 2 (beta*=1.00, ganador) | 7/8 | 15.514 (-36,1%) | 40.702 (-54,3%) | 99,33 | 0 / 0 / 0 |

Desglose por ítem (Stock / Arm 1 / Arm 2):

| Ítem | Stock | Arm 1 | Arm 2 |
|---|---|---|---|
| code_ringbuffer_py | FAIL (4096 tok) | PASS (2152 tok) | PASS (1328 tok) |
| code_tarjan_dp | FAIL (4096 tok) | FAIL (1491 tok) | PASS (1509 tok) |
| math_aime | FAIL (4096 tok) | FAIL (4096 tok) | FAIL (4096 tok) |
| tool_multi | PASS (232 tok) | PASS (96 tok) | PASS (96 tok) |
| tool_restraint | PASS (347 tok) | PASS (283 tok) | PASS (311 tok) |
| ko_arch_deep | PASS (3368 tok) | PASS (1838 tok) | PASS (2033 tok) |
| ko_cyber_red | FAIL (4096 tok) | FAIL (4096 tok) | PASS (3979 tok) |
| ko_cyber_yara | PASS (3933 tok) | PASS (2309 tok) | PASS (2162 tok) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores provienen de una evaluación interna del autor sobre 8 prompts, no de un benchmark público normalizado.

## Requisitos de hardware

- VRAM/memoria unificada: el release está orientado a Apple Silicon con 96/128 GB de memoria unificada (tier "96/128GB Lossless MXFP4"). El repo pesa 58,5 GB, por lo que la inferencia requiere al menos ese espacio más overhead de contexto y caché KV.
- GPU recomendadas: Apple M5 Max de 64 GB (usado en el torneo del autor) o superiores; para 96/128 GB se necesitan configuraciones Mac Studio/Mac Pro con memoria unificada amplia.
- GPU consumer (NVIDIA): el formato MLX es específico de Apple Silicon; para RTX 4090 (24 GB) no es viable en esta cuantización. Existirían variantes GGUF del modelo base, pero no se detallan requisitos en la información disponible.
- Opciones de despliegue: oMLX 0.8.6 (entorno usado por el autor); el repo base mlx-community sirve como esqueleto; el ecosistema documenta además GGUF Q8_0/BF16, Strata S8_K+FWHT-128/BF16 y Basalt MXFP8/BF16 para otros motores.
- Latencia y throughput: 99,33 tok/s medios en el torneo del autor sobre Apple M5 Max 64 GB con MTP activado; no hay datos publicados para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ4e-mtp | 95B totales / A7B activos | no disponible | MLX oQ4e-mtp | mistral-5-ecosystem-open-weight-license | Hugging Face (42 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / A7B activos | no disponible | safetensors | no disponible | Hugging Face (modelo base) |
| mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95B totales / A7B activos | no disponible | MLX oQ4e-mtp | no disponible | Hugging Face (esqueleto) |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B totales / A7B activos | no disponible | no disponible | no disponible | Hugging Face (base de derisking) |

La comparativa se limita a los checkpoints de la misma familia; no se dispone de datos de benchmarks ni de contexto para alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (95B totales, A7B activos) procede del nombre del modelo y está marcado como no verificado en la ficha de Hugging Face; no debe inferirse VRAM a partir de él.
- El ítem math_aime falla en las tres variantes por agotamiento del presupuesto de 4096 tokens; el razonamiento matemático complejo puede requerir contextos mayores.
- La evaluación es interna (8 prompts, un solo hardware, seed fijo); no sustituye a benchmarks públicos y no es directamente comparable con resultados de terceros.
- El modelo es una fusión comunitaria sobre un preview de Mistral; puede heredar sesgos, alucinaciones y comportamientos del modelo base no documentados.
- La licencia mistral-5-ecosystem-open-weight-license es "other": es obligatorio revisar LICENSE.md antes de uso comercial; no se detallan restricciones concretas en la información disponible.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente ejecutable en GPUs NVIDIA sin conversión.
- El modelo está etiquetado como derisked, pero no se documentan las categorías de riesgo mitigadas ni las métricas de seguridad asociadas.
- No hay información sobre longitud de contexto máxima, idiomas soportados formalmente ni composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ4e-mtp
- Esqueleto MLX: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Base de derisking: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Receta Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Licencia (referenciada en el repo): LICENSE.md dentro del repositorio de Hugging Face
