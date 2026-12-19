# Jorrst/Gemma-4-12B-it-Abliterated-VocabTrimmed

## Resumen

Gemma-4-12B-it-Abliterated-VocabTrimmed es una variante modificada de Gemma 4 12B instruct, el modelo multimodal de Google, publicada por el usuario Jorrst. La ficha combina dos intervenciones sobre el checkpoint original: un proceso de "abliteration" heredado de AEON-7, que reduce los mecanismos de rechazo del modelo, y un recorte del vocabulario del tokenizador de 262.144 a 189.035 tokens para reducir el consumo de memoria asociado a la matriz de embeddings compartida.

El modelo mantiene la arquitectura transformer multimodal de Gemma 4 con un proyector ligero sin encoder para visión y audio, y se distribuye en tres formatos GGUF cuantizados (Q3_K_M, Q4_K_M y Q8_0), un proyector multimodal BF16 (`mmproj`) y los pesos maestros en safetensors BF16 divididos en 15 shards. Está pensado para ejecución local en GPUs de consumo mediante llama.cpp y LM Studio.

Su relevancia actual reside en la combinación de reducción de huella de memoria con capacidades multimodales y un modelo sin censura, orientado a desarrolladores que necesitan desplegar un modelo de 12B con visión en hardware limitado y con control total sobre las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (`gemma4_unified`), con proyector sin encoder para visión y audio |
| Parametros totales | 12B (según denominación del modelo base); recuento exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q8_0 (GGUF); BF16 (safetensors) |
| Idiomas soportados | Inglés (en), indonesio (id), chino (zh), malayo (ms); otros idiomas latinos parcialmente por retención de Latin Extended |
| Licencia | Gemma |
| Formato de pesos | GGUF (llama.cpp), safetensors BF16 (15 shards), mmproj GGUF BF16 |
| Vocabulario | 189.035 tokens (recortado desde 262.144) |
| Tamaño del repo | 48,9 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` y pasa por el checkpoint abliterado de AEON-7 (`Gemma-4-12B-it-AEON-Abliterated-K4-BF16`), que aplica una biproyección multidireccional con K=4 en BF16 para reducir los comportamientos de rechazo. Sobre esa base, Jorrst aplica un recorte del vocabulario: elimina 73.109 tokens correspondientes a escrituras no latinas (hangul, kana, cirílico, árabe, devanagari, tailandés, lao, tibetano, birmano, hebreo, georgiano, jemer y mongol), conservando Latin Basic y Extended, CJK Unified Ideographs, griego, símbolos matemáticos y técnicos, slots `<unused*>` y todos los tokens especiales y de control multimodal. Los tokens de byte-fallback `<0x00>`–`<0xFF>` permanecen intactos para evitar fallos del tokenizador.

El recorte afecta únicamente a la matriz de embeddings compartida (`model.language_model.embed_tokens.weight`, `[262144, 3840]` en BF16), eliminando unos 280,7M de parámetros (~561,5 MB en BF16), sin tocar las capas transformer ni las proyecciones multimodales. No se incluye MTP (Multi-Token Prediction): Gemma 4 12B lo distribuye por separado (`google/gemma-4-12B-it-assistant`) y está atado al vocabulario original de 262.144 tokens, por lo que este build ejecuta decodificación plana sin drafter especulativo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Gemma 4.
- Procesamiento multimodal de imagen y audio mediante el proyector `mmproj` sin encoder (pipeline `image-text-to-text`).
- Razonamiento y matemáticas heredados del modelo instruct base.
- Generación de código y soporte de tool calling / function calling (capacidades del modelo base Gemma 4 instruct; no verificadas específicamente en este build).
- Capacidades multilingües limitadas a inglés, indonesio, chino y malayo, más idiomas de escritura latina por retención de Latin Extended.
- Comportamiento "uncensored" por efecto de la abliteración: menor tasa de rechazos ante peticiones sensibles.
- Ejecución local en llama.cpp, LM Studio y `transformers` (`Gemma4UnifiedForConditionalGeneration`).

## Casos de uso

- **Asistentes locales sin filtros editoriales**: la abliteración reduce los rechazos, lo que permite desplegar un asistente conversacional que responda a consultas técnicas o creativas sin bloqueos innecesarios, útil en entornos de investigación controlados.
- **Análisis de imágenes en hardware de consumo**: con el `mmproj` BF16 (175 MB) y el GGUF Q4_K_M (7,15 GB), el modelo puede procesar imágenes en GPUs de 8 GB o más, permitiendo tareas de descripción, OCR ligero o moderación visual en local.
- **Procesamiento de audio local**: el proyector sin encoder cubre también audio, habilitando transcripción o análisis de clips sin depender de servicios en la nube.
- **Fine-tuning y cuantizaciones personalizadas**: los safetensors BF16 en 15 shards (23,36 GB) sirven como base para ajuste fino o para generar nuevas cuantizaciones con llama.cpp.
- **Despliegue en edge con Q3_K_M**: los 5,85 GB del Q3_K_M permiten ejecutar el modelo en GPUs de 6 GB con KV cache cuantizada (`q8_0`) y Flash Attention activado.
- **Atención al cliente multilingüe en mercados asiáticos**: el soporte de chino, indonesio y malayo junto con inglés lo hace apto para despliegues en el sudeste asiático, siempre que se acepte la ausencia de otras escrituras.
- **Pipelines de agentes con tool calling**: integrable en servidores `llama-server` con plantilla de chat para orquestación de herramientas en flujos multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada (inferencia, solo pesos)**:
  - Q3_K_M: 5,85 GB (recomendado para GPU de 6 GB con KV cache cuantizada).
  - Q4_K_M: 7,15 GB (recomendado para GPU de 8 GB o más).
  - Q8_0: 12,37 GB (recomendado para GPU de 16 GB o más).
  - BF16 safetensors: ~23,36 GB (requiere 24 GB o más).
  - `mmproj` BF16: 175,1 MB adicionales.
- **GPU recomendadas**: RTX 3060 6 GB (Q3_K_M), RTX 4060/4070 8-12 GB (Q4_K_M), RTX 4080/4090 16-24 GB (Q8_0 o BF16), A100/H100 para BF16 con margen amplio.
- **Cabe en consumer GPU**: sí, desde 6 GB con Q3_K_M.
- **Opciones de despliegue**: llama.cpp (`llama-server`), LM Studio, `transformers` con `Gemma4UnifiedForConditionalGeneration`. No se mencionan vLLM, Ollama ni TGI en la información proporcionada.
- **Latencia y throughput**: no disponibles. El ejemplo de llama.cpp usa `-ngl 99 -c 8192 -fa on --cache-type-k q8_0 --cache-type-v q8_0` como configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it-Abliterated-VocabTrimmed (este) | 12B | No disponible | Imagen y audio | Gemma | GGUF + safetensors BF16 |
| google/gemma-4-12B-it | 12B | No disponible | Imagen y audio | Gemma | Safetensors oficial |
| AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16 | 12B | No disponible | Imagen y audio | Gemma | Safetensors BF16 |
| google/gemma-4-12B-it-assistant (MTP) | No disponible | No disponible | No disponible | Gemma | Safetensors |

La diferencia principal frente al modelo base es el vocabulario recortado (189.035 vs 262.144 tokens), que reduce ~561 MB en BF16, y la abliteración, que elimina los rechazos. Frente al checkpoint de AEON-7, este build añade las cuantizaciones GGUF y el `mmproj` listo para llama.cpp.

## Limitaciones y advertencias

- **Idiomas recortados**: no se recomienda generar en hangul, kana, cirílico, árabe, devanagari, tailandés, lao, tibetano, birmano, hebreo, georgiano, jemer ni mongol; los byte-fallback evitan fallos pero la calidad será degradada.
- **Sin MTP**: no hay decodificación especulativa disponible porque el drafter de Gemma 4 está atado al vocabulario original.
- **Abliteration**: reduce los rechazos, lo que implica mayor riesgo de generar contenido sensible o inapropiado; requiere filtros externos en producción.
- **Riesgo de alucinación**: no se han publicado evaluaciones específicas de este build; el recorte de vocabulario podría afectar ligeramente a la perplejidad en idiomas no latinos.
- **Licencia Gemma**: restricciones de uso comercial según los términos de Google; revisar la política de uso aceptable antes de desplegar.
- **Contexto**: no se especifica la longitud máxima de contexto soportada; el ejemplo usa 8192 tokens.
- **Recuento de parámetros**: el dato de 12B proviene de la denominación del modelo, no de un recuento verificado.
- **Repo de 48,9 GB**: incluye todos los formatos; descargar solo los ficheros necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/Jorrst/Gemma-4-12B-it-Abliterated-VocabTrimmed
- Modelo base abliterado: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
