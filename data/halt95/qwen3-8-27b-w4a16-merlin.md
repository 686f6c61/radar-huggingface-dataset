# halt95/Qwen3.8-27B-W4A16-Merlin

## Resumen

Qwen3.8-27B-W4A16-Merlin es una cuantización de 4 bits del modelo denso Qwen3.8-27B de Qwen, publicada por el usuario halt95 y pensada para ejecutar el modelo completo con su ventana de contexto nativa de 262.144 tokens en una, dos o cuatro GPU de 24 GB. Reduce el peso de 52 GiB a unos 16 GiB: las proyecciones de atención, Gated DeltaNet y feed-forward están en AWQ INT4 asimétrico con grupo 128, mientras que `lm_head` y la cabeza de borrador MTP están en INT4, y la torre de visión, los embeddings y las normas permanecen en BF16.

El checkpoint no funciona con vLLM estándar: requiere el motor Merlin, un fork de vLLM 0.33.0 afinado para tarjetas NVIDIA Ampere y Ada que mantiene los embeddings en RAM del host y el pool KV en VRAM (FP8 E4M3 con escalas estáticas por capa). Las mediciones publicadas se hicieron sobre RTX 3090, con cifras de 267 tok/s de decodificación a 262K de contexto y 3.023 tok/s de prefill sobre un prompt de 100K.

Es relevante porque demuestra que un modelo multimodal de 27B con contexto muy largo puede desplegarse en hardware de consumo profesional (24 GB por tarjeta) sin renunciar a la ventana completa, algo que el checkpoint original en BF16 no permite. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido con atención con puertas (16 capas) y Gated DeltaNet (48 capas), 64 capas en total; torre de visión; cabeza MTP para decodificación especulativa |
| Parametros totales | 27.356.728.560 (~27,36B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | AWQ INT4 asimétrico grupo 128 (atención, Gated DeltaNet, feed-forward); INT4 GPTQ asimétrico grupo 128 (`lm_head` y cabeza MTP); BF16 (torre de visión, embeddings, normas, `in_proj_a`/`in_proj_b`, conv); KV cache FP8 E4M3 con escalas estáticas |
| Idiomas soportados | Inglés (según la model card; el modelo base Qwen3.8-27B puede tener capacidades multilingües adicionales no documentadas aquí) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors; requiere motor Merlin, fork de vLLM 0.33.0) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida: 16 capas de atención con puertas y 48 capas de Gated DeltaNet, un mecanismo de atención lineal recurrente que reduce el coste computacional en secuencias largas. Esta cuantización preserva esa estructura: las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de las capas DeltaNet y todas las proyecciones feed-forward se cuantizan a AWQ INT4, mientras que `in_proj_a`, `in_proj_b`, convoluciones y normas quedan en BF16 por sensibilidad numérica. La torre de visión y los embeddings también permanecen en BF16.

La innovación principal del checkpoint es la integración de la cabeza MTP (multi-token prediction) cuantizada a INT4 y calibrada con GPTQ sobre las entradas del borrador, lo que habilita decodificación especulativa dentro del motor Merlin. El KV cache se almacena en FP8 E4M3 con escalas estáticas por capa calibradas (`kv_scales.safetensors`), lo que permite mantener sesiones de 262K en VRAM. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) y esfuerzo configurable (por defecto, medio).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con torre de visión en BF16.
- Procesamiento de vídeo según los procesadores incluidos en el repositorio.
- Contexto largo de hasta 262.144 tokens, con soporte medido de siete sesiones simultáneas de 262K en cuatro GPU de 24 GB.
- Decodificación especulativa mediante cabeza MTP cuantizada, que acelera la generación.
- Conversación multi-turno con plantilla de chat de Qwen (Merlin sirve por defecto la plantilla corregida de Froggeric v22.5).
- No se documenta explícitamente soporte de tool calling ni de agentes multi-paso en la información disponible, aunque el escenario de ocho agentes concurrentes medido sugiere uso en cargas agénticas.

## Casos de uso

- Asistentes con contexto muy largo: el modelo puede mantener conversaciones o documentos de hasta 262K tokens en una sola GPU de 24 GB, útil para análisis de contratos, expedientes o bases de código completas sin truncar.
- Procesamiento de documentos escaneados con visión: al conservar la torre visual en BF16, puede extraer información de imágenes y PDFs renderizados manteniendo calidad en la percepción.
- Despliegue en estaciones de trabajo con RTX 3090 o 4090: permite servir un modelo de 27B multimodal en hardware de consumo profesional, con perfiles del motor para Ampere y Ada.
- Servicio multiagente concurrente: las mediciones de ocho conversaciones de 16K con seguimientos simultáneos (1.012 tok/s agregados en cuatro tarjetas) lo hacen adecuado para orquestadores de agentes.
- Generación de código y análisis de repositorios: el contexto de 262K permite cargar árboles de proyecto completos; conviene verificar el soporte de tool calling antes de integrarlo en pipelines de CI/CD.
- Investigación en eficiencia de inferencia: sirve como banco de pruebas para decodificación especulativa con MTP, KV cache FP8 y cuantización W4A16 sobre arquitecturas híbridas.
- Prefill masivo de prompts: con 3.023 tok/s de prefill en un prompt de 100K, es viable para tareas de resumen o clasificación sobre entradas muy extensas.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor (Merlin 3.0.2.2 sobre 4× RTX 3090 sin NVLink a 220W, P2P activado, bench card de 2026-11-21, trasladados sin cambios a 3.0.2.3):

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion | 267 tok/s (rango 266,7–277,6) | 1 stream, thinking medio, 261.888 tokens de prompt + 128 de salida, mediana de 3 envíos |
| Prefill | 3.023 tok/s | Prompt frío de 101.845 tokens |
| Agentes concurrentes | 1.012 tok/s agregados | 8 conversaciones de 16K + 8 seguimientos simultáneos de 512 tokens, thinking activo |
| Pool KV | 2.012.105 tokens en VRAM | 4 GPU, FP8 |
| Sesiones de 262K simultáneas | 7 | 4 GPU (ejecución 3.0.0) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GiB de pesos; el pool KV en FP8 ocupa el resto de la VRAM disponible. Cabe en una GPU de 24 GB con contexto reducido y escala a cuatro GPU para el contexto completo.
- GPU recomendadas: RTX 3090 (medido), RTX 4090, tarjetas de estación de trabajo de 48 GB, A100 y CMP 170HX (perfiles del motor). Los perfiles para Ada están en pruebas o sin validar según la model card.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB; el contexto máximo práctico depende del número de tarjetas.
- Despliegue: exclusivamente mediante el motor Merlin (fork de vLLM 0.33.0); no es compatible con vLLM estándar, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: 267 tok/s de decodificación a 262K y 3.023 tok/s de prefill en cuatro RTX 3090; las cifras para una y dos tarjetas son las de la bench card 3.0.2.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-W4A16-Merlin (este) | 27,36B | 262.144 | W4A16 + KV FP8 | Apache 2.0 | Hugging Face, requiere motor Merlin |
| Qwen/Qwen3.8-27B (base) | 27,36B | 262.144 | BF16 (~52 GiB) | Apache 2.0 | Hugging Face, vLLM estándar |
| philbert440/Qwen3.8-27B-W4A16-AWQ | 27,36B | no disponible | AWQ INT4 | Apache 2.0 (presumiblemente) | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor Merlin: el checkpoint no carga en vLLM estándar ni en otras herramientas habituales, lo que limita la portabilidad y añade riesgo de mantenimiento.
- Compatibilidad de hardware restringida: los perfiles están validados para Ampere (RTX 3090); los de Ada están en pruebas o sin validar, y no se documenta soporte para Hopper.
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación inherente a los modelos generativos; la cuantización INT4 puede degradar la precisión en tareas sensibles respecto al BF16 original.
- La cuantización W4A16 y el KV cache FP8 introducen pérdida numérica; conviene validar en el dominio de aplicación antes de producción.
- Las cifras de agentes concurrentes se tomaron en una ventana de solapamiento inferior a 5 s y el propio autor recomienda leerlas con cautela.
- Sesgos: no documentados en la información disponible; heredables del modelo base Qwen3.8-27B.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de las dependencias del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Qwen3.8-27B-W4A16-Merlin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card 2026-11-21: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.3/models/qwen38-27b/benchmarks/2026-11-21/BENCH-CARD.md
- Bench card 3.0.2.1 (2026-11-12): https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.3/models/qwen38-27b/benchmarks/2026-11-12/BENCH-CARD.md
- Checkpoint AWQ de referencia: https://huggingface.co/philbert440/Qwen3.8-27B-W4A16-AWQ
- Plantillas de chat corregidas de Qwen: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Discord del proyecto: https://discord.gg/jVDYAwdGzt
- Apoyo al autor: https://ko-fi.com/halt95
