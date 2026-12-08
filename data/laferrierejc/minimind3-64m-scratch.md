# LaferriereJC/minimind3-64m-scratch

## Resumen

minimind3-64m-scratch es un modelo de lenguaje causal denso de 64 millones de parámetros (63.912.192 exactos según los pesos en safetensors) desarrollado por el usuario LaferriereJC. Se trata de un entrenamiento desde inicialización aleatoria sobre un corpus plano multi-fuente, concebido como base de validación de pipeline para el proyecto RL_V2, que prevé experimentos posteriores de SFT y RL. No es un modelo ajustado a instrucciones ni un modelo de razonamiento.

La arquitectura sigue el diseño MiniMind-3: transformer decoder-only con 768 dimensiones ocultas, 8 capas, 8 cabezas de consulta y 4 de clave-valor (GQA), dimensión de cabeza 96, FFN de 2.432, vocabulario de 6.400 tokens, embeddings atados y RoPE con theta 1e6. El modelo soporta hasta 32.768 tokens de contexto, aunque el entrenamiento se realizó con tensores de 2.048 tokens.

Su relevancia es fundamentalmente metodológica: documenta de forma transparente el régimen de entrenamiento (1,34B tokens, una sola pasada, ratio de 20,96 tokens por parámetro alineado con Chinchilla), la mezcla de datos realizada y las métricas de validación. Es una pieza útil para reproducir pipelines de preentrenamiento a pequeña escala, no para aplicaciones de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (MiniMind-3), GQA, RoPE, RMSNorm, SiLU |
| Parametros totales | 63.912.192 (~64M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens soportados; 2.048 usados en entrenamiento |
| Tipos de cuantizacion | no disponible (solo safetensors FP16/BF16 en el repo) |
| Idiomas soportados | inglés (corpus de entrenamiento íntegramente en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors), con código de arquitectura en model_minimind.py |
| Dimension oculta | 768 |
| Capas | 8 |
| Cabezas de atencion | 8 query, 4 KV (GQA), head dim 96 |
| FFN | 2.432 |
| Vocabulario | 6.400 tokens |
| Embeddings | atados (tied) |
| Normalizacion | RMSNorm, epsilon 1e-6 |
| Activacion | SiLU |
| Posicional | RoPE, theta 1e6 |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con atención de múltiples consultas agrupadas (8 cabezas de query y 4 de clave-valor), dimensión de cabeza 96, FFN de 2.432 y vocabulario reducido de 6.400 tokens. Usa embeddings atados, RMSNorm con epsilon 1e-6, activación SiLU y RoPE con theta 1e6, lo que permite extender el contexto hasta 32.768 tokens aunque el entrenamiento se hiciera con ventanas de 2.048. La atención se implementa mediante PyTorch SDPA.

El entrenamiento partió de inicialización aleatoria (no es continuación de un modelo previo) y consumió 655.000 secuencias de 2.048 tokens, es decir, 1.341.440.000 tokens en una única pasada, sin padding. Con ~64M de parámetros, el ratio resultante es de 20,96 tokens por parámetro, alineado con la referencia de planificación de Chinchilla (20×), aunque el autor advierte que Chinchilla estudió modelos desde 70M en adelante y que 64M es una extrapolación. La mezcla de datos realizada fue: FineWeb-Edu 37,08%, MiniPile 31,86%, ensayos de IvyPanda 16,90%, WikiText-103 13,89%, Brown Corpus 0,15%, definiciones de WordNet 0,10% y citas en inglés 0,01%. El texto de las citas se reparó con ftfy.fix_text antes de la tokenización.

El régimen de optimización usó AdamW con batch efectivo de 256 (microbatch 8 × acumulación 32), learning rate pico de 5e-4 con decaimiento coseno hasta el 10% del pico, warmup lineal del 3%, gradient clipping de norma 1,0 y precisión FP16 con GradScaler. Se realizaron 2.554 actualizaciones exitosas (5 omitidas por el GradScaler) y se guardó checkpoint cada 1.000 actualizaciones. El entrenamiento se ejecutó en una Quadro RTX 5000 Max-Q de 16 GB, con un pico de memoria asignada de 8,62 GiB. La pérdida media registrada fue 2,03630 y la del último update 1,85102.

## Capacidades

- Generación de texto en inglés: produce prosa fluida a nivel de superficie, aunque con frecuencia factualmente incorrecta.
- Modelado de lenguaje base: útil para completar texto, continuar documentos y generar borradores.
- Capacidad multilingüe: prácticamente nula; el corpus es íntegramente en inglés y el vocabulario de 6.400 tokens está optimizado para ese idioma.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso y uso como agente: no soportado.
- Modo thinking: no soportado (no hay etiquetas think ni entrenamiento asociado).
- Matemáticas: capacidad prácticamente nula; 0 de 22 en la evaluación fija de matemáticas del proyecto bajo el protocolo sin thinking.
- Visión y audio: no soportados.
- Instrucciones: no es un modelo ajustado a instrucciones; no responde a formatos de chat.

## Casos de uso

- Validación de pipelines de preentrenamiento: sirve como referencia reproducible para comprobar que un pipeline de tokenización, mezcla de datos y entrenamiento produce un modelo con pérdida y perplejidad esperadas antes de escalar a modelos mayores.
- Reproducción de recetas MiniMind: permite verificar configuraciones de arquitectura (GQA, RoPE theta 1e6, embeddings atados) en hardware de consumo, con un pico de 8,62 GiB en una GPU de 16 GB.
- Base para experimentos de SFT y RL: el autor lo concibe como punto de partida para los experimentos de SFT y RL del proyecto RL_V2, de modo que investigadores puedan medir la ganancia de estas fases sobre un modelo base conocido.
- Estudio de mezclas de datos: la documentación de la mezcla realizada (siete fuentes con porcentajes exactos) permite experimentar con variaciones de admixture y comparar contra esta línea base.
- Investigación sobre decodificación: dado que la decodificación greedy degenera en repetición, es un banco de pruebas útil para estudiar estrategias de muestreo (temperatura, top-p, min-p) y su efecto en la coherencia.
- Docencia y divulgación: por su tamaño reducido y su documentación transparente, resulta adecuado para explicar el ciclo completo de preentrenamiento de un LLM en cursos y talleres.
- Pruebas de infraestructura de inferencia: sirve para validar integraciones con transformers y trust_remote_code, medir latencias y comprobar el comportamiento de generación en entornos de desarrollo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Entropia cruzada en held-out (131 documentos, 328.479 objetivos, ponderado por fuente) | 2,605 nats/token |
| Perplejidad en held-out | 13,54 |
| Entropia cruzada frente a modelo aleatorio (10 registros, seed 42) | 8,913 → 2,262 nats/token (−74,6%) |
| Entropia cruzada fuera de dominio (64 ventanas × 256 tokens, seed 42) | 8,931 → 2,907 nats/token |
| Entropia predictiva media fuera de dominio | 8,611 → 2,794 nats/token |
| Evaluacion fija de matematicas del proyecto (sin thinking) | 0 de 22 |
| Perdida media de entrenamiento | 2,03630 |
| Perdida del ultimo update | 1,85102 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son diagnósticos internos del proyecto sobre muestras acotadas, no una medida de generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16 el modelo ocupa aproximadamente 128 MB de pesos; con overhead de activaciones y caché KV para 2.048 tokens, cabe holgadamente en 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio entrenamiento se hizo en una Quadro RTX 5000 Max-Q de 16 GB con pico de 8,62 GiB, lo que indica que una RTX 3060 de 12 GB o superior puede entrenar y ejecutar el modelo sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM para inferencia (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers con trust_remote_code=True (requerido, porque el repo incluye model_minimind.py). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; dado que solo se distribuyen pesos safetensors y no hay GGUF, el despliegue estándar es vía transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| minimind3-64m-scratch | 63,9M | 32.768 (entrenado a 2.048) | no disponible | safetensors | Base de validación de pipeline, sin instrucciones |
| MiniMind-2 (referencia de la familia) | ~26M | variable según receta | según repo original | safetensors | Receta pública de la que deriva la arquitectura |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | safetensors, GGUF | Modelo mayor, con más capacidad pero más requisitos |
| GPT-2 small | 124M | 1.024 | MIT | safetensors, GGUF | Referencia clásica de tamaño similar, ampliamente soportado |

La comparación con alternativas de la misma categoría es limitada: no se dispone de datos de benchmarks comparables publicados para este modelo, y su propósito (validación de pipeline) difiere del de modelos orientados a uso general. La licencia no está declarada, lo que impide confirmar compatibilidad con uso comercial.

## Limitaciones y advertencias

- Modelo pequeño (64M parámetros) con una sola pasada sobre 1,34B tokens: produce texto fluido pero a menudo factualmente incorrecto; el riesgo de alucinación es alto.
- No está ajustado a instrucciones ni entrenado con las trazas SFT de RL_V2; no debe usarse como asistente conversacional.
- Capacidad matemática y de razonamiento prácticamente nula (0 de 22 en la evaluación fija del proyecto).
- La decodificación greedy degenera en repetición; es necesario usar muestreo (temperatura 1,1, top-p 1,0, min-p 0,05, penalizaciones de frecuencia y presencia de 0,2).
- Idioma: solo inglés; el vocabulario de 6.400 tokens y el corpus no cubren otros idiomas.
- Licencia no declarada: no se puede confirmar el uso comercial ni la redistribución.
- Requiere trust_remote_code=True, lo que implica ejecutar código del repositorio (model_minimind.py); conviene auditar el archivo antes de cargarlo en entornos de producción.
- Las métricas de evaluación son diagnósticos internos sobre muestras acotadas (131 documentos), no una puntuación de holdout completa (21.220 documentos reservados) ni una garantía de generalización.
- El ratio de tokens por parámetro (20,96) se basa en una extrapolación de Chinchilla por debajo de los 70M, no en una validación empírica a esa escala.

## Enlaces

- Hugging Face: https://huggingface.co/LaferriereJC/minimind3-64m-scratch
- Repositorio del proyecto RL_V2 (manifiestos de datos y muestreo): referenciado en la model card como `data/cpt/minimind3_64m_655k/`; no se proporciona URL directa.
- Receipts de evaluación: referenciados en la model card como `.tmp/receipts/eval/`; no se proporciona URL directa.
- Código de arquitectura: `model_minimind.py`, incluido en el repositorio de Hugging Face.
