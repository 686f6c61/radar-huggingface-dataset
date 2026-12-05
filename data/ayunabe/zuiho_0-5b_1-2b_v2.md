# ayunabe/ZUIHO_0.5B_1.2B_V2

## Resumen

ZUIHO_0.5B_1.2B_V2 es un modelo de lenguaje causal en japonés de 515 millones de parámetros (0,5B) desarrollado por el usuario independiente ayunabe, construido desde cero sobre un corpus de 1,2 billones de tokens y posteriormente sometido a un pipeline de post-entrenamiento que combina calibración de cabeza sin gradientes y optimización de preferencias Byte-SimPO. El modelo parte del checkpoint base ayunabe/ZUIHO-0.5B-base-1.2B y añade tres fases: mid-training sobre diez corpus japoneses, una corrección de la cabeza de salida mediante gradiente natural de segundo orden sin retropropagación (ZeroGrad) y un ajuste de preferencias con anclaje de entropía cruzada. Su relevancia reside en que demuestra que es posible superar a Qwen2.5-0.5B (entrenado con 18 billones de tokens) en razonamiento de sentido común en japonés con un presupuesto de cómputo de una sola GTX 1080 de 8 GB.

La arquitectura es un transformer decoder-only con atención GQA, activación ReLU al cuadrado, memoria Engram de 64K y convolución CanonConv4, sobre un tokenizador BPE japonés puro de 32K. El contexto de entrenamiento declarado es de 1024 tokens. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors con código personalizado (custom_code), por lo que requiere confiar en la implementación del autor al cargarlo con transformers.

El modelo está orientado exclusivamente al japonés y a tareas de generación de texto conversacional y razonamiento de opción múltiple. No se han publicado datos sobre tool calling, agentes ni capacidades multimodales, y el autor no documenta el tamaño de vocabulario efectivo ni la longitud máxima de contexto en inferencia más allá de la usada en entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con GQA, ReLU al cuadrado, Engram-64K y CanonConv4 |
| Parámetros totales | 515.323.136 (0,5B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento declarada); no se especifica contexto de inferencia |
| Tipos de cuantización | no disponible (el repo solo publica safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 0,5B parámetros con atención de consultas agrupadas (GQA), activación ReLU al cuadrado (ReLU²) y dos componentes propietarios: una memoria Engram de 64K entradas y una convolución CanonConv4. El tokenizador es un BPE japonés puro de 32K. El preentrenamiento base se realizó sobre 1,2 billones de tokens en una A100 de 80 GB, según declara el autor.

El post-entrenamiento se estructura en tres etapas documentadas. Primero, un mid-training sobre diez corpus japoneses (fineweb-2-edu-japanese, fineweb-2, Wikipedia, wiki40b-ja y varios conjuntos SFT como magpie-sft-v1.0, dolly-15k-ja, alpaca japonés, llm-japanese-dataset y math-synthetic-108k) con Muon-NS3 al 25% de ortogonalización y blanqueamiento de segundo orden en línea, que aporta +0,36 puntos. Segundo, una calibración de la cabeza de salida sin retropropagación (ZeroGrad) que aplica un gradiente natural de segundo orden con regularización de Cholesky sobre la matriz de covarianza de activaciones, ejecutada en 12,8 minutos con 2,28 GB de VRAM y que aporta +0,66 puntos. Tercero, la optimización de preferencias Byte-SimPO sobre las 24 capas, con pares de preferencia construidos a partir de QA japonesas, contraste de contexto de Wikipedia y correferencia dura (intercambio de entidades dentro del mismo artículo), anclada con entropía cruzada de preentrenamiento a intensidad 0,85, que aporta el salto principal de +4,55 puntos.

El autor declara explícitamente que el modelo no es un base puro sino un modelo post-entrenado, y que la fase de preferencias se distingue de un SFT convencional porque optimiza el margen de log-verosimilitud por byte entre respuesta correcta y negativos duros, no solo la verosimilitud del token siguiente.

## Capacidades

- Generación de texto conversacional en japonés.
- Razonamiento de sentido común y resolución de preguntas de opción múltiple en japonés (JCommonsenseQA, XWinograd-JA).
- Comprensión de relaciones de correferencia y entidades en textos japoneses, reforzada mediante el entrenamiento con negativos de correferencia dura.
- Razonamiento matemático básico, a partir del corpus yamaTK/japanese-math-synthetic-108k incluido en el mid-training.
- Instrucciones conversacionales en japonés, gracias a los corpus SFT (magpie-sft-v1.0, dolly-15k-ja, alpaca japonés).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo thinking o etiquetas think: no disponible.
- Capacidades multilingües: limitadas al japonés; no se declara soporte de otros idiomas.

## Casos de uso

- Evaluación de sentido común en japonés: el modelo sirve como referencia ligera para medir el rendimiento en JCommonsenseQA y XWinograd-JA con flexeval, útil para investigadores que comparan técnicas de post-entrenamiento de bajo coste.
- Generación de respuestas conversacionales en japonés: adecuado para prototipos de chat en japonés donde el presupuesto de cómputo es de una sola GPU de gama media, gracias a sus 0,5B parámetros y pesos safetensors de 2,1 GB.
- Clasificación y resolución de preguntas de opción múltiple: se puede usar como cabecera de scoring para tareas de selección múltiple en japonés, dado que el autor reporta métricas directas en ese formato.
- Investigación sobre optimización sin retropropagación: el modelo es un caso de estudio reproducible de calibración de cabeza mediante gradiente natural de segundo orden en una GTX 1080, útil para quienes investigan alternativas al backprop.
- Filtrado y anotación de corpus japoneses: puede puntuar pares de frases o detectar inconsistencias de entidades en textos japoneses, aprovechando el entrenamiento con negativos de correferencia.
- Educación y demostración de pipeline completo: sirve para ilustrar un flujo de preentrenamiento, mid-training y post-entrenamiento con preferencias sobre hardware de consumo, con métricas documentadas en cada etapa.
- Experimentos de ajuste fino ligero: al ser Apache 2.0 y de tamaño reducido, se puede reentrenar o adaptar en una única GPU para dominios japoneses específicos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), evaluados con flexeval en modo 0-shot:

| Modelo | Tipo | XWinograd-JA byte_norm (raw) | JCommonsenseQA byte_norm (raw) | Macro byte_norm |
|---|---|---:|---:|---:|
| ZUIHO-0.5B-base-1.2B | Base | 52,03% (51,82%) | 43,88% (52,64%) | 47,96% |
| Qwen2.5-0.5B | Base | 53,81% (58,19%) | 45,67% (48,61%) | 49,74% |
| open-calm-small (0,16B) | Base | 52,66% | 48,35% | 50,50% |
| Qwen2.5-0.5B-Instruct | Instruct | 54,22% (57,77%) | 48,35% (50,31%) | 51,29% |
| ZUIHO_0.5B_1.2B_V2 | Post-entrenado | 52,76% (53,49%) | 52,64% (56,30%) | 52,70% |
| open-calm-medium (0,4B) | Base | 53,70% | 53,89% | 53,80% |
| sarashina2.2-0.5b | Base | 60,38% (63,09%) | 70,33% (75,07%) | 65,36% |

Progresión interna declarada por el autor: base 47,96% → mid-training 48,32% → calibración ZeroGrad 48,62% → Byte-SimPO 52,51% → integración de pesos 52,43% → versión final 52,70%.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,1 GB para los pesos (515M parámetros × 2 bytes) más overhead de activaciones y caché KV, en torno a 1,5-2,5 GB en total.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,6-1 GB para pesos; no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó y calibró en una GTX 1080 de 8 GB.
- Cabe en GPU de consumo: sí, en GTX 1080, RTX 2060, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF oficiales limita el despliegue en llama.cpp sin conversión manual.
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de las fases de calibración (12,8 minutos para ZeroGrad y 5,9 minutos para la integración de pesos), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro byte_norm (JCommonsenseQA + XWinograd-JA) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| ZUIHO_0.5B_1.2B_V2 | 0,5B | 1024 tokens | 52,70% | Apache 2.0 | Hugging Face, safetensors con custom_code |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K tokens (Qwen2.5) | 51,29% | Apache 2.0 | Hugging Face, amplio ecosistema |
| open-calm-medium | 0,4B | no disponible | 53,80% | no disponible | Hugging Face |
| sarashina2.2-0.5b | 0,5B | no disponible | 65,36% | no disponible | Hugging Face |

ZUIHO supera a Qwen2.5-0.5B-Instruct en la media de las dos tareas japonesas declaradas, pero queda por debajo de open-calm-medium y muy por debajo de sarashina2.2-0.5b, que está entrenado con más de 2,1 billones de tokens específicamente en japonés. La ventaja de ZUIHO es el coste de entrenamiento, no el rendimiento absoluto.

## Limitaciones y advertencias

- Modelo exclusivamente japonés: no se declara ni se espera un rendimiento aceptable en castellano u otros idiomas.
- Contexto corto: la longitud de secuencia de entrenamiento es de 1024 tokens, lo que limita tareas que requieran documentos largos.
- Riesgo de alucinación: al ser un modelo de 0,5B con solo 1,2 billones de tokens de preentrenamiento, la cobertura factual es limitada y la probabilidad de generar contenido inventado es alta.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; los corpus japoneses de web y Wikipedia pueden introducir sesgos de representación.
- Benchmarks no verificados: los resultados del model-index están marcados como `verified: false` y proceden del propio autor; las comparaciones con Qwen y open-calm usan la misma herramienta pero no han sido replicadas de forma independiente.
- Código personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- Sin cuantizaciones oficiales ni soporte documentado en motores de inferencia populares (vLLM, llama.cpp, Ollama), lo que complica el despliegue escalado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluación de seguridad hace recomendable una validación propia antes de producción.
- El propio autor clasifica el modelo como post-entrenado, no como base puro; no debe usarse como checkpoint base para preentrenamiento adicional sin tenerlo en cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayunabe/ZUIHO_0.5B_1.2B_V2
- Modelo base: https://huggingface.co/ayunabe/ZUIHO-0.5B-base-1.2B
- Dataset fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset wiki40b-ja: https://huggingface.co/datasets/range3/wiki40b-ja
- Dataset magpie-sft-v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset Japanese_wikipedia_conversation_100K: https://huggingface.co/datasets/shi3z/Japanese_wikipedia_conversation_100K
- Dataset databricks-dolly-15k-ja: https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
- Dataset japanese_alpaca_data: https://huggingface.co/datasets/fujiki/japanese_alpaca_data
- Dataset llm-japanese-dataset: https://huggingface.co/datasets/izumi-lab/llm-japanese-dataset
- Dataset japanese-math-synthetic-108k: https://huggingface.co/datasets/yamaTK/japanese-math-synthetic-108k
- Benchmark JGLUE: https://huggingface.co/datasets/llm-book/JGLUE
- Benchmark XWinograd: https://huggingface.co/datasets/Muennighoff/xwinograd
