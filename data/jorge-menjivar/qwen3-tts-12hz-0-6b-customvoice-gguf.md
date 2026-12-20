# jorge-menjivar/Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF es una conversion a formato GGUF del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, realizada por el usuario jorge-menjivar y publicada en Hugging Face. Se trata de un modelo text-to-speech de 602 millones de parametros (0,6B) que genera audio a una frecuencia de muestreo de 12 Hz en el dominio del codec, con soporte para nueve voces predefinidas (serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan) controlables mediante la eleccion de hablante y una instruccion opcional.

La relevancia de esta ficha radica en que permite ejecutar el modelo original de Qwen en llama.cpp, sin necesidad de GPU de gran capacidad ni de dependencias de Python especificas del ecosistema Qwen. El repositorio empaqueta dos ficheros GGUF: un "talker" (modelo de texto) cuantizado a Q4_K_M de 361 MB y un "mmproj" (predictor de codigos y decodificador code2wav) en BF16 de 603 MB, ambos necesarios para la inferencia.

El modelo esta publicado bajo licencia Apache 2.0, la misma que el modelo original, y esta pensado para desarrolladores que quieran integrar sintesis de voz local con control de hablante en aplicaciones de escritorio o servidores con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo text-to-speech de Qwen3-TTS; el talker sigue la arquitectura del transformer de Qwen3-TTS, con predictor de codigos y decodificador code2wav en el mmproj) |
| Parametros totales | 602.341.376 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M para el talker (169 tensores Q4_K, 29 Q6_K, 113 F32); mmproj en BF16/F16/F32 |
| Idiomas soportados | No disponible (el ejemplo de la model card usa `--tts-lang english`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: talker y mmproj) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice es un sistema text-to-speech de Qwen que opera a 12 Hz en el dominio del codec. La conversion a GGUF separa los pesos en dos ficheros: el "talker", que es el modelo de texto que procesa el prompt y genera tokens de codigo, y el "mmproj", que contiene el predictor de codigos y el decodificador code2wav (conversion de codigos de audio a forma de onda). El talker se cuantizo con `llama-quantize` estandar a Q4_K_M sin matriz de importancia (imatrix): Q4_K para las matrices y para `token_embd`, Q6_K para `attn_v`, `ffn_down` y `output`, y F32 para las normas. El mmproj se mantiene a precision completa (170 tensores F32, 101 BF16, 29 F16) porque el conversor fuerza F16 o F32 en los kernels de convolucion y en el `ffn_down` del predictor de codigos.

La conversion se realizo con llama.cpp en el commit `b8d32bd`, aplicando un pequeno parche a `conversion/qwen3tts.py` para escribir solo el lado de generacion (predictor de codigos y decodificador code2wav) en los checkpoints CustomVoice y VoiceDesign, que no tienen speaker encoder. El autor probo una version con imatrix generada a partir de texto generico y la descarto porque empeoraba la calidad del habla (mayor tasa de error de palabras y algunas frases corruptas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles, con salida en formato WAV mediante `llama-tts`.
- Control de hablante mediante nueve voces integradas: serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan.
- Control mediante instruccion opcional que acompana a la eleccion de hablante.
- Generacion de audio a 12 Hz en el dominio del codec, con decodificacion a forma de onda mediante el mmproj.
- Ejecucion en CPU con llama.cpp; el autor verifico la salida en CPU con una frase en ingles transcrita palabra por palabra por Qwen3-ASR-1.7B.
- Compatibilidad con runtimes que cargan los ficheros GGUF por separado (talker en CPU, mmproj en GPU).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es un modelo especifico de text-to-speech.

## Casos de uso

- Sintesis de voz local en aplicaciones de escritorio: el modelo se ejecuta con `llama-tts` en CPU o GPU consumer gracias al talker Q4_K_M de 361 MB, lo que permite integrar lectura de texto en herramientas de accesibilidad sin depender de servicios en la nube.
- Generacion de audiolibros o narraciones con voces consistentes: las nueve voces integradas permiten asignar un hablante fijo a cada personaje o seccion, manteniendo coherencia de timbre a lo largo de un texto largo.
- Asistentes de voz en entornos sin conectividad: al ser un modelo local en GGUF, puede desplegarse en dispositivos con recursos limitados para leer respuestas de un asistente conversacional en tiempo real.
- Pruebas de calidad de sistemas ASR: el modelo sirve para generar corpus sinteticos en ingles con voces controladas y evaluar la tasa de error de palabras de sistemas de reconocimiento de voz como faster-whisper o Qwen3-ASR.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan una voz sintetica rapida para demos o pruebas de UX pueden usar el modelo con `llama-tts` sin configurar un stack Python completo.
- Integracion en pipelines de CI/CD para validacion de audio: el modelo puede generar clips de referencia en pruebas automatizadas que verifiquen la transcripcion de un sistema ASR o la integridad de un pipeline de audio.
- Generacion de avisos y notificaciones habladas: en sistemas de monitorizacion o domotica, el modelo puede leer alertas en ingles con una voz predefinida, ejecutandose en el propio servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones cualitativas: la transcripcion con Qwen3-ASR-1.7B de una frase en ingles generada en CPU coincidio palabra por palabra, y en un runtime separado que carga los ficheros (talker en CPU, mmproj en GPU) la tasa de error de palabras bajo faster-whisper large-v3-turbo en 30 frases en ingles fue equivalente a la de los pesos originales dentro del margen de ruido, con coincidencia de voz por similitud de embeddings de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: el talker Q4_K_M ocupa 361 MB y el mmproj BF16 ocupa 603 MB; en total, menos de 1 GB de pesos. Con overhead de runtime, la inferencia cabe en menos de 2 GB de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM puede cargar el mmproj; el talker puede ejecutarse en CPU. El autor probo un runtime con el talker en CPU y el mmproj en GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-tts` con los dos ficheros GGUF; el autor menciona un runtime separado que carga los bloques del talker tal cual y el mmproj en GPU.
- Latencia y throughput estimados: no disponibles. La model card no reporta tiempos de generacion ni factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF (este) | 602 M | No disponible | WER equivalente a los pesos originales en 30 frases (faster-whisper large-v3-turbo) | Apache 2.0 | GGUF en Hugging Face, ejecutable con llama.cpp |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (original) | 602 M | No disponible | Referencia de calidad del modelo cuantizado | Apache 2.0 | Pesos originales en Hugging Face |
| ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF | 1,7 B | No disponible | No disponible | Apache 2.0 (segun el modelo base) | GGUF en Hugging Face, ejecutable con llama.cpp |
| mradermacher 0.6B Base i1-Q4_K_M | 602 M | No disponible | No disponible | Apache 2.0 (segun el modelo base) | GGUF en Hugging Face |

La comparativa se limita a variantes del mismo modelo Qwen3-TTS porque no se dispone de datos de benchmarks de alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion no esta hecha por el equipo de Qwen ni afiliada a el; es una conversion de terceros de los pesos originales.
- En el commit de llama.cpp usado (`b8d32bd`), `llama-tts` no ofrece una opcion para elegir uno de los hablantes integrados; sin un runtime que inserte los tokens de hablante (`<|spk_vivian|>`, etc.), el modelo habla con una voz elegida por el mismo.
- La cuantizacion Q4_K_M puede introducir degradaciones de calidad respecto a los pesos originales, aunque el autor reporta WER equivalente en sus pruebas.
- La version con imatrix se descarto por empeorar la calidad del habla; no se recomienda regenerar una imatrix con texto generico.
- Los idiomas soportados no estan documentados en la model card; el unico ejemplo usa `--tts-lang english`, por lo que el soporte multilingue no esta verificado.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe conservar el fichero `LICENSE` incluido en el repositorio (Copyright 2026 Alibaba Cloud).
- El modelo es exclusivamente text-to-speech; no admite tool calling, agentes ni otras capacidades de un LLM general.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jorge-menjivar/Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio de referencia GGUF de ggml-org: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Repositorio QwenLM/Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Licencia Apache 2.0 del proyecto: https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
- Commit de llama.cpp usado en la conversion: https://github.com/ggml-org/llama.cpp/commit/b8d32bd4fb5af838843a6616776b9a44dc3ac0b3
