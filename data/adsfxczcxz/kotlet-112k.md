# adsfxczcxz/Kotlet-112K

## Resumen

Kotlet-112K es un modelo de lenguaje de tipo Llama entrenado desde cero por el usuario adsfxczcxz, con tan solo 111.696 parámetros. Se entrenó sobre 30 millones de tokens del conjunto Cosmopedia en 35 segundos usando una única GPU de Apple Silicon, y su propósito declarado es estudiar hasta dónde puede reducirse un modelo en el SLM Efficiency Leaderboard y qué mide realmente la puntuación de esa clasificación a esta escala.

El modelo emplea una arquitectura `LlamaForCausalLM` con embeddings de entrada y salida compartidos, 3 capas, tamaño oculto de 48 y una ventana de contexto de 256 tokens. El propio autor lo describe explícitamente como un juguete de investigación y no como un generador de texto útil: sus resultados están apenas unos puntos por encima del azar.

Su relevancia es metodológica más que práctica. Sirve como referencia extrema para estudiar la relación entre tamaño, datos de entrenamiento y métricas de evaluación, y para comprobar cuánto de la puntuación de un benchmark puede explicarse por una simple tabla de bigramas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (transformer decoder-only, embeddings de entrada y salida compartidos) |
| Parámetros totales | 111.696 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | no disponible (entrenado y evaluado en float32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Detalles adicionales de arquitectura: 3 capas, tamaño oculto 48, 4 cabezas de atención (2 cabezas key-value, tamaño de cabeza 12), MLP de tamaño 96 con SwiGLU, vocabulario de 1.024 tokens BPE a nivel de byte con dígitos separados.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de tipo Llama con 3 capas y embeddings atados entre entrada y salida. El vocabulario es muy reducido (1.024 tokens BPE a nivel de byte, con dígitos separados), lo que limita la granularidad de la tokenización a cambio de mantener un número de parámetros tan bajo.

El entrenamiento utilizó 29.999.104 tokens (3.662 pasos × 32 secuencias × 256 tokens, una sola pasada sin repetición de tokens). Los datos provienen del primer archivo parquet de cuatro subconjuntos de Cosmopedia (`stories`, `openstax`, `stanford`, `web_samples_v2`), mezclados con el mismo número de secuencias de cada subconjunto en cada paso. El tokenizador se entrenó sobre 30.000 documentos de FineWeb-Edu (`sample/10BT`). La receta fue AdamW (β 0.9, 0.95), tasa de aprendizaje 3e-3, 100 pasos de calentamiento, decaimiento coseno hasta 3e-4, weight decay 0.1 en matrices, clipping de gradiente 1.0, batch 32, float32 y semilla 1. No se realizó RLHF ni DPO, y no se incluyó ningún dato de benchmarks en el entrenamiento (sin splits de HellaSwag, ARC o PIQA ni texto formateado como opción múltiple).

## Capacidades

- Generación de texto autoregresiva básica en inglés, limitada a contextos de 256 tokens.
- No dispone de modo de razonamiento, visión, audio ni capacidades multimodales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- El propio autor indica que el modelo está cerca del azar en todas las pruebas evaluadas, por lo que no debe usarse para comprensión de texto.

## Casos de uso

- Estudio de escalado extremo de modelos: sirve como punto de referencia para investigar cómo varían las métricas de evaluación al reducir un transformer hasta ~112K parámetros, útil en trabajos sobre eficiencia y límites de los SLM.
- Análisis de benchmarks y su validez: permite comparar la puntuación de un modelo real frente a una tabla de bigramas entrenada con los mismos datos, para evaluar cuánto de una métrica mide comprensión real y cuánto mide estadística superficial.
- Docencia y formación: ejemplo reproducible y rápido (35 segundos de entrenamiento) para explicar el ciclo completo de entrenamiento de un modelo de lenguaje desde cero, desde la preparación de datos hasta la evaluación con lm-evaluation-harness.
- Validación de pipelines de evaluación: al ser tan pequeño, se puede ejecutar en cualquier máquina para verificar que un flujo de `lm_eval` o de inferencia con transformers funciona correctamente antes de pasar a modelos grandes.
- Pruebas de infraestructura y despliegue: útil como modelo de humo para comprobar integraciones con transformers, text-generation-inference o endpoints compatibles sin consumir recursos significativos.
- Investigación sobre tokenizadores: su vocabulario de 1.024 tokens BPE permite estudiar el impacto de vocabularios mínimos en la calidad de representación y en el rendimiento final.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-evaluation-harness 0.4.13, métrica `acc_norm` en porcentaje. HellaSwag y PIQA en splits de validación; ARC-Easy y ARC-Challenge en splits de test.

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | S |
|---|---|---|---|---|---|
| Kotlet-112K (checkpoint, semilla 1) | 25.57 | 27.48 | 27.22 | 51.31 | 2.17 |
| Misma receta, semilla 2 | 25.46 | 27.36 | 26.79 | 50.71 | 1.60 |
| Misma receta, semilla 3 | 25.94 | 27.82 | 26.88 | 49.95 | 1.43 |
| Tabla de bigramas sobre los mismos 30M tokens (suavizado add-1) | 25.23 | 27.44 | 26.96 | 48.64 | 0.18 |

S es la media corregida por azar del leaderboard: ((HS−25)/0.75 + ((ARC-E−25)/0.75 + (ARC-C−25)/0.75)/2 + (PIQA−50)/0.5) / 3. El error estándar de S en estos conjuntos es de aproximadamente ±0.9, principalmente por las 1.838 preguntas de PIQA. La media de S sobre las tres semillas es 1.73. Comando de evaluación: `lm_eval --model hf --model_args pretrained=adsfxczcxz/Kotlet-112K,dtype=float32 --tasks hellaswag,arc_easy,arc_challenge --num_fewshot 0`, y lo mismo para `piqa` añadiendo `max_length=1024` a `--model_args`. Diecinueve opciones de respuesta de PIQA superan los 256 tokens de contexto del modelo y se puntúan fuera del rango entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en float32 para los pesos (111.696 parámetros), por lo que cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU dedicada; se ejecuta en CPU sin problema y también en cualquier GPU consumer (RTX 4090, etc.) o en Apple Silicon.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según los tags del Hub; no se documenta soporte de GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables de tamaño equivalente (del orden de 100K parámetros) en la información proporcionada. La única referencia cuantitativa del autor es una tabla de bigramas entrenada sobre los mismos 30M tokens, que obtiene resultados muy próximos al modelo en HellaSwag, ARC-Easy y ARC-Challenge, y ligeramente inferiores en PIQA (48.64 frente a 51.31).

| Modelo | Parámetros | Contexto | S (leaderboard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kotlet-112K | 111.696 | 256 | 2.17 | Apache 2.0 | Hugging Face |
| Tabla de bigramas (mismos datos) | no aplica | no aplica | 0.18 | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está cerca del azar en las cuatro pruebas evaluadas: en HellaSwag está exactamente en el nivel de azar; en ARC una tabla de bigramas obtiene la misma puntuación; en PIQA supera a la tabla de bigramas pero dentro de un error estándar del azar.
- No debe usarse para tareas que requieran comprensión de texto; el autor lo describe como un juguete de investigación.
- Ventana de contexto muy corta (256 tokens); diecinueve ítems de PIQA exceden ese límite y se evalúan fuera del rango entrenado.
- Solo inglés y vocabulario de 1.024 tokens, lo que limita severamente la expresividad.
- Riesgo de alucinación muy alto por su naturaleza estadística y su entrenamiento mínimo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no es funcional para aplicaciones reales.
- No se realizó comprobación de solapamiento de n-gramas entre Cosmopedia y los benchmarks, por lo que no se descarta contaminación de los datos de evaluación.
- Los resultados tienen un error estándar de ±0.9 en S, con alta variabilidad entre semillas (S entre 1.43 y 2.17).

## Enlaces

- Hugging Face: https://huggingface.co/adsfxczcxz/Kotlet-112K
- Código (preparación de datos, entrenamiento, puntuación y baselines): https://github.com/3h4x/3h4x.github.io/blob/master/scripts/2026-12-23-kotlet.py
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset del tokenizador: https://huggingface.co/datasets/HuggingFaceTB/fineweb-edu
