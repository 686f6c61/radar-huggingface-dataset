# aviskaar-lab/scamlens-system-one-42m

## Resumen

ScamLens System One 42.2M es un clasificador binario de mensajes fraudulentos (scam/safe) desarrollado por Aditya Karnam Gururaj Rao y Arjun Jaggi bajo el sello aviskaar-lab. Está diseñado específicamente para el mercado indio y cubre inglés, hindi en devanagari e hinglish (hindi romanizado), incluyendo el fenómeno del code-mixing tan habitual en SMS y aplicaciones de mensajería en la India. El modelo devuelve la probabilidad de que un mensaje sea fraudulento, con una latencia declarada de 3,6 ms p95 en un Apple M4 Pro.

Se trata de un transformer decoder-only de 42,2 millones de parámetros, entrenado desde cero (tokenizer incluido) sobre un Apple M4 Pro Mac mini, con una ventana de contexto de 256 tokens y una cabeza de clasificación lineal sobre el estado oculto final promediado. La relevancia actual reside en su enfoque de eficiencia: un modelo pequeño, entrenado íntegramente con datos de licencia permisiva y publicado bajo licencia MIT, pensado para despliegue en local o en el borde (edge), sin depender de APIs externas.

El proyecto incluye tres checkpoints individuales (seed0, seed1, seed2), un ensemble de 12 modelos y un decoder base para fine-tuning posterior. Las métricas declaradas son muy altas (macro F1 de 0,978 en un solo modelo), aunque el propio autor advierte que las etiquetas del conjunto de evaluación no han sido verificadas por anotadores humanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen: 12 capas, hidden size 512, 8 cabezas de consulta / 2 de clave-valor (GQA), SwiGLU (1.408), RMSNorm, QK-norm, RoPE (theta = 10.000), embeddings atados |
| Parametros totales | 42,2 M (modelo individual); 12 x 42,2 M (ensemble) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 2,7 GB, lo que sugiere pesos en precision alta) |
| Idiomas soportados | Ingles, hindi (devanagari), hinglish (hindi romanizado) |
| Licencia | MIT (pesos y codigo) |
| Formato de pesos | Safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención causal, 12 capas y un tamaño oculto de 512. Incorpora atención con query/key-value agrupadas (GQA, 8 cabezas de consulta y 2 de clave-valor), activación SwiGLU con dimensión intermedia de 1.408, normalización RMSNorm y QK-norm, embeddings atados y RoPE con theta de 10.000. Sobre el estado oculto final promediado se aplica una capa lineal que produce la probabilidad sobre las clases `{safe, scam}`. El tokenizer es un BPE a nivel de byte de 16.384 tokens, diseñado para preservar las marcas combinantes del devanagari (3,07 caracteres hindi por token). La entrada se enmarca con tokens de fin de texto y se trunca a 256 tokens.

El entrenamiento se realizó desde cero (tokenizer, decoder y cabeza de clasificación) en un único Apple M4 Pro Mac mini, usando exclusivamente datos con licencias que permiten uso comercial. Las fuentes de datos citadas son HuggingFaceFW/fineweb-edu y ai4bharat/sangraha. El decoder base se preentrenó como modelo de lenguaje causal hasta el paso 30.518 y después se afinó como clasificador en tres semillas independientes y cuatro particiones cruzadas (cross-fitting), dando lugar a los checkpoints individuales y al ensemble de 12 modelos. El framework de entrenamiento es MLX, a través de Zorp RL Studio. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación binaria de mensajes de texto en scam/safe con salida de probabilidad calibrada (ECE aproximado de 0,012 en los modelos individuales).
- Detección de fraude en SMS y mensajería en inglés, hindi (devanagari) e hinglish, incluyendo texto con code-mixing.
- Manejo de marcas combinantes del devanagari gracias a un tokenizer BPE a nivel de byte especializado.
- Soporte de ensemble: 12 modelos (4 particiones cruzadas x 3 semillas) con regla de decisión sobre la media de probabilidad (umbral 0,67794).
- Checkpoint base (decoder causal) disponible para fine-tuning o probing adicional.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido; es exclusivamente un clasificador de texto.
- Capacidades multilingües limitadas a los tres idiomas/registros indicados.

## Casos de uso

- Filtrado de SMS fraudulentos en operadores de telecomunicaciones: el modelo puntúa cada mensaje entrante con una probabilidad de fraude en 3,6 ms p95, lo que permite procesar grandes volúmenes en tiempo real en infraestructura modesta.
- Protección de banca móvil y billeteras digitales: integración como primera pasada de riesgo antes de mostrar notificaciones o enlaces sospechosos, aprovechando la detección de suplantación de entidades como SBI o HDFC presente en los ejemplos de la model card.
- Moderación en aplicaciones de mensajería (WhatsApp, Telegram): clasificación de mensajes reenviados o de remitentes desconocidos en entornos con mucho hinglish y code-mixing, donde los clasificadores entrenados solo en inglés fallan.
- Despliegue en el borde o en local: al ser un modelo de 42,2 M ejecutable con MLX en Apple Silicon, puede correr en un Mac mini o portátil sin conexión a la nube, útil para organizaciones con requisitos de privacidad estrictos.
- Investigación sobre detección de fraude en contextos multilingües de la India: el checkpoint base y los tres seeds permiten reproducir experimentos y hacer probing sobre representaciones internas.
- Generación de alertas con umbral ajustable: gracias a la calibración de las probabilidades, un equipo de operaciones puede fijar el umbral según su tolerancia a falsos positivos (2,1 % en modelo individual, 0,85 % en ensemble).
- Enriquecimiento de pipelines anti-phishing: combinar la puntuación del modelo con listas de dominios maliciosos para priorizar revisiones humanas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente; etiquetas del holdout no verificadas por humanos):

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro F1 (modelo individual, media de 3 semillas) | 0,978 | BharatScamBench holdout (4.352 mensajes) |
| Tasa de falsos positivos (modelo individual, media de 3 semillas) | 0,021 | BharatScamBench holdout |
| ROC AUC (modelo individual, semilla 0) | 0,9965 | BharatScamBench holdout |
| Macro F1 (ensemble de 12 modelos) | 0,982 | BharatScamBench holdout |
| Tasa de falsos positivos (ensemble de 12 modelos) | 0,0085 | BharatScamBench holdout |

El autor advierte que, en una primera revisión ciega de 100 mensajes del holdout, los revisores coincidieron con 45 de 46 etiquetas de scam del dataset pero disputaron 17 de 36 etiquetas legítimas, lo que indica ruido en las etiquetas. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 42,2 M de parámetros, la inferencia en fp32 requiere aproximadamente 170 MB de pesos, y en fp16 unos 85 MB, a lo que hay que sumar el estado de activaciones y el tokenizer.
- GPU recomendadas: el modelo está implementado en MLX, por lo que el soporte nativo es para Apple Silicon (M1, M2, M3, M4 y superiores). No se documenta soporte para CUDA ni ROCm en la información disponible.
- Cabe en cualquier Mac con Apple Silicon; el autor reporta 3,6 ms p95 por mensaje en un M4 Pro Mac mini.
- Opciones de despliegue: MLX con el script `scamlens_mlx.py` incluido y la librería `scamlens_mlx` para Python; selección de checkpoint mediante `--model seed1`, `--model seed2` o `--ensemble`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,6 ms p95 por mensaje en Apple M4 Pro (modelo individual). No se proporciona throughput agregado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros clasificadores de fraude ni con modelos de tamaño similar.

## Limitaciones y advertencias

- Las métricas declaradas no están verificadas por anotadores humanos; el propio autor califica los resultados como validación, no como garantía de despliegue.
- Ruido en las etiquetas del conjunto de evaluación: en la revisión ciega de 100 mensajes se disputaron 17 de 36 etiquetas legítimas.
- Ventana de contexto muy corta (256 tokens), insuficiente para mensajes largos o conversaciones multi-turno.
- Cobertura lingüística limitada a inglés, hindi en devanagari e hinglish; no se documenta rendimiento en otras lenguas o registros.
- Posible sesgo hacia patrones concretos del mercado indio (entidades bancarias, formatos de SMS), lo que puede reducir la generalización a otros países.
- Riesgo de falsos negativos ante campañas de fraude que eviten los patrones vistos en entrenamiento; el modelo es un clasificador, no un sistema de seguridad completo.
- Dependencia del ecosistema MLX y Apple Silicon: no hay soporte documentado para GPU NVIDIA o AMD, lo que limita el despliegue en servidores convencionales.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento citados (fineweb-edu y sangraha) si se redistribuyen derivados.
- No se especifican sesgos demográficos ni evaluaciones de robustez frente a adversarial examples.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aviskaar-lab/scamlens-system-one-42m
- Repositorio de Zorp RL Studio: https://github.com/aviskaar/zorp
- MLX (framework de Apple): https://github.com/ml-explore/mlx
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset ai4bharat/sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Paper en arXiv: en moderación en el momento de la publicación (sin enlace disponible)
