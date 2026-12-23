# beileng/jev-novel-4-bf16

## Resumen

JEVnovel 4 (BF16) es un modelo de clasificación de texto en chino desarrollado por el usuario beileng, especializado en puntuar la calidad de frases individuales dentro de novelas y textos de rol. Se construye como un ajuste fino del codificador bidireccional `jhu-clsp/mmBERT-base` (arquitectura ModernBERT) y no genera texto: dada una secuencia de frases, emite en una sola pasada de forward una puntuación de "frase mala" (`p_bad`, entre 0 y 1) y una distribución de probabilidad sobre cinco niveles de calidad.

El modelo resuelve un problema concreto en pipelines de reescritura de texto: identificar qué frases de un capítulo contienen tics típicos de texto generado por IA (metáforas exageradas, microexpresiones forzadas, relleno emocional vacío) antes de pasarlas a un modelo de reescritura, de modo que este solo modifique lo necesario y preserve las frases correctas. Frente a la generación anterior, que usaba un modelo generativo de 0,8B frase a frase con dependencia de GPU NVIDIA y operadores FP8, esta versión reduce el peso a 304 MB, funciona en CPU pura con BF16 y mejora la precisión en el conjunto de test ciego (Macro-F1 0,7900 frente a 0,7800; tasa de falsos positivos en frases buenas del 6,74 % frente al 10,10 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder bidireccional), `ModernBertModel`, hidden 768, 22 capas (7 de atención global + 15 de atención local deslizante con ventana 128) |
| Parámetros totales | ~156,9 M (embeddings con vocabulario recortado de 57.458 tokens: ~44,1 M; capas del encoder: ~110,3 M; cabecera de pool por frase y clasificación: ~2,5 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; para capítulos más largos `infer.py` aplica ventana deslizante por frases con solapamiento de 6 frases |
| Tipos de cuantización | BF16 (encoder) + FP32 (pool y cabecera); no se documentan otras cuantizaciones (GGUF, INT8, etc.) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 (modelo base `jhu-clsp/mmBERT-base` bajo MIT) |
| Formato de pesos | `model.safetensors` (archivo único, 304,2 MB); tokenizer `tokenizer.json` (2,6 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional ModernBERT de 22 capas con hidden size 768, donde 7 capas usan atención global y 15 usan atención local deslizante con ventana de 128 tokens. Sobre el encoder se añade una cabecera de pool por frase: las frases se concatenan separadas por `\n` y, para cada intervalo de tokens correspondiente a una frase, se concatenan cuatro representaciones (token inicial, token final, media dentro de la frase y suma ponderada por atención intra-frase), generando un vector de 3.072 dimensiones que se proyecta a 768 y pasa por una capa `Linear(768 -> 5)` que produce las cinco probabilidades de calidad (`优秀`, `还可以`, `平庸`, `小改`, `烂完了`). El `p_bad` se deriva de la probabilidad de la categoría `烂完了` con una compensación exponencial suave por encima de 0,075 para alinear la escala con la generación anterior.

El vocabulario multilingüe del modelo base se recortó de forma sin pérdida al subconjunto necesario para escritura en chino (57.458 tokens), reduciendo el peso de ~1 GB a 304 MB. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí menciona un proceso de limpieza de datos y un conjunto de test ciego de 4.254 frases (subconjunto de alta concordancia entre anotadores de 538 frases) con separación estricta entre obras de entrenamiento y test. El umbral de decisión (`0,073`) se fijó en un conjunto de validación independiente y no se ajustó sobre el test. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Clasificación de calidad de frases en chino: emite `p_bad` (0–1), decisión booleana `bad`, `p_bad_raw` y distribución completa de 5 niveles de calidad por frase.
- Procesamiento de documentos completos en una sola pasada de forward: puntúa decenas o cientos de frases simultáneamente.
- Manejo de capítulos largos mediante ventana deslizante con contexto solapado (6 frases) cuando se superan los 8.192 tokens.
- Segmentación automática de frases a partir de texto no segmentado (puntuación china y emparejamiento de comillas) mediante `sentences.py`.
- Ejecución en CPU pura con BF16 (sin VRAM) y en GPU CUDA para aceleración por lotes.
- No realiza generación de texto, tool calling, razonamiento multi-paso ni procesamiento multimodal.

## Casos de uso

- Filtrado previo a reescritura de capítulos: el modelo puntúa todas las frases de un capítulo y las que superan el umbral (`bad = true`) se envían al modelo de reescritura, mientras las frases buenas se conservan intactas, evitando que el reescritor degrade texto correcto.
- Resaltado visual en interfaces de edición (por ejemplo, clientes tipo SillyTavern): las frases con `p_bad` alto se marcan en rojo usando el umbral configurable (0,073 por defecto, 0,080 para compatibilidad con configuraciones antiguas).
- Control de calidad en pipelines de generación de novelas: integrado tras el modelo generador, permite detectar y corregir automáticamente frases con tics de IA antes de publicar el capítulo.
- Evaluación comparativa de modelos generadores: al puntuar los mismos prompts con distintos modelos generadores, la distribución de `p_bad` por frase sirve como métrica objetiva de "sabor a IA" en el texto producido.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con 467 MB de memoria del sistema y ~97 ms por capítulo de mil caracteres (6 hilos), es viable procesar corpus grandes en máquinas convencionales.
- Moderación de calidad en plataformas de escritura colaborativa: el modelo puede señalar frases problemáticas en tiempo real mientras el autor escribe, usando la distribución de 5 niveles para dar retroalimentación graduada en lugar de una simple etiqueta binaria.
- Análisis de regresión en actualizaciones de modelos de reescritura: la consistencia de distribución con la generación anterior (Pearson r = 0,8821, MAE = 0,0478 sobre 7.925 frases) permite sustituir el scorer sin recalibrar los umbrales del pipeline existente.

## Benchmarks y rendimiento

Evaluación en el conjunto de test ciego de calidad de frases (4.254 frases totales; subconjunto principal de alta concordancia con 538 frases):

| Modelo | Estructura y método | Despliegue | Macro-F1 (principal) | Precisión bad | Recall bad | Falsos positivos en frases buenas |
|---|---|---|---|---|---|---|
| `jev-novel-2-0.8b-bf16` | Qwen3.5-0.8B, puntuación frase a frase | GPU | 0,7426 | 78,30 % | 67,90 % | 19,10 % |
| `jev-novel-3-4b-fp8` | Qwen3.5-4B, doble cabeza por curva | GPU NVIDIA | 0,7490 | 73,90 % | 77,50 % | 27,70 % |
| `jev-novel-3-0.8b-fp8` (generación anterior en producción) | Qwen3.5-0.8B, doble cabeza por curva | GPU NVIDIA | 0,7760 | 86,50 % | 66,40 % | 10,50 % |
| `jev-novel-3-0.8b-bf16` | Qwen3.5-0.8B, doble cabeza por curva | GPU | 0,7800 | 87,00 % | 66,80 % | 10,10 % |
| **`jev-novel-4-bf16` (este modelo, umbral 0,073)** | **mmBERT, una pasada por documento** | **CPU / GPU** | **0,7900** | **90,82 %** | 65,68 % | **6,74 %** |
| `jev-novel-4-bf16` (umbral compatible 0,080) | mmBERT, una pasada por documento | CPU / GPU | 0,7798 | 91,01 % | 63,47 % | 6,37 % |
| `jev-novel-3-27b-fp8` (profesor de destilación) | Qwen3.8-27B, puntuación frase a frase (~29 GB) | GPU de gran VRAM | 0,8151 | — | — | — |

Consistencia con la generación anterior: sobre 300 novelas reales no vistas en entrenamiento (7.925 frases), la correlación a nivel de frase entre este modelo (una pasada) y `JEVnovel 3` (frase a frase) es Pearson r = 0,8821 con MAE = 0,0478. Las medias globales son 0,1167 frente a 0,1169; mediana 0,037 frente a 0,036; P75 0,115 frente a 0,112; P90 0,389 frente a 0,421; P95 0,567 frente a 0,551.

## Requisitos de hardware

- VRAM para inferencia: 0 en CPU pura (BF16); ~467 MB de memoria del sistema en CPU (6 hilos, Ryzen 7 9800X3D).
- GPU recomendadas: cualquier GPU CUDA compatible con BF16 para acelerar por lotes; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, dado el tamaño de 304 MB de pesos, cabe en cualquier GPU con al menos ~1 GB de VRAM, aunque no se documentan pruebas concretas en modelos de consumo.
- Opciones de despliegue: `infer.py` incluido en el repositorio (obligatorio, ya que la cabecera de pool personalizada no es compatible con `AutoModelForSequenceClassification`); requiere Python 3.10+ y `requirements.txt`. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU (6 hilos, BF16) ~97,2 ms mediana por capítulo de mil caracteres (~28 frases), media 134,0 ms, ~3,5 ms por frase; en GPU (BF16), 300 novelas (7.925 frases) en 11–32 segundos totales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **JEVnovel 4 BF16** (este modelo) | ~156,9 M | 8.192 tokens | Clasificador ModernBERT, una pasada por documento, CPU/GPU | Apache-2.0 | Hugging Face |
| JEVnovel 3 0.8B FP8/BF16 | ~0,8 B | No disponible | Modelo generativo Qwen3.5-0.8B, puntuación frase a frase | No disponible | Hugging Face (mismo autor) |
| JEVnovel 3 4B FP8 | ~4 B | No disponible | Modelo generativo Qwen3.5-4B, doble cabeza | No disponible | Hugging Face (mismo autor) |
| JEVnovel 3 27B FP8 | ~27 B | No disponible | Modelo generativo Qwen3.8-27B (profesor de destilación) | No disponible | Hugging Face (mismo autor) |

La ventaja principal de JEVnovel 4 es la combinación de menor tamaño (156,9 M frente a 0,8 B–27 B), ejecución en CPU sin GPU y mejor Macro-F1 que las generaciones anteriores de 0,8B, a costa de un recall de frases malas ligeramente inferior (65,68 % frente a 66,80 % en `jev-novel-3-0.8b-bf16`).

## Limitaciones y advertencias

- Modelo especializado exclusivamente en chino; no soporta otros idiomas.
- Es un clasificador, no un generador: no puede reescribir frases ni producir texto, solo puntuarlas.
- La cabecera de pool personalizada impide cargarlo con `AutoModelForSequenceClassification`; es obligatorio usar el código `infer.py` del repositorio.
- El recall de frases malas (65,68 %) implica que aproximadamente un tercio de las frases problemáticas no se detectan; el umbral de 0,073 prioriza precisión (90,82 %) sobre exhaustividad.
- El umbral de decisión está calibrado para el dominio de novelas y textos de rol en chino; su comportamiento fuera de ese dominio no está documentado.
- Riesgo de sesgo hacia estilos de escritura concretos: frases con recursos literarios poco convencionales pero válidos podrían puntuarse como malas (tasa de falsos positivos del 6,74 % en frases buenas del conjunto de test).
- La model card indica que el modelo es solo para investigación y pide no usarlo para generación ilegal o inapropiada; la licencia Apache-2.0 permite uso comercial, pero el modelo base `jhu-clsp/mmBERT-base` se rige por MIT.
- No se documentan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K); toda la evaluación es específica del dominio de calidad de frases en chino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/jev-novel-4-bf16
- Informe técnico: https://huggingface.co/beileng/jev-novel-4-bf16/blob/main/TECHNICAL_REPORT.md
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
