# GarvinBhati/s1-extract-v3

## Resumen

s1-extract-v3 es un modelo especializado en extracción de información estructurada, desarrollado por GarvinBhati a partir de Qwen/Qwen3.5-35B-A3B. Se trata de un derivado de arquitectura MoE (mixture of experts) al que se le han podado los expertos enrutados de 256 a 52 por capa, reduciendo el total de parámetros por debajo de los 9.000 millones (8.974.758.528 exactamente), con unos 3.000 millones activos por token. El modelo conserva 40 capas y una ventana de contexto configurada de 262.144 tokens.

El problema que resuelve es concreto: dado un contexto (documento, correo, factura, transcripción), una pregunta y un esquema JSON, el modelo devuelve un único objeto JSON que cumple dicho esquema. Está afinado mediante LoRA sobre el modelo podado, con los expertos enrutados y el router congelados, y entrenado exclusivamente con ejemplos sintéticos de extracción cuyas respuestas se calculan por código.

Su relevancia es acotada pero clara: es un artefacto construido en un día para el Interfaze System One Extraction Challenge (Lossfunk, Bengaluru, 13 de diciembre de 2026), no un asistente de propósito general. Aun así, ilustra una técnica útil (podado de expertos con calibración consciente del formato, la regla REAP) y ofrece un punto de partida reproducible para tareas de extracción a JSON con contexto largo bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3_5MoeForCausalLM), 40 capas, 52 expertos enrutados por capa (de 256), 8 activos por token más experto compartido |
| Parámetros totales | 8.974.758.528 |
| Parámetros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 262.144 tokens configurados; probado hasta aproximadamente 110K (hasta 127K según la model card) |
| Tipos de cuantización | Pesos publicados en bf16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un MoE de texto con 256 expertos enrutados por capa, 8 activos por token y un experto compartido. El proceso de podado empleó 160 ejemplos sintéticos de extracción, cada uno ejecutado como prompt más respuesta JSON de referencia (hasta 4.096 tokens). En cada capa MoE se registró, por experto, el peso del router multiplicado por el tamaño de la salida del experto, de forma separada para tokens de prompt y tokens de respuesta. La puntuación de cada experto sigue la regla REAP: promedio de peso del router por tamaño de salida sobre los tokens enrutados a ese experto. Las puntuaciones de prompt y respuesta se normalizaron por capa y se sumaron, de modo que los expertos que escriben el JSON pesan tanto como los que leen el documento (calibración "consciente del formato"), lo que aportó aproximadamente un punto de mejora en la métrica Overall frente a la calibración solo con prompt. Se conservaron los 52 mejores expertos de cada capa (el máximo que cabe bajo 9.000 millones de parámetros) y se eliminaron el codificador de visión y la cabeza de predicción multi-token.

El ajuste fino se realizó con LoRA de rango 32 sobre las proyecciones de atención, atención lineal y experto compartido, manteniendo congelados los expertos enrutados y el router. Se entrenó un ejemplo a la vez, solo sobre tokens de respuesta, con tasa de aprendizaje 1e-4, batch efectivo de 16, sobre ejemplos sintéticos revisados con respuestas calculadas por código y respuesta directa en JSON. En total, 66 pasos de optimizador (unos 1.060 ejemplos). Como referencia, el modelo podado sin ajustar obtiene un Overall de 73,88 con calibración consciente del formato, y el podado por frecuencia de router simple da 70,95.

## Capacidades

- Extracción de información a JSON: recibe un contexto, una pregunta y un esquema JSON, y devuelve un único objeto JSON conforme al esquema.
- Salida estructurada: el ajuste está orientado explícitamente a la conformidad con esquemas (structured output).
- Procesamiento de contexto largo: ventana configurada de 262.144 tokens, con pruebas hasta aproximadamente 110K-127K.
- Entrada multimodal en origen: el modelo base admitía texto, imagen y audio; el derivado podado conserva la capacidad de procesar esos contenidos como contexto de entrada (la model card reporta métricas separadas para texto, imagen y audio), aunque se eliminó el codificador de visión del modelo base.
- Modo de razonamiento opcional: la plantilla de chat desactiva el pensamiento salvo que la petición pase `enable_thinking: true` (etiquetas think).
- Compatibilidad con vLLM y con la API compatible de OpenAI.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo no está diseñado como asistente general).
- Capacidades multilingües: no disponibles (no documentadas).

## Casos de uso

- Extracción de campos en facturas y nóminas: dado el texto o la imagen de un documento y un esquema con importes, fechas y conceptos, el modelo devuelve el JSON correspondiente; es su caso principal y el que mayor peso tiene en la evaluación (imagen, 0,668).
- Procesamiento de correos para poblar un CRM: a partir del cuerpo de un correo y un esquema de contacto/oportunidad, se extraen entidades y valores; el modelo rinde mejor en texto (82,8 de precisión de valor en la métrica de texto).
- Digitalización de extractos bancarios: con un esquema de movimientos, se obtienen arrays de transacciones; conviene validar totales y completitud de arrays antes de usarlos.
- Enriquecimiento de tickets de soporte: extracción de categoría, producto, severidad y datos del cliente a partir de la descripción, para alimentar sistemas de triaje.
- Preprocesado para pipelines RAG: convertir documentos no estructurados en registros JSON validables contra un esquema antes de indexarlos, aprovechando la ventana de contexto larga.
- Extracción sobre transcripciones de llamadas y reuniones: es el punto más débil del modelo (44,7 en audio), por lo que su uso realista requiere revisión humana y validación de valores calculados.
- Prototipado rápido de extractores con esquema propio: al estar bajo Apache 2.0 y servirse con vLLM en un solo comando, sirve para validar viabilidad de extracción antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 130 casos públicos de práctica del dataset interfaze-ai/system-one-extraction, evaluados con el evaluador SOB y ponderados como el leaderboard del reto (texto 0,148; imagen 0,668; audio 0,184).

| Conjunto | Precisión de valor | Texto / Imagen / Audio | Overall | Tiempo por petición |
|---|---:|---|---:|---:|
| Práctica (130 casos) | 62,9 | 82,8 / 63,5 / 44,7 | 75,08 | 1,02 s |

| Modelo | Overall |
|---|---:|
| s1-extract-v3 (ajustado) | 75,08 |
| Podado sin ajustar, calibración consciente del formato | 73,88 |
| Podado por frecuencia de router simple | 70,95 |

Condiciones de medición: vLLM 0.35, temperatura 0, `max_tokens` 2048, pensamiento desactivado, una petición a la vez en una RTX PRO 6000. Una petición de aproximadamente 105K tokens tarda unos 6,4 s en bf16. El propio autor advierte que diferencias de alrededor de un punto están dentro del ruido y que el conjunto de práctica es más fácil que el conjunto oculto del reto, especialmente en llamadas y reuniones.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 18 GB solo para pesos (el repositorio ocupa 18,0 GB), más caché KV; con contexto largo la memoria crece de forma significativa.
- GPU recomendadas: RTX PRO 6000 (usada por el autor), A100 80 GB, H100; para contextos de 100K+ tokens conviene disponibilidad de memoria amplia.
- GPU de consumo: los pesos en bf16 caben en tarjetas de 24 GB (RTX 4090, RTX 3090) en teoría, pero el contexto largo requiere cuantización o GPUs de mayor memoria; no se publican cuantizaciones oficiales.
- Despliegue: vLLM es la vía documentada (`vllm serve GarvinBhati/s1-extract-v3 --max-model-len 131072`); también es compatible con transformers. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1,02 s por petición en los casos de práctica y unos 6,4 s para una petición de ~105K tokens en RTX PRO 6000 bf16, con una petición a la vez; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1-extract-v3 | 8,97B (≈3B activos) | 262.144 configurados | Extracción a JSON, MoE podado | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-35B-A3B (base) | 35B (MoE) | No disponible en la información | Asistente general, multimodal | No disponible en la información | Hugging Face |
| Podado sin ajustar (mismo autor) | ≈9B | Igual que s1-extract-v3 | Extracción, sin LoRA | Apache 2.0 | No disponible como repo separado |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento se limita a las variantes del propio autor (75,08 frente a 73,88 y 70,95 de Overall).

## Limitaciones y advertencias

- Modelo construido en un día para un reto concreto; no es un asistente de propósito general y no debe usarse como tal.
- Punto más débil: transcripciones largas de llamadas y reuniones (44,7 en la métrica de audio).
- Riesgo de errores en valores calculados (totales, recuentos, diferencias de fechas) y en la completitud de arrays; se recomienda validación programática antes de confiar en la salida.
- Contextos probados hasta aproximadamente 110K-127K tokens; entradas más largas no están verificadas.
- El conjunto de práctica es más fácil que el conjunto oculto del reto, por lo que las cifras reportadas probablemente sobreestiman el rendimiento real.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un extractor, el riesgo principal es inventar valores ausentes o rellenar campos del esquema sin evidencia en el contexto.
- Idiomas soportados: no documentados.
- Licencia Apache 2.0, que permite uso comercial; aun así, conviene verificar las condiciones del modelo base Qwen3.5-35B-A3B antes de un despliegue en producción.
- El codificador de visión y la cabeza de predicción multi-token se eliminaron; las métricas de imagen y audio proceden de la evaluación del modelo sobre esos contenidos como contexto, no de un pipeline multimodal completo documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GarvinBhati/s1-extract-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Dataset de evaluación: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Evaluador SOB: https://github.com/InterfazeAI/sob
