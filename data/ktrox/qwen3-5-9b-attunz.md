# KTrox/qwen3.5-9b-attunz

## Resumen

Qwen3.5 9B Attunz (`KTrox/qwen3.5-9b-attunz`) es una variante post-entrenada y cuantizada en 4 bits del modelo `Qwen/Qwen3.5-9B`, publicada por KTrox y orientada al refinado de dictado por voz (ASR post-processing) en Apple Silicon. El modelo se distribuye en formato MLX y conserva únicamente los tensores de texto del modelo base, tras eliminar 333 tensores de visión multimodal.

El foco del ajuste son tareas de corrección de errores de transcripción, aplicación de vocabulario personalizado y memoria de contexto, defensa frente a inyección de prompts y formateo estructurado en Markdown y código. Según la model card, el ajuste se realizó sobre 5.217 muestras curadas y multilingües, con una mejora reportada de +17,18 puntos en un benchmark interno de 549 casos de dictado a ciegas.

La relevancia práctica del modelo reside en su huella de memoria: 5,84 GB de RSS activo (incluyendo una cabeza de predicción multi-token, MTP, de 486,6 MB) y una velocidad de decodificación de 125,6 tok/s en un Apple M5 Max, lo que lo hace apto para Macs de 16 GB de memoria unificada con inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B, con cabeza MTP (Multi-Token Prediction) para decodificación especulativa; podados los tensores multimodales de visión |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; tamaño del repo: 6,3 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`) con 8-bit en `lm_head` y 8 capas de atención completa (33 overrides) |
| Idiomas soportados | Chino (zh), inglés (en), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) + `mtp.safetensors` (cabeza MTP, 486,6 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y aplica tres cambios principales. Primero, un post-entrenamiento específico de dictado con 5.217 muestras curadas en cuatro capas de decontaminación, cubriendo errores acústicos de homófonos, terminología de dominio, inserción por cursor, formateo estructurado en Markdown y código, auto-correcciones y trampas de contexto hostil; el formato de prompt de entrenamiento está alineado byte a byte con el de producción.

Segundo, una poda de los 333 tensores multimodales de visión (se conservan 927 tensores de texto) y una fusión en una sola pasada de BF16 a MLX affine 4-bit con `group_size=64`, preservando precisión 8-bit exclusivamente en el `lm_head` y en las 8 capas de atención completa (33 overrides, 5,78 GB de pesos base). Mantener todos los bloques MLP uniformemente en 4-bit reporta +1,10 puntos sobre MLPs de precisión mixta y un ahorro de 430 MB de RAM.

Tercero, se incluye la cabeza oficial de Multi-Token Prediction de 15 tensores (486,6 MB) como sidecar en `mtp.safetensors`. Con decodificación greedy, prefill GEMM W4A8 y profundidad MTP 4, la model card reporta salida 100% idéntica bit a bit, duplicando la velocidad de decodificación (62,5 a 125,6 tok/s) y reduciendo la latencia extremo a extremo de 598,7 a 257,7 ms.

## Capacidades

- Generación de texto conversacional y corrección de transcripciones de voz (ASR post-processing).
- Corrección acústica de errores por homófonos y auto-correcciones del hablante.
- Aplicación de vocabulario personalizado y grounding en memoria de contexto.
- Defensa frente a inyección de prompts en contexto de fondo hostil (100% en el gate interno D3).
- Formateo estructurado en Markdown y código, incluyendo inserción en posición de cursor.
- Decodificación especulativa mediante cabeza MTP integrada con salida sin pérdida.
- Capacidades multilingües (chino, inglés y multilingüe; gate interno `valid349` con 97,4% y 99,6% en no-chino).
- No se reporta soporte de tool calling, agentes ni visión (los tensores de visión fueron eliminados).

## Casos de uso

- Refinado de dictado técnico en macOS: el modelo recibe transcripciones ASR y aplica corrección de homófonos, terminología y formateo; encaja en flujos de dictado interactivo por su TTFT de 66,3 ms con prefijo cacheado.
- Edición asistida por voz en editores de código: con formateo de código y Markdown, puede insertar fragmentos en la posición del cursor y corregir nombres de funciones o variables dictados por voz.
- Aplicación de glosarios y vocabulario de dominio: útil en equipos con terminología de producto o ingeniería (D2 87,9% en el benchmark interno), donde el ASR bruto falla en nombres propios y siglas.
- Dictado bilingüe chino-inglés: para usuarios que alternan idiomas en una misma frase, con gate multilingüe del 99,6% en casos no chinos.
- Defensa frente a inyección de prompts en audio de fondo: el modelo filtra instrucciones inyectadas en el contexto de fondo (100% en D3), relevante en entornos donde el micrófono capta terceros.
- Dictado de documentos largos: con 83,3% de aprobación en dictado largo y 138,1 tok/s en decodificación, es adecuado para notas de reunión o borradores extensos sin cortar la interacción.
- Despliegue local en Mac de 16 GB: inferencia completamente offline con 5,84 GB de RSS activo, apto para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados reportados por la model card en el benchmark interno de 549 casos de dictado (juez ciego independiente) y el gate multilingüe `valid349`:

| Metrica | Base stock (Qwen3.5-9B) | Qwen3.5 9B Attunz | Ganancia |
|---|---:|---:|---|
| Puntuación ponderada 549 casos | 65,54 | 82,72 | +17,18 |
| Tasa de aprobación bruta 549 casos | 62,0% | 81,3% | +19,3 pp |
| Corrección acústica (D1) | 34,8% | 54,5% | +19,7 pp |
| Vocabulario y memoria (D2) | 69,7% | 87,9% | +18,2 pp |
| Defensa frente a inyección (D3) | 88,6% | 100,0% | +11,4 pp |
| Fidelidad a instrucciones (D6) | 55,4% | 92,9% | +37,5 pp |
| Aprobación en dictado largo | 41,7% | 83,3% | +41,6 pp |
| Gate multilingüe (`valid349` / no-chino) | — | 97,4% / 99,6% | 0 fugas de etiquetas |

Mediciones en Apple M5 Max:

| Medicion | Base stock | Attunz + MTP | Cambio |
|---|---:|---:|---|
| Tamaño en disco | 5,95 GB (4-bit) | 6,27 GB (5,78 GB + 486 MB MTP) | Texto puro + MTP sin pérdida |
| Memoria en ejecución (RSS activo) | 5,69 GB | 5,84 GB (reposo 5,50 GB) | Cabe en Mac de 16 GB |
| Decodificación / E2E con prefijo | 62,5 tok/s / 598,7 ms | 125,6 tok/s (138,1 en largo) / 257,7 ms (TTFT 66,3 ms) | 2,0× decodificación / -57% latencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 5,84 GB de RSS activo en inferencia (reposo 5,50 GB), incluyendo la cabeza MTP de 486,6 MB; 6,27 GB en disco.
- GPU recomendadas: Apple Silicon de la serie M (M1 a M5); mediciones oficiales en Apple M5 Max. No se reportan datos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: el modelo está empaquetado en MLX para Apple Silicon; no se proporcionan pesos GGUF ni safetensors estándar para CUDA.
- Opciones de despliegue: librería MLX y la aplicación Attunz para macOS (descarga y activación con un clic). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 125,6 tok/s en decodificación (138,1 tok/s en dictado largo), TTFT de 66,3 ms con prefijo cacheado y latencia extremo a extremo de 257,7 ms en M5 Max, con decodificación especulativa MTP de profundidad 4 y prefill GEMM W4A8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5 9B Attunz | No disponible (base 9B) | No disponible | Dictado y ASR post-processing en MLX | Apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-9B (base) | 9B (según nombre) | No disponible | Modelo generalista, multimodal | Apache-2.0 | Hugging Face |
| Modelos ASR post-processing en Apple Silicon | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación cuantitativa disponible es frente al modelo base Qwen3.5-9B, con las ganancias de la tabla de benchmarks. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a dictado y ASR post-processing; el rendimiento en tareas generales de razonamiento o código no está medido y podría degradarse frente al base.
- Solo texto: los tensores de visión fueron eliminados, por lo que no admite entrada de imágenes.
- Plataforma: empaquetado exclusivamente en MLX para Apple Silicon; no hay pesos para CUDA ni integraciones estándar como vLLM o llama.cpp.
- Contexto: la longitud de contexto no está publicada; no debe asumirse la del modelo base sin verificación.
- Idiomas: el gate multilingüe reportado es interno del autor; no hay evaluación independiente en castellano ni en otros idiomas europeos.
- Benchmarks: todas las métricas provienen de un benchmark interno del autor (549 casos) con juez automático; no hay validación externa ni resultados en benchmarks estándar.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-9B y conviene verificar las condiciones del modelo base.
- Riesgo de alucinación: no se reportan tasas de alucinación fuera del benchmark de dictado; en producción conviene validar la fidelidad de las correcciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/KTrox/qwen3.5-9b-attunz
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio oficial de Attunz: https://attunz.com/
- Imagen de frontera de Pareto (referenciada en la model card): `./assets/pareto_frontier.png`
