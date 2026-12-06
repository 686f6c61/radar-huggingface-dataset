# Mohsen07/Qwen3-1.7B-Tunisian-Arabizi-Sentiment-LoRA

## Resumen

El modelo `Mohsen07/Qwen3-1.7B-Tunisian-Arabizi-Sentiment-LoRA` es un adaptador LoRA (concretamente rsLoRA) de análisis de sentimiento entrenado sobre el modelo base `Qwen/Qwen3-1.7B`. Lo desarrolla el usuario Mohsen07 y resuelve un problema muy concreto: clasificar como positivo o negativo un comentario escrito en *arabizi* tunecino, es decir, dialecto tunecino transcrito con caracteres latinos y dígitos (3, 7, 9, 5, 8) mezclado con francés. Es relevante porque el arabizi es un registro informal, sin ortografía normalizada y muy poco cubierto por los modelos multilingües genéricos.

El adaptador se entrena con Supervised Fine-Tuning (SFT) mediante `TRL SFTTrainer` con pérdida solo en la completion, sobre el dataset TUNIZI limpio. Solo se entrenan 34.865.152 de parámetros sobre 1.755.440.128 totales (1,99 %), lo que permite entrenar en una única GPU T4 con 3,34 GB de VRAM. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

No es un modelo generativo de propósito general: es un clasificador binario de sentimiento empaquetado como adaptador PEFT que se carga junto al modelo base Qwen3-1.7B. Su valor está en el rendimiento especializado: supera ligeramente a un baseline TF-IDF + regresión logística y muy claramente al Qwen3-1.7B en zero-shot sobre el mismo conjunto de test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, r=32, lora_alpha=64) sobre transformer decoder-only Qwen3-1.7B |
| Parámetros totales | 1.755.440.128 (modelo base); 34.865.152 entrenables en el adaptador (1,99 %) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | ar, fr, en (declarados); el dominio real es arabizi tunecino con mezcla de francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-1.7B`, un transformer decoder-only de la familia Qwen3. La técnica elegida es rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, lo que estabiliza el entrenamiento a rangos relativamente altos frente al LoRA clásico. El ajuste se realiza con SFT supervisado usando `TRL SFTTrainer` y pérdida calculada únicamente sobre la completion (completion-only loss), de modo que el modelo aprende a emitir la etiqueta y no a reconstruir el prompt.

Los datos provienen del dataset TUNIZI (comentarios de redes sociales en arabizi tunecino) tras un proceso de limpieza. El prompt de inferencia incluye una instrucción con ejemplos léxicos positivos y negativos y una normalización previa del texto (colapso de repeticiones de caracteres y de espacios). El conjunto de test es un split estratificado limpio de n = 589. El entrenamiento completo cabe en 3,34 GB de VRAM en una T4, lo que indica un coste de ajuste muy bajo.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) de comentarios en arabizi tunecino.
- Manejo de mezcla de código árabe dialectal latinizado y francés dentro de la misma frase.
- Robustez ante comentarios muy cortos (≤ 2 palabras): 85,1 % de accuracy en ese segmento.
- Buen rendimiento en comentarios largos (≥ 15 palabras): 82,1 % de accuracy.
- Normalización implícita de repeticiones de caracteres y espaciado mediante el preprocesado del prompt.
- Generación restringida a una etiqueta (`positive` o `negative`); no está pensado para texto libre.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Moderación y análisis de opinión en redes sociales tunecinas: el adaptador clasifica comentarios en arabizi que los modelos multilingües genéricos fallan al interpretar, con 78,61 % de accuracy sobre el test limpio.
- Monitorización de reputación de marca en Facebook o Instagram: se puede procesar el flujo de comentarios en dialecto tunecino y agregar la proporción de sentimiento positivo/negativo por campaña.
- Análisis de encuestas abiertas y formularios: el modelo clasifica respuestas cortas (donde logra 85,1 %) que suelen ser las más difíciles para baselines léxicos.
- Enriquecimiento de datasets para otros modelos: usar las predicciones como etiquetado débil o preetiquetado en un pipeline de anotación humana asistida.
- Filtrado previo en atención al cliente: derivar automáticamente los comentarios negativos a un agente humano y dejar los positivos para respuestas automáticas.
- Investigación en PLN de dialectos magrebíes: el adaptador sirve como baseline reproducible (con métricas, IC de Wilson y curvas de pérdida publicadas) para comparar futuros enfoques sobre arabizi.
- Clasificación en producción de bajo coste: al requerir solo 3,34 GB de VRAM en entrenamiento y ser un adaptador de 0,2 GB, se puede desplegar en una GPU consumer pequeña o incluso CPU con cuantización del modelo base.

## Benchmarks y rendimiento

Resultados sobre el test estratificado limpio (n = 589) publicados en la model card:

| Modelo | Accuracy | IC 95 % Wilson | Macro F1 | ROC-AUC |
|---|---|---|---|---|
| Baseline solo longitud | 63,50 % | [59,5 %, 67,3 %] | 0,6294 | — |
| Qwen3-1.7B zero-shot | 56,20 % | [52,2 %, 60,2 %] | 0,4549 | — |
| TF-IDF char + word + LogReg | 77,93 % | [74,4 %, 81,1 %] | 0,7791 | 0,8563 |
| Qwen3-1.7B + SFT + LoRA (este modelo) | 78,61 % | [75,1 %, 81,7 %] | 0,7858 | 0,8751 |
| Híbrido (LoRA + TF-IDF) | 79,46 % | [76,0 %, 82,5 %] | 0,7945 | 0,8826 |

Desglose por longitud de comentario:

| Segmento | Este modelo | TF-IDF | Zero-shot |
|---|---|---|---|
| Comentarios cortos (≤ 2 palabras) | 85,1 % | 78,2 % | 43,6 % |
| Comentarios largos (≥ 15 palabras) | 82,1 % | no disponible | no disponible |

## Requisitos de hardware

- VRAM de entrenamiento: 3,34 GB en una única T4 (documentado en la model card).
- VRAM de inferencia: el adaptador añade ~0,2 GB; el peso real lo pone Qwen3-1.7B. En fp16 el modelo base ronda los 3,5 GB, por lo que con overhead se puede ejecutar en GPUs de 6-8 GB.
- GPU recomendadas: T4 (entrenamiento validado), RTX 3060/4060 y superiores para inferencia; A100/H100 no son necesarias por el tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con ≥ 6 GB de VRAM en fp16; con cuantización de 8 o 4 bits del modelo base cabe en GPUs de 4 GB.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado); el adaptador se puede fusionar con el modelo base y servir con vLLM o TGI; llama.cpp/Ollama requerirían convertir el adaptador a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al generar solo 3 tokens nuevos (`max_new_tokens=3`, decodificación greedy) la latencia es baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Accuracy en TUNIZI | Licencia |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-1.7B + LoRA) | Clasificador especializado | 1,7 B base + 34,9 M adaptador | no disponible | 78,61 % | Apache 2.0 |
| Qwen3-1.7B zero-shot | LLM general | 1,7 B | no disponible | 56,20 % | Apache 2.0 |
| TF-IDF + LogReg | Baseline clásico | n/a | n/a | 77,93 % | n/a |
| Híbrido LoRA + TF-IDF | Ensemble | 1,7 B + TF-IDF | n/a | 79,46 % | Apache 2.0 |

No se dispone de comparación con otros adaptadores especializados en arabizi tunecino en la información proporcionada.

## Limitaciones y advertencias

- Clasificación binaria: no distingue neutro ni intensidad del sentimiento; solo positivo o negativo.
- Dominio estrecho: entrenado sobre comentarios de redes sociales en arabizi tunecino; el rendimiento puede degradarse en otros dialectos magrebíes o en árabe estándar.
- Dependencia del prompt: la model card exige un prompt con instrucción y ejemplos léxicos concretos; usar otro formato puede alterar las predicciones.
- Dependencia del preprocesado: el colapso de repeticiones de caracteres y de espacios forma parte del pipeline; omitirlo cambia la distribución de entrada respecto al entrenamiento.
- Riesgo de alucinación: al ser un modelo generativo restringido a una etiqueta, puede emitir texto distinto de `positive`/`negative` si el prompt se desvía; conviene validar la salida.
- Sesgos: el dataset TUNIZI proviene de redes sociales, por lo que puede reflejar sesgos de la plataforma, de género o de temática; no se documenta un análisis de sesgo.
- Contexto e idiomas: la longitud de contexto efectiva no se documenta; los idiomas declarados (ar, fr, en) no garantizan buen rendimiento fuera del arabizi tunecino.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar también la licencia del modelo base Qwen3-1.7B.
- Madurez: 93 descargas y 0 likes en el momento de la consulta; es un adaptador de investigación, no un producto validado en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohsen07/Qwen3-1.7B-Tunisian-Arabizi-Sentiment-LoRA
- Demo interactiva: https://huggingface.co/spaces/Mohsen07/Tunisian-Arabizi-Sentiment-Demo
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
