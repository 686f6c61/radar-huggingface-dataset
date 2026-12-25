# joe2643/Qwen3-ASR-1.7B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-GGUF es la distribucion en formato GGUF del modelo de reconocimiento automatico del habla (ASR) koelony/Qwen3-ASR-1.7B-Cantonese-HK, un fine-tune de Qwen3-ASR-1.7B orientado a cantonés coloquial de Hong Kong (yue-HK) con cambio de codigo castellano-ingles (code-switching). Lo publica el usuario joe2643 dentro del proyecto Koelony y esta pensado para ejecutarse en llama.cpp (llama-server) y en Munia, no solo en el ecosistema Transformers original.

El problema que resuelve es especifico: el Qwen3-ASR-1.7B original suele transcribir en chino simplificado o en caracteres de cantonés continental (por ejemplo, 噶 o 捻) en lugar de chino tradicional de Hong Kong. Este modelo emite de forma nativa tradicional de Hong Kong con vocabulario coloquial autentico y mantiene las palabras en ingles sin traducir, ademas de soportar sesgo de vocabulario por contexto y hotwords.

Es relevante ahora porque combina un encoder de audio compacto con pesos cuantizados de ~1,1 a 1,8 GB que caben en GPU de consumo, y porque la version v2.1 mejora el sesgo de vocabulario y reduce drásticamente el error en comandos cortos con glosarios largos (CER de 21,88 % a 7,19 %, con 0,0 % de parroting). El repositorio acumula mas de 10.000 descargas y un total de 19,4 GB entre todos sus ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (derivada de Qwen3-ASR-1.7B, encoder de audio mas decodificador de texto, seguida de cuantizacion GGUF) |
| Parametros totales | 1.720.574.976 (~1,72 mil millones), segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q6_K_H (recomendada), Q8_0; mmproj en Q8_0 |
| Idiomas soportados | yue (cantonés yue-HK), zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y mmproj GGUF para el encoder de audio; los pesos BF16 originales estan en el repo base |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo mas alla de que es un fine-tune de Qwen3-ASR-1.7B, un modelo de speech-to-text de Qwen. El repo base koelony/Qwen3-ASR-1.7B-Cantonese-HK contiene los pesos BF16 en formato Transformers y el repo aqui descrito contiene unicamente las conversiones a GGUF para llama.cpp. El pipeline declarado en el Hub es automatic-speech-recognition.

La innovacion principal es el ajuste fino sobre cantonés coloquial de Hong Kong con cambio de codigo a ingles, mas la alineacion de sesgo de vocabulario por contexto. La version v2.1 (14 de noviembre de 2026) incorpora esa alineacion y el 21 de noviembre de 2026 anade la variante protegida Q6_K_H. Esta cuantizacion mantiene token_embd y attn_v en Q8_0 y la salida en F16, evitando los bucles de repeticion que aparecen en Q6_K estandar sobre habla real (MER de 12,98 % en T1 frente a 12,33 % de BF16, mientras Q6_K_H baja a 12,52 %).

## Capacidades

- Reconocimiento automatico del habla en cantonés de Hong Kong (yue-HK) con salida en chino tradicional de Hong Kong, no en simplificado.
- Vocabulario coloquial autentico (係, 喺, 嘅, 咗, 㗎, 閂, 撚, 屌) en lugar de caracteres de cantonés continental.
- Cambio de codigo (code-switching) cantonés-ingles: mantiene las palabras en ingles en ingles. En el conjunto MCE baja el CER a 5,52 % frente a 5,46 % del modelo base en Common Voice.
- Sesgo de vocabulario por contexto y hotwords mediante el parametro prompt de /v1/audio/transcriptions. En la sonda entity_probe_v1 (220 enunciados, 271 menciones, 20 distractores por enunciado) alcanza un 50,00 % de fix-rate, eleva la recall de 89,67 % a 94,83 %, con 0,00 % de break-rate y 0,00 % de copia falsa de distractores (0/4.400).
- Ejecucion en llama-server y Munia, con compatibilidad de endpoints (tag endpoints_compatible).
- Modo conversacional segun la etiqueta conversational del Hub.
- No se documentan capacidades de razonamiento, generacion de codigo, matematicas, vision, tool calling ni agentes; es un modelo de ASR.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en Hong Kong: el modelo emite chino tradicional con vocabulario coloquial y conserva los terminos en ingles que los clientes mezclan en la conversacion, lo que evita post-procesado de normalizacion. Adecuado por el CER de 3,94 % en Common Voice yue y 5,02 % en Common Voice 23 zh-HK.
- Subtitulado de contenido audiovisual de Hong Kong: la salida en tradicional de Hong Kong con caracteres coloquiales permite publicar subtitulos directamente, sin la revision manual que exige el modelo base por su tendencia a simplificado.
- Comandos de voz con vocabulario de dominio cerrado: con el sesgo de hotwords y contexto, el CER sobre comandos cortos con glosarios largos baja de 21,88 % a 7,19 % y sin parroting, lo que lo hace util en dispositivos con listas de nombres o termos especificos.
- Transcripcion de actas del Consejo Legislativo de Hong Kong (LegCo): el modelo mantiene un CER de 7,16 % en ese conjunto, frente a 32,15 % de whisper-large-v3, por lo que es viable en archivo parlamentario de larga duracion.
- Integracion en pipelines de desarrollo: se ejecuta con llama-server en endpoints compatibles (/v1/audio/transcriptions), de modo que puede insertarse en servicios existentes sin reescribir la capa de inferencia.
- Despliegue en dispositivos con recursos limitados: la cuantizacion Q4_K_M ocupa aproximadamente 1,11 GB, lo que permite inferencia en portatiles y mini-PCs sin GPU dedicada.
- Evaluacion de calidad de transcripcion en cantonés: el repo incluye scripts de cliente y evaluacion en GitHub, lo que facilita reproducir los seis conjuntos de prueba documentados.

## Benchmarks y rendimiento

Resultados de Character Error Rate con decodificacion greedy en BF16 con transformers (menor es mejor):

| Conjunto | Qwen3-ASR-1.7B base | v1 | v2 | v2.1 | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 4,20 % | 4,00 % | 3,95 % | 3,89 % | 20,97 % |
| Common Voice yue | 5,46 % | 3,80 % | 3,86 % | 3,94 % | 36,44 % |
| Common Voice 23 zh-HK | 7,65 % | 5,18 % | 5,09 % | 5,02 % | 41,76 % |
| MDCC | 4,25 % | 2,53 % | 2,49 % | 2,47 % | 34,52 % |
| LegCo | 7,22 % | 7,17 % | 7,16 % | 7,16 % | 32,15 % |
| MCE (code-switching) | 11,74 % | 5,61 % | 5,62 % | 5,52 % | 24,00 % |

Comparacion de cuantizaciones GGUF con llama-server Vulkan frente a la referencia PyTorch BF16:

| Variante | T1 Pooled (1.292) L1_PURE_NEUTRAL | Delta vs Q6_K | Delta vs BF16 | gold_core_400 | T3 (200) oratype_v2 | t3_real (118) |
|---|---:|---:|---:|---:|---:|---:|
| v2.1 PyTorch BF16 (ref.) | 12,33 % | -0,65 pt | ref. | 11,64 % | 1,00 % | 5,08 % |
| v2.1 GGUF Q6_K (antigua) | 12,98 % | ref. | +0,65 pt | 12,69 % | 0,00 % | 4,24 % |
| v2.1 GGUF Q6_K_H (recomendada) | 12,52 % | -0,46 pt | +0,19 pt | 11,64 % | 0,50 % | 4,24 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros de modelos de lenguaje) en la informacion disponible; el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM en funcion de la cuantizacion: Q4_K_M ~1,11 GB; Q6_K ~1,42 GB; Q6_K_H ~1,51 GB; Q8_0 ~1,83 GB. Hay que anadir el fichero mmproj-Q8_0 (~0,36 GB) mas el uso de la KV cache y el buffering de audio, no cuantificado en la documentacion.
- GPU recomendadas: no se publica una lista oficial; por tamano de pesos, cualquier GPU con 3 a 4 GB de VRAM libre es suficiente. En la evaluacion se uso llama-server con backend Vulkan.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 4 GB o mas (por ejemplo RTX 3050, RTX 4060 o superiores), aunque el autor no da cifras de latencia por tarjeta.
- Opciones de despliegue: llama-server (llama.cpp), Munia y, para los pesos BF16 originales, el ecosistema Transformers del repo base. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible. No se aportan tasas de aceptacion, RTF ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | CER FLEURS yue | CER MCE | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK-GGUF (v2.1) | ~1,72 B | yue, zh, en | Apache 2.0 | 3,89 % | 5,52 % | GGUF en Hub |
| Qwen/Qwen3-ASR-1.7B (stock) | 1,7 B (repo base) | no disponible | no disponible en la informacion | 4,20 % | 11,74 % | no disponible |
| whisper-large-v3 | no disponible | multilingue | no disponible en la informacion | 20,97 % | 24,00 % | no disponible |

En los seis conjuntos evaluados el modelo supera claramente a whisper-large-v3, con reducciones de CER de entre 17 y 36 puntos, y mejora al Qwen3-ASR-1.7B base sobre todo en code-switching (11,74 % a 5,52 %) y en Common Voice 23 zh-HK (7,65 % a 5,02 %). La comparativa de parametros y licencias de los alternativos no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: como fine-tune sobre un unico dialecto y dominio geografico (cantonés de Hong Kong), puede degradarse en hablantes de cantonés de otras regiones o en registros formales de chino mandarin.
- Riesgo de alucinacion: la model card menciona explicitamente bucles de repeticion en cuantizaciones agresivas; en Q6_K estandar se observaron bucles en habla real (MER 12,98 % frente a 12,33 % en BF16). Se recomienda usar Q6_K_H o superior y evitar Q4_K_M si la precision es critica.
- El parametro de hotwords puede provocar copia indebida de terminos del prompt; los resultados reportados son 0,00 % de distractores copiados, pero conviene validar en el dominio propio.
- Longitud de contexto no documentada: limita la estrategia de troceado en audios largos (LegCo y similares).
- Restricciones de licencia: Apache 2.0, sin restriccion de uso comercial conocida en la informacion disponible, sujeta a los terminos de la licencia del modelo base koelony/Qwen3-ASR-1.7B-Cantonese-HK, no detallados.
- Versionado: el repo es la cuantizacion GGUF; el autor mantiene las versiones v1 y v2 en revisiones concretas. En produccion conviene fijar una revision y verificar los SHA-256 listados.
- Repo de 19,4 GB por almacenar todas las cuantizaciones; el despliegue debe descargar solo los ficheros necesarios.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/joe2643/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Revision v2: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF/tree/b1c3dc91
- Revision v1: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF/tree/1afe540def044173f7412dc72584f803b92bfa96
- GitHub del proyecto: https://github.com/koelony/qwen3-asr-cantonese-hk
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Web del autor: https://koelony.com
- Apoyo al autor: https://buymeacoffee.com/joe2643
