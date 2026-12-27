# arbicity/Qwen4-35B-A3B-arbi-4.15bpw

## Resumen

Qwen4-35B-A3B-arbi-4.15bpw es una cuantización de alta fidelidad del modelo Qwen4-35B-A3B, un modelo MoE (mixture of experts) de la familia Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen. La versión publicada por arbicity aplica cuantización 2D en formato trellis con un codebook entrenado por Lloyd (`w20lloyd-tb`), un tamaño de bloque Hadamard de 128 y asignación de tasas por capa guiada por la matriz Hessiana, alcanzando una precisión efectiva de 4,1656 bits por peso sobre 34.130 millones de parámetros cuantizados.

El objetivo de esta variante es hacer viable el servicio de contexto largo y multiusuario en una única GPU de estación de trabajo de 24 GB, algo que los GGUF de 4 bits (`UD-Q4_K_XL`, 28,64 GiB) no permiten. La model card reporta 20,96 GiB de VRAM, unos 7,68 GiB menos que ese GGUF, y una fidelidad frente al profesor BF16 superior a EXL3 4,17 bpw y a los GGUF de 24 GB en divergencia KL, TVD y acuerdo Top-1. El checkpoint completo, de 63,2 GB en disco, incluye además las tablas PLE de Qwen4 que se transmiten desde la RAM del host, proyecciones densas recurrentes y de compuerta, cabeza MTP y torres de visión y audio.

Es relevante ahora porque combina contexto largo (hasta 128k en las evaluaciones publicadas), un motor de servicio propio (`arbi-serve`) con compresión de KV calibrada (`tkv`) y rendimiento declarado muy superior a `llama.cpp` en prefill y decodificación agregada multiusuario, todo bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tag `qwen4_moe`) con atención lineal GDN, tablas PLE por capa, cabeza MTP y torres de visión y audio; cuantizada en formato arbi v1 (`trellis_2d_l16_r8`) |
| Parámetros totales | 40.434.694.522 según metadatos del Hub; 34,13B cuantizados en pesos (el resto, tablas PLE y proyecciones densas protegidas) |
| Parámetros activos | Prefijo del nombre indica A3B (aproximadamente 3B activos); cifra exacta no disponible |
| Longitud de contexto | Evaluado a 128k tokens; longitud máxima nativa no disponible |
| Tipos de cuantización | arbi v1 2D L=16 trellis, codebook `w20lloyd-tb` (ventana tail-biting de 20 bits, tabla entrenada con Lloyd, búsqueda Viterbi exacta en CUDA), rotación Walsh-Hadamard de bloque 128, 4,1656 bpw efectivos; existe variante `arbi-4.15bpw-fp4` para Blackwell |
| Idiomas soportados | No disponible (campo `languages` vacío en el Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con librería `arbi-serve` (formato propietario arbi v1); no incluye GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4 con atención lineal GDN (las proyecciones `in_proj_a` e `in_proj_b` se mantienen densas en esta cuantización, igual que las normas, las compuertas del router y la cabeza MTP de borrador). El nombre indica 35B de parámetros totales con unos 3B activos por token, y los metadatos del Hub registran 40.434.694.522 parámetros en los tensores publicados. El checkpoint incorpora, además de los pesos del transformer, tablas de embedding por capa (PLE) que se transmiten desde la memoria del host en lugar de residir en VRAM, una cabeza MTP (multi-token prediction) para decodificación especulativa y torres de visión y audio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo RLHF, DPO u otras etapas de ajuste, porque la model card se centra exclusivamente en la cuantización. La innovación técnica de esta publicación es el pipeline de cuantización: trellis 2D con ventana tail-biting de 20 bits y codebook entrenado con Lloyd, rotación Walsh-Hadamard de bloque 128 para aplanar valores atípicos, asignación de precisión por capa guiada por la Hessiana, búsqueda Viterbi exacta en CUDA y salida de prefill en MMA INT8 única, con capas sensibles protegidas en densidad completa.

## Capacidades

- Generación de texto conversacional y de contexto largo: las evaluaciones de fidelidad se realizan a 128k tokens y el motor `tkv` sustenta 8 flujos concurrentes de 128k.
- Razonamiento multi-paso: la cabeza MTP incluida permite decodificación especulativa con borrador propio del modelo.
- Capacidades multimodales: la card menciona torres de visión y audio en el checkpoint, aunque no detalla las tareas concretas ni cifras de evaluación.
- Codificación y matemáticas: no se han publicado evaluaciones específicas en la información disponible.
- Tool calling y function calling: no documentado en la información proporcionada.
- Uso como agente: no documentado; la API expuesta es compatible con OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`).
- Capacidades multilingües: no disponibles; el Hub no declara idiomas.
- Modo de razonamiento con etiquetas think: no mencionado en la información disponible.

## Casos de uso

- Servicio de chat conversacional multiusuario en una única RTX 4090 o A5000 de 24 GB: el checkpoint ocupa 20,96 GiB, cabe en esa VRAM y el motor dimensiona contexto y concurrencia según la memoria libre, exponiendo API compatible con OpenAI y Anthropic.
- Procesamiento de documentos largos (hasta 128k tokens) en una estación de trabajo: la variante mantiene una ΔPPL de +0,00038 a 128k frente al profesor BF16, 26 veces menor que EXL3 4,17 bpw, lo que permite resumir o consultar contratos, informes y transcripciones largas sin degradación apreciable.
- Atención a clientes con conversaciones multi-turno extensas: soporta 8 flujos concurrentes de 128k con 1.036,4 tok/s agregados en una RTX 5090, suficiente para atender varias sesiones simultáneas de usuarios con historial largo.
- Despliegue en pipelines de generación asistida de código sobre GPU de consumo: 295,5 tok/s de decodificación en un solo flujo en RTX 5090 y 22.192 tok/s de prefill a 16k, con decodificación especulativa opcional mediante la cabeza MTP incluida.
- Flujos multimodales si se despliegan las torres de visión y audio del checkpoint: la card confirma su presencia en el paquete, aunque no publica métricas de calidad; conviene validar antes de producción.
- Laboratorio de evaluación de cuantizaciones: el repositorio documenta KL, TVD, Top-1 y ΔPPL a 128k frente a EXL3 y GGUF, y sirve como referencia reproducible para comparar pipelines de cuantización en GPU de 24 GB.
- Prototipado rápido con un solo comando: `uvx arbi-serve` o una línea de Docker con `registry.arbicity.com/arbi-serve` levantan el modelo sin configuración manual.

## Benchmarks y rendimiento

Fidelidad frente al profesor BF16 (greedy determinista; KL, TVD y ΔPPL más bajos son mejores; Top-1 más alto es mejor):

| Cuantización / motor | VRAM | Eval v2 KL ↓ | Eval v2 TVD ↓ | Eval v2 Top-1 ↑ | 128k KL ↓ | 128k ΔPPL ↓ |
|---|---:|---:|---:|---:|---:|---:|
| arbi 4.15 bpw (`arbi-serve`, `tkv k4v4`) | 20,96 GiB | 0,02294 | 0,04397 | 95,15 % | 0,01866 | +0,00038 |
| EXL3 4.17 bpw (`arbi-serve`, `tkv k4v4`) | 21,93 GiB | 0,02482 | 0,04724 | 94,76 % | 0,01976 | +0,010 |
| Unsloth UD-Q3_K_XL (`llama.cpp`, 24 GB) | 22,97 GiB | 0,03180 | 0,05406 | 93,95 % | 0,02558 | — |
| Unsloth UD-Q4_K_XL (`llama.cpp`, 32 GB) | 28,64 GiB | 0,02232 | 0,04397 | 95,00 % | 0,01806 | — |

Rendimiento en una RTX 5090 con `tkv k4v4` y sin modelo borrador:

| Motor / cuantización | short_c1 dec | 16k_c1 prefill / dec | 16k_c8 dec agg | 128k_c1 prefill / dec | 128k_c8 dec agg |
|---|---:|---:|---:|---:|---:|
| `arbi-serve` (este repo) | 295,5 tok/s | 22.192 / 280,9 tok/s | 1.209,2 tok/s | 18.929 / 276,8 tok/s | 1.036,4 tok/s |
| `arbi-serve` (`arbi-4.15bpw-fp4`, Blackwell) | 275,0 tok/s | 27.481 / 261,3 tok/s | 1.114,4 tok/s | 22.823 / 256,2 tok/s | 1.086,3 tok/s |
| `llama.cpp` (UD-Q4_K_XL, 28,64 GiB) | 204,5 tok/s | 9.990 / 195,2 tok/s | 609,7 tok/s | — | — |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,96 GiB con `arbi-serve` y compresión KV `tkv k4v4`, según la model card. El checkpoint en disco ocupa 63,2 GB y las tablas PLE se transmiten desde la RAM del host, por lo que hace falta RAM suficiente (cifra concreta no disponible).
- GPU recomendadas: una RTX 4090, RTX 5090 o A5000 de 24 GB es el perfil objetivo explícito; la variante `arbi-4.15bpw-fp4` está indicada para GPUs Blackwell.
- Cabe en consumer GPU: sí, en GPU de 24 GB. No cabe con UD-Q4_K_XL de `llama.cpp` (28,64 GiB), que requiere 32 GB.
- Opciones de despliegue: `arbi-serve` mediante Docker (`registry.arbicity.com/arbi-serve`) o `uvx arbi-serve`; expone API OpenAI y Anthropic en el puerto 8000. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato arbi v1 es propietario.
- Latencia y throughput estimados: en RTX 5090, 295,5 tok/s de decodificación en un flujo corto, 280,9 tok/s a 16k, 276,8 tok/s a 128k y 1.036,4 tok/s agregados con 8 flujos de 128k; 22.192 tok/s de prefill a 16k y 18.929 tok/s a 128k. La card declara +44,5 % de decodificación y 2,22× de prefill a 16k frente a `llama.cpp` con UD-Q4_K_XL.

## Comparativa con modelos similares

| Modelo / formato | Parámetros | Contexto | VRAM | Licencia | Fidelidad / rendimiento | Disponibilidad |
|---|---|---|---|---:|---|---|
| arbi 4.15 bpw (este repo) | 40,43B totales / ~3B activos | 128k evaluado | 20,96 GiB | Apache 2.0 | KL 0,02294; 295,5 tok/s dec (RTX 5090) | Hugging Face + `arbi-serve` |
| EXL3 4.17 bpw de Qwen4-35B-A3B | Mismo modelo base | 128k evaluado | 21,93 GiB | Apache 2.0 | KL 0,02482; −7,6 % peor que este repo | Motor `arbi-serve` |
| Unsloth UD-Q3_K_XL (GGUF) | Mismo modelo base | No disponible | 22,97 GiB | Apache 2.0 | KL 0,03180; Top-1 93,95 % | `llama.cpp` |
| Unsloth UD-Q4_K_XL (GGUF) | Mismo modelo base | No disponible | 28,64 GiB | Apache 2.0 | KL 0,02232; 204,5 tok/s dec (RTX 5090) | `llama.cpp` |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el modelo base Qwen4 y el proceso de cuantización pueden heredar sesgos del corpus de entrenamiento, no descrito en la card.
- Riesgo de alucinación: no se han publicado métricas de veracidad; la cuantización introduce una divergencia KL de 0,02294 frente al BF16 que, aunque pequeña, puede alterar respuestas en tareas sensibles.
- Limitaciones de contexto e idioma: la card no especifica longitud máxima nativa ni idiomas soportados; las evaluaciones llegan a 128k pero no se documenta el comportamiento más allá.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato de pesos arbi v1 solo es utilizable con `arbi-serve`, lo que obliga a adoptar ese motor (el código de `arbi-serve` no aparece con licencia en la información disponible; conviene verificarla antes de producción).
- Dependencia de proveedor y compatibilidad: no hay conversión a GGUF documentada, por lo que no se puede desplegar en vLLM, Ollama, TGI u otros motores estándar; la compatibilidad Blackwell requiere la variante `arbi-4.15bpw-fp4`.
- Requisitos de memoria del host: las tablas PLE se transmiten desde RAM, así que la VRAM de 20,96 GiB no basta por sí sola; no se documenta la cantidad de RAM necesaria.
- Trazabilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el creador no es la organización Qwen; la procedencia del modelo base no se detalla más allá del nombre.
- Rendimiento no verificado de forma independiente: las cifras provienen de la model card del autor y no de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/arbicity/Qwen4-35B-A3B-arbi-4.15bpw
- Repositorio `arbi-serve`: https://github.com/arbicity/arbi-serve
- Repositorio `turbo-attn`: https://github.com/arbicity/turbo-attn
- Imagen Docker: registry.arbicity.com/arbi-serve
- No se han encontrado otros enlaces (papers, blogs o demos) en la información disponible.
