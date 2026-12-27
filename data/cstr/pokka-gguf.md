# cstr/pokka-GGUF

## Resumen

Pokka GGUF es la conversion a formato GGUF del modelo de texto a voz Pokka (variante flagship, 421M) desarrollado originalmente por bgub, preparada por el usuario cstr para el runtime nativo en C++/ggml CrispASR. Resuelve la sintesis de voz multilingue en local sin dependencias de PyTorch, empaquetando en un unico archivo el modelo principal, la cabeza de flujo (flow head), el vocoder Pokka Vocos, el encoder Mimi para clonacion de voz, 40 presets de voz, el tokenizador y el frontend de texto en ingles.

Arquitectonicamente es un transformer Prefix-LM de 28 capas con dimension 1024 y 16/4 cabezas que opera sobre latentes continuos Mimi de 32 dimensiones a 12,5 Hz, con una cabeza de flujo LSD de un paso y un vocoder ConvNeXt + iSTFT a 24 kHz. El repo pesa 3,7 GB e incluye tres cuantizaciones (Q8_0, Q4_K y F16) con tamanos de 550 MiB, 366 MiB y 879 MiB respectivamente.

Su relevancia actual radica en que ofrece TTS multilingue (25 idiomas) con clonacion de voz y calidad verificada mediante roundtrip TTS-ASR, ejecutable en CPU (RTF 0,52-0,78 en un Xeon de 4 vCPU), lo que lo hace apto para despliegues sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Prefix-LM sobre latentes continuos Mimi (32 dim, 12,5 Hz) + flow head LSD de un paso + vocoder Pokka Vocos (ConvNeXt + iSTFT, 24 kHz) |
| Parametros totales | 477.885.850 (421M segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de referencia de clonacion: primeros 5 s) |
| Tipos de cuantizacion | Q8_0, Q4_K, F16 (GGUF) |
| Idiomas soportados | 25: en, de, fr, es, pt, it, nl, pl, cs, ru, uk, tr, id, vi, ar, fa, ur, hi, bn, th, zh, yue, ko, sv, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base en bgub/pokka) |

## Arquitectura y entrenamiento

El modelo es un transformer Prefix-LM de 28 capas, dimension 1024 y 16 cabezas de atencion / 4 cabezas KV, que predice latentes continuos Mimi de 32 dimensiones a 12,5 Hz. Un flow head LSD de un solo paso transforma los latentes en audio, que el vocoder Pokka Vocos (ConvNeXt + iSTFT) sintetiza a 24 kHz. Los archivos GGUF empaquetan el modelo principal, el flow head, el vocoder, el encoder Mimi para clonacion, 40 presets de voz, el tokenizador y el frontend de texto en ingles.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion disponible. La conversion se realizo con `models/convert-pokka-to-gguf.py --variant flagship` y la cuantizacion con `crispasr-quantize`. El frontend de texto se porto linea a linea del upstream, con lexico IPA para frances, acento para ruso, jamo para coreano y lecturas para mandarin/cantonés; para japones usa lecturas Open JTalk y acentos de tono portados a C++ (contrastes con el motor upstream en 5145 frases).

## Capacidades

- Sintesis de texto a voz (TTS) en 25 idiomas, incluidos japones, mandarin, cantonés, arabe, hindi y vietnamita, con tokens de variedad regional (`-l de`, `-l pt-BR`, `-l ar-EG`, `-l en-GB`, etc.).
- Deteccion automatica de idioma a partir del texto (`-l auto`).
- 40 presets de voz empaquetados en cada archivo.
- Clonacion de voz a partir de los primeros 5 segundos de un audio de referencia, con consentimiento obligatorio (`--i-have-rights`).
- Frontend de texto completo: normalizadores, lexico IPA frances, acento ruso, jamo coreano, lecturas mandarin/cantones y lectura japonesa con diccionarios Open JTalk y Sudachi.
- Salida en WAV a 24 kHz.
- Ejecucion nativa en C++/ggml mediante CrispASR (`--backend pokka-tts`), sin dependencias de PyTorch.
- No soporta tool calling, razonamiento ni agentes (es un modelo TTS puro).

## Casos de uso

- Sintesis local en CPU para servidores sin GPU: con RTF de 0,52-0,78 en un Xeon de 4 vCPU y cuantizacion Q8_0 o Q4_K, se puede generar voz en tiempo real o casi real en entornos embebidos.
- Clonacion de voz para generacion de audiolibros o podcasting: a partir de 5 segundos de referencia se reproduce la voz del hablante en los 25 idiomas soportados.
- Sistemas de atencion al cliente multilingue: el modelo puede generar respuestas habladas en el idioma detectado automaticamente del texto de entrada (`-l auto`), con 40 presets de voz para segmentar personajes o marcas.
- Accesibilidad y lectura de pantalla: generacion de voz en lote para articulos, documentacion tecnica o libros, en uno o varios idiomas, con salida WAV de 24 kHz.
- Integracion en pipelines de CI/QA: el roundtrip TTS-ASR con parakeet-tdt-0.6b-v2 verifica transcripcion correcta en Q8_0, Q4_K y F16, util como prueba de regresion en sistemas de voz.
- Contenido educativo y de idiomas: 25 idiomas con variedades (en-GB, pt-BR, ar-EG) permiten practicar pronunciacion y generar material de aprendizaje de idiomas.
- Prototipado de aplicaciones de voz en japonés: mediante los diccionarios externos `cstr/pokka-ja-dict` (Open JTalk ~103 MB y Sudachi ~193 MB), el modelo genera lecturas japonesas con errores de caracter del 0,000 segun la verificacion con whisper-large-v3-turbo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K (no aplican a un modelo TTS). La model card incluye validaciones propias:

| Prueba | Resultado |
|---|---|
| Paridad por etapas (F32/F16) | 68/68 por frase con preset; 71/71 con encoder Mimi; conteo de frames identico |
| Q8_0 (backbone, hidden state, latentes, flow head) | coseno ≥ 0,999 por frame; vocoder Q8_0 suma ~0,18 dB de diferencia log-mel |
| Q4_K | peor capa del backbone coseno 0,976; latentes ≥ 0,990; logit EOS dentro de 1,7; parada ±2 frames |
| Roundtrip TTS→ASR (parakeet-tdt-0.6b-v2) | transcripcion correcta en F16, Q8_0 y Q4_K (numeros, hora, voz clonada) |
| CER japones (whisper-large-v3-turbo, 5145 frases) | 0,000 en Q8_0, F16 y motor upstream |
| CER multilingue (24 idiomas) | igual o inferior al upstream en 22 de 24 (mejor en tailandes); hindi y bengali al mismo nivel en barrido de 5 semillas |
| Velocidad (4 hilos, 116 frames / 9,3 s) | Q4_K 35 ms/frame (RTF 0,52); Q8_0 44 ms/frame (RTF 0,64); F16 56 ms/frame (RTF 0,78); Pokka Mini ~10 ms/frame (RTF ~0,21) |

## Requisitos de hardware

- Inferencia en CPU viable: las pruebas se hicieron en Kaggle CPU (Intel Xeon 2,20 GHz, 4 vCPU) con RTF 0,52-0,78.
- Memoria requerida: Q4_K 366 MiB, Q8_0 550 MiB, F16 879 MiB de pesos; el repo completo ocupa 3,7 GB.
- Cabe en cualquier GPU de consumo (por ejemplo RTX 4090) y en equipos sin GPU.
- Despliegue: runtime CrispASR con `--backend pokka-tts`; opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas.
- Para japones se requieren diccionarios adicionales `cstr/pokka-ja-dict` (~103 MB + ~193 MB), descargables con `--auto-download` o via variables de entorno `CRISPASR_POKKA_JA_DICT` / `CRISPASR_POKKA_JA_SUDACHI`.
- Latencia estimada: 35-56 ms por frame (116 frames = 9,3 s de audio) segun cuantizacion en el equipo de referencia.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pokka flagship GGUF (este) | 421M / 477,9M params | no disponible; clonacion con primeros 5 s | RTF 0,52-0,78 en 4 vCPU; CER japones 0,000 | Apache-2.0 | GGUF en HF, runtime CrispASR |
| Pokka Mini GGUF (cstr/pokka-mini-GGUF) | no disponible | no disponible | ~10 ms/frame (RTF ~0,21) en la misma maquina | no disponible | GGUF en HF, mismo backend |
| Pokka upstream (bgub/pokka, revision b446ce46) | 421M (477,9M) | no disponible | referencia de paridad; PyTorch | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado para TTS; la validacion muestra parada de generacion cercana a la referencia (±2 frames en Q4_K).
- La clonacion de voz exige `--i-have-rights` y es responsabilidad del usuario obtener el consentimiento del hablante.
- Q4_K degrada la fidelidad: peor capa del backbone con coseno 0,976 y latentes ≥ 0,990, por lo que Q8_0 es la cuantizacion recomendada.
- El frontend de texto de japones depende de dos diccionarios externos (~296 MB adicionales) no incluidos en el GGUF.
- El frontend de texto solo empaquetado en ingles en los archivos; el resto de idiomas dependen del port en C++ integrado en CrispASR.
- Los presets de voz proceden de grabaciones CC0-1.0 / CC-BY-4.0 con atribuciones en `VOICES_ATTRIBUTION.md`; los assets del frontend tienen licencias propias en `FRONTEND_LICENSES.md`.
- Aunque las etiquetas listan 25 idiomas, el campo `language` de la metadata del Hub solo declara `en`; para multilingue conviene verificar el comportamiento en el caso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/pokka-GGUF
- Modelo base: https://huggingface.co/bgub/pokka
- Variante Mini: https://huggingface.co/cstr/pokka-mini-GGUF
- Diccionarios japoneses: https://huggingface.co/cstr/pokka-ja-dict
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
