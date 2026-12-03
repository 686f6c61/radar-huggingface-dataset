# clementine2021/bili-zh-en-qwen3-0.6b-GGUF

## Resumen

El repositorio `clementine2021/bili-zh-en-qwen3-0.6b-GGUF` agrupa dos modelos ligeros de traduccion chino-ingles (`zh -> en`) especializados en jerga de Bilibili: danmaku (comentarios flotantes sobre el video) y comentarios de la comunidad. El autor, clementine2021, ha destilado el modelo profesor `IndexTeam/Index-Translate-2B-GGUF` sobre un conjunto de 3.992 pares reales extraidos de videos de Bilibili (3.792 de entrenamiento y 200 de validacion, excluyendo los videos reservados para test). El objetivo es resolver un problema muy concreto: los traductores genericos fallan con expresiones culturales como "前方高能" o "爷青回", que requieren conocimiento del contexto de la plataforma.

El primer artefacto es un ajuste fino de `Qwen/Qwen3-0.6B` (596 millones de parametros) cuantizado en GGUF `Q4_K_M` (379 MiB), pensado para GPU, Vulkan, Metal o CUDA mediante `llama.cpp`, `node-llama-cpp` u Ollama. El segundo es un ajuste fino de `Helsinki-NLP/opus-mt-zh-en` exportado a ONNX con cuantizacion dinamica `q8` y decoder fusionado (152 MB), orientado a inferencia pura en CPU con `@huggingface/transformers` u ONNX Runtime. Ambos se entrenaron en modo no-thinking y con etiquetas compactas (`<|dm|>` para danmaku, `<|cm|>` para comentarios) para minimizar latencia.

La relevancia actual reside en su tamano minimo (por debajo de 400 MB y 152 MB), su capacidad de ejecutarse en hardware modesto y su enfoque en un dominio muy especifico donde los modelos multilingues grandes rinden peor por falta de vocabulario cultural. El modelo Qwen3 destaca por mejor reconocimiento de marcas y jerga; el ONNX destaca por velocidad en CPU y ausencia de fugas de caracteres CJK en la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) y Transformer encoder-decoder Seq2Seq (opus-mt-zh-en) |
| Parametros totales | 596.049.920 (variante Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens configurados en el ejemplo de uso con `node-llama-cpp`; contexto nativo de Qwen3-0.6B no disponible en la informacion |
| Tipos de cuantizacion | GGUF `Q4_K_M` (variante Qwen3); ONNX `q8` dinamico con decoder fusionado (variante opus-mt) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 (GGUF Qwen3); CC BY 4.0 (ONNX opus-mt) |
| Formato de pesos | safetensors (base), GGUF, ONNX |

## Arquitectura y entrenamiento

La variante principal es un ajuste fino supervisado de `Qwen/Qwen3-0.6B`, un transformer decoder-only de 596 millones de parametros. El entrenamiento se realizo en modo no-thinking, forzando un prefijo de asistente vacio con etiquetas think, y utiliza etiquetas compactas de tarea: `<|dm|>` para danmaku, `<|cm|>` para comentarios y `Translate to English only: {span}` como fallback para terminos aislados. El conjunto de datos consta de 3.992 pares chino-ingles reales de Bilibili, divididos en 3.792 de entrenamiento y 200 de validacion, con videos de test reservados (por ejemplo, `BV1byyrz8EL5`) para evitar contaminacion. La supervision proviene de destilacion del modelo profesor `IndexTeam/Index-Translate-2B-GGUF`, no de traducciones humanas directas.

La segunda variante parte de `Helsinki-NLP/opus-mt-zh-en`, un modelo Seq2Seq clasico encoder-decoder, ajustado sobre el mismo corpus y exportado a ONNX con cuantizacion dinamica `q8` y decoder fusionado. Esta variante prioriza velocidad en CPU (141,3 ms por item) y garantiza cero fugas de caracteres CJK en la salida, a costa de peor manejo de jerga cultural y nombres de modelos de hardware. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO; el proceso descrito es destilacion supervisada.

## Capacidades

- Traduccion chino-ingles de danmaku y comentarios de Bilibili con etiquetas de tarea dedicadas (`<|dm|>` y `<|cm|>`).
- Reconocimiento de jerga cultural y marcas de la comunidad (por ejemplo, "前方高能" -> "High-energy ahead", "爷青回" -> "Back to my youth").
- Traduccion de terminos aislados mediante el prefijo `Translate to English only:`.
- Inferencia en modo no-thinking, sin generacion de cadenas de razonamiento, para reducir latencia.
- Ejecucion en GPU, Vulkan, Metal y CUDA mediante `llama.cpp` y `node-llama-cpp` (variante GGUF).
- Ejecucion en CPU pura mediante ONNX Runtime y `@huggingface/transformers` (variante ONNX).
- Integracion en pipelines de Node.js con `node-llama-cpp` y `QwenChatWrapper` configurado con `thoughts: 'discourage'`.
- Soporte de decodificacion con `temperature: 0`, `maxTokens: 64` y `repeatPenalty` de 1,18 para traducciones deterministas.

## Casos de uso

- Traduccion en tiempo real de danmaku de Bilibili: el modelo procesa cada comentario flotante con la etiqueta `<|dm|>` y devuelve una traduccion en ingles con una latencia de 90,2 ms por item en GPU Vulkan, adecuada para superponer subtitulos mientras el video se reproduce.
- Moderacion y analisis de comentarios multilingues: la etiqueta `<|cm|>` permite traducir comentarios de la comunidad a ingles para que equipos internacionales revisen toxicidad, tendencias o feedback sin conocer chino.
- Extension de navegador o plugin de accesibilidad: la variante ONNX de 152 MB se puede empaquetar en una extension que traduzca danmaku en el cliente sin enviar datos a un servidor, con 141,3 ms por item en CPU y cero fugas de CJK.
- Pipeline de subtitulado para creadores que publican en ambas comunidades: el modelo traduce comentarios y descripciones de videos de Bilibili a ingles para reutilizarlos en YouTube, con reconocimiento especifico de marcas y jerga.
- Investigacion en traduccion de dominio especifico: el corpus de 3.992 pares y la comparacion con el profesor de 2B permiten estudiar la degradacion de calidad al reducir el tamano del modelo en un dominio cultural concreto.
- Despliegue en dispositivos de borde: la variante GGUF `Q4_K_M` de 379 MiB cabe en GPUs integradas, dispositivos con Vulkan o portatiles modestos, lo que permite traduccion local sin conexion para usuarios de Bilibili en el extranjero.
- Generacion de datasets paralelos: el modelo puede pre-anotar pares chino-ingles de danmaku para entrenar modelos mayores, usando la etiqueta de tarea correspondiente y temperatura cero para maximizar consistencia.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el video no visto `BV1byyrz8EL5`:

| Variante | Tamano | Dispositivo y throughput | Fugas CJK brutas | Fugas con reparacion de terminos | Eval loss |
|---|---|---|---|---|---|
| `Qwen/Qwen3-0.6B` base `Q4_K_M` | 462 MB | GPU Vulkan 79,1 ms/item (100 items) | 4 / 100 | no disponible | no disponible |
| `bili-zh-en-qwen3-0.6b-Q4_K_M.gguf` | 379 MB | GPU Vulkan 90,2 ms/item (130 items pipeline completo); CPU 464,0 ms/item | 6 / 100 | 0 / 130 | 1,2329 |
| `opus-mt-zh-en-bili-onnx` (`q8`) | 152 MB | CPU 141,3 ms/item (100 items) | 0 / 100 | no disponible | 2,3620 |
| `Index-Translate-2B.Q4_K_M` (profesor) | 1,3 GB | GPU Vulkan ~142 ms/item (130 items) | no disponible | 0 / 130 | no disponible |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante GGUF `Q4_K_M`: aproximadamente 379 MiB de pesos mas overhead de contexto; con contexto de 512 tokens el consumo total ronda los 500-700 MB.
- VRAM estimada para la variante ONNX `q8`: 152 MB en disco; en CPU no requiere VRAM.
- GPU recomendadas: cualquier GPU con soporte Vulkan, Metal o CUDA; el autor reporta 90,2 ms/item en GPU Vulkan. No se especifica modelo de GPU concreto.
- Cabe en GPUs de consumo: si, la variante GGUF de 379 MiB entra en cualquier GPU integrada o dedicada con al menos 1 GB de memoria libre; la variante ONNX funciona sin GPU.
- Opciones de despliegue: `llama.cpp`, `node-llama-cpp`, Ollama (variante GGUF); `@huggingface/transformers` y ONNX Runtime (variante ONNX).
- Latencia y throughput: 90,2 ms/item en GPU Vulkan (Qwen3 GGUF), 464,0 ms/item en CPU (Qwen3 GGUF), 141,3 ms/item en CPU (opus-mt ONNX). El profesor de 2B tarda aproximadamente 142 ms/item en GPU Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| `bili-zh-en-qwen3-0.6b` (este) | 596 M | 512 configurados | GGUF Q4_K_M | Apache 2.0 | Traduccion zh-en de Bilibili |
| `opus-mt-zh-en-bili-onnx` (este) | no disponible | no disponible | ONNX q8 | CC BY 4.0 | Traduccion zh-en de Bilibili en CPU |
| `IndexTeam/Index-Translate-2B-GGUF` (profesor) | 2B (aproximado) | no disponible | GGUF Q4_K_M | no disponible | Traduccion zh-en general |
| `Helsinki-NLP/opus-mt-zh-en` (base) | no disponible | no disponible | safetensors | CC BY 4.0 | Traduccion zh-en generica |
| `Qwen/Qwen3-0.6B` (base) | 596 M | no disponible | safetensors | Apache 2.0 | Modelo generalista multilingue |

La ventaja de este modelo frente al profesor de 2B es el tamano (379 MB frente a 1,3 GB) y la velocidad en GPU (90,2 ms frente a ~142 ms por item), con cero fugas de CJK tras la reparacion de terminos. Frente al opus-mt base, mejora el reconocimiento de jerga cultural pero es mas lento en CPU.

## Limitaciones y advertencias

- A 0,6B en Q4_K_M, algunas frases idiomaticas culturales quedan por detras del profesor de 2B: "泪目了家人们" se traduce como "LMAO, family!" y "真香警告" como "True Love Warning".
- La variante ONNX mantiene las debilidades clasicas de los modelos Seq2Seq en jerga de Bilibili y nombres de modelos de hardware: "华为pura80pro" se traduce como "Hua's uraa80pro is here to challenge".
- El modelo solo cubre chino e ingles; no soporta otros idiomas.
- El entrenamiento se basa en destilacion de un profesor, no en traducciones humanas verificadas, por lo que puede heredar sesgos y errores del profesor.
- El corpus es pequeno (3.992 pares) y especifico de Bilibili; el rendimiento fuera de ese dominio no esta evaluado.
- La licencia Apache 2.0 aplica a la variante GGUF; la variante ONNX queda bajo CC BY 4.0, que exige atribucion.
- Riesgo de alucinacion en terminos aislados o fuera de vocabulario, especialmente en la variante ONNX.
- El contexto configurado en el ejemplo es de 512 tokens, insuficiente para traduccion de documentos largos.
- No se han publicado evaluaciones con metricas estandar de traduccion (BLEU, COMET, chrF) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/clementine2021/bili-zh-en-qwen3-0.6b-GGUF
- Modelo base Qwen3: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base opus-mt: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- Modelo profesor: https://huggingface.co/IndexTeam/Index-Translate-2B-GGUF
- Video de evaluacion: https://www.bilibili.com/video/BV1byyrz8EL5
