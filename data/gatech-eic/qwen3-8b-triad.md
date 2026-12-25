# GaTech-EIC/Qwen3-8B-TriAD

## Resumen

Qwen3-8B-TriAD es un adaptador LoRA para decodificación especulativa sin pérdida (lossless) asociado al modelo Qwen3-8B, desarrollado por GaTech-EIC y enmarcado en el artículo TriAD: A Tri-Mode Autoregressive-Diffusion Language Model. No es un modelo generativo autónomo: actúa como modelo borrador (draft) que reutiliza las últimas 16 capas del decodificador de Qwen3-8B reorganizadas como 8 pares secuenciales de capas, y lee directamente la caché KV del modelo objetivo, proponiendo 15 tokens en una sola pasada paralela.

Su relevancia reside en que el modelo objetivo original (Qwen3-8B sin modificar) verifica las propuestas, de modo que la distribución de salida coincide exactamente con la del modelo objetivo, pero con una aceleración notable en la decodificación: entre 2,5× y 6,9× según la tarea (media de 5,47× a T=0 y 4,38× a T=1 sobre una H200 con batch 1).

El repositorio contiene únicamente los pesos entrenables del borrador: un adaptador LoRA de r=256 (unos 580 MB), junto con copias entrenadas de las normalizaciones, los embeddings y la cabeza LM. Los pesos congelados provienen de Qwen/Qwen3-8B. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo sobre Qwen3-8B: 8 pares secuenciales reutilizando las últimas 16 capas del decodificador del objetivo; lectura de la caché KV del objetivo; propuesta de 15 tokens por pasada paralela |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador LoRA de ~580 MB y copias entrenadas de embeddings, LM head y normas; los pesos congelados son los de Qwen3-8B) |
| Parametros activos | No aplica (adaptador LoRA r=256, α=128 sobre q/k/v/o de las capas 20–35 y sobre la FFN fusionada) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B; el dataset de entrenamiento está empaquetado a 2048 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json + draft_training_config.json + ficheros del tokenizador) |

## Arquitectura y entrenamiento

TriAD es un borrador especulativo sin pérdida para Qwen3-8B. En lugar de entrenar una red independiente, reutiliza las últimas 16 capas del decodificador del modelo objetivo y las organiza como 8 pares secuenciales de capas (`draft_pair_mode: seq`, 8 pares de cola). El borrador lee la caché KV del propio modelo objetivo y propone 15 tokens en una única pasada paralela (ancho de bloque 16, token máscara con id 151669 dentro del vocabulario original), que el objetivo sin modificar verifica después. El resultado es una distribución de salida idéntica a la del objetivo.

El entrenamiento consta de dos etapas sobre 4 GPU, con batch global de 256 secuencias de 2.048 tokens y un total de aproximadamente 15,7 mil millones de tokens. La etapa 1 (CE) se ejecuta durante 20.000 pasos con tasa de aprendizaje 5e-4 y emplea entropía cruzada anclada con pesos por posición (γ=7). La etapa 2 (NLD) se ejecuta durante 10.000 pasos con tasa de aprendizaje 1e-4 e iguala la distribución frente al objetivo congelado mediante KL y TV sobre el soporte top-200 a T=3, junto con entropía cruzada sobre el argmax del objetivo, muestreando borradores a T=1 durante el entrenamiento.

## Capacidades

- Decodificación especulativa sin pérdida para Qwen3-8B: propone 15 tokens por pasada paralela y el objetivo sin modificar los verifica, preservando exactamente la distribución del modelo base.
- Aceleración del decodificado autoregresivo: 5,47× de media a T=0 y 4,38× de media a T=1 sobre una H200 con batch 1.
- Reutilización de la caché KV del modelo objetivo, sin necesidad de un borrador independiente con su propia memoria.
- Compatibilidad con el tokenizador de Qwen3 más un token adicional de máscara (id 151669).
- Integración con el paquete de evaluación del repositorio TriAD (`triad-eval`).
- No incorpora capacidades propias de generación, razonamiento, visión ni tool calling: depende íntegramente de Qwen3-8B como modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia sobre Qwen3-8B: el borrador reduce el coste del decodificado autoregresivo de 2,8× a 6,9× según la tarea, adecuado para entornos de atención al cliente o asistentes conversacionales donde la latencia percibida es crítica.
- Evaluación de razonamiento matemático en producción: en GSM8K, MATH-500 y AIME25 se obtienen aceleraciones de 6,89×, 6,64× y 5,38× respectivamente a T=0, con lo que se acelera la ejecución de pipelines de evaluación o generación de soluciones sin alterar las respuestas del modelo base.
- Generación de código a gran escala: en HumanEval, MBPP y LiveCodeBench las aceleraciones a T=0 son 5,66×, 5,18× y 5,73×, útil para entornos de autocompletado o generación masiva de código sobre Qwen3-8B.
- Despliegue en entornos con GPU única de gama alta: con una H200 y batch 1 se consiguen las cifras publicadas, por lo que es viable acelerar un endpoint de Qwen3-8B sin duplicar el modelo completo ni rediseñar el servidor.
- Investigación en decodificación especulativa: la arquitectura de pares secuenciales de capas y la reutilización de la caché KV del objetivo sirven como referencia reproducible para experimentos sobre borradores sin pérdida.
- Reproducción de benchmarks con el paquete `triad-eval`: permite lanzar tareas como `gsm8k` con `--method triad --draft-model GaTech-EIC/Qwen3-8B-TriAD` y comparar directamente el rendimiento frente a la decodificación autoregresiva.

## Benchmarks y rendimiento

Resultados publicados en la model card (una H200, batch 1, Qwen3-8B, razonamiento desactivado). Las cifras expresan la aceleración del rendimiento de decodificado extremo a extremo respecto a Qwen3-8B autoregresivo en la misma GPU (mejor de 3 ejecuciones):

| T | GSM8K | MATH-500 | AIME25 | HumanEval | MBPP | LiveCodeBench | MT-Bench | Mean |
|---|---|---|---|---|---|---|---|---|
| 0 speedup | 6,89× | 6,64× | 5,38× | 5,66× | 5,18× | 5,73× | 2,82× | 5,47× |
| 1 speedup | 5,79× | 4,95× | 3,34× | 4,24× | 4,47× | 5,35× | 2,51× | 4,38× |

La media sobre 3 ejecuciones es 5,34× a T=0 y 4,32× a T=1. No se publican resultados de precisión (MMLU, HumanEval en porcentaje, etc.) en la información disponible; la decodificación es sin pérdida, por lo que la calidad equivale a la de Qwen3-8B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita para el borrador; el repositorio ocupa 0,6 GB (adaptador LoRA de 580 MB) y requiere además cargar íntegro Qwen3-8B como modelo objetivo y su caché KV.
- GPU recomendadas: las cifras publicadas se obtuvieron con una NVIDIA H200; no se documentan pruebas en A100, H100 ni GPU de consumo.
- GPU de consumo: no disponible; no hay datos sobre si cabe o funciona en RTX 4090 ni en otras GPU de consumo.
- Opciones de despliegue: el paquete de evaluación del repositorio TriAD (`pip install -e eval` y `triad-eval`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: únicamente las aceleraciones relativas de la tabla de benchmarks (media 5,47× a T=0 y 4,38× a T=1, batch 1 en H200); no se publican cifras absolutas de tokens por segundo ni latencia en milisegundos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-TriAD (borrador especulativo sobre Qwen3-8B) | Adaptador LoRA r=256 (~580 MB) + pesos congelados de Qwen3-8B | No disponible | Aceleración media 5,47× (T=0) y 4,38× (T=1) sobre Qwen3-8B | Apache 2.0 | Hugging Face (GaTech-EIC/Qwen3-8B-TriAD) |
| Qwen/Qwen3-8B (modelo objetivo) | 8B (no detallado en la información) | No disponible | Línea base autoregresiva (1×) | Apache 2.0 | Hugging Face |
| Otros borradores especulativos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia estricta de Qwen3-8B: el borrador reutiliza las capas 20–35 y la caché KV del objetivo, por lo que no funciona con otros modelos ni con versiones modificadas de Qwen3-8B.
- No es un modelo autónomo: sin el modelo objetivo y el código de verificación de TriAD no puede generar texto por sí mismo.
- Rendimiento medido en condiciones muy concretas: una H200, batch 1 y razonamiento desactivado; las aceleraciones pueden degradarse con batch mayor, otras GPU o con el modo de razonamiento activado (no se documenta este último caso).
- MT-Bench muestra la menor加速 (2,82× a T=0 y 2,51× a T=1), lo que indica que las ganancias varían notablemente según la tarea y el patrón de aceptación del borrador.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe del borrador, que hereda la del modelo base.
- No se documentan sesgos, tasas de alucinación ni límites de contexto específicos más allá de los heredados de Qwen3-8B.
- Soporte de despliegue limitado: solo se documenta el paquete de evaluación `triad-eval`; no hay integración publicada con servidores de inferencia estándar.
- Aunque la licencia es Apache 2.0, el uso en producción exige cumplir también la licencia y los términos de Qwen3-8B, del que se cargan los pesos congelados.

## Enlaces

- Hugging Face: https://huggingface.co/GaTech-EIC/Qwen3-8B-TriAD
- Paper (arXiv): https://arxiv.org/abs/2612.29567
- Código (GitHub): https://github.com/GATECH-EIC/TriAD
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/GaTech-EIC/Qwen3-8B-TriAD-Dataset
- Dataset empaquetado a 2048 tokens: https://huggingface.co/datasets/GaTech-EIC/Qwen3-8B-TriAD-Dataset-Packed-2048
