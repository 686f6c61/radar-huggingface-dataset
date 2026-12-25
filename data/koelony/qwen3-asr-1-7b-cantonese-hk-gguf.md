# koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-GGUF es la version cuantizada en formato GGUF de un modelo de reconocimiento automatico del habla (ASR) afinado por el desarrollador independiente koelony a partir de Qwen3-ASR-1.7B, con 1.720.574.976 parametros. El modelo esta especializado en cantonés coloquial de Hong Kong (yue-HK) con alternancia de codigo con ingles, es decir, transcripciones de habla real donde el hablante mezcla frases en cantonés con palabras o expresiones en ingles.

Su principal aportacion frente al Qwen3-ASR-1.7B original es que produce de forma nativa caracteres chinos tradicionales de Hong Kong y vocabulario coloquial autentico (係, 喺, 嘅, 咗, 㗎, entre otros), en lugar de derivar hacia chino simplificado o caracteres de cantonés continental. Ademas, la version v2.1 incorpora sesgo de vocabulario de contexto (biasing de hotwords y glosarios de dominio) y se distribuye en varios niveles de cuantizacion GGUF para ejecutarse en llama.cpp (llama-server) y en Munia.

La relevancia actual del modelo reside en que cubre un nicho poco servido: ASR fiable para cantonés de Hong Kong con mezcla ingl\u00e9s-cantones en produccion, con licencia Apache 2.0, pesos abiertos y una variante Q6_K_H recomendada que reduce los bucles de repeticion inducidos por cuantizacion manteniendo un consumo de memoria moderado (ficheros de entre 1,1 GB y 1,8 GB, mas el codificador de audio mmproj de unos 356 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-1.7B; incluye codificador de audio mmproj separado) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K (legado), Q6_K_H (recomendado), Q8_0; codificador de audio mmproj en Q8_0 |
| Idiomas soportados | yue (cantonés, yue-HK), zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 originales en Transformers en el repo base |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3-ASR-1.7B, un modelo de 1.720.574.976 parametros orientado a reconocimiento automatico del habla, afinado por koelony para cantonés coloquial de Hong Kong (yue-HK) con alternancia de codigo con ingles. La distribucion GGUF separa los pesos del modelo de un codificador de audio requerido (fichero mmproj) cuantizado a Q8_0, necesario para procesar la entrada de audio en llama.cpp. No se detallan en la informacion disponible ni la arquitectura interna exacta del transformer ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO).

La innovacion mas destacable es el sesgo de vocabulario de contexto (context / domain-vocabulary biasing) introducido en la version v2.1 (publicada el 14 de noviembre de 2026), que mejora el CER en comandos cortos con glosarios largos del 21,88 % al 7,19 % y reduce el "parroting" al 0,0 %. Ademas, la cuantizacion protegida Q6_K_H mantiene en Q8_0 los tensores token_embd y attn_v y en F16 la capa de salida, lo que elimina la mayoria de bucles de repeticion inducidos por cuantizacion en habla real, con un coste de unos 90 MiB adicionales y una mejora de 0,46 puntos porcentuales frente a Q6_K. El ajuste v2.1 mejora cinco de los seis conjuntos de prueba estandar en cantonés. Se han publicado revisiones anteriores (v1 y v2) con sus pesos disponibles.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) de alta precision para cantonés de Hong Kong (yue-HK), con CER del 3,89 % en FLEURS yue_hant_hk.
- Alternancia de codigo canton\u00e9s-ingl\u00e9s: mantiene las palabras en ingles en ingles y transcribe el resto en canton\u00e9s coloquial (CER del 5,52 % en el conjunto MCE).
- Salida nativa en chino tradicional de Hong Kong con vocabulario coloquial autentico (係, 喺, 嘅, 咗, 㗎, 閂, 撚, 屌), a diferencia del Qwen3-ASR-1.7B original.
- Sesgo de vocabulario de dominio y hotwords mediante el parametro `prompt` del endpoint `/v1/audio/transcriptions`: tasa de correccion del 50,00 % (recall del 89,67 % al 94,83 %) con 0,00 % de falsos positivos por distractores (0/4.400).
- Capacidad multiling\u00fce en yue, zh y en.
- Compatible con endpoints (tag endpoints_compatible) y con despliegue en llama-server y Munia.

## Casos de uso

- Transcripcion de reuniones y actas de consejos y parlamentos: el modelo logra un CER del 7,16 % en LegCo (Consejo Legislativo de Hong Kong), lo que permite transcribir sesiones oficiales con terminologia institucional y alternancia de codigo en ingles.
- Atencion al cliente en Hong Kong: permite convertir en texto llamadas y mensajes de voz donde el cliente habla canton\u00e9s con terminos en ingles (nombres de productos, numeros, direcciones) y el modelo conserva el vocabulario coloquial real.
- Subtitulado y accesibilidad de contenido multimedia: con 3,89 % de CER en FLEURS yue_hant_hk, es adecuado para generar subtitulos automaticos de videos en canton\u00e9s de Hong Kong mas precisos que whisper-large-v3 (20,97 %).
- Dictado y comandos por voz con vocabulario de dominio: la version v2.1 reduce el CER al 7,19 % en comandos cortos con glosarios largos, ideal para dictado de nombres propios, jerga medica, legal o de producto.
- Asistentes de agentes con herramientas: al soportar tool calling y sesgo de vocabulario por endpoint, puede integrarse en pipelines de voz donde el reconocimiento alimenta agentes que ejecutan acciones (reservas, busqueda, control de dispositivos).
- Investigacion en ASR multiling\u00fce y alternancia de codigo: el modelo y su pipeline de evaluacion (oratype_v2, entity_probe_v1) sirven como referencia para estudiar el rendimiento en mezcla canton\u00e9s-ingl\u00e9s.
- Analisis de conversaciones de call centers y transcripcion de archivos historicos en yue-HK, con despliegue local en llama.cpp sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados de Character Error Rate (CER, decodificacion greedy, BF16 en transformers):

| Conjunto de prueba | Qwen3-ASR-1.7B original | v1 | v2 | v2.1 (este modelo) | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 4,20 % | 4,00 % | 3,95 % | 3,89 % | 20,97 % |
| Common Voice yue | 5,46 % | 3,80 % | 3,86 % | 3,94 % | 36,44 % |
| Common Voice 23 zh-HK | 7,65 % | 5,18 % | 5,09 % | 5,02 % | 41,76 % |
| MDCC | 4,25 % | 2,53 % | 2,49 % | 2,47 % | 34,52 % |
| LegCo (Consejo Legislativo de Hong Kong) | 7,22 % | 7,17 % | 7,16 % | 7,16 % | 32,15 % |
| MCE (alternancia canton\u00e9s-ingl\u00e9s) | 11,74 % | 5,61 % | 5,62 % | 5,52 % | 24,00 % |

Comparativa de cuantizacion (llama-server Vulkan, v2.1):

| Modelo / cuantizacion | T1 pooled (1.292) L1_PURE_NEUTRAL | Delta vs v2.1 Q6_K | Delta vs v2.1 BF16 | gold_core_400 | T3 (200) oratype_v2 | t3_real (118) oratype_v2 |
|---|---:|---:|---:|---:|---:|---:|
| v2.1 PyTorch BF16 (referencia) | 12,33 % | -0,65 pt | ref | 11,64 % | 1,00 % | 5,08 % |
| v2.1 GGUF Q6_K (legado) | 12,98 % | ref | +0,65 pt | 12,69 % | 0,00 % | 4,24 % |
| v2.1 GGUF Q6_K_H (recomendado) | 12,52 % | -0,46 pt | +0,19 pt | 11,64 % | 0,50 % | 4,24 % |

Ademas, en la prueba de sesgo de entidades de Hong Kong (entity_probe_v1, 220 enunciados, 271 menciones, 20 distractores por enunciado), v2.1 GGUF alcanza un 50,00 % de tasa de correccion (recall del 89,67 % al 94,83 %) con 0,00 % de break-rate y 0,00 % de falsas copias por distractores (0/4.400).

## Requisitos de hardware

- VRAM estimada: entre 1,1 GB y 1,8 GB para los pesos segun cuantizacion (Q4_K_M: 1,10 GB; Q6_K_H recomendado: 1,51 GB; Q8_0: 1,83 GB), mas unos 356 MB del codificador de audio mmproj-Q8_0. El total ronda los 1,5 GB en Q4_K_M y los 2,2 GB en Q8_0.
- Cabe holgadamente en cualquier GPU de consumo actual: RTX 4090, RTX 4080, RTX 3080 o incluso tarjetas economicas con 4-6 GB de VRAM, y en Mac con Metal o en CPU.
- GPUs recomendadas: cualquier GPU con mas de 3 GB de VRAM o CPU con llava/llama.cpp; se ha evaluado en llama-server con backend Vulkan.
- Opciones de despliegue: llama.cpp (llama-server), Munia; los pesos BF16 originales pueden ejecutarse en Transformers con el repo koelony/Qwen3-ASR-1.7B-Cantonese-HK.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Rendimiento (CER yue/alternancia) | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK (este) | 1.720.574.976 | yue, zh, en | Apache 2.0 | FLEURS 3,89 %; MCE 5,52 % | GGUF (llama.cpp) y BF16 en HF |
| Qwen3-ASR-1.7B original | 1.700.000.000 (aprox.) | no disponible | no disponible en la informacion | FLEURS 4,20 %; MCE 11,74 % | BF16 en Transformers |
| whisper-large-v3 | no disponible | multi | Apache 2.0 (no indicado en la informacion proporcionada) | FLEURS 20,97 %; MCE 24,00 % | GGUF, Transformers |

El modelo supera a whisper-large-v3 en todas las pruebas de canton\u00e9s mostradas y mejora al Qwen3-ASR-1.7B original, especialmente en alternancia de codigo ingl\u00e9s-canton\u00e9s.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se especializa en canton\u00e9s de Hong Kong y su vocabulario coloquial; puede no ajustarse a variantes de canton\u00e9s continental o a registro formal de otros paises.
- Riesgo de alucinacion y bucles: la cuantizacion agresiva Q6_K puede provocar bucles de repeticion en habla real (12,98 % de MER en T1 frente al 12,33 % BF16); se recomienda usar Q6_K_H.
- Limitaciones de contexto o idioma: solo soporta yue, zh y en; la informacion no detalla la longitud de contexto ni el rendimiento fuera de estos idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; verificar la licencia del modelo base Qwen3-ASR-1.7B, no indicada en la informacion disponible.
- Caveat de produccion: el sesgo de vocabulario por `prompt` puede mejorar recall pero requiere validacion en corpus propio; no hay datos de latencia ni throughput publicados.
- El modelo y su evaluacion son mantenidos por un desarrollador independiente (koelony); los datos de benchmarks no estan contrastados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Pesos BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Sitio del autor: https://koelony.com
- GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- Revision v2: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF/tree/b1c3dc91
- Revision v1: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF/tree/1afe540def044173f7412dc72584f803b92bfa96
- Apoyo economico: https://buymeacoffee.com/joe2643
