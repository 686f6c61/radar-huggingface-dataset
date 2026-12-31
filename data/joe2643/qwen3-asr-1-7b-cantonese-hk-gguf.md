# joe2643/Qwen3-ASR-1.7B-Cantonese-HK-GGUF

## Resumen
Qwen3-ASR-1.7B-Cantonese-HK-GGUF es la distribucion en formato GGUF del modelo de reconocimiento automatico de voz Qwen3-ASR-1.7B-Cantonese-HK, afinado por el usuario joe2643 (proyecto Koelony) a partir del modelo base de koelony. Resuelve un problema muy concreto: la transcripcion de cantones coloquial de Hong Kong (yue-HK) con mezcla de ingles, un caso de code-switching que los modelos multilingues genericos suelen transcribir en chino simplificado o con caracteres de canton continental en lugar de chino tradicional hongkones. Con 1.720.574.976 parametros, el modelo se ofrece en cuatro cuantizaciones (Q4_K_M, Q6_K, Q6_K_H y Q8_0) mas el codificador de audio mmproj, listas para llama.cpp (llama-server) y Munia. La version 2.1 anade sesgo de vocabulario por contexto (hotwords) y reduce la tasa de error de caracteres (CER) hasta el 3,89 % en FLEURS yue_hant_hk, frente al 20,97 % de whisper-large-v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transductor multimodal de voz a texto, base Qwen3-ASR-1.7B) |
| Parametros totales | 1.720.574.976 (1,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q6_K_H (recomendada: token_embd Q8_0, attn_v Q8_0, output F16), Q8_0; mmproj en Q8_0 |
| Idiomas soportados | yue (canton hongkones, yue-HK), zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y Munia), con auditoria SHA-256 por fichero |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-ASR-1.7B y se ha afinado para canton coloquial de Hong Kong con code-switching ingles, produciendo nativamente chino tradicional hongkones (係, 喺, 嘅, 咗, 㗎, 閂, 撚, 屌) y manteniendo las palabras en ingles como tales. Incluye un codificador de audio independiente (mmproj-Q8_0, 355.709.216 bytes) obligatorio para la inferencia. La version 2.1 introduce alineacion de sesgo de contexto/dominio (listas de vocabulario o hotwords) que, segun el autor, baja el CER en comandos cortos con glosarios largos del 21,88 % al 7,19 % y reduce la «repeticion por eco» (parroting) al 0,0 %. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La optimizacion Q6_K_H esta disenada para evitar los bucles de repeticion que aparecen en Q6_K estandar al cuantizar agresivamente token_embd y attn_v.

## Capacidades
- Reconocimiento automatico de voz (speech-to-text) de canton de Hong Kong con salida en chino tradicional y vocabulario coloquial autentico.
- Code-switching canton-ingles, manteniendo los terminos ingleses en ingles.
- Sesgo de vocabulario por contexto y hotwords para dominios especificos.
- Transcripcion conversacional (tag conversational en el Hub).
- Soporte multilingue en yue, zh y en.
- Ejecucion local via llama.cpp (llama-server), endpoints compatibles y Munia.

## Casos de uso
- Atencion al cliente en centros de llamadas de Hong Kong: transcripcion de conversaciones multi-turno en canton coloquial con terminos ingleses de producto, algo que los modelos genericos malinterpretan o pasan a chino simplificado.
- Subtitulado y actas de reuniones en hongkongueses bilingues: convertir audio de juntas o sesiones en texto en chino tradicional con terminologia inglesa intacta.
- Analisis de debates legislativos: el benchmark LegCo (7,16 % CER) indica utilidad para transcribir sesiones del Consejo Legislativo de Hong Kong.
- Asistentes de voz para moviles en entorno consumer: los ficheros Q4_K_M (1,10 GB) y Q6_K_H (1,51 GB) permiten inferencia local en GPUs modestas o CPU.
- Sistema de comandos por voz con vocabulario cerrado: el sesgo de contexto reduce el CER en comandos cortos con glosarios largos del 21,88 % al 7,19 %, util para control de dispositivos o kioscos.
- Investigacion sobre recursos limitados para lenguas de baja cobertura: base abierta (Apache-2.0) en GGUF para experimentar con cuantizacion, code-switching y dialectos del canton.

## Benchmarks y rendimiento
CER medido en BF16 (transformers), decodificacion greedy:

| Conjunto de prueba | Qwen3-ASR-1.7B stock | v1 | v2 | v2.1 (este) | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 4,20 % | 4,00 % | 3,95 % | 3,89 % | 20,97 % |
| Common Voice yue | 5,46 % | 3,80 % | 3,86 % | 3,94 % | 36,44 % |
| Common Voice 23 zh-HK | 7,65 % | 5,18 % | 5,09 % | 5,02 % | 41,76 % |
| MDCC | 4,25 % | 2,53 % | 2,49 % | 2,47 % | 34,52 % |
| LegCo (Consejo Legislativo de HK) | 7,22 % | 7,17 % | 7,16 % | 7,16 % | 32,15 % |
| MCE (canton-ingles code-switching) | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa de cuantizaciones GGUF (llama-server Vulkan) sobre T1 (1.292) y otros conjuntos:

| Modelo/cuantizacion | T1 Pooled L1_PURE_NEUTRAL | Δ vs v2.1 Q6_K | gold_core_400 | T3 (200) oratype_v2 | t3_real (118) oratype_v2 |
|---|---:|---:|---:|---:|---:|
| v2.1 PyTorch BF16 (ref.) | 12,33 % | -0,65 pt | 11,64 % | 1,00 % | 5,08 % |
| v2.1 GGUF Q6_K (legacy) | 12,98 % | ref | 12,69 % | 0,00 % | 4,24 % |
| v2.1 GGUF Q6_K_H (recomendada) | 12,52 % | -0,46 pt | 11,64 % | 0,50 % | 4,24 % |

## Requisitos de hardware
- VRAM estimada: ~1,1 GB para Q4_K_M, ~1,5 GB para Q6_K_H, ~1,8 GB para Q8_0, mas ~356 MB del codificador mmproj-Q8_0.
- Cabe en GPU consumer (GTX/RTX con 4 GB o incluso 2 GB en Q4_K_M) y en CPU via llama.cpp.
- GPUs recomendadas: ninguna especifica indicada; el autor reporta mediciones con llama-server sobre Vulkan, por lo que cualquier GPU con soporte Vulkan es adecuada.
- Despliegue: llama.cpp (llama-server), Munia, endpoints compatibles; transformadores para los pesos BF16 originales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLEURS yue | Common Voice yue | Licencia |
|---|---:|---:|---:|---:|---|
| Qwen3-ASR-1.7B-Cantonese-HK-GGUF (v2.1) | 1,7 B | no disponible | 3,89 % | 3,94 % | Apache-2.0 |
| Qwen3-ASR-1.7B (stock) | 1,7 B | no disponible | 4,20 % | 5,46 % | no disponible |
| whisper-large-v3 | no disponible | no disponible | 20,97 % | 36,44 % | MIT (segun la referencia, no disponible en el material) |

El modelo afinado supera al Qwen3-ASR-1.7B original en FLEURS y Common Voice y reduce drasticamente el error frente a whisper-large-v3. No queda claro en la informacion disponible el tamano exacto de whisper-large-v3, por lo que no se compara en parametros.

## Limitaciones y advertencias
- El modelo esta especializado en canton de Hong Kong (yue-HK) con code-switching ingles; el rendimiento fuera de ese dominio no esta documentado.
- En la columna MCE (code-switching) de los benchmarks del autor no aparecen cifras en el material disponible.
- Riesgo de alucinacion y bucles de repeticion: el propio autor documenta bucles de repeticion en Q6_K estandar (12,98 % MER en T1), mitigados con Q6_K_H pero no eliminados (12,52 % frente a 12,33 % de BF16).
- La cuantizacion Q4_K_M y Q6_K degrade la precision frente a BF16 (diferencia de +0,19 pt a +0,65 pt en T1 segun la cuantizacion), a tener en cuenta en produccion.
- Licencia Apache-2.0 del repo GGUF; los derechos del modelo base pueden aplicar por separado.
- No hay datos sobre sesgos, longitud de contexto maxima ni rendimiento en lenguas distintas de yue, zh y en.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/joe2643/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Modelo base en Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Pagina del proyecto: https://koelony.com/asr/
- Demo en vivo: https://demo.koelony.com
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Web del autor: https://koelony.com
- Apoyo al autor: https://buymeacoffee.com/joe2643
