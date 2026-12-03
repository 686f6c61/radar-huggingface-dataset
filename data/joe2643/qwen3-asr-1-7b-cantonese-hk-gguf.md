# joe2643/Qwen3-ASR-1.7B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático del habla (ASR) koelony/Qwen3-ASR-1.7B-Cantonese-HK, un ajuste fino de Qwen3-ASR-1.7B orientado específicamente al cantonés coloquial de Hong Kong (yue-HK) con code-switching inglés. Lo publica el usuario joe2643 bajo el paraguas del proyecto Koelony, y su propósito es ofrecer una alternativa que transcriba en chino tradicional de Hong Kong con vocabulario coloquial auténtico, en lugar de derivar a chino simplificado o a caracteres del cantonés continental como ocurre con el modelo base original.

El modelo resuelve un problema muy concreto: el Qwen3-ASR-1.7B original tiende a producir salidas en simplificado o a usar caracteres impropios del cantonés de Hong Kong, lo que degrada la fidelidad de las transcripciones en contextos reales (subtitulado, atención al cliente, actas). Esta versión incorpora además sesgo por contexto y vocabulario de hotwords, lo que permite mejorar la precisión sobre entidades y términos de dominio mediante un prompt.

Con 1.720.574.976 parámetros reales (aproximadamente 1,7 mil millones), licencia Apache 2.0 y pesos disponibles en varias cuantizaciones (Q4_K_M, Q6_K, Q6_K_H y Q8_0, más un codificador de audio mmproj en Q8_0), está pensado para desplegarse con llama.cpp (llama-server) y Munia. Su relevancia actual radica en que cubre un nicho lingüístico poco atendido con un modelo pequeño, desplegable en hardware modesto y con métricas de error publicadas frente a whisper-large-v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR derivado de Qwen3-ASR-1.7B; pesos en GGUF para llama.cpp) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q6_K_H (protegida, recomendada), Q8_0; mmproj en Q8_0 |
| Idiomas soportados | yue (cantonés, yue-HK), zh (chino), en (inglés, con code-switching) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura interna del modelo (tipo de encoder/decoder, mecanismo de atención, composición exacta del dataset de ajuste fino ni número de tokens de entrenamiento). Lo que sí se documenta es que se trata de un ajuste fino de Qwen3-ASR-1.7B para cantonés coloquial de Hong Kong con code-switching inglés, y que el modelo base original en BF16 está disponible en koelony/Qwen3-ASR-1.7B-Cantonese-HK.

La innovación técnica destacable es doble. Por un lado, la alineación con sesgo por contexto y vocabulario de dominio (hotword biasing), que según la model card reduce el CER del 21,88 % al 7,19 % en comandos cortos con glosarios largos y mantiene un 0,0 % de "parroting" (repetición espuria de términos del prompt). Por otro, la publicación de una cuantización protegida Q6_K_H que mantiene `token_embd` y `attn_v` en Q8_0 y la salida en F16, lo que elimina la mayoría de los bucles de repetición inducidos por cuantización sin necesidad de recurrir a Q8_0 completo. La versión documentada es v2.1 (2026-11-14), con la variante Q6_K_H añadida el 2026-11-21.

## Capacidades

- Reconocimiento automático del habla (transcripción) en cantonés de Hong Kong con salida en chino tradicional y vocabulario coloquial auténtico (係, 喺, 嘅, 咗, 㗎, 閂, 撚, 屌).
- Code-switching cantonés-inglés: mantiene las palabras en inglés en inglés en lugar de transliterarlas.
- Sesgo por contexto y vocabulario de hotwords mediante system-prompt o el parámetro `prompt` de la API OpenAI `/v1/audio/transcriptions`.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), lo que facilita su integración en clientes existentes.
- Soporte de `llama-server` de llama.cpp y de Munia como motores de inferencia.
- Capacidad conversacional (tag `conversational`) en el contexto de transcripción.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es un modelo especializado en ASR.

## Casos de uso

- Subtitulado automático de contenido audiovisual en cantonés de Hong Kong: el modelo genera transcripciones en chino tradicional con vocabulario coloquial, lo que evita la corrección manual de caracteres simplificados que impone el modelo base original.
- Actas y transcripción de reuniones del Consejo Legislativo de Hong Kong (LegCo): con un CER del 7,16 % en ese conjunto, es adecuado para generar borradores de actas que luego revisa un humano.
- Atención al cliente en centros de llamadas de Hong Kong: la transcripción de conversaciones con mezcla cantonés-inglés (CER del 5,52 % en MCE) permite alimentar sistemas de análisis de calidad y búsqueda sobre las llamadas.
- Dictado y comandos de voz con vocabulario de dominio: gracias al sesgo por hotwords, se pueden sesgar nombres de productos, entidades o jerga interna mediante el prompt, con una tasa de corrección del 50 % y sin falsos positivos por distractores.
- Investigación lingüística y corpus de habla cantonesa: la salida en tradicional de Hong Kong con vocabulario auténtico facilita la anotación y el análisis de fenómenos coloquiales.
- Despliegue en edge o en servidores modestos: al ser un modelo de 1,7 B en GGUF, puede ejecutarse en hardware de consumo para transcripción local sin enviar audio a la nube, útil por privacidad.
- Integración en pipelines de accesibilidad: generación de subtítulos en directo para personas con discapacidad auditiva en entornos de habla cantonesa.

## Benchmarks y rendimiento

Resultados de Character Error Rate (CER) en modo greedy con BF16 en `transformers`, según la model card:

| Conjunto de prueba | Qwen3-ASR-1.7B original | v1 | v2 | v2.1 (esta versión) | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (`yue_hant_hk`) | 4,20 % | 4,00 % | 3,95 % | 3,89 % | 20,97 % |
| Common Voice `yue` | 5,46 % | 3,80 % | 3,86 % | 3,94 % | 36,44 % |
| Common Voice 23 `zh-HK` | 7,65 % | 5,18 % | 5,09 % | 5,02 % | 41,76 % |
| MDCC | 4,25 % | 2,53 % | 2,49 % | 2,47 % | 34,52 % |
| LegCo (Consejo Legislativo de HK) | 7,22 % | 7,17 % | 7,16 % | 7,16 % | 32,15 % |
| MCE (code-switching cantonés-inglés) | 11,74 % | 5,61 % | 5,62 % | 5,52 % | 24,00 % |

Comparativa de cuantizaciones GGUF en `llama-server` con Vulkan (v2.1):

| Modelo / cuantización | T1 Pooled (1.292) ↓ | Δ vs Q6_K | Δ vs BF16 | gold_core_400 ↓ | T3 (200) ↓ | t3_real (118) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| v2.1 PyTorch BF16 (ref.) | 12,33 % | -0,65 pt | ref. | 11,64 % | 1,00 % | 5,08 % |
| v2.1 GGUF Q6_K (legado) | 12,98 % | ref. | +0,65 pt | 12,69 % | 0,00 % | 4,24 % |
| v2.1 GGUF Q6_K_H (recomendada) | 12,52 % | -0,46 pt | +0,19 pt | 11,64 % | 0,50 % | 4,24 % |

En sesgo de hotwords de entidades de Hong Kong sobre `entity_probe_v1` (220 enunciados, 271 menciones, 20 distractores por enunciado), la v2.1 GGUF alcanza una tasa de corrección del 50,00 % (recall del 89,67 % al 94,83 %), con 0,00 % de break-rate y 0,00 % (0 de 4.400) de falsa copia de distractores.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 1.107.404.736 bytes (~1,03 GiB); Q6_K, 1.417.750.464 bytes (~1,32 GiB); Q6_K_H, 1.507.332.032 bytes (~1,40 GiB); Q8_0, 1.834.422.208 bytes (~1,71 GiB). El codificador de audio mmproj Q8_0 ocupa 355.709.216 bytes (~0,33 GiB). El total en memoria para Q6_K_H más mmproj ronda los 1,7-1,8 GiB.
- GPU recomendadas: no se especifican modelos concretos en la información; el ejemplo de la model card usa `llama-server` con backend Vulkan, lo que sugiere compatibilidad con GPU de consumo con soporte Vulkan.
- Cabe en GPU de consumo: sí, por el tamaño de las cuantizaciones (inferior a 2 GiB de pesos), aunque no se detallan modelos concretos.
- Opciones de despliegue: `llama-server` de llama.cpp (con `-m`, `--mmproj`, `-c 4096`, `-np 1`) y Munia. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER representativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK-GGUF (v2.1) | 1,72 B | no disponible | 3,89 % (FLEURS yue); 5,52 % (MCE) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-ASR-1.7B (original) | 1,7 B | no disponible | 4,20 % (FLEURS yue); 11,74 % (MCE) | no disponible en la información | Hugging Face |
| whisper-large-v3 | no disponible en la información | no disponible | 20,97 % (FLEURS yue); 24,00 % (MCE) | no disponible en la información | Disponible |

El modelo supera claramente a whisper-large-v3 en todos los conjuntos cantoneses reportados y mejora al Qwen3-ASR-1.7B original de forma notable en code-switching (11,74 % a 5,52 %) y en Common Voice zh-HK (7,65 % a 5,02 %).

## Limitaciones y advertencias

- El modelo está especializado en cantonés de Hong Kong con code-switching inglés; su rendimiento en otros dialectos del chino o en cantonés continental no está documentado y podría degradarse.
- Riesgo de bucles de repetición inducidos por cuantización: la model card documenta que Q6_K estándar provoca ocasionalmente repeticiones en habla real (12,98 % MER en T1 frente a 12,33 % de BF16); se recomienda usar Q6_K_H o Q8_0.
- El sesgo por hotwords puede inducir copia espuria de términos del prompt; la model card reporta 0,00 % de falsos positivos en su evaluación, pero conviene validarlo en dominios propios.
- Riesgo de alucinación en audio con ruido, solapamiento de hablantes o acentos no representados en los conjuntos de prueba.
- No se dispone de información sobre sesgos demográficos, de género o de edad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base koelony/Qwen3-ASR-1.7B-Cantonese-HK y de Qwen3-ASR-1.7B.
- El repositorio ocupa 19,4 GB, aunque los ficheros individuales son pequeños; hay que descargar solo la cuantización y el mmproj necesarios.
- No se documentan requisitos de contexto ni límites de duración de audio; el ejemplo usa `-c 4096`.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/joe2643/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Repositorio GGUF del autor del modelo base: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demo en vivo: https://demo.koelony.com
- Página del proyecto: https://koelony.com/asr/
- GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Sitio del autor: https://koelony.com
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
