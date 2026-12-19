# JoemamaAI/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors

## Resumen

Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors es una variante del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario JoemamaAI bajo el nombre de proyecto Genesis. Se trata de un modelo de lenguaje causal con codificador de vision, de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, mas 20.000 millones de parametros de embedding n-gram y 2.000 millones de MTP (Multi-Token Prediction). El modelo base es Qwen/Qwen4-35B-A3B y esta variante aplica un post-procesado numerico propietario denominado Genesis.

El problema que aborda esta variante es la inestabilidad numerica de los pesos en modelos MoE: bloques de ceros no dispersos, desajustes de escala entre capas, deriva de medias y espectros de pesos distorsionados que degradan la inferencia y hacen que el modelo ignore las instrucciones del system prompt. Genesis afirma corregir estos problemas mediante cirugia numerica sobre los bytes del fichero, sin reentrenamiento, en una base tensorial "normalized-sylvester-walsh-hadamard" y con un presupuesto de cambio del 1% de la norma de Frobenius. La relevancia actual radica en su contexto nativo de 1.048.576 tokens, su modo de razonamiento configurable y su pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; MoE hibrido con Gated DeltaNet (atencion lineal) y Qwen Sparse Attention |
| Parametros totales | 35B (LM) + 20B embedding n-gram + 2B MTP; metadatos del Hub: 56.823.261.843 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | BF16 (variante publicada); el autor menciona compatibilidad con GGUF en el algoritmo Genesis, sin cuantizaciones concretas publicadas |
| Idiomas soportados | en, zh, multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo sigue un layout hibrido de 40 capas con dimension oculta 2048: 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguidos de 1 x (Qwen Sparse Attention -> MoE). Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128), con un presupuesto de 512 bloques o 2048 tokens. El bloque MoE tiene 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512. Incorpora Gated Residual de 4 ramas con rango de cuello de botella 256, embedding de tokens de 248.320 (con padding), embedding n-gram de 10.000.000 (bigramas/trigramas en la capa 2), salida LM de 248.320 y una capa MTP entrenada con multiples pasos.

El modelo base paso por preentrenamiento y postentrenamiento, aunque la model card no detalla el numero de tokens ni la composicion del dataset ni si se uso RLHF o DPO. La innovacion especifica de esta variante es el algoritmo Genesis: un post-procesado numerico que restaura bloques corruptos, ajusta escalas y estabiliza el espectro de pesos tensoriales para que las operaciones matriciales entre tensores sean estables durante la inferencia. El autor afirma que no anade conocimiento nuevo al modelo, solo repara la "pureza y estabilidad de la senal" entre tensores, preservando el conocimiento aprendido dentro de un presupuesto estricto del 1% de la norma de Frobenius. La model card cita como referencia parcial el paper arXiv:2605.29843.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (niveles `xhigh`, `high`, `low`, `off`) y `preserve_thinking`; por defecto opera en `high` con preservacion activada.
- Procesamiento multimodal image-text-to-text gracias al codificador de vision integrado.
- Razonamiento multi-paso y tareas complejas en modo `xhigh`.
- Capacidades multilingues limitadas a ingles, chino y multilingue generico.
- Compatibilidad con runtimes de safetensors.
- El autor afirma que la variante Genesis mejora el seguimiento de instrucciones del system prompt al estabilizar las operaciones matriciales.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos en una sola pasada, evitando fragmentacion y perdida de contexto entre trozos.
- Procesamiento de imagenes con texto asociado: el pipeline image-text-to-text permite describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes combinadas con instrucciones largas.
- Razonamiento complejo por lotes: el nivel `reasoning_effort=xhigh` esta pensado para tareas donde prima la calidad, como analisis juridico, revision tecnica o resolucion de problemas matematicos, a costa de mayor latencia.
- Asistentes en tiempo real: con `reasoning_effort=low` u `off` el modelo responde con minimo razonamiento, adecuado para chat interactivo o autocompletado donde la latencia importa.
- Investigacion sobre estabilidad numerica en MoE: el modelo sirve como caso de estudio reproducible del algoritmo Genesis, permitiendo comparar el comportamiento del modelo base frente a la variante estabilizada.
- Despliegue en entornos multilingues ingles-chino: para aplicaciones de atencion al cliente o traduccion tecnica en esos dos idiomas, aprovechando el soporte nativo de en y zh.
- Generacion de codigo y documentacion tecnica: aunque no se documenta tool calling, el modelo puede usarse para explicar codigo, generar documentacion o revisar fragmentos largos de repositorios gracias al contexto de un millon de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 113,7 GB, por lo que la carga completa en BF16 requiere del orden de 114 GB de VRAM mas overhead de activaciones y KV cache; con 35B parametros activos el calculo por token es mucho menor que el de un modelo denso equivalente.
- GPU recomendadas: para BF16 completo, configuraciones multi-GPU como 2x H100 80GB o 4x A100 80GB; el modelo no cabe en una unica GPU consumer en BF16.
- GPU consumer: no cabe en BF16 en RTX 4090 (24 GB) ni en GPUs de 48 GB; requeriria cuantizacion a 4 bits o inferior, no publicada en esta variante.
- Opciones de despliegue: runtimes compatibles con safetensors; el autor menciona GGUF dentro del algoritmo Genesis, pero no se publican ficheros GGUF en esta ficha. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; con 3B parametros activos por token se espera un coste de computo por token bajo, pero la KV cache sobre 1M de contexto puede dominar el consumo de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Si (vision) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Si (vision) | apache-2.0 | Hugging Face oficial |
| Alternativas MoE de ~30-35B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo base Qwen/Qwen4-35B-A3B, del que esta variante hereda arquitectura, contexto y licencia; la diferencia es el post-procesado Genesis y la eliminacion de censura declarada en el nombre. No se dispone de datos de benchmarks que permitan comparar rendimiento frente a otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- El modelo es una modificacion no oficial de Qwen4-35B-A3B realizada por un autor individual; el proyecto Genesis no esta respaldado por el equipo de Qwen y no hay evaluacion independiente publicada.
- Las afirmaciones sobre mejora del seguimiento de instrucciones y estabilidad numerica provienen unicamente de la model card del autor, sin benchmarks que las respalden.
- La variante se declara "Uncensored", lo que implica que puede generar contenido que el modelo base rechazaria; esto supone un riesgo para despliegues en produccion sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no hay datos de evaluacion de fidelidad.
- El contexto de 1M tokens en BF16 exige infraestructura multi-GPU y una KV cache muy grande, lo que limita su uso practico en entornos economicos.
- No se documenta soporte de tool calling ni function calling, lo que restringe su uso en pipelines de agentes.
- La licencia apache-2.0 permite uso comercial, pero al ser una modificacion de pesos de un tercero conviene verificar la trazabilidad de la variante antes de usarla en produccion.
- El autor solicita donaciones en criptomonedas y ofrece contacto por correo y Telegram; no hay repositorio de codigo ni proceso de publicacion verificable.
- Los datos de cuantizacion disponibles son limitados: solo se publica BF16 en safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/JoemamaAI/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia: https://arxiv.org/pdf/2605.29843
- Discord del autor: https://discord.gg/SZ5vacTXYf
