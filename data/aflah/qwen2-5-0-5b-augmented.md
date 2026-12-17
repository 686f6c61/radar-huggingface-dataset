# aflah/qwen2.5-0.5b-augmented

## Resumen

`qwen2.5-0.5b-augmented` es un ajuste fino supervisado (SFT) de parámetros completos en BF16 sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, desarrollado por el usuario aflah. El objetivo declarado es reforzar el comportamiento de llamada a herramientas (*tool calling*) y, en particular, la gestión de respuestas erróneas de herramientas (*tool deference*), un caso habitualmente descuidado en modelos pequeños.

El entrenamiento se realizó sobre un subconjunto de 10.000 ejemplos del dataset `allenai/Dolci-Instruct-SFT-Tool-Use`, ampliado con 1.608 ejemplos sintéticos de respuestas incorrectas de herramientas. Se trata de un modelo de 494 millones de parámetros con arquitectura Qwen2, pensado para entornos con recursos muy limitados (edge, CPU o GPU de gama baja) donde se necesita un asistente conversacional con soporte de function calling.

Su relevancia radica en que los modelos de 0,5B suelen degradarse cuando una herramienta devuelve un error o un resultado inesperado; este ajuste busca que el modelo detecte el fallo, lo comunique o reintente en lugar de alucinar una respuesta. El repositorio pesa 1,0 GB e incluye checkpoint consolidado, tokenizador y plantilla de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó secuencias de 4.096 tokens) |
| Tipos de cuantización | bf16 nativo; cuantizaciones GGUF/AWQ/GPTQ no publicadas por el autor |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen2.5, multilingüe) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1,0 GB, incluye tokenizador y chat template) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Qwen2 del base: transformer decoder-only denso con atención causal, RoPE y normalización RMSNorm, en una variante de 0,5B parámetros (24 capas, dimensión oculta 896, 14 cabezas de atención y 2 cabezas KV, según la configuración estándar de Qwen2.5-0.5B). No se introduce ningún cambio estructural respecto al base.

El ajuste fue de parámetros completos en BF16 durante una época, con longitud de secuencia 4.096, tamaño de lote efectivo 16, tasa de aprendizaje 1e-5, sin *sequence packing* y con FlashAttention 2. Los datos provienen del subconjunto de 10.000 ejemplos de `allenai/Dolci-Instruct-SFT-Tool-Use`, al que se añadieron 1.608 aumentaciones de respuestas erróneas de herramientas. No se documenta uso de RLHF, DPO ni preferencia explícita; es SFT puro. La innovación principal es, por tanto, la composición del dataset: el énfasis en trayectorias donde la herramienta falla y el modelo debe reaccionar correctamente.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat (plantilla incluida en el repo).
- Llamada a herramientas / *function calling*, con énfasis específico en la recuperación ante respuestas erróneas de herramientas.
- Razonamiento de varios pasos dentro de flujos de agente, limitado por el tamaño del modelo.
- Capacidad multilingüe heredada del base Qwen2.5 (el autor no lista idiomas).
- Compatible con `text-generation-inference` y *endpoints* de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Agentes de automatización de tareas ligeras: el ajuste en *tool deference* permite que el modelo detecte cuando una API devuelve un error y proponga un reintento o pida confirmación al usuario, en lugar de inventar el resultado.
- Asistentes de atención al cliente con integración de backend: el modelo puede encadenar consultas a herramientas (estado de pedido, stock) y manejar respuestas vacías o malformadas de forma controlada.
- Enrutado de consultas (*query routing*) en pipelines RAG: el modelo decide qué herramienta invocar y, si la búsqueda no devuelve resultados, comunica la ausencia en vez de alucinar.
- Prototipado rápido de agentes en portátil o Raspberry Pi: con 494M parámetros y BF16, el modelo cabe en menos de 1 GB de VRAM y puede ejecutarse en CPU con llama.cpp.
- Evaluación de estrategias de SFT en investigación: el repo documenta hiperparámetros y composición del dataset, lo que lo hace útil como baseline reproducible de tool calling en modelos pequeños.
- Sistemas de *fallback* o clasificación de intenciones en entornos con latencia estricta: el bajo coste de inferencia permite ejecutarlo en paralelo a un modelo mayor como filtro previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,0 GB de pesos más caché KV; entre 1,5 y 2,5 GB en función de la longitud de contexto.
- VRAM estimada en cuantización 4 bits (GGUF Q4_K_M, no publicada por el autor pero generable con llama.cpp): en torno a 0,4-0,6 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más (RTX 3050, RTX 4060, T4, L4); también A100/H100 para despliegues con muchas peticiones concurrentes.
- Cabe en GPU de consumo y en CPU: es un modelo de gama *edge*.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag `endpoints_compatible`), vLLM, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen2.5-0.5b-augmented | 494M | no disponible | SFT en tool calling con énfasis en errores de herramienta | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (según model card del base) | Instrucción generalista | Apache 2.0 (según el base) | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según model card del base) | Instrucción generalista | Apache 2.0 (según el base) | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Instrucción generalista con tool calling | Llama 3.2 Community License | Hugging Face |

La ventaja diferencial frente al base es el ajuste específico en *tool deference*; la contrapartida es que el autor no publica evaluaciones que cuantifiquen la mejora ni la licencia resultante del ajuste.

## Limitaciones y advertencias

- Capacidad de razonamiento limitada por el tamaño (494M parámetros): esperable degradación en matemáticas, código complejo y cadenas largas de razonamiento.
- Riesgo de alucinación en tool calling cuando la herramienta devuelve formatos no vistos durante el entrenamiento, pese al ajuste específico.
- La licencia del modelo ajustado no está declarada; conviene verificar la del base (Apache 2.0 en Qwen2.5) antes de uso comercial.
- No se documentan idiomas soportados ni evaluación multilingüe del ajuste.
- La longitud de contexto efectiva del ajuste no se especifica; el entrenamiento usó secuencias de 4.096, por lo que contextos mayores pueden degradarse aunque el base soporte más.
- No hay benchmarks publicados ni comparación cuantitativa con el base; la mejora en tool deference es una afirmación del autor no verificada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no existe validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen2.5-0.5b-augmented
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-Tool-Use
