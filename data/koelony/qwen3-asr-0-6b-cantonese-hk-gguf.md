# koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) koelony/Qwen3-ASR-0.6B-Cantonese-HK, un fine-tuning del Qwen3-ASR-0.6B de Alibaba orientado a cantonés coloquial de Hong Kong (yue-HK) con cambio de codigo (code-switching) cantones-ingles. Lo publica el autor koelony y esta pensado para ejecutarse en llama.cpp (llama-server) y en Munia, asi como en proyectos de terceros como transcribe.cpp o Hex mediante los ficheros GGUF de un solo archivo.

El modelo resuelve un problema concreto: la transcripcion fiable de habla cantonesa coloquial de Hong Kong mezclada con ingles, incluyendo comandos de voz cortos y vocabulario personalizado mediante hotwords, con salida nativa en chino tradicional de Hong Kong (caracteres como 係, 喺, 嘅, 咗, 㗎, 閂) y manteniendo las palabras inglesas en ingles. Con 596.049.920 parametros y un peso total de unos 584 MB en la combinacion Q4_K_M mas mmproj, es relevante porque ofrece una alternativa compacta y de licencia Apache 2.0 frente a Whisper-large-v3 para cantonés, con errores de caracter notablemente menores en los conjuntos de prueba publicados.

La arquitectura base es la de Qwen3-ASR (modelo de lenguaje multimodal con codificador de audio y proyeccion mmproj), adaptada y cuantizada a GGUF. La longitud de contexto indicada en los ejemplos de ejecucion es de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo multimodal de audio y lenguaje, con proyector mmproj) |
| Parametros totales | 596.049.920 (0,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de llama-server) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (pesos del modelo) y mmproj Q8_0 |
| Idiomas soportados | yue (cantonés, yue-HK), zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Munia en dos ficheros; variante de fichero unico en transcribe-cpp/) |

Tamano de los ficheros publicados:

| Fichero | Cuantizacion | Tamano (bytes) |
|---|---|---:|
| Qwen3-ASR-0.6B-Cantonese-HK.Q4_K_M.gguf | Q4_K_M | 396.700.672 |
| Qwen3-ASR-0.6B-Cantonese-HK.Q6_K.gguf | Q6_K | 495.102.976 |
| Qwen3-ASR-0.6B-Cantonese-HK-Q8_0.gguf | Q8_0 | 639.442.944 |
| Qwen3-ASR-0.6B-Cantonese-HK.mmproj-Q8_0.gguf | Q8_0 (mmproj) | 214.392.416 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-0.6B, un modelo de reconocimiento del habla multimodal que combina un codificador de audio con un modelo de lenguaje y un proyector multimodal (mmproj en terminología llama.cpp). El fine-tuning se ha realizado sobre el checkpoint original y se distribuye primero en BF16 para Transformers (koelony/Qwen3-ASR-0.6B-Cantonese-HK) y despues cuantizado a GGUF para inferencia en llama.cpp. Los ficheros del repositorio son GGUF de dos archivos: los pesos del modelo y un mmproj-Q8_0 separado; en la subcarpeta transcribe-cpp/ se ofrecen variantes de un solo archivo para proyectos independientes de terceros.

Entre las innovaciones declaradas por el autor destacan el soporte dedicado de comandos de voz cortos (por ejemplo 閂燈, 閂冷氣, 開燈), el sesgo por hotwords mediante contexto en el mensaje de sistema con anti-parroting (0,0 % de copia literal del prompt en una bateria de 210 clips), y la salida nativa en chino tradicional de Hong Kong con preservacion de terminos ingleses. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en cantonés de Hong Kong (yue-HK), chino y ingles.
- Manejo de cambio de codigo cantones-ingles (conjunto MCE).
- Comandos de voz cortos con reconocimiento preciso de expresiones como 閂燈 o 開燈.
- Sesgo de vocabulario mediante hotwords pasados en el mensaje de sistema, con mecanismo anti-parroting para evitar repetir el propio prompt.
- Salida nativa en chino tradicional de Hong Kong (係, 喺, 嘅, 咗, 㗎, 閂) y terminos ingleses conservados en ingles.
- Interfaz conversacional compatible con la API de chat completions de llama-server (entradas de tipo input_audio en base64, temperatura 0).
- Salida con prefijo de idioma y marcador de transcripcion: el texto reconocido es la parte posterior al marcador asr_text.
- Uso en llama.cpp (llama-server), Munia, y mediante GGUF de fichero unico en transcribe.cpp y Hex (macOS).
- No se documentan capacidades adicionales como traduccion, diarizacion o vision.

## Casos de uso

- Transcripcion de llamadas y atencion al cliente en Hong Kong: el modelo reconoce cantonés coloquial con terminos ingleses intercalados, habituales en soporte tecnico y financiero, y devuelve texto en chino tradicional de Hong Kong listo para archivo o analisis.
- Subtitulado y actas de reuniones: permite transcribir sesiones del Consejo Legislativo de Hong Kong (conjunto LegCo evaluado) y reuniones corporativas en las que se mezcla cantonés e ingles.
- Asistentes de voz para domotica: los comandos cortos (閂燈, 閂冷氣, 開燈) y el sesgo por hotwords permiten construir interfaces de control por voz con latencia baja y sin falsos disparos por repeticion del prompt.
- Vocabulario personalizado en entornos especializados: las hotwords en el mensaje de sistema permiten sesgar el reconocimiento hacia nombres propios, marcas, terminologia juridica o medica y jerga interna.
- Despliegue en dispositivos de gama media: con unos 584 MB en Q4_K_M mas mmproj, se puede ejecutar en portatiles, mini-PC o Mac con llama-server y servir transcripciones locales sin enviar audio a la nube.
- Procesado por lotes de archivos de audio: integrable en pipelines en CI/CD o scripts que invocan la API de chat completions de llama-server con audio en base64 para transcribir archivadores completos.
- Investigacion en ASR cantonés: sirve como referencia reproducible (con hashes SHA-256 publicados) para comparar cuantizaciones Q4_K_M, Q6_K y Q8_0 frente al modelo en BF16.

## Benchmarks y rendimiento

Error de caracter (CER, decodificacion greedy) sobre los pesos BF16 en la revision fijada del benchmark:

| Conjunto de prueba | Qwen3-ASR-0.6B stock | Este (0.6B-Cantonese-HK) | Qwen3-ASR-1.7B stock | 1.7B-Cantonese-HK v2.1 | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 6,10 % | 5,70 % | 4,20 % | 3,89 % | 20,97 % |
| Common Voice yue | 6,84 % | 5,12 % | 5,46 % | 3,94 % | 36,44 % |
| Common Voice 23 zh-HK | 9,55 % | 6,44 % | 7,65 % | 5,02 % | 41,76 % |
| MDCC | 5,45 % | 3,29 % | 4,25 % | 2,47 % | 34,52 % |
| LegCo (Consejo Legislativo de Hong Kong) | 8,81 % | 7,62 % | 7,22 % | 7,16 % | 32,15 % |
| MCE (code-switching cantones-ingles) | 15,52 % | 6,98 % | 11,74 % | 5,52 % | 24,00 % |

Verificacion de las cuantizaciones GGUF con llama-server (llama.cpp 78ffbaa) sobre 60 clips de prueba de mce, cvhk, fleurs y mdcc, sin normalizacion de numeros:

| Cuantizacion | CER |
|---|---:|
| Q4_K_M | 4,76 % |
| Q6_K | 4,52 % |
| Q8_0 | 4,76 % |

Adicionalmente, el comando corto 閂燈 se supera con y sin contexto de hotwords, con 0,0 % de parroting del prompt en una bateria de estres de contexto de 210 clips.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,58 GB en Q4_K_M mas mmproj Q8_0 (396,7 MB + 214,4 MB), unos 0,68 GB en Q6_K mas mmproj y unos 0,82 GB en Q8_0 mas mmproj, segun los tamanos de fichero publicados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre es suficiente por tamano de pesos; para mayor throughput se recomiendan GPU de consumo como RTX 3060 o superiores, y en servidor A100, H100 o L40S si se necesita procesar muchos audios en paralelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo (RTX 2060 en adelante), y tambien en CPU o Apple Silicon, dado el reducido tamano del modelo.
- Opciones de despliegue: llama.cpp con llama-server (documentado por el autor, con ejemplo de contexto 4096 y -np 1), Munia, y GGUF de fichero unico en transcribe.cpp y Hex para macOS. No se documenta despliegue en vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER destacado (cantonés) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3-ASR-0.6B-Cantonese-HK (este, GGUF) | 0,6B | 4096 tokens en llama-server | 5,70 % FLEURS, 5,12 % CV yue, 6,98 % MCE | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-ASR-0.6B stock | 0,6B | no disponible | 6,10 % FLEURS, 6,84 % CV yue, 15,52 % MCE | no disponible en esta ficha | checkpoint base |
| Qwen3-ASR-1.7B-Cantonese-HK v2.1 | 1,7B | no disponible | 3,89 % FLEURS, 3,94 % CV yue, 5,52 % MCE | no disponible en esta ficha | GGUF separado del mismo autor |
| whisper-large-v3 | ~1,55B (large-v3) | no disponible | 20,97 % FLEURS, 36,44 % CV yue, 24,00 % MCE | no disponible en esta ficha | pesos ampliamente disponibles |

La comparativa muestra que el tier 0,6B-Cantonese-HK supera al Qwen3-ASR-0.6B original en los seis conjuntos de prueba y reduce drasticamente el error frente a whisper-large-v3 en cantonés, con un tamano diez veces menor que el tier 1,7B del mismo autor, que aun asi obtiene mejores CER.

## Limitaciones y advertencias

- El modelo esta especializado en cantonés de Hong Kong (yue-HK) con mezcla de ingles; su rendimiento fuera de ese dominio o en otros dialectos del chino no esta documentado.
- Los CER de la tabla de seis benchmarks corresponden a los pesos BF16; las cifras de las cuantizaciones GGUF se midieron sobre 60 clips y sin normalizacion de numeros, por lo que no son directamente comparables entre si.
- No se documentan sesgos conocidos, pero al ser un fine-tuning sobre Qwen3-ASR hereda los sesgos del modelo base, no evaluados en la informacion disponible.
- Riesgo de alucinacion o de repeticion del prompt mitigado con el mecanismo anti-parroting (0,0 % en la bateria de 210 clips), aunque no se garantiza en todos los dominios.
- La salida incluye un prefijo de idioma y un marcador; los consumidores deben extraer el texto posterior al marcador asr_text.
- No se documentan restricciones comerciales adicionales: la licencia es Apache 2.0, permisiva para uso comercial.
- Las variantes de fichero unico en transcribe-cpp/ pertenecen a proyectos de terceros no afiliados a Koelony; conviene verificar compatibilidad y version antes de usarlas en produccion.
- No se dispone de datos de latencia, throughput ni requisitos minimos de CPU/GPU medidos por el autor.

## Enlaces

- Modelo GGUF: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Modelo BF16 (Transformers): https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Tier 1,7B GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Sitio del autor: https://koelony.com
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Revision del benchmark (commit 4d272ac): https://github.com/koelony/qwen3-asr-cantonese-hk/blob/4d272acbef710178ef6a8fb710dbf436c9e98d28/README.md#benchmark
- Subcarpeta transcribe-cpp (GGUF de fichero unico): https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF/tree/main/transcribe-cpp
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- Apoyo al autor: https://buymeacoffee.com/joe2643
