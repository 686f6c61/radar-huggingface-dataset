# koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK-GGUF es una version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) koelony/Qwen3-ASR-0.6B-Cantonese-HK, un ajuste fino del modelo Qwen3-ASR-0.6B de Alibaba especializado en cantonés coloquial de Hong Kong (yue-HK) con cambio de codigo a ingles. Lo desarrolla el autor independiente koelony (usuario @joe2643) y resuelve el problema de la transcripcion precisa de habla cantonesa conversacional, un dominio historicamente mal cubierto por los sistemas ASR genericos, incluyendo whisper-large-v3.

El modelo parte de una arquitectura Qwen3-ASR de aproximadamente 596 millones de parametros (segun los pesos safetensors del modelo base) y se distribuye en cuantizaciones Q4_K_M, Q6_K y Q8_0, con un archivo mmproj separado para el codificador de audio. El paquete completo Q4_K_M + mmproj ocupa unos 584 MB, lo que permite ejecucion en CPU y en GPU de consumo. Soporta tres idiomas declarados (yue, zh, en) y esta publicado bajo licencia Apache 2.0.

Su relevancia actual radica en que ofrece una alternativa compacta y de alta precision (CER de un solo digito en varios conjuntos de prueba) frente a modelos mucho mayores como whisper-large-v3, con soporte nativo de caracteres tradicionales de Hong Kong, sesgo de hotwords anti-parroting y compatibilidad con llama.cpp, Munia y transcribe.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder de audio + decoder tipo transformer), exportada a GGUF |
| Parametros totales | 596.049.920 (~0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de ejemplo en llama-server con -c 4096) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; mmproj en Q8_0; variante single-file para transcribe.cpp |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles); metadatos indican 30 idiomas en la variante single-file |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: modelo + mmproj; y single-file en subcarpeta transcribe-cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-ASR-0.6B, un sistema ASR multimodal que combina un encoder de audio con un decoder de lenguaje. La exportacion a GGUF emplea la arquitectura `qwen3_asr` y requiere un archivo mmproj separado para procesar la entrada de audio en llama.cpp. En la variante single-file para transcribe.cpp se usa `general.architecture = "qwen3_asr"` y `stt.variant = "qwen3-asr-0.6b"`, sin mmproj independiente.

El ajuste fino se centro en cantonés coloquial de Hong Kong, con soporte dedicado a comandos de voz cortos (por ejemplo `閂燈`, `閂冷氣`, `開燈`) y a un mecanismo de sesgo de hotwords anti-parroting que evita que el modelo repita el vocabulario del contexto en la transcripcion. El modelo emite de forma nativa caracteres tradicionales de Hong Kong (`係`, `喺`, `嘅`, `咗`, `㗎`, `閂`) y conserva las palabras en ingles en ingles. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Reconocimiento automatico del habla en cantonés de Hong Kong (yue-HK), chino y ingles, con manejo de cambio de codigo cantones-ingles (conjunto MCE).
- Transcripcion con salida en caracteres tradicionales de Hong Kong y preservacion de terminos en ingles.
- Soporte de comandos de voz cortos entrenados especificamente.
- Sesgo de vocabulario mediante hotwords pasadas en el mensaje `system`, con comportamiento anti-parroting verificado (0,0 % de parroting en una suite de estres de 210 clips).
- Salida con prefijo de idioma y etiqueta `<asr_text>`; la transcripcion es la parte posterior a esa etiqueta.
- Compatibilidad con la API de chat completions de llama-server (entrada `input_audio` en base64).
- Ejecucion en llama.cpp, Munia, transcribe.cpp y la app Hex (macOS) mediante GGUF single-file.
- Capacidades de vision, audio generativo o tool calling: no disponibles (es un modelo ASR, no un LLM general).

## Casos de uso

- Transcripcion de reuniones y actas en cantonés: el modelo procesa audio con contexto de 4096 tokens y produce texto en caracteres tradicionales de Hong Kong, adecuado para documentar sesiones del Consejo Legislativo (LegCo) u organismos similares.
- Subtitulado de contenido audiovisual: con un CER del 5,12 % en Common Voice yue, es viable para generar subtitulos en cantonés y en ingles en videos con cambio de codigo.
- Dictado offline en macOS: mediante el GGUF single-file para Hex o transcribe.cpp, permite dictado sin conexion en un Apple M4 Max con un rendimiento medido de 49,8-51,7x en tiempo real de computo.
- Control por voz de dispositivos del hogar: los comandos cortos entrenados (`閂燈`, `開燈`, `閂冷氣`) permiten integrar el modelo en asistentes locales de domotica con latencia baja.
- Atencion al cliente en centros de llamadas de Hong Kong: la combinacion de cantonés coloquial, ingles y hotwords permite transcribir conversaciones telefonicas y extraer terminos de negocio especificos.
- Investigacion linguistica y creacion de corpus: el CER del 3,29 % en MDCC y del 7,62 % en LegCo lo hacen util para anotar grandes volumenes de audio cantones con supervision limitada.
- Integracion en pipelines de transcripcion por lotes: al ocupar solo ~584 MB en Q4_K_M, se puede desplegar en servidores modestos o en CPU para procesar archivos en paralelo.

## Benchmarks y rendimiento

Resultados de Character Error Rate (CER, greedy, BF16 transformers), menores es mejor:

| Conjunto de prueba | Qwen3-ASR-0.6B original | Este modelo (0.6B-Cantonese-HK) | Qwen3-ASR-1.7B original | 1.7B-Cantonese-HK v2 | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 6,10 % | 5,70 % | 4,20 % | 3,95 % | 20,97 % |
| Common Voice yue | 6,84 % | 5,12 % | 5,46 % | 3,86 % | 36,44 % |
| Common Voice 23 zh-HK | 9,55 % | 6,44 % | 7,65 % | 5,09 % | 41,76 % |
| MDCC | 5,45 % | 3,29 % | 4,25 % | 2,49 % | 34,52 % |
| LegCo (Consejo Legislativo de HK) | 8,81 % | 7,62 % | 7,22 % | 7,16 % | 32,15 % |
| MCE (cambio de codigo cantones-ingles) | 15,52 % | 6,98 % | 11,74 % | 5,62 % | 24,00 % |

Verificacion con llama-server (llama.cpp `78ffbaa`) sobre 60 clips de prueba (mce, cvhk, fleurs, mdcc, CER sin normalizacion de numeros): Q4_K_M 4,76 %, Q6_K 4,52 %, Q8_0 4,76 %. El comando corto `閂燈` pasa con y sin contexto de hotwords (0,0 % de parroting en la suite de 210 clips). Throughput en Apple M4 Max Metal con Q8_0: 49,8-51,7x en tiempo real de computo (~36,5-37,0x en tiempo real de reloj).

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 396,7 MB y el mmproj Q8_0 214,4 MB (~584 MB en total); Q6_K 495,1 MB; Q8_0 639,4 MB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: funciona en CPU y en GPU de gama baja; probado con Metal en Apple M4 Max. No se especifican requisitos de A100 o H100 porque el modelo no los necesita.
- GPU de consumo: si, cabe en cualquier GPU con 1-2 GB de VRAM libre, e incluso en CPU pura.
- Opciones de despliegue: llama.cpp (`llama-server`), Munia, transcribe.cpp y la app Hex (macOS) mediante el GGUF single-file.
- Latencia y throughput: 49,8-51,7x en tiempo real de computo (~36,5-37,0x de reloj) en Apple M4 Max con Q8_0; no se publican cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER MCE | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (0.6B-Cantonese-HK) | ~0,6 B | 4096 tokens | 6,98 % | Apache 2.0 | GGUF en HF |
| Qwen3-ASR-0.6B original | ~0,6 B | no disponible | 15,52 % | no disponible | HF |
| Qwen3-ASR-1.7B-Cantonese-HK v2 | ~1,7 B | no disponible | 5,62 % | no disponible | GGUF en HF |
| whisper-large-v3 | no disponible | no disponible | 24,00 % | no disponible | HF |

El modelo supera al Qwen3-ASR-0.6B original en todos los conjuntos de prueba y reduce el CER en MCE de 15,52 % a 6,98 %. Frente al tier de 1,7 B, este modelo es peor en precision pero mucho mas ligero. Frente a whisper-large-v3, la mejora es muy amplia en todos los conjuntos (por ejemplo, 5,12 % frente a 36,44 % en Common Voice yue).

## Limitaciones y advertencias

- El modelo esta especializado en cantonés de Hong Kong; su rendimiento en otros dialectos del chino o en cantonés de otras regiones no esta documentado.
- Los benchmarks se han medido en BF16 con transformers; las cifras en GGUF (Q4_K_M, Q6_K, Q8_0) proceden de una muestra reducida de 60 clips, por lo que pueden no ser representativas de todos los dominios.
- El CER en LegCo (7,62 %) es el mas alto entre los conjuntos de prueba, lo que sugiere mayor dificultad en audio formal o con ruido de sala.
- No se detalla el dataset de entrenamiento ni posibles sesgos; al ser un ajuste fino de Qwen3-ASR, puede heredar sesgos del modelo base.
- Riesgo de alucinacion o parroting mitigado pero no eliminado: el autor reporta 0,0 % en su suite de estres, pero no hay garantia fuera de ella.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR puede tener condiciones adicionales no reflejadas en esta ficha; conviene verificar la licencia del modelo base.
- El contexto de 4096 tokens limita la duracion de audio procesable por peticion; audios largos requieren segmentacion.
- La salida incluye prefijo de idioma y etiqueta `<asr_text>`; los pipelines deben parsear esa etiqueta.

## Enlaces

- Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Tier 1.7B GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demo en vivo: https://demo.koelony.com
- Pagina del proyecto: https://koelony.com/asr/
- GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- App Hex: https://github.com/anomalyco/hex
