# ahpah/Muse-Glimmer-1.5-30B-Uncensored-Smart-12GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Smart-12GB-GGUF es una redistribución cuantizada en GGUF del modelo Muse Glimmer 1.5 30B Uncensored de AtomicChat, a su vez derivado de meta-models/Muse-Glimmer-1.5-30B. El autor, ahpah, aplica una asignación de precisión mixta consciente de la profundidad y del rol de cada tensor para que los 52 bloques del transformer (27,85B parámetros de texto, sin poda de capas) quepan íntegramente en una GPU de 12 GB como la RTX 5070 con `-ngl 99`, dejando además espacio para caché KV en `q8_0` de 8K a 16K tokens.

El punto diferencial frente a cuantizaciones convencionales del mismo tamaño es doble: mantiene `token_embd.weight` en `Q8_0` (mapeado en CPU, 0 bytes de VRAM) y las proyecciones `attn_k`/`attn_v` en `Q8_0` en las 52 capas, mientras comprime agresivamente las capas tempranas y concentra la precisión en las capas tardías y en `output.weight`. El resultado son dos variantes (`MaxQ` y `Fit`) con métricas de divergencia KL frente a los logits `Q8_0` de referencia.

Es relevante porque demuestra que con asignación de bits guiada por imatrix multi-dominio se puede servir un modelo de ~28B en hardware de consumo de gama media-alta, con pérdidas de calidad medibles y acotadas, algo útil para quienes despliegan modelos locales sin GPUs de datacenter. El modelo es solo texto y hereda la edición de dirección de rechazo (abliteration) del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, atención GQA 32:2 (`head_dim = 128`), bloques de atención completa en capas 3, 7, 11, ..., 51 |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; probado con caché KV `q8_0` de 8K (MaxQ) y 16K (Fit) |
| Tipos de cuantizacion | GGUF mixto: `IQ2_XXS`–`IQ2_S` en capas tempranas (blk.0..17), precisión creciente hacia capas tardías (blk.35..51), `attn_k`/`attn_v` en `Q8_0` (52/52), `token_embd` en `Q8_0`, `output.weight` en `Q6_K` (MaxQ) o `Q5_K` (Fit), `attn_output` en `IQ3_S`–`IQ4_XS` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con atención GQA de ratio 32:2 y dimensión de cabeza 128. Las proyecciones `attn_k` y `attn_v` suman 177M parámetros (0,63% del total), lo que permite mantenerlas en `Q8_0` sin coste apreciable de VRAM y preservar el enrutamiento de atención en contexto largo. La cuantización se construyó a partir del GGUF `Q8_0` casi sin pérdida de AtomicChat (sha256 `804a11de...`, con edición de dirección de rechazo de rango 1 aplicada a fuerza 1.1), usando un imatrix nuevo de 100 chunks (51.200 tokens) con `--parse-special --process-output`, calibrado sobre prosa de WikiText-2 train, código fuente en 9 lenguajes, matemáticas/razonamiento de GSM8K con la plantilla de chat nativa del modelo y ejemplos de tool calling de ATEM.

No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO). La innovación técnica documentada reside en la asignación de precisión: las capas tempranas toleran compresión agresiva, mientras que las tardías dominan la divergencia KL de salida, de modo que la precisión se asigna de forma monótona hacia el final de la red, incluyendo `attn_output`, `attn_gate` y `output.weight`. El autor reporta que esta estrategia supera ampliamente a la auto-cuantización ingenua por error de Frobenius de `llama-quantize` (que a igual presupuesto de 9.707 MiB obtiene KLD medio de 0,087410, un 37,4% peor que `RCO-10650M`).

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla nativa del modelo.
- Razonamiento y matemáticas: el imatrix incluye GSM8K y los benchmarks cubren matemáticas, con PPL ratio de 1,0012 en `MaxQ`.
- Generación de código en múltiples lenguajes: el imatrix cubre 9 lenguajes de programación y hay evaluación específica de código multi-lenguaje.
- Tool calling / function calling: el imatrix incluye ejemplos de tool calling de ATEM; no se documenta soporte formal de API de herramientas.
- Capacidades multilingües: no documentadas explícitamente; el imatrix incluye texto multi-idioma y código en 9 lenguajes, pero la lista de idiomas soportados no está disponible.
- Modo «uncensored»: hereda una edición de dirección de rechazo (abliteration) de rango 1 a fuerza 1.1, que reduce los rechazos del modelo.
- Solo texto: no incluye proyector de visión.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistente conversacional local en estación de trabajo con RTX 5070: el modelo cabe completo en 12 GB con `-ngl 99` y caché KV `q8_0` de 8K–16K, lo que permite mantener conversaciones multi-turno con contexto amplio sin descargar capas a CPU.
- Generación de código asistida en IDE: el imatrix calibrado con 9 lenguajes y la retención de `token_embd` en `Q8_0` preservan identificadores raros y símbolos, adecuado para autocompletado y refactorización local sin enviar código a la nube.
- Resolución de problemas matemáticos y razonamiento paso a paso: el rendimiento en GSM8K (KLD medio 0,036567 en `MaxQ`, PPL ratio 1,0012) indica que la cuantización apenas degrada la distribución de salida en este dominio.
- Prototipado de agentes con tool calling: los ejemplos de ATEM en el imatrix y la ventana de 8K–16K permiten cadenas de varias llamadas a herramientas en local, útil para pruebas antes de pasar a un modelo mayor.
- Investigación sobre cuantización y abliteration: las dos variantes (`MaxQ` y `Fit`) y las métricas KLD/Top-1 frente a `Q8_0` sirven como caso de estudio reproducible de asignación de precisión por capas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware local con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la máquina.
- Evaluación comparativa de cuantizaciones: los scripts y métricas de `llama-bench` y KLD permiten validar otras asignaciones de bits sobre el mismo checkpoint base.

## Benchmarks y rendimiento

Evaluación en RTX 5070 con `llama.cpp b13581`, `-ngl 99 -fa on -ctk q8_0 -ctv q8_0`, `c=512, b=512, ub=256`, frente a logits `Q8_0` exactos. PPL base `Q8_0`: WikiText-2 8,0193; Código 3,9372; Matemáticas 2,9364.

| Dominio | Metrica | AtomicChat RCO-10650M (9.723 MiB GPU) | Smart-12GB-Fit (9.708 MiB GPU) | Smart-12GB-MaxQ (10.138 MiB GPU) |
|---|---|---:|---:|---:|
| WikiText-2 test | Mean KLD ↓ | 0,097715 | 0,095680 (-2,1%) | 0,087298 (-10,7%) |
| | 99% KLD ↓ | 1,0944 | 0,8761 (-19,9%) | 0,8555 (-21,8%) |
| | RMS Δp ↓ | 8,387% | 8,305% | 7,869% |
| | Top-1 agreement ↑ | 86,601% | 86,797% | 87,451% |
| | PPL ratio ↓ | 1,0733 | 1,0717 | 1,0573 |
| Codigo multi-lenguaje | Mean KLD ↓ | 0,051461 | 0,048971 (-4,8%) | 0,047928 (-6,9%) |
| | Median KLD ↓ | 0,013139 | 0,011957 | 0,011598 |
| | RMS Δp ↓ | 7,747% | 7,401% | 7,173% |
| | Top-1 agreement ↑ | 94,444% | 93,333% | 94,248% |
| | PPL ratio ↓ | 1,0488 | 1,0403 | 1,0446 |
| GSM8K Math | Mean KLD ↓ | 0,041721 | 0,038191 (-8,5%) | 0,036567 (-12,4%) |
| | Median KLD ↓ | 0,004759 | 0,004908 | 0,003552 |
| | RMS Δp ↓ | 6,566% | 5,657% | 5,205% (-20,7%) |
| | Top-1 agreement ↑ | 93,333% | 93,137% | 94,412% |
| | PPL ratio ↓ | 1,0038 | 1,0160 | 1,0012 |
| Media 3 dominios | Mean KLD ↓ | 0,063632 | 0,060947 (-4,2%) | 0,057264 (-10,0%) |
| | RMS Δp ↓ | 7,567% | 7,121% (-5,9%) | 6,749% (-10,8%) |
| | Top-1 agreement ↑ | 91,459% | 91,089% | 92,037% |
| Velocidad (`llama-bench`) | pp512 (tok/s) ↑ | 1.548,86 | 1.621,73 | 1.456,72 |
| | tg128 (tok/s) ↑ | 43,52 | 45,37 (+4,3%) | 45,78 (+5,2%) |

No se han publicado resultados de benchmarks tipo MMLU o HumanEval en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: `MaxQ` ocupa 10.137,6 MiB de pesos en GPU con `token_embd` en CPU (1.362,7 MiB); `Fit` ocupa 9.707,9 MiB. El tamaño en disco es de 12,07 GB (11,24 GiB) y 11,62 GB (10,82 GiB) respectivamente.
- GPU recomendadas: RTX 5070 de 12 GB es el objetivo declarado y probado; cualquier GPU con ≥12 GB de VRAM debería poder ejecutar `-ngl 99` con caché KV `q8_0` de 8K–16K.
- Cabe en GPU de consumo: sí, en RTX 5070 (12 GB) y superiores (RTX 4080, 4090, 5090). En GPUs de 8 GB no cabe con todos los bloques en GPU.
- Opciones de despliegue: `llama.cpp` (probado con build b13581), Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: en RTX 5070 con `llama-bench`, `MaxQ` alcanza 1.456,72 tok/s en `pp512` y 45,78 tok/s en `tg128`; `Fit` alcanza 1.621,73 tok/s en `pp512` y 45,37 tok/s en `tg128`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD medio 3 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smart-12GB-MaxQ (este) | 27,85B | no disponible (probado 8K) | 0,057264 | Apache 2.0 | GGUF en HF |
| Smart-12GB-Fit | 27,85B | no disponible (probado 16K) | 0,060947 | Apache 2.0 | GGUF en HF |
| AtomicChat RCO-10650M | 27,85B | no disponible | 0,063632 | Apache 2.0 (heredada) | GGUF en HF |
| Auto-cuantizacion Frobenius de `llama-quantize` | 27,85B | no disponible | 0,087410 | Apache 2.0 (heredada) | generada localmente |
| Muse-Glimmer-1.5-30B (base, Q8_0) | 27,85B | no disponible | referencia (0) | Apache 2.0 | GGUF en HF |

## Limitaciones y advertencias

- Contenido sin filtrar: la edición de dirección de rechazo (abliteration, fuerza 1.1) heredada del checkpoint de AtomicChat puede producir respuestas inseguras o no filtradas; no es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el modelo base no documenta datos de entrenamiento ni proceso de alineamiento.
- Contexto: la longitud máxima de contexto del modelo no está documentada; las pruebas se limitan a 8K y 16K con caché KV `q8_0`.
- Idiomas: la lista de idiomas soportados no está disponible; el imatrix cubre 9 lenguajes de código y texto multi-idioma, pero no garantiza cobertura amplia de idiomas naturales.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta (meta-models/Muse-Glimmer-1.5-30B) y del checkpoint de AtomicChat, ya que la model card no detalla términos adicionales.
- Solo texto: no incluye proyector de visión; no sirve para tareas multimodales.
- Cuantización agresiva en capas tempranas (`IQ2_XXS`–`IQ2_S`): aunque las métricas globales son buenas, puede haber degradación en tareas que dependan de representaciones tempranas finas.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia comunitaria de validación independiente.
- La model card está truncada en la información proporcionada; pueden existir detalles adicionales no recogidos aquí.

## Enlaces

- Hugging Face: https://huggingface.co/ahpah/Muse-Glimmer-1.5-30B-Uncensored-Smart-12GB-GGUF
- Modelo base cuantizado (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de llama.cpp: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
