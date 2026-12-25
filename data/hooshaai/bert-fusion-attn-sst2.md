# Hooshaai/bert-fusion-attn-sst2

## Resumen

`bert-fusion-attn-sst2` es un checkpoint de clasificación de sentimiento binaria derivado de `bert-base-uncased` (110 millones de parámetros) en el que las capas de atención softmax cuadrática de los 12 bloques del transformer se han sustituido por el mecanismo `fusion_attn` de la librería NeuralOps, de complejidad subcuadrática O(N) u O(N log N). Lo publica Hooshaai (Mohammad Taha Majlesi) y está especializado en la tarea SST-2 del benchmark GLUE, con una precisión reportada del 91,63 % en el split de validación (872 muestras).

El interés del modelo es metodológico más que de producto: demuestra que es posible destilar las representaciones de un BERT base a un estudiante con atención subcuadrática sin pérdida de precisión en la tarea (delta de +0,00 %), usando un protocolo de destilación con caché offline de representaciones que evita reservar VRAM para el profesor. Todo el proceso se ejecutó en una única RTX 3090 de 24 GB en 47,3 segundos y 230 pasos de optimización.

El repositorio no redistribuye los pesos completos de BERT: solo almacena los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), y reconstruye el modelo base congelado desde `bert-base-uncased` en tiempo de carga mediante código remoto. La licencia es MIT y el único idioma soportado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `fusion_attn` subcuadrática en las 12 capas |
| Parametros totales | 110 M (modelo base `bert-base-uncased`); pesos entrenados redistribuidos: solo atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de `bert-base-uncased`, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible; los pesos se publican en FP16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, serialización modular attention-only) |
| Libreria | `neuralops` (con soporte de `transformers` mediante `trust_remote_code=True`) |
| Tarea | Clasificación de secuencias binaria (sentimiento, SST-2) |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parámetros, y reemplaza en cada capa el bloque de multi-head attention estándar de coste O(N²) por `fusion_attn`, un mecanismo de atención subcuadrática con escalado efectivo O(N) u O(N log N). El resto de la arquitectura (embeddings, capas feed-forward, normalización y cabeza de clasificación) se mantiene. Los pesos del backbone base permanecen congelados; solo se entrenan y distribuyen los parámetros de atención y la cabeza de tarea.

El entrenamiento sigue el Protocolo de Destilación con Caché de Representaciones de NeuralOps, en dos etapas: primero una alineación de subespacios ocultos y después una combinación de KL sobre logits y entropía cruzada de la tarea. La destilación se hizo de forma offline, sin asignar VRAM al modelo profesor, lo que permitió completar el proceso en 230 pasos y 47,3 segundos con un throughput efectivo de 39 823,5 tokens por segundo y un pico de VRAM de 13 512 MB en una RTX 3090. No se indica en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación de sentimiento binaria (negativo/positivo) en inglés, con una precisión reportada del 91,63 % en la validación de SST-2.
- Extracción de representaciones contextuales de secuencias en inglés mediante el encoder BERT modificado.
- Inferencia con `AutoModelForSequenceClassification` de `transformers` activando `trust_remote_code=True`, o mediante la API de alto nivel `neuralops.hub`.
- Carga modular: el código remoto inicializa los pesos congelados de `bert-base-uncased` y aplica encima los pesos de atención destilados.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni capacidades de agente: es exclusivamente un clasificador.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica cada reseña como positiva o negativa en una sola pasada, con un coste de inferencia bajo gracias a los ~55 MB de pesos descargables y a la atención subcuadrática.
- Moderación de comentarios en foros y redes: se puede integrar como filtro previo que marque mensajes con polaridad negativa para revisión humana, aprovechando la latencia reducida en secuencias largas.
- Monitorización de opinión en encuestas abiertas: clasificación por lotes de respuestas de texto libre para agregar métricas de satisfacción sin necesidad de un LLM generativo.
- Enrutamiento de tickets de soporte: usar la polaridad del mensaje como señal auxiliar para priorizar tickets negativos en una cola de atención al cliente.
- Investigación en atención eficiente: sirve como punto de partida reproducible para comparar `fusion_attn` frente a atención softmax cuadrática en tareas de clasificación de GLUE, dado que la model card documenta el protocolo de destilación y las métricas.
- Destilación y ajuste fino ligero: al distribuir solo los pesos de atención, es adecuado como base para experimentos de reentrenamiento de la cabeza de clasificación en otros datasets de clasificación de texto en inglés.
- Evaluación de pipelines de despliegue modular: permite probar el flujo de carga con código remoto y reconstrucción del backbone congelado, útil para validar integraciones con la librería NeuralOps antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Evaluación reportada en el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`fusion_attn`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 91,63 % | 91,63 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,3052 | convergido |

Telemetría de entrenamiento (clúster HPC Sharif, RTX 3090 24 GB): 47,3 s de duración, 230 pasos de optimización, 39 823,5 tokens/s, pico de VRAM de 13 512 MB. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con el backbone BERT-base completo en FP16 y los ~55 MB de pesos de atención, el modelo ocupa del orden de 220 MB en FP16 más activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 13 512 MB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub.load_pretrained_bert` o `load_surgeried_model`, y exportación a ONNX o TorchScript mediante las herramientas estándar de `transformers`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; el único dato de rendimiento es el throughput de entrenamiento (39 823,5 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-fusion-attn-sst2` | 110 M (backbone) + ~55 MB de pesos de atención | no disponible | 91,63 % | MIT | Hugging Face (`Hooshaai/bert-fusion-attn-sst2`) |
| `bert-base-uncased` ajustado en SST-2 | 110 M | 512 tokens | ~93 % (referencia habitual de la literatura, no verificada en esta ficha) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia habitual, no verificada en esta ficha) | Apache 2.0 | Hugging Face |
| RoBERTa-base ajustado en SST-2 | 125 M | 512 tokens | ~94-95 % (referencia habitual, no verificada en esta ficha) | MIT | Hugging Face |

La comparativa con los modelos de referencia se ofrece solo como orientación de categoría; los valores de terceros no proceden de la información proporcionada y deben verificarse antes de usarse en decisiones técnicas.

## Limitaciones y advertencias

- Sesgos: al estar entrenado únicamente en SST-2 (reseñas de cine en inglés), el modelo puede generalizar mal a dominios distintos como redes sociales, texto técnico o reseñas de productos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en frases ambiguas, sarcásticas o con negaciones complejas.
- Limitaciones de contexto e idioma: solo inglés; la longitud máxima de contexto no está documentada explícitamente en la model card.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo depende de `bert-base-uncased` (Apache 2.0) y de la librería NeuralOps, cuyas condiciones deben revisarse por separado.
- Dependencia de código remoto: la carga requiere `trust_remote_code=True` y la reconstrucción del backbone desde `bert-base-uncased`, lo que introduce un paso de descarga adicional y un riesgo de seguridad si no se audita el código.
- Divergencia de identificadores: la model card muestra ejemplos con el identificador `tahamajs/bert-fusion-attn-sst2`, mientras que el repositorio publicado es `Hooshaai/bert-fusion-attn-sst2`; conviene verificar cuál es el identificador operativo.
- Calibración: la entropía cruzada de validación del estudiante destilado (0,3052) es peor que la del profesor (0,2428) pese a la igualdad en exactitud, por lo que las probabilidades de salida pueden estar peor calibradas.
- Madurez: el repositorio tiene 39 descargas y 0 likes, sin validación independiente de la comunidad; no se recomienda su uso en producción sin una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-fusion-attn-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
