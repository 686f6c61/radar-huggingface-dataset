# koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) koelony/Qwen3-ASR-0.6B-Cantonese-HK, un fine-tuning de Qwen3-ASR-0.6B especializado en cantonés coloquial de Hong Kong (yue-HK) con cambio de codigo cantones-ingles. Lo publica el autor koelony (perfil joe2643) bajo licencia Apache 2.0 y esta pensado para su uso con llama.cpp (llama-server), Munia y, mediante conversiones adicionales, con transcribe.cpp y la app Hex en macOS.

El modelo resuelve el problema de la transcripcion de habla cantonesa real, con expresiones coloquiales, caracteres tradicionales propios de Hong Kong (系, 喺, 嘅, 咗, 㗎, 閂) y mezcla de ingles dentro de la frase, algo que los modelos multilingues genericos como Whisper resuelven con tasas de error muy superiores. Incluye soporte especifico para comandos de voz cortos y sesgo por palabras clave (hotwords) pasado por mensaje de sistema, con una estrategia anti-parroting verificada en una bateria de 210 clips contextuales.

Con aproximadamente 596 millones de parametros totales (repo base de 3,9 GB con todas las cuantizaciones), el modelo cabe en cualquier GPU de consumo e incluso en CPU. El paquete minimo Q4_K_M mas el proyector multimodal mmproj ocupa unos 584 MB, lo que lo hace adecuado para dictado en local, asistentes de voz y despliegues en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal para ASR (arquitectura Qwen3-ASR: modelo de lenguaje + proyector multimodal mmproj); en la conversion single-file de transcribe.cpp aparece como general.architecture = "qwen3_asr", stt.variant = "qwen3-asr-0.6b" |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de arranque de llama-server (-c 4096) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; proyector multimodal mmproj-Q8_0; GGUFs single-file en la subcarpeta transcribe-cpp |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles); salida nativa en chino tradicional de Hong Kong con cambio de codigo cantones-ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros para llama.cpp/Munia: modelo + mmproj; single-file GGUF para transcribe.cpp/Hex); pesos originales BF16 en koelony/Qwen3-ASR-0.6B-Cantonese-HK |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-0.6B, un modelo de reconocimiento de voz que combina un modelo de lenguaje tipo transformer con un proyector multimodal (mmproj) que transforma la entrada de audio en embeddings compatibles con el modelo de lenguaje. Sobre esa base, koelony ha realizado un fine-tuning orientado a cantonés coloquial de Hong Kong (yue-HK) con cambio de codigo cantones-ingles, entrenado con soporte dedicado para comandos de voz cortos (閂燈, 閂冷氣, 開燈) y sesgo de hotwords por contexto con estrategia anti-parroting. La salida es chino tradicional de Hong Kong, manteniendo las palabras en ingles en ingles.

Los pesos originales se publican en BF16 para Transformers; este repositorio contiene las conversiones GGUF para llama.cpp y Munia, ademas de conversiones single-file all-in-one para transcribe.cpp y la app Hex (macOS). En la model card se cita una verificacion con llama-server (llama.cpp 78ffbaa) sobre 60 clips de los conjuntos mce, cvhk, fleurs y mdcc con temperatura greedy, obteniendo CER sin normalizacion de numeros del 4,76% en Q4_K_M, 4,52% en Q6_K y 4,76% en Q8_0. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en cantonés coloquial de Hong Kong (yue-HK), con soporte de cambio de codigo cantones-ingles.
- Salida nativa en chino tradicional de Hong Kong (係, 喺, 嘅, 咗, 㗎, 閂) conservando las palabras en ingles sin traducir.
- Comandos de voz cortos, con ejemplos como 閂燈, 閂冷氣 y 開燈.
- Sesgo de vocabulario mediante hotwords pasados en el mensaje de sistema, con estrategia anti-parroting verificada (0,0% de parroting en 210 clips contextuales).
- Deteccion e indicacion de idioma en la salida: la respuesta incluye el idioma (por ejemplo, "language Cantonese") seguido de la etiqueta asr_text y la transcripcion.
- Compatibilidad con API de chat de llama-server (endpoints_compatible) recibiendo audio en base64 (formato wav) como tipo input_audio.
- Soporte multilingue de entrada en las lenguas declaradas: yue, zh y en.
- No se documentan en la informacion disponible capacidades de vision, razonamiento textual general, tool calling, agentes ni matematicas; la tarea es ASR.

## Casos de uso

- Dictado por voz offline en macOS: mediante los GGUFs single-file de la subcarpeta transcribe-cpp, convertidos con handy-computer/transcribe.cpp, se pueden importar directamente en apps de dictado sin conexion como Hex de anomalyco, con una ventana de contexto de 4096 tokens para frases largas.
- Control por voz de domotica domestica en Hong Kong: el modelo esta entrenado especificamente para comandos cortos como 閂燈, 開燈 o 閂冷氣, y el sesgo de hotwords permite fijar la lista de comandos esperados en el mensaje de sistema para reducir confusiones en reconocimiento.
- Transcripcion de reuniones y actas del Consejo Legislativo de Hong Kong: en la model card se reporta un CER del 7,62% en el conjunto LegCo con este modelo, frente al 32,15% de whisper-large-v3, lo que lo hace adecuado para transcribir sesiones formales con chino tradicional de Hong Kong.
- Atencion al cliente en centros de llamadas bilingues cantones-ingles: el modelo maneja naturalmente el cambio de codigo (CER del 6,98% en MCE frente al 15,52% del Qwen3-ASR-0.6B base), por lo que sirve para transcribir llamadas reales con terminos en ingles intercalados.
- Subtitulado de contenido audiovisual para audiencia de Hong Kong: la salida en chino tradicional con terminos en ingles sin traducir simplifica el flujo de subtitulado sin postprocesado de conversion de variantes de caracteres.
- Despliegue en servidor local con llama-server: el ejemplo de la model card arranca llama-server con -c 4096 -np 1 y expone una API compatible con /v1/chat/completions, lo que permite integrarlo en pipelines internos sin dependencias en la nube.
- Prototipado e investigacion de ASR cantones: al ser un modelo de 0,6B con licencia Apache 2.0 y pesos GGUF de pocos cientos de MB, permite entrenar variantes o evaluar tecnicas de hotwords y anti-parroting en hardware de consumo.
- Ingesta de audio en sistemas de transcripcion en CPU: el tamano del paquete minimo (~584 MB con Q4_K_M + mmproj) permite ejecutar transcripcion en equipos sin GPU dedicada usando llama.cpp.

## Benchmarks y rendimiento

Character Error Rate (CER) con decodificacion greedy en BF16 con Transformers, segun la model card:

| Test set | Qwen3-ASR-0.6B stock | Este (0.6B-Cantonese-HK) | Qwen3-ASR-1.7B stock | 1.7B-Cantonese-HK v2.1 | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 6,10% | 5,70% | 4,20% | 3,89% | 20,97% |
| Common Voice yue | 6,84% | 5,12% | 5,46% | 3,94% | 36,44% |
| Common Voice 23 zh-HK | 9,55% | 6,44% | 7,65% | 5,02% | 41,76% |
| MDCC | 5,45% | 3,29% | 4,25% | 2,47% | 34,52% |
| LegCo (HK Legislative Council) | 8,81% | 7,62% | 7,22% | 7,16% | 32,15% |
| MCE (Cantonese-English Code-Switching) | 15,52% | 6,98% | 11,74% | 5,52% | 24,00% |

Verificacion adicional con llama-server (llama.cpp 78ffbaa) sobre 60 clips en mce, cvhk, fleurs y mdcc, con CER sin normalizacion de numeros: Q4_K_M 4,76%, Q6_K 4,52%, Q8_0 4,76%. El comando corto 閂燈 pasa con y sin contexto de hotwords, y la bateria de estres de contexto de 210 clips reporta 0,0% de parroting.

## Requisitos de hardware

- VRAM estimada: el modelo Q4_K_M ocupa 396.700.672 bytes (~396 MB) y el mmproj Q8_0 214.392.416 bytes (~214 MB), en total unos 584 MB de pesos; Q6_K ocupa 495.102.976 bytes (~495 MB) y Q8_0 639.442.944 bytes (~639 MB), sumando el mmproj en todos los casos.
- Cabe en cualquier GPU de consumo con al menos 1-2 GB de VRAM libre; no se dispone de datos de latencia ni throughput medidos en GPU concretas.
- Al estar en formato GGUF para llama.cpp, tambien puede ejecutarse en CPU, en cuyo caso la memoria requerida son las mismas decenas o centenas de MB de pesos mas el estado de inferencia.
- Opciones de despliegue documentadas: llama.cpp (llama-server), Munia, y los GGUFs single-file para transcribe.cpp y Hex en macOS. No se mencionan despliegues con vLLM ni TGI para estos ficheros GGUF.
- El ejemplo de la model card usa llama-server con -c 4096 -np 1; no se documentan cuantificaciones mas agresivas que Q4_K_M ni mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER recomendado en la model card (FLEURS / CV yue / MCE / MDCC / LegCo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-Cantonese-HK-GGUF (este) | 596 M | 4096 tokens en llama-server | 5,70% / 5,12% / 6,98% / 3,29% / 7,62% | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-ASR-0.6B stock | no disponible en la informacion | no disponible | 6,10% / 6,84% / 15,52% / 5,45% / 8,81% | no disponible en la informacion | base original del fine-tuning |
| Qwen3-ASR-1.7B-Cantonese-HK-GGUF | no disponible (tier 1.7B de koelony) | no disponible | 3,89% / 3,94% / 5,52% / 2,47% / 7,16% (v2.1) | Apache 2.0 (mismo autor, segun la model card) | GGUF en Hugging Face |
| whisper-large-v3 | no disponible en la informacion | no disponible | 20,97% / 36,44% / 24,00% / 34,52% / 32,15% | no disponible en la informacion | modelo publicado por OpenAI, segun la comparativa de la model card |

## Limitaciones y advertencias

- Alcance linguistico restringido: el fine-tuning se centra en cantonés de Hong Kong con cambio de codigo a ingles; el comportamiento en otras variantes de chino o en idiomas fuera de yue, zh y en no esta documentado.
- Salida en chino tradicional de Hong Kong: los consumidores deben esperar esta variante de caracteres y no una salida en chino simplificado.
- La salida del servidor incluye el idioma y la etiqueta asr_text; es necesario parsear la parte posterior a dicha etiqueta para obtener la transcripcion limpia.
- Las evaluaciones reportadas no aplican normalizacion de numeros, por lo que las cifras de CER entre modelos pueden variar segun el preprocesado empleado.
- El uso de hotwords depende de pasar la lista en el mensaje de sistema; no se documentan garantias de comportamiento fuera de la bateria de estres anti-parroting descrita (210 clips).
- No se documenta el dataset de entrenamiento ni si existe algun filtro de sesgos o de contenido; el riesgo de alucinacion en audio ruidoso, dialectos no cubiertos o solapamientos de hablantes no esta cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; los proyectos de terceros citados (llama.cpp, transcribe.cpp, Hex, Munia) tienen sus propias condiciones y no estan afiliados a Koelony.
- Los ficheros GGUF de la raiz son de dos archivos (modelo + mmproj) y los de transcribe-cpp son single-file; mezclar formatos entre herramientas puede provocar errores de carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Pesos originales BF16: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Tier de 1.7B GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Subcarpeta transcribe-cpp (GGUFs single-file): https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF/tree/main/transcribe-cpp
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto ASR: https://koelony.com/asr/
- Sitio del autor: https://koelony.com
- GitHub del proyecto: https://github.com/koelony/qwen3-asr-cantonese-hk
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
- transcribe.cpp (conversor single-file): https://github.com/handy-computer/transcribe.cpp
