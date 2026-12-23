# beileng/jev-novel-2.5-0.8b-GGUF

## Resumen

JEVnovel 2.5 · 0.8B (GGUF) es la encapsulación en formato GGUF para `llama.cpp` de un clasificador de calidad de frases en chino, desarrollado por el usuario beileng. No es un modelo generativo de chat: es un modelo de clasificación de texto (`text-classification`) que puntúa oraciones y fragmentos de texto narrativo (novela en chino) según su calidad, mediante dos cabezas de salida (puntuación de frase completa y detección de fragmentos defectuosos).

El modelo base es `beileng/jev-novel-2.5-0.8b-bf16`, con 752.393.024 parámetros (aproximadamente 0,8B) y una ventana máxima de 1024 tokens (incluyendo un prompt fijo). Se distribuye bajo licencia Apache 2.0 y está etiquetado como versión histórica "legacy", sustituida por la colección JEVnovel 3, que el autor recomienda para nuevas implantaciones.

Su relevancia práctica es acotada pero específica: sirve para filtrar y puntuar automáticamente texto narrativo en chino con un consumo de recursos muy bajo, ya que la inferencia se hace con `llama-embedding` y un script en Python que solo requiere `numpy` y `tokenizers`, sin PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen35` según la model card); clasificador con dos cabezas de salida |
| Parametros totales | 752.393.024 (aprox. 0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (máximo de entrada, incluyendo prompt fijo) |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) + `heads.npz` (parámetros de las cabezas y umbrales) |

## Arquitectura y entrenamiento

La model card indica que el modelo se apoya en la arquitectura `qwen35` y que la inferencia GGUF se realiza extrayendo los estados ocultos por token con `llama-embedding`, para después aplicar dos cabezas cargadas desde `heads.npz` mediante el script `jev_gguf.py`. El GGUF no incluye `lm_head`, lo que confirma que el modelo está diseñado exclusivamente para clasificación, no para generación autoregresiva.

Los detalles de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO u otras técnicas) no están disponibles en la información proporcionada. La model card sí documenta los umbrales de decisión por defecto: puntuación de frase completa con `p >= 0.050`, y detección de fragmento defectuoso cuando `Δ >= 0.05` y `P >= 0.15` con longitud de fragmento `>= 2` caracteres, o bien `P >= 0.5`.

## Capacidades

- Clasificación de calidad de frases en chino (puntuación binaria por umbral configurable).
- Detección de fragmentos defectuosos dentro de una frase mediante una segunda cabeza de salida.
- Procesamiento por lotes de entradas en formato JSONL (campo `sentence`, con `id` opcional).
- Salida estructurada en JSON en modo de frase única (`--json`).
- Inferencia ligera sin PyTorch: solo requiere Python 3.8+, `numpy` y `tokenizers`, más el binario `llama-embedding`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Filtrado de corpus narrativo en chino: puntuar automáticamente miles de frases de novelas o borradores y descartar las que queden por debajo del umbral `p >= 0.050`, reduciendo el coste de revisión manual.
- Control de calidad en pipelines editoriales: integrar el clasificador en un flujo de prepublicación para marcar frases o fragmentos defectuosos antes de que lleguen a un editor humano.
- Detección de fragmentos problemáticos en textos generados: usar la segunda cabeza (`Δ`, `P`) para localizar subsegmentos concretos dentro de una frase que degradan la calidad, útil en sistemas de reescritura asistida.
- Evaluación comparativa de modelos generativos: puntuar las salidas de distintos modelos de generación de narrativa en chino con una métrica objetiva y reproducible.
- Aumento de datos con filtrado previo: depurar datasets sintéticos de narrativa en chino antes de usarlos para entrenar o afinar otros modelos.
- Despliegue en entornos con recursos muy limitados: al caber en CPU y requerir solo `llama-embedding` más `numpy`, puede ejecutarse en servidores sin GPU o en contenedores pequeños para tareas de clasificación por lotes.
- Monitorización de calidad en producción: procesar lotes JSONL periódicos de textos publicados y generar informes de puntuación con el script incluido.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye una tabla de consistencia de cuantización frente al modelo oficial BF16 en PyTorch:

| Cuantizacion | Consistencia frase completa | Consistencia marcado por fragmento | Consistencia clasificación frase corta | Desviación máxima de probabilidad Δp |
|---|---|---|---|---|
| f16 | 33/33 (100,0 %) | 102/102 (100,0 %) | 102/102 (100,0 %) | 0,0055 |
| Q8_0 | 33/33 (100,0 %) | 102/102 (100,0 %) | 102/102 (100,0 %) | 0,0142 |
| Q4_K_M | 33/33 (100,0 %) | 100/102 (98,0 %) | 99/102 (97,1 %) | 0,0459 |

No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla de consistencia.

## Requisitos de hardware

- VRAM estimada: muy baja; con 0,8B parámetros, la versión Q4_K_M ocupa del orden de 0,5 GB y la f16 en torno a 1,5 GB (estimación a partir del tamaño de parámetros; el repositorio completo ocupa 2,9 GB con las tres cuantizaciones).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `llama-embedding` (obligatorio para extraer estados ocultos) junto con `jev_gguf.py`; no debe usarse en LM Studio, Ollama ni `llama-cli` en modo generación, ya que el GGUF no contiene `lm_head`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna del mismo autor, existe la colección JEVnovel 3 (recomendada para nuevas implantaciones) y la versión BF16 del mismo modelo (`beileng/jev-novel-2.5-0.8b-bf16`), pero no se han facilitado métricas comparativas entre ellas.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| JEVnovel 2.5 · 0.8B (GGUF) | 0,8B | 1024 tokens | Apache 2.0 | Legacy, sustituido por JEVnovel 3 |
| JEVnovel 2.5 · 0.8B (BF16) | 0,8B | 1024 tokens | Apache 2.0 | Versión base del mismo modelo |
| JEVnovel 3 | no disponible | no disponible | no disponible | Recomendado por el autor |

## Limitaciones y advertencias

- Es un clasificador, no un modelo de chat: no genera texto y no debe cargarse en herramientas de generación como Ollama, LM Studio o `llama-cli`.
- El GGUF no incluye `lm_head`; la inferencia requiere `llama-embedding` y el script `jev_gguf.py` con `heads.npz` y `tokenizer.json`.
- Solo soporta chino (`zh`); no hay evidencia de funcionamiento en otros idiomas.
- Ventana máxima de 1024 tokens incluyendo el prompt fijo, lo que limita la longitud de las frases o fragmentos evaluables.
- Versión legacy: el autor recomienda migrar a JEVnovel 3 para nuevas implantaciones.
- Los umbrales de decisión están fijados por defecto en la model card; cambiarlos sin recalibrar puede alterar la tasa de falsos positivos y negativos.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada (al ser un clasificador, el riesgo de alucinación se traduce en falsas clasificaciones).
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/beileng/jev-novel-2.5-0.8b-GGUF
- Modelo base BF16: https://huggingface.co/beileng/jev-novel-2.5-0.8b-bf16
- Colección JEVnovel 3 (recomendada): https://huggingface.co/collections/beileng/jevnovel-3-6acb1ba8e431a8f2d595b4a3
- Colección JEVnovel 2.5: https://huggingface.co/collections/beileng/jevnovel-25-6ac4bb74f1a5865bae9dc988
