# maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF

## Resumen

Qwen4-35B-A3B-ApexRL-GGUF es la suite de cuantizaciones GGUF de 7 niveles del modelo Qwen4-35B-A3B-ApexRL, un ajuste fino posterior de la familia Qwen4-35B-A3B (arquitectura MoE con 35B de parametros totales y unos 3,8B activos por token) publicado por el usuario maxhuangmax con licencia Apache-2.0. El repositorio cuantiza el modelo base (publicado en paralelo en versiones BF16, FP8 y GGUF) mediante imatrix dinamica de Unsloth, e incluye un proyector de vision separado (`mmproj`) para dar soporte multimodal imagen-texto-a-texto.

La motivacion del repositorio es hacer accesible un modelo de razonamiento, codigo y matematicas de 35B (con contexto nativo de 1M tokens y salidas largas de >=128K) en GPUs de consumo y Apple Silicon. Gracias a la tabla de embeddings por capa (PLE) de ~20 GB que llama.cpp mantiene en RAM del host, la suite cubre desde 16,5 GiB de VRAM medidos en el tier mas bajo (`UD-IQ2_XXS`) hasta 39,1 GiB en `Q8_0`, manteniendo segun el autor entre un 91% y un 96% de calidad en su metrica interna Core-100.

Su relevancia actual radica en la combinacion de un modelo con modo de pensamiento configurable en cuatro niveles (`none`/`low`/`high`/`xhigh`), capacidades de agente, razonamiento visual y ejecucion local rapida: segun la model card, entre 195 y 202 tok/s en Blackwell con llama.cpp, muy por encima de los ~158-159 tok/s reportados para vLLM en BF16/FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con tabla PLE por capa y proyector de vision separado |
| Parametros totales | 56.376.690.560 (~56,4B) segun metadatos del Hub; la model card indica 35B totales |
| Parametros activos | 3,8B por token (MoE, segun model card) |
| Longitud de contexto | 1M tokens nativos (1M-context en tags); ejemplos de uso con -c 65536 |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, UD-Q4_K_XL, UD-Q3_K_XL, UD-Q2_K_XL, UD-IQ2_XXS (imatrix dinamica); FP8 y BF16 en repos hermanos |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LLaMA.cpp/Ollama/LM Studio) + `mmproj` BF16 para vision; repos hermanos en BF16 y FP8 |

Tamano del repo: 322,2 GB (incluye los 7 tiers GGUF y el proyector). Tamanos por tier segun model card: de 35,42 GB (`UD-IQ2_XXS`) a 59,98 GB (`Q8_0`).

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4-35B-A3B, con ~35B parametros totales y ~3,8B activos por token, contexto nativo de 1M tokens y salidas de al menos 128K tokens. Incorpora una tabla de embeddings por capa (PLE) de ~20 GB que en llama.cpp permanece en RAM del host, lo que reduce aproximadamente a la mitad la VRAM GPU medida respecto al tamano del fichero. El modelo es multimodal: usa un proyector de vision (`mmproj`) de 0,9 GB en BF16 que se empareja con cualquier tier GGUF.

El sufijo ApexRL indica un post-entrenamiento con refuerzo (RLVR, reinforcement learning con verificacion) sobre la base limpia del Qwen4-35B-A3B, segun la model card. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la tecnica RL especifica. Las cuantizaciones GGUF se generan con imatrix dinamica (enfoque "UD" de Unsloth) y se ofrecen siete niveles de precision, todos con calidad Core-100 reportada entre 91% y 96%. El modelo soporta cuatro niveles de esfuerzo de razonamiento (`none`, `low`, `high`, `xhigh`) mediante el parametro `reasoning_effort`.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo de pensamiento configurable (etiquetas think activables por nivel de esfuerzo).
- Generacion de codigo en multiples lenguajes (HumanEval 100% en BF16 segun el autor) incluyendo tareas de ingenieria largas y multiparte.
- Razonamiento matematico (GSM8K 100%, MATH-500 95%, AIME 2025 80% segun model card).
- Vision: entrada imagen-texto-a-texto mediante el proyector `mmproj` BF16.
- Tool calling / function calling: la model card menciona `--jinja` y clientes compatibles con OpenAI; el soporte de llamadas a herramientas esta indicado en los tags y el ejemplo de API compatible.
- Capacidades de agente y cadenas de razonamiento de varios pasos (tags `reasoning`, `rlvr`, `long-output`).
- Contexto largo de hasta 1M tokens y salidas largas (>=128K).
- Multilingue limitado a ingles y chino (tags `en`, `zh`).
- Compatible con endpoints OpenAI-compatible y con `extra_body={"reasoning_effort": ...}`.

## Casos de uso

- **Generacion de codigo en produccion y auditorias de seguridad:** el modelo destaca en tareas de ingenieria complejas (58/60 vs 29/60 del base en una prueba ciega de 6 tareas segun el autor), por lo que encaja en pipelines de revision de codigo, auditorias de fugas en proyectos TypeScript y generacion de aplicaciones Three.js/SVG animado.
- **Asistente de programacion local en portatiles o estaciones con 24 GB de VRAM:** con `UD-Q3_K_XL` (22,61 GiB medidos) puedes servir un asistente con tool calling y razonamiento via llama-server, manteniendo la mayoria del rendimiento del modelo completo.
- **Atencion al cliente automatizada multi-turno:** el contexto nativo de 1M tokens permite mantener historiales largos y politicas extensas sin truncar, en ingles o chino.
- **Procesamiento de documentos e imagenes con preguntas:** con el `mmproj` se pueden hacer consultas sobre capturas, diagramas o paginas escaneadas en el mismo endpoint que el texto.
- **Resolucion de problemas matematicos y verificacion de pasos:** con GSM8K y AIME al 80-100% en BF16, sirve para asistencia en educacion STEM o validacion automatica de soluciones.
- **Agentes autonomos con salidas largas:** el soporte de >=128K tokens de salida y niveles de razonamiento permite tareas de planificacion larga, generacion de informes extensos y ejecucion multi-paso con herramientas.
- **Backend de APIs locales compatible con OpenAI:** depositar el tier `Q8_0` o `Q6_K` en un Mac Studio o GPU de 32-48 GB y exponerlo con llama-server permite sustituir APIs propietarias en entornos sensibles a privacidad.

## Benchmarks y rendimiento

Datos publicados en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| HumanEval | 100,0% (25/25) |
| GSM8K | 100,0% |
| MATH-500 | 95,0% |
| MMLU-Pro | 88,0% |
| AIME 2025 | 80,0% (12/15) |
| Prueba ciega de ingenieria (6 tareas bilingües) | 58/60 (vs 29/60 del base) |
| Core-100 por tier GGUF | 91,0% - 96,0% |
| Throughput Blackwell (llama.cpp) | 195,2 - 201,9 tok/s segun tier |
| Throughput vLLM | 159,2 tok/s (BF16), 158,3 tok/s (FP8) |

La model card tambien menciona el modelo sucesor `Qwen4-35B-A3B-ApexRL-Max` (ApexRL-Max v3) con 92,50% en AIME 2025 completo y 86,87% en GPQA-Diamond completo.

## Requisitos de hardware

- **VRAM medida por tier (model card):** `UD-IQ2_XXS` 16,52 GiB · `UD-Q2_K_XL` 19,31 GiB · `UD-Q3_K_XL` 22,61 GiB · `UD-Q4_K_XL` 28,6 GiB · `Q5_K_M` 28,04 GiB · `Q6_K` 31,47 GiB · `Q8_0` 39,12 GiB.
- **Nota clave:** la tabla PLE (~20 GB) queda en RAM del host en llama.cpp, por lo que la VRAM GPU es aproximadamente la mitad del tamano del fichero; cuanta con 32 GB de RAM adicional para los tiers bajos.
- **GPU recomendadas:** 16 GB GPU para `UD-IQ2_XXS`; 24 GB GPU para `UD-Q3_K_XL`; 32 GB GPU para `Q5_K_M` o `UD-Q4_K_XL`; 48-96 GB GPU para `Q8_0`. Apple Silicon: Mac de 64 GB para `Q5_K_M`/`Q6_K` y Mac Studio de 96-128 GB para `Q8_0`.
- **Despliegue:** llama.cpp (`llama-server -hf ... --mmproj mmproj-... -ngl 99 --flash-attn on -c 65536 --jinja`), Ollama, LM Studio y vLLM (recomendado el repo FP8 para produccion). Cliente OpenAI-compatible con `base_url` local.
- **Rendimiento esperado:** 195,2-201,9 tok/s en Blackwell con llama.cpp (por tier); 159,2 tok/s BF16 y 158,3 tok/s FP8 con vLLM. No se reporta latencia especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL-GGUF (este) | ~35B totales (56,4B segun Hub) / 3,8B activos | 1M | Apache-2.0 | GGUF 7 tiers + mmproj | Vision, thinking 4 niveles, RLVR |
| Qwen4-35B-A3B-ApexRL (BF16) | 35B / 3,8B activos | 1M | Apache-2.0 | safetensors BF16 (113,65 GB) | Calidad maxima, fine-tuning, 159,2 tok/s vLLM |
| Qwen4-35B-A3B-ApexRL-FP8 | 35B / 3,8B activos | 1M | Apache-2.0 | FP8 blockwise (60,16 GB) | Recomendado para APIs de produccion con vLLM |
| Qwen4-35B-A3B-ApexRL-Max (v3) | 35B / 3,8B activos (presumible) | 1M | Apache-2.0 | BF16, FP8, GGUF, Strata | Mejor rendimiento reportado: AIME 81-92,5% segun variante, GPQA-Diamond 86,87% |

Las alternativas de la misma categoria fuera de la familia ApexRL (por ejemplo, otros MoE de tamano similar con soporte GGUF) no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Idiomas soportados solo ingles y chino; el castellano no esta declarado como idioma oficial, por lo que la calidad en espanol es incierta.
- Los benchmarks publicados provienen de la model card del autor, con muestras pequenas (por ejemplo, AIME 2025 con 12/15), y no son verificaciones independientes.
- Riesgo de alucinacion propio de modelos de razonamiento y RLVR; la model card no documenta tasas de alucinacion.
- Los defectos de cuantizacion se reducen con los tiers altos, pero tieres bajos (`UD-IQ2_XXS`, `UD-Q2_K_XL`) pierden calidad (Core-100 91-92%).
- Aunque la licencia es Apache-2.0, hay que verificar las obligaciones de atribucion y las condiciones del modelo base Qwen4-35B-A3B, que no se detallan en la informacion disponible.
- El modelo base declara ~35B parametros pero los metadatos del Hub informan de 56.376.690.560 (~56,4B); la discrepancia sin explicacion debe tenerse en cuenta al planificar hardware.
- El repo ocupa 322,2 GB en disco; descargar el conjunto completo no es necesario, pero cada tier con shards requiere descargar la carpeta entera.
- El contexto de 1M tokens es nativo, pero en los ejemplos se usa `-c 65536`; usar el contexto completo implica costes de memoria y velocidad no documentados.
- Compatibilidad de clientes con `reasoning_effort` y el modo thinking depende de bibliotecas actualizadas; clientes que no lo soporten pueden recibir etiquetas think en la salida.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF
- Modelo base BF16: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL
- Version FP8 para produccion: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8
- Sucesor ApexRL-Max (v3): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max
- Proyecto ModelBank: https://modelbank.ai
- Repositorio ModelBank Desktop & Engine: https://github.com/modelbank-ai/modelbank
- Perfil Hugging Face del autor: https://huggingface.co/ModelBank
- Perfil en X del autor: https://x.com/MaxChinaMax
