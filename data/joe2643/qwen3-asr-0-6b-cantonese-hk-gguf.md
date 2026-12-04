# joe2643/Qwen3-ASR-0.6B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK-GGUF es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla koelony/Qwen3-ASR-0.6B-Cantonese-HK, un ajuste fino del Qwen3-ASR-0.6B de Alibaba orientado especificamente al cantonés coloquial de Hong Kong (yue-HK) con cambio de codigo a ingles. Lo publica el desarrollador independiente joe2643 bajo el paraguas del proyecto Koelony, y resuelve el problema de la transcripcion precisa de habla cantonesa conversacional, un caso historicamente mal cubierto por los sistemas ASR multilingues genericos.

El modelo parte de una arquitectura Qwen3-ASR con 596.049.920 parametros (aproximadamente 0,6B) y se distribuye en cuantizaciones Q4_K_M, Q6_K y Q8_0 junto con un proyector multimodal mmproj separado, lo que permite ejecutarlo en llama.cpp (llama-server) y en aplicaciones de dictado offline. Su relevancia actual radica en que ofrece una tasa de error de caracteres (CER) muy inferior a whisper-large-v3 en todos los conjuntos de prueba cantoneses reportados, con un tamano de fichero de solo ~584 MB en la configuracion Q4_K_M + mmproj.

Incluye soporte nativo de hotwords (sesgo de vocabulario mediante contexto) con proteccion anti-parroting, salida en chino tradicional de Hong Kong y conservacion de palabras en ingles, lo que lo hace practico para comandos de voz cortos y transcripcion de reuniones en entornos reales de Hong Kong.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento de voz, exportado a GGUF) |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de ejemplo en llama-server) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; mmproj en Q8_0 |
| Idiomas soportados | yue (cantonés), zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo + mmproj; y variante single-file para transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-ASR-0.6B, un sistema ASR basado en transformer con proyector multimodal que procesa audio y genera texto. La version GGUF conserva la arquitectura del modelo base pero se exporta en formato llama.cpp, con un fichero de pesos cuantizado y un fichero mmproj separado que contiene el proyector de audio. Los pesos originales en BF16 para Transformers estan en koelony/Qwen3-ASR-0.6B-Cantonese-HK.

El ajuste fino se ha orientado a tres objetivos concretos segun la model card: comandos de voz cortos (por ejemplo 閂燈, 閂冷氣, 開燈), sesgo de hotwords mediante contexto con proteccion anti-parroting (0,0% de parroting en una suite de estres de 210 clips), y salida nativa en chino tradicional de Hong Kong (係, 喺, 嘅, 咗, 㗎, 閂) manteniendo las palabras en ingles en ingles. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La exportacion single-file para transcribe.cpp usa la arquitectura `qwen3_asr` con variante `qwen3-asr-0.6b` y metadatos que declaran 30 idiomas, incluyendo yue.

## Capacidades

- Reconocimiento automatico del habla en cantonés coloquial de Hong Kong (yue-HK), chino y ingles.
- Manejo de cambio de codigo cantones-ingles (code-switching) dentro de la misma frase.
- Salida en chino tradicional de Hong Kong con caracteres coloquiales correctos.
- Soporte de comandos de voz cortos con alta precision.
- Sesgo de vocabulario mediante hotwords pasadas en el mensaje de sistema, con proteccion anti-parroting.
- Generacion de transcripciones con etiqueta de idioma y texto tras `<asr_text>`.
- Compatibilidad con la API de chat completions de llama-server (entrada de audio en base64).
- Ejecucion offline en aplicaciones de dictado (Hex en macOS) mediante GGUF single-file.
- Capacidades multilingues limitadas a yue, zh y en.
- No se documentan capacidades de vision, audio generativo ni tool calling en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y actas en cantonés: el modelo transcribe audio de reuniones con cambio de codigo a ingles y salida en chino tradicional, adecuado para entornos corporativos de Hong Kong.
- Comandos de voz para domotica: entrenado especificamente para frases cortas como 閂燈 o 閂冷氣, se puede integrar en asistentes de hogar que necesitan reconocer ordenes breves con alta precision.
- Dictado offline en macOS: la variante single-file para Hex permite dictar sin conexion en un Apple M4 Max con un rendimiento medido de 49,8-51,7x en tiempo real de computo (~36,5-37,0x en tiempo real de reloj) con Q8_0.
- Subtitulado de contenido audiovisual cantones: util para generar subtitulos de videos, podcasts o retransmisiones con terminologia especifica gracias al sesgo de hotwords.
- Atencion al cliente por voz: integrable en sistemas de IVR o transcripcion de llamadas en centros de contacto de Hong Kong, con soporte de vocabulario personalizado por dominio.
- Investigacion linguistica y corpus: permite transcribir grandes volumenes de audio cantones para construir corpus anotados, con CER bajo en conjuntos como MDCC y Common Voice.
- Transcripcion de sesiones legislativas: el conjunto LegCo aparece en los benchmarks, lo que sugiere aplicabilidad a la transcripcion de actas parlamentarias de Hong Kong.

## Benchmarks y rendimiento

Resultados de Character Error Rate (CER, greedy, BF16 transformers) reportados en la model card:

| Conjunto de prueba | Qwen3-ASR-0.6B stock | Este modelo (0.6B-Cantonese-HK) | Qwen3-ASR-1.7B stock | 1.7B-Cantonese-HK v2 | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 6,10% | 5,70% | 4,20% | 3,95% | 20,97% |
| Common Voice yue | 6,84% | 5,12% | 5,46% | 3,86% | 36,44% |
| Common Voice 23 zh-HK | 9,55% | 6,44% | 7,65% | 5,09% | 41,76% |
| MDCC | 5,45% | 3,29% | 4,25% | 2,49% | 34,52% |
| LegCo (HK Legislative Council) | 8,81% | 7,62% | 7,22% | 7,16% | 32,15% |
| MCE (code-switching cantones-ingles) | 15,52% | 6,98% | 11,74% | 5,62% | 24,00% |

Verificacion con llama-server (llama.cpp 78ffbaa) sobre 60 clips de prueba (mce, cvhk, fleurs, mdcc, CER sin normalizacion de numeros): Q4_K_M 4,76%, Q6_K 4,52%, Q8_0 4,76%. El comando corto 閂燈 pasa con y sin contexto de hotwords, con 0,0% de parroting en la suite de estres de 210 clips.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 396.700.672 bytes (~378 MB) y el mmproj Q8_0 214.392.416 bytes (~204 MB), para un total de ~584 MB. El Q8_0 del modelo ocupa 639.442.944 bytes (~610 MB).
- GPU recomendadas: cualquier GPU consumer moderna puede ejecutarlo por su reducido tamano; se ha verificado en Apple M4 Max con Metal. No se especifican modelos de GPU dedicadas en la informacion disponible.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer con al menos ~1 GB de memoria libre, y tambien en CPU.
- Opciones de despliegue: llama.cpp (llama-server), Munia, transcribe.cpp y aplicaciones de dictado offline como Hex (macOS).
- Latencia y throughput: en Apple M4 Max con Metal y Q8_0 se midio 49,8-51,7x en tiempo real de computo (~36,5-37,0x en tiempo real de reloj). No se reportan datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en MCE (code-switching) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (0.6B-Cantonese-HK, Q4_K_M) | ~0,6B | 4096 | 6,98% (BF16) | Apache 2.0 | GGUF en HF |
| Qwen3-ASR-0.6B stock | ~0,6B | no disponible | 15,52% | no disponible en la informacion | HF |
| Qwen3-ASR-1.7B-Cantonese-HK v2 | ~1,7B | no disponible | 5,62% | no disponible en la informacion | GGUF en HF |
| whisper-large-v3 | no disponible | no disponible | 24,00% | no disponible en la informacion | HF |

El modelo supera claramente a whisper-large-v3 en todos los conjuntos cantoneses reportados y mejora al Qwen3-ASR-0.6B stock en todos ellos. La variante de 1,7B del mismo proyecto obtiene CER inferiores a costa de mayor tamano.

## Limitaciones y advertencias

- El modelo esta especializado en cantonés de Hong Kong; su rendimiento en otros dialectos del chino o en mandarin estandar no esta documentado en la informacion disponible.
- Los benchmarks se han medido en BF16 con transformers; las cifras con cuantizaciones GGUF pueden variar ligeramente (se reportan CER de 4,52-4,76% en la suite de 60 clips).
- No se documentan sesgos especificos ni evaluaciones de robustez ante ruido, acentos o audio de baja calidad.
- Riesgo de alucinacion o parroting mitigado con la funcion anti-parroting, pero no se garantiza en todos los escenarios.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3-ASR subyacente.
- El contexto de 4096 tokens limita la duracion de audio procesable por peticion; para audios largos sera necesario segmentar.
- La salida incluye prefijo de idioma y etiqueta `<asr_text>`; el consumidor debe parsear el texto posterior a la etiqueta.
- La variante single-file para transcribe.cpp y Hex es de terceros no afiliados; su soporte depende de esos proyectos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/joe2643/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Variante 1.7B GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Hex (dictado macOS): https://github.com/anomalyco/hex
