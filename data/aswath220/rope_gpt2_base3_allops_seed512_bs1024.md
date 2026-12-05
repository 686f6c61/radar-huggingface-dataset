# Aswath220/rope_gpt2_base3_allops_seed512_bs1024

## Resumen

`rope_gpt2_base3_allops_seed512_bs1024` es un modelo de investigación publicado por el usuario Aswath220 en Hugging Face. Se trata de una GPT-2 modificada con embeddings posicionales rotatorios (RoPE) de 6 capas, 6 cabezas y 768 dimensiones, entrenada desde cero sobre un corpus sintético de operaciones aritméticas (suma, resta, multiplicación y división) con operandos enteros entre 0 y 999.

La particularidad del modelo es su esquema de tokenización numérica: en lugar de representar los números en base 10, utiliza una generalización en base 3 (BaseB) con 43 dígitos ternarios tanto para el operando como para su inverso, codificados en one-hot con relleno de ceros y una cabeza de entropía cruzada a nivel de dígito. El nombre del repositorio indica además un entrenamiento con batch de 1024, 10 épocas, optimizador Muon con learning rate 0,02 y semilla 512.

No es un modelo de propósito general: es un artefacto experimental orientado a estudiar cómo la representación numérica afecta al aprendizaje de la aritmética en transformers pequeños. Su relevancia es académica, no productiva, y no debe confundirse con un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 con RoPE (6 capas, 6 cabezas, 768 dimensiones) |
| Parametros totales | no disponible (no se indica en la model card; el tamaño del repo es de 18,6 GB por los snapshots) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre dígitos y operadores aritméticos) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors` por snapshot, con `config.json` y `meta.json`) |

## Arquitectura y entrenamiento

El modelo sigue la implementación `networks/rope_gpt2.py` del repositorio BitTokens (commit `2a84bb1`): un transformer decoder-only de 6 capas y 6 cabezas de atención con dimensión oculta de 768, al que se le sustituyen los embeddings posicionales aprendidos por rotary position embeddings (RoPE). El vocabulario no es textual sino numérico: cada número se descompone en 43 dígitos en base 3 (tanto el operando como su recíproco), se codifica en one-hot con `zero_pad` y se predice mediante una cabeza de entropía cruzada a nivel de dígito. La decodificación es exacta (`digits = exact`).

El entrenamiento se realizó desde cero sobre un dataset sintético de sumas, restas, multiplicaciones y divisiones con operandos enteros de 0 a 999. Se usaron 10 épocas con batch de 1024, optimizador Muon con learning rate 0,02 y semilla 512. El repositorio incluye snapshots por época y por paso (`snapshots/epoch_XX/`, `snapshots/step_XXXXXXX/`), así como la configuración de entrenamiento, el log (`log.jsonl`) y los resultados de test (`test_results.json`) en el directorio `run/`. No se documenta el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO (muy improbable en este tipo de experimento).

## Capacidades

- Aritmética básica con enteros de 0 a 999: suma, resta, multiplicación y división.
- Representación numérica en base 3 mediante dígitos one-hot, con predicción a nivel de dígito.
- Decodificación exacta de dígitos (`digits = exact`), sin muestreo aproximado en la salida numérica.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá de la operación aritmética directa.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Estudio de tokenización numérica: comparar el rendimiento de la representación en base 3 frente a base 10 en tareas aritméticas, usando los snapshots por época para analizar curvas de aprendizaje.
- Investigación sobre RoPE en modelos pequeños: evaluar cómo afectan los embeddings rotatorios a la generalización en secuencias numéricas cortas frente a embeddings posicionales aprendidos.
- Reproducibilidad de experimentos: el repositorio incluye configuración, semilla, log y resultados de test, lo que permite replicar el entrenamiento y contrastar métricas.
- Análisis de optimizadores: el uso de Muon con lr 0,02 y batch 1024 sobre un dataset sintético permite estudiar la estabilidad del optimizador en tareas de precisión discreta.
- Benchmark de generalización aritmética: evaluar si el modelo resuelve operaciones no vistas durante el entrenamiento dentro del rango 0-999.
- Docencia y divulgación: ejemplo didáctico de cómo se construye un transformer desde cero con un esquema de tokenización no textual y una cabeza de clasificación por dígito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un archivo `run/test_results.json` con resultados de test del propio experimento, pero sus cifras no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repo (18,6 GB) corresponde a múltiples snapshots, no a un único checkpoint. Un modelo de 6 capas y 768 dimensiones es pequeño y probablemente quepa en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño de la arquitectura, aunque no confirmado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de investigación con tokenización numérica propia, requeriría código específico del repositorio BitTokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (transformers pequeños entrenados desde cero con tokenización numérica en base 3 para aritmética).

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo conversacional ni de propósito general; su uso está restringido a operaciones aritméticas con enteros de 0 a 999.
- Licencia no especificada: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier uso fuera de investigación.
- Idiomas no documentados: no hay evidencia de capacidades lingüísticas.
- Riesgo de alucinación: en un modelo de decodificación por dígitos, el fallo se manifiesta como dígitos incorrectos en el resultado, no como texto inventado; aun así, no se documentan tasas de error.
- Generalización limitada: el entrenamiento cubre operandos de 0 a 999; no hay garantía de comportamiento fuera de ese rango.
- Sin pipeline declarado en Hugging Face: no se puede cargar con `pipeline()` estándar sin adaptar la tokenización numérica.
- Contexto no documentado: se desconoce la longitud máxima de secuencia soportada.
- Repositorio con múltiples snapshots (18,6 GB): la descarga completa incluye todos los checkpoints, no solo el final.

## Enlaces

- Hugging Face: https://huggingface.co/Aswath220/rope_gpt2_base3_allops_seed512_bs1024
- Repositorio BitTokens referenciado en la model card (`networks/rope_gpt2.py`, commit `2a84bb1`): no se proporciona URL directa en la información disponible.
