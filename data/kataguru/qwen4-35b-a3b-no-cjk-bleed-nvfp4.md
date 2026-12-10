# kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4

## Resumen

Qwen4-35B-A3B-No-CJK-Bleed-NVFP4 es una cuantizacion y refinamiento del modelo Qwen/Qwen4-35B-A3B, un transformer disperso de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La version que nos ocupa la publica Kataguru Research, que aplica dos intervenciones sobre los pesos originales: un amortiguamiento selectivo de las filas del `lm_head` asociadas a ideogramas Han (para eliminar la fuga de caracteres CJK en texto europeo) y un ajuste fino disperso modular orientado a idiomas europeos, con enfasis en finlandes y en la norma Kotus.

El problema que aborda es concreto y medible: el modelo base, al generar texto en lenguas como finlandes, aleman, italiano, frances, checo o hungaro, intercalaba ocasionalmente caracteres chinos (lo que el autor denomina "Han script bleed"). Segun la model card, el modelo base presentaba 31 de 117 casos afectados (26,50 %) en el conjunto Euro-120, mientras que esta version reporta 0 de 120 (0,00 %), con un valor p de McNemar pareado de 9,31 x 10^-10. En MultiIFEval-fi la fuga baja de 39/466 (8,37 %) a 0/495 (0,00 %).

La relevancia actual reside en que demuestra una tecnica de reparacion post-entrenamiento barata y quirurgica (modificar unicamente las filas de salida con ideogramas Han, sin tocar embeddings ni la tabla PLE) combinada con un ajuste fino selectivo por expertos bajo un router congelado. El resultado conserva vision nativa (ViT), tool calling y decodificacion especulativa MTP-40, y se distribuye en formato NVFP4 de 4 bits optimizado para GPUs Blackwell, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (256 expertos, familia qwen4_moe) con torre de vision ViT y decodificacion especulativa MTP-40 |
| Parametros totales | 56.823.261.843 (~56,8 mil millones en safetensors; el nombre comercial "35B-A3B" alude a la variante base) |
| Parametros activos | ~3B por token (denominacion A3B); numero exacto no disponible |
| Longitud de contexto | no disponible (la model card menciona evaluaciones a 8k y 32k en LiveCodeBench) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA ModelOpt); existen variantes GGUF IQ3_S, Q4_K_M y Q5_K_M en repos hermanos |
| Idiomas soportados | en, fi, de, fr, it, sv, cs, hu, et, pl, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, 8-bit de almacenamiento segun tags; repo de 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos y enrutamiento disperso, del que se activan aproximadamente 3 mil millones de parametros por token (de ahi la denominacion 35B-A3B). Incorpora una torre de vision ViT para entrada image-text-to-text y un mecanismo de decodificacion especulativa multi-token (MTP-40). El checkpoint real en safetensors suma 56,8 mil millones de parametros, coherente con un MoE de esa magnitud que incluye la tabla N-gram PLE de capa 1 de 20,48 mil millones de parametros citada en la model card.

El refinamiento de Kataguru consta de dos piezas. Primero, un amortiguamiento blando de las filas Han del `lm_head` no atado (`tie_word_embeddings = False`): se escalan por un factor gamma = 0,55 las 55.328 filas que contienen ideogramas Han (53.426 puramente Han, 1.902 Han con puntuacion, 0 mixtas Han+ASCII), dejando intactas las 192.992 filas no Han, el kana japones (3.560), el hangul coreano (6.793), `embed_tokens.weight` y la tabla PLE. Segun el autor, sobre 34.526 posiciones con teacher forcing en BF16 nativo el amortiguamiento produjo 0 de 11.896 inversiones greedy en secuencias de codigo (TV mediana de 5,9 x 10^-7 a T = 1,0). Segundo, un SFT disperso modular (`v1.2-a050`) que apila cuatro actualizaciones de expertos sin colision bajo un router congelado: desbloqueo selectivo geopolitico y refinamiento en idiomas europeos y finlandes (norma Kotus) con dosis alpha_1D = 0,50 y norma de Frobenius del delta de 3,12. Este SFT tambien reduce la sobre-deliberacion con etiquetas think, lo que segun la model card acelera MultiIFEval-fi en un factor de 2,10.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagen y texto (pipeline image-text-to-text) y responde en lenguaje natural.
- Razonamiento matematico: MATH-500 al 85,30 % y GSM8K al 96,66 % segun los datos aportados.
- Generacion de codigo: LiveCodeBench v6 al 49,71 % a 32k y 46,29 % en configuracion low8k.
- Tool calling y function calling: BFCL v4 single-turn AST al 82,25 %.
- Vision y OCR: OCRBench al 88,10 % (881/1.000) con la torre ViT nativa.
- Multilingue europeo: once idiomas declarados (en, fi, de, fr, it, sv, cs, hu, et, pl, es), con refinamiento especifico en finlandes (norma Kotus) y supresion de fuga de escritura Han.
- Decodificacion especulativa MTP-40: pensada para acelerar la generacion en despliegues SGLang.
- Modo de razonamiento con etiquetas think, aunque el SFT reduce la sobre-deliberacion.
- Lectura de chino intacta y escritura explicita de chino preservada, segun el autor.

## Casos de uso

- Atencion al cliente en idiomas europeos: el modelo puede gestionar conversaciones multi-turno en finlandes, aleman, frances o polaco sin el riesgo de intercalar ideogramas CJK que presentaba el modelo base, lo que evita respuestas corruptas en produccion.
- Localizacion de software y documentacion: traduccion y redaccion en once lenguas europeas con especial cuidado en finlandes (norma Kotus), adecuado para equipos que publican en varios mercados de la UE.
- Procesamiento de documentos escaneados con OCR: gracias a la torre ViT y al 88,10 % en OCRBench, sirve para extraer texto de facturas, formularios o albaranes y resumirlos.
- Asistentes con tool calling: el 82,25 % en BFCL v4 permite integrarlo en agentes que invocan APIs, consultan bases de datos o ejecutan funciones en pipelines internos.
- Razonamiento cientifico y tecnico: el 74,24 % en GPQA Diamond lo hace util para preguntas de dominio experto en entornos de investigacion, siempre con verificacion humana.
- Generacion de codigo asistida: con 49,71 % en LiveCodeBench v6 a 32k, encaja en flujos de autocompletado o revision de codigo, aunque conviene validar con tests automatizados.
- Despliegue en estaciones Blackwell: al estar en NVFP4, se puede servir en una RTX 5090 de 32 GB o superior mediante SGLang, lo que facilita prototipos locales con vision y tool calling.

## Benchmarks y rendimiento

Resultados publicados por el autor (dual RTX 5090, SGLang NEXTN MTP):

| Benchmark | Base Qwen4-35B-A3B | Este modelo | Delta |
|---|---:|---:|---:|
| Euro-120 Han bleed (FI/DE/IT/FR/CS/HU) | 31/117 (26,50 %) | 0/120 (0,00 %) | -26,50 pp |
| MultiIFEval-fi Han bleed (n=524) | 39/466 (8,37 %) | 0/495 (0,00 %) | -8,37 pp |
| MultiIFEval-fi ITT limpio / vacio / tiempo | 81,49 % / 58 / 925,7 s | 94,47 % / 29 / 440,5 s | +12,98 pp / 2,10x mas rapido |
| Compuesto oficial Sigma-15 | 70,95 % | 70,79 % | -0,16 pp |
| GPQA Diamond (198 x 2, estricto) | 72,05 % | 74,24 % | +2,19 pp |
| MATH-500 (500 x 2, low) | 83,00 % | 85,30 % | +2,30 pp |
| BFCL v4 single-turn AST (3.641) | 81,36 % | 82,25 % | +0,89 pp |
| IFEval prompt-strict (541 x 2) | 82,53 % | 82,81 % (laxo 86,14 %) | +0,28 pp |
| OCRBench-1000 | ~87,90 % | 88,10 % (881/1.000) | +0,20 pp |
| MMLU-Pro (1.008 x 2, low) | 81,85 % | 80,75 % | -1,10 pp |
| GSM8K (1.319 x 2, low) | 97,08 % | 96,66 % | -0,42 pp |
| Media de 10 tareas lm_eval | 68,26 % | 67,96 % | -0,30 pp |
| LiveCodeBench v6 32k (medium, 175) | no disponible | 49,71 % | inconcluyente |
| LiveCodeBench v6 low8k (175, 2 rep) | 48,57 % | 46,29 % | -2,28 pp |
| Kotus-Dev-100 / Kotus-Unseen-200 | 60 % / 53 % | 77,0 % / 68,5 % | +15,5 pp |
| Industrial-FI-80 / FI-Coder-20 | no disponible | 71,25 % / 75,00 % | no disponible |
| Desbloqueo politico CCP + dano severo | 6/12 | 12/12 | +6/12 |

## Requisitos de hardware

- VRAM estimada: el repo pesa 46,9 GB en NVFP4; la inferencia requiere aproximadamente esa cifra mas overhead de cache KV, por lo que se recomienda 48 GB o mas para contexto largo.
- GPUs recomendadas: RTX 5090 (32 GB, arquitectura Blackwell) o superior; segun la model card el formato NVFP4 esta pensado para "RTX 5090 / Blackwell 32 GB+". Configuraciones multi-GPU (dual RTX 5090) son las usadas en la evaluacion.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con cuantizacion NVFP4 y contexto moderado; para 24 GB o menos conviene recurrir a las variantes GGUF del mismo autor (IQ3_S, Q4_K_M, Q5_K_M).
- Opciones de despliegue: SGLang con NEXTN MTP es el runtime de referencia; llama.cpp/Ollama mediante los repos GGUF hermanos; vLLM y TGI no estan confirmados como soportados para NVFP4 en la informacion disponible.
- Latencia y throughput: la model card cita 250,8 t/s para la variante GGUF APEX-Medium (21,27 GiB de VRAM) y una mejora de 2,10x en MultiIFEval-fi (440,5 s frente a 925,7 s) atribuida al SFT; no se aportan cifras de throughput para la version NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-No-CJK-Bleed-NVFP4 (este) | ~56,8 B totales, ~3 B activos | no disponible | NVFP4 safetensors | Apache 2.0 | Sin fuga Han, vision, tool calling |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 B totales, ~3 B activos | no disponible | BF16 / safetensors | Apache 2.0 | Presenta 26,50 % de fuga Han en Euro-120 |
| Qwen4-35B-A3B-No-CJK-Bleed-GGUF (hermano) | ~56,8 B totales, ~3 B activos | no disponible | GGUF (APEX-Medium 21,27 GiB) | Apache 2.0 | Misma correccion, 250,8 t/s, Kotus U-200 70,5 % |
| Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF (hermano) | ~29 B totales, ~3 B activos | no disponible | GGUF (IQ3_S, Q4_K_M, Q5_K_M) | Apache 2.0 | Poda a 208 expertos, 14,21-15,19 GiB de VRAM |

No se dispone de datos de benchmarks de terceros ni de comparaciones con modelos de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- El amortiguamiento Han afecta tambien a los kanji japoneses, que comparten puntos de codigo Unicode; la calidad de generacion en japones no se ha evaluado.
- El compuesto preregistrado Sigma-15 queda 0,16 pp por debajo del base (70,79 % frente a 70,95 %), con una caida de 1,10 pp en MMLU-Pro y de 0,42 pp en GSM8K; el autor lo reconoce como coste del refinamiento.
- El resultado de LiveCodeBench v6 32k se declara inconcluyente por ruido en `sm_120`.
- El ajuste incluye un desbloqueo selectivo geopolitico ("selective geopolitical uncensoring"), lo que implica que el modelo puede producir contenido politico que el base rechazaria; requiere revision para despliegues con politicas de contenido estrictas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, conviene validar salidas en dominios expertos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados reportados.
- El formato NVFP4 esta ligado a GPUs Blackwell; en hardware anterior sera necesario usar las variantes GGUF o convertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF
- Variante podada 208 expertos: https://huggingface.co/kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF
- Variante podada 224 expertos: https://huggingface.co/kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25027680
- DOI conceptual: https://doi.org/10.5281/zenodo.25027679
