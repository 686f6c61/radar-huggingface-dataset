# nabshah/Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD

## Resumen
Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD es una cuantizacion GGUF de 8,81 GiB (9,46 GB, 3,00 bpw) del modelo google/gemma-4-26B-A4B-it, publicada por el usuario nabshah. El modelo base es un transformer MoE de 30 capas y 128 expertos con 25.233.142.046 parametros totales y 4B parametros activos, disenado para generacion de texto y razonamiento en ingles. La cuantizacion busca ejecutar el modelo con margen para la cache KV en Macs Apple Silicon de 16 GB de RAM y GPUs de 12 GB.

La relevancia de esta publicacion radica en su pipeline de recuperacion de precision en tres fases: asignacion MCKP guiada por KLD end-to-end en cuatro dominios (matematicas, codigo, tool calling y prosa), imatrix intercalada de cuatro dominios y QAD de solo escalas sobre super-bloques 3D MoE con profesor BF16. Segun el autor, esta ultima fase reduce el KLD de WikiText-2 en un 47,6 % (de 2,6515 a 1,3905).

El modelo conserva capacidades de razonamiento matematico competitivo (76,67 % en AIME 2026 pass@1, 23/30) y de generacion de codigo y uso de herramientas, aunque la torre de vision se ha omitido en esta variante GGUF. No tiene descargas ni likes registrados en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (30 capas, 128 expertos), cuantizado en GGUF |
| Parametros totales | 25.233.142.046 (metadatos del Hub) |
| Parametros activos | 4B (A4B) |
| Longitud de contexto | No especificada en la model card; los ejemplos de ejecucion usan -c 16384 y -c 32768 |
| Tipos de cuantizacion | IQ4_NL, IQ2_XXS, Q4_K, IQ3_S, Q5_0, IQ3_XXS, IQ2_S, IQ2_XS, IQ4_XS (3,00 bpw globales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 30 capas y 128 expertos por capa, 25,23B parametros totales y 4B activos. La variante GGUF aplica una asignacion de presupuesto de bits por tensor resuelta como problema de mochila multiple (MCKP) bajo un limite de 8,85 GiB, con KLD exacto de vocabulario completo (262K) en 512 tokens de contexto sobre cuatro dominios: matematicas (CoT), codigo (MBPP), JSON de tool calling y prosa (WikiText-2).

Los tensores de salida de los 30 modulos MoE ffn_down_exps usan IQ4_NL (4,50 bpw, bloques de 32 elementos), mientras que ffn_gate_up_exps usa IQ2_XXS (2,06 bpw). Los 205 tensores de atencion y MLP denso compartido emplean Q4_K (103), IQ3_S (56), Q5_0 (18), IQ4_NL (12), IQ3_XXS (12), IQ2_S (3) e IQ2_XS (1). El token_embd va en IQ4_XS (4,25 bpw). Se uso una imatrix de llama.cpp con 64 fragmentos intercalados de los cuatro dominios, y posteriormente un QAD de solo escalas sobre super-bloques 3D MoE: codigos cuantizados congelados, escalas FP16 super-bloque (d/dmin), normalizacion y per_expert_scale destilados frente al profesor BF16 con 512 secuencias diversas y lr=4e-4, parcheando el binario GGUF bit a bit. No se detalla la composicion del dataset original de entrenamiento ni el uso de RLHF o DPO en la model card.

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento matematico competitivo (AIME 2026).
- Generacion de codigo, evaluada con MBPP.
- Tool calling y salida estructurada en JSON.
- Razonamiento de multiples pasos (la plantilla de chat y razonamiento se activa con --jinja; la model card menciona etiquetas think).
- Ejecucion local en llama.cpp con backend Metal en Apple Silicon.
- Capacidades de vision: no disponibles (torre de vision omitida en esta variante).

## Casos de uso
- **Razonamiento matematico local en portatiles**: con 3,00 bpw y 4B parametros activos, el modelo puede ejecutar cadenas de razonamiento matematico prolongadas en Macs de 16 GB sin desbordar a swap; el autor verifico 23/30 en AIME 2026 con 65K tokens maximos.
- **Generacion de codigo en entornos con VRAM limitada**: las proyecciones ffn_down_exps en IQ4_NL preservan la fidelidad de codigo (KLD 0,88921 en MBPP, 74,41 % de acuerdo top-1), lo que permite usarlo para autocompletado y generacion de funciones en GPUs de 12 GB.
- **Tool calling y agentes ligeros**: la asignacion MCKP concede presupuesto a los tensores implicados en JSON de herramientas (KLD 0,92105, 76,54 % de acuerdo top-1), adecuado para servidores locales OpenAI-compatibles con llama-server.
- **Servidor de inferencia local**: llama-server con -c 32768 permite atender conversaciones multi-turno desde aplicaciones de escritorio en hardware de consumo.
- **Asistente conversacional en ingles con presupuesto de memoria estricto**: el modelo cabe en 9,46 GB en disco con unos 7 GiB de margen en un MacBook Pro M1 Pro de 16 GB, lo que deja espacio para otras aplicaciones.
- **Evaluacion rapida de cuantizaciones**: el repositorio incluye trazas JSON de AIME 2026 y de KLD por dominio, utiles para comparar tecnicas de cuantizacion en un pipeline de investigacion.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados):

| Benchmark | Modelo / version | Tamano | bpw | Resultado |
|---|---|---:|---:|---|
| AIME 2026 (pass@1) | google/gemma-4-26B-A4B-it BF16 | 50,5 GB | 16,0 | 88,3 % |
| AIME 2026 (pass@1) | Esta cuantizacion GGUF | 9,46 GB (8,81 GiB) | 3,00 | 76,67 % (23/30) |
| AIME 2026 | bartowski IQ2_XXS | 9,66 GB | ~3,06 | No publicado |
| AIME 2026 | unsloth UD-IQ2_XXS | 9,92 GB | ~3,14 | No publicado |

Fidelidad de cuantizacion (KLD exacto de vocabulario completo 262K, 512 tokens de contexto):

| Dominio | KLD exacto | Acuerdo top-1 |
|---|---:|---:|
| Math CoT | 0,69154 | 78,89 % |
| Code (MBPP) | 0,88921 | 74,41 % |
| Tool JSON | 0,92105 | 76,54 % |
| Prose (WikiText-2) | 1,78414 | 49,41 % |
| Media 4 dominios | 1,07148 | 69,81 % |

Recuperacion QAD (KLD top-64 en WikiText-2, hold-out): de 2,65150 antes de QAD a 1,39050 despues (-47,6 %).

Prueba de humo local en MacBook Pro M1 Pro de 16 GB (llama-completion -ngl 99 -c 2048 --temp 0): carga en 14,17 s, prefill 12,75 tok/s, decodificacion 26,86 tok/s, con acierto exacto en 27*26+15=717 y unos 7 GiB de margen.

## Requisitos de hardware
- **VRAM/almacenamiento**: 8,81 GiB (9,46 GB) de pesos; el autor indica que cabe en Macs de 16 GB y GPUs de 12 GB con espacio para cache KV.
- **GPU recomendadas**: Apple Silicon (verificado en M1 Pro de 16 GB con Metal), GPUs de 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100); no se aportan mediciones en GPU discreta.
- **GPUs de consumo**: si, en tarjetas de 12 GB o superiores y en Macs de 16 GB.
- **Despliegue**: llama.cpp (llama-cli y llama-server), con -ngl 99 y --jinja; otros motores no se mencionan, aunque el repositorio aparece como compatible con endpoints.
- **Latencia y throughput**: verificados en M1 Pro: 12,75 tok/s de prefill y 26,86 tok/s de decodificacion en contexto de 2048; no hay cifras para GPU discreta.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Formato | Tamano | Contexto | Rendimiento AIME 2026 | Licencia |
|---|---|---|---:|---:|---:|---:|---|
| Esta cuantizacion (MCKP + 3D MoE Scale-QAD) | 25,23B | 4B | GGUF 3,00 bpw | 9,46 GB | 16K-32K en ejemplos | 76,67 % | Gemma |
| bartowski IQ2_XXS | 25,23B | 4B | GGUF ~3,06 bpw | 9,66 GB | no disponible | no publicado | Gemma |
| unsloth UD-IQ2_XXS | 25,23B | 4B | GGUF ~3,14 bpw | 9,92 GB | no disponible | no publicado | Gemma |
| google/gemma-4-26B-A4B-it BF16 | 25,23B | 4B | safetensors | 50,5 GB | no disponible | 88,3 % | Gemma |

## Limitaciones y advertencias
- Cuantizacion a 3,00 bpw: la perdida de fidelidad frente al BF16 es sustancial en prosa (KLD 1,78414 y solo 49,41 % de acuerdo top-1), aunque menor en matematicas, codigo y tool JSON.
- En AIME 2026 la caida frente al BF16 es de unos 11,6 puntos porcentuales (88,3 % a 76,67 %); el autor indica tres truncamientos en contexto largo.
- La torre de vision se ha omitido, por lo que no hay capacidades multimodales.
- Solo ingles como idioma declarado.
- Licencia Gemma: conviene revisar sus terminos de uso comercial y de atribucion antes de desplegar en produccion.
- Los resultados de benchmarks y KLD son declarados por el autor y no estan verificados.
- Riesgo de alucinacion inherente al modelo base de 4B parametros activos, sin datos especificos de evaluacion en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente del binario.
- El contexto maximo del modelo base no se documenta en la model card; los ejemplos usan 16K y 32K.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nabshah/Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Traza AIME 2026: benchmarks/aime2026_gemma4_26b_8.8g_mckp_qad_gguf.json (en el repositorio)
- Traza KLD: benchmarks/kld_gemma4_26b_8.8g_mckp_qad_gguf.json (en el repositorio)
