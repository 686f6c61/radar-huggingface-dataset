# hai15665/qwen3-omni-talker-voice-gguf

## Resumen

`hai15665/qwen3-omni-talker-voice-gguf` es un repositorio de pesos GGUF derivados de Qwen3-Omni-30B-A3B-Instruct, el modelo omni-modal de Alibaba Qwen. Concretamente, contiene dos componentes extraídos del modelo unificado que implementan la mitad "hablante" de la cadena de síntesis de voz nativa de Omni: el Talker (el modelo de lenguaje que genera tokens de codec) y el módulo Voice (proyección de texto, cabecera MTP y vocoder Code2Wav). El objetivo es permitir que llama.cpp ejecute la ruta Thinker → Talker → MTP → Code2Wav sin Python, PyTorch ni transformers en tiempo de ejecución.

El Talker es un transformer de 3.170.437.120 parámetros con atención estilo Qwen3 (head_dim 128, normalización q/k, GQA 16:2, rope NEOX, theta 1e6) y FFN estilo Qwen2-MoE (128 expertos enrutados con top-6, más un experto compartido con puerta sigmoide). El módulo Voice, de 0,76 GB, empaqueta la proyección de estados ocultos del Thinker a 1024 dimensiones, la cabecera MTP que expande un código cb0 en 16 códigos RVQ por trama, y el vocoder Code2Wav que convierte ventanas de 72 tramas en audio mono a 24 kHz.

La relevancia de este repositorio es práctica: ofrece una vía de despliegue de TTS nativo de Qwen3-Omni en hardware de consumo (16 GB de VRAM), con latencias medidas (primer token 0,24 s, primer audio 1,59 s, ~4,4 caracteres por segundo) y una licencia Apache-2.0 heredada. No incluye el Thinker, que debe aportarse por separado con cualquier GGUF de Qwen3-Omni-30B-A3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención Qwen3 y FFN MoE estilo Qwen2-MoE (Talker); Code2Wav + MTP en el módulo Voice |
| Parametros totales | 3.170.437.120 (Talker, segun safetensors); el modulo Voice suma 0,76 GB en F16 |
| Parametros activos | 6 de 128 expertos enrutados por token, mas experto compartido (MoE del Talker) |
| Longitud de contexto | No disponible (el repositorio no declara ventana de contexto del Talker) |
| Tipos de cuantizacion | Q8_0 (Talker y Voice); el Thinker admite la cuantizacion del GGUF que se aporte (referencia Q2_K) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); arch `qwen3omnitalker` |

## Arquitectura y entrenamiento

El Talker es un modelo de lenguaje autoregresivo que nunca consume tokens de texto directamente: cada trama se construye sumando dos embeddings, el flujo de texto (estados ocultos del Thinker proyectados por `text_projection` a 1024 dimensiones) y el flujo de codec (embedding del código de la trama anterior). La atención sigue el esquema Qwen3 con `head_dim` explícito de 128, normalización de q/k, GQA con ratio 16:2, rope NEOX y theta de 1e6. La FFN emplea 128 expertos enrutados con selección top-6, `norm_topk_prob` y un experto compartido con puerta sigmoide.

El módulo Voice concentra tres piezas: la proyección 2048→2048→1024 con activación SiLU, la cabecera MTP (multi-token prediction) que expande cada código cb0 en 16 códigos RVQ, y el vocoder Code2Wav que sintetiza ventanas de 72 tramas a 24 kHz mono. El códec de Omni usa una tabla plana de forma `[n_embd, 16*2048]` con reducción por media sobre las 16 filas, distinta de la proyección RVQ de Qwen3-TTS. Los códigos especiales de codec ocupan las filas 0-8 de `codec_special_embd`: nothink 2155, think_bos 2156, think_eos 2157, pad 2148, bos 2149, eos 2150, y los identificadores de voz chelsie 2301, ethan 2302 y aiden 2303.

No hubo reentrenamiento ni ajuste fino: los pesos se extrajeron del GGUF unificado ya cuantizado mediante los scripts `extract_talker_from_unified.py` y `extract_voice_from_unified.py` del repositorio `tc-mb/llama.cpp-omni`, y solo se recuantizaron a Q8_0 y se reempaquetaron. La validación consistió en comprobar que la secuencia cb0 de la primera trama (1049, 196, 1914) coincide con la trayectoria registrada por OmniLlama en una RTX 3090, y en verificar por reconocimiento con faster-whisper que el audio chino sintetizado transcribe prácticamente palabra por palabra.

## Capacidades

- Síntesis de voz (text-to-speech) nativa a partir de la salida del Thinker de Qwen3-Omni, con audio mono a 24 kHz.
- Tres voces predefinidas seleccionables por identificador de codec: `chelsie`, `ethan` y `aiden`.
- Generación de habla en chino e inglés.
- Reproducción determinista: misma configuración y misma entrada producen salida byte a byte idéntica, tanto con `top_k=1` como con `top_k=0` y semilla fija.
- Control de parada por EOS de codec (id 2150) además del límite por número de tramas (`--max-frames`, con 600 tramas ≈ 48 s).
- Funcionamiento sin Python, PyTorch ni transformers en tiempo de ejecución, mediante el binario `llama-omni-tts` del proyecto `haiyingxunge/qwen3-omni-voice`.
- No incluye el Thinker: requiere un GGUF de Qwen3-Omni-30B-A3B-Instruct aportado por el usuario para la parte de comprensión.
- No soporta entrada de visión ni de audio hacia el Talker; solo la ruta de texto.

## Casos de uso

- Síntesis de voz local en escritorio: con el Talker en Q8_0 (unos 3,1 GB) y el vocoder en F16 (0,76 GB) cabe en 16 GB de VRAM, lo que permite integrar TTS en aplicaciones de escritorio sin depender de servicios en la nube.
- Lectura de documentos en chino e inglés: la cadena segmenta por puntuación y sintetiza por frases, adecuada para convertir artículos o informes en audio con una voz consistente entre ejecuciones.
- Asistentes conversacionales con respuesta hablada: al combinarse con un Thinker de Qwen3-Omni, se obtiene un pipeline completo de comprensión y respuesta oral en local, con primer audio en torno a 1,59 s en una RTX 5060 Ti.
- Pruebas de regresión de audio en CI: la naturaleza determinista de la salida (byte a byte idéntica con la misma configuración) permite usar comparaciones de ficheros como test automatizado de la cadena TTS.
- Generación de audiolibros o contenido narrado por lotes: el límite de 48 s por generación y la concatenación por ventanas de 72 tramas facilitan el procesado por párrafos con una de las tres voces fijas.
- Investigación en TTS y evaluación de cuantización: el repositorio documenta un experimento controlado sobre el efecto de la precisión de los embeddings en prosodia y duración, útil como base para estudiar la sensibilidad de cadenas autoregresivas discretas.
- Integración vía HTTP: el proyecto de referencia incluye un servicio HTTP, lo que permite exponer la síntesis como API interna en una máquina con GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El repositorio sí aporta mediciones de latencia y un experimento controlado de calidad de audio:

| Metrica | Valor |
|---|---|
| Entorno de medida | RTX 5060 Ti 16 GB + Ryzen 9 5900X |
| Arranque en frio del Talker (carga + precalentamiento) | 3,8 s |
| Tiempo hasta el primer token | 0,24 s |
| Tiempo hasta el primer audio | 1,59 s |
| Velocidad de habla | ~4,4 caracteres/s |
| Duracion, chino largo (greedy, Q2_K) | 9,04 s |
| Duracion, chino largo (greedy, Q8_0) | 7,76 s |
| Duracion, ingles (greedy, Q8_0) | 4,96 s |
| Duracion, chino corto (greedy) | 72,00 s (fallo de EOS, sin recorte) |

## Requisitos de hardware

- VRAM estimada: el Talker en Q8_0 ocupa unos 3,1 GB y el vocoder/MTP 0,76 GB en F16; con el Thinker (cuantizado, referencia Q2_K) el conjunto medido cabe en 16 GB de VRAM.
- GPU recomendadas: RTX 5060 Ti 16 GB (entorno de referencia), RTX 3090 (verificación de trayectoria cb0), y por capacidad cualquier GPU con 16 GB o más; no se han publicado medidas en A100 o H100.
- Cabe en GPU de consumo con 16 GB; con menos VRAM no hay datos publicados sobre el comportamiento del Thinker junto al Talker.
- Opciones de despliegue: llama.cpp con el parche y el driver `llama-omni-tts` del repositorio `haiyingxunge/qwen3-omni-voice`; también existen las bases `tc-mb/llama.cpp-omni` y `dgracey01/OmniLlama`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: ver tabla de benchmarks; el rendimiento medido es de 4,4 caracteres por segundo con primer audio en 1,59 s en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hai15665/qwen3-omni-talker-voice-gguf | 3,17 B (Talker) + 0,76 GB (Voice) | no disponible | zh, en | Apache-2.0 | GGUF | Requiere Thinker externo; 3 voces fijas; determinista |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30 B totales (3 B activos) | no disponible en esta ficha | multilingue | Apache-2.0 | safetensors | Modelo completo omni-modal; este repositorio es un derivado parcial |
| Qwen3-TTS | no disponible | no disponible | no disponible | no disponible | no disponible | Esquema RVQ distinto; el repositorio lo cita como referencia de contraste |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Frases de cinco caracteres o menos pueden no emitir el EOS de codec y agotar el presupuesto de tramas, generando ficheros de 72 s con solo 1-2 s de audio útil. El driver de referencia incorpora una parada por RMS inferior a 0,005 en los últimos 2 s, desactivable con `--silence-stop 0`.
- La salida es determinista: ante una muestra defectuosa, la única vía de corrección es cambiar el texto, la semilla o el modo de muestreo.
- La síntesis es por frases y la concatenación por ventanas de 72 tramas no garantiza alineación estricta en las fronteras entre frases.
- La segmentación depende de la puntuación; textos largos sin puntuación final se acumulan hasta 90 caracteres antes de cortarse.
- Solo se ha conectado la ruta de texto: no hay entrada de visión ni de audio hacia el Talker.
- Solo se declaran chino e inglés; no hay evidencia de calidad en otros idiomas.
- El repositorio no incluye el Thinker, por lo que no es un modelo autónomo: sin un GGUF de Qwen3-Omni-30B-A3B-Instruct no produce habla.
- El experimento de cuantización de embeddings usa una simulación (recuantización en memoria de filas Q2_K a Q4_K/Q8_0), no embeddings bf16 originales; las conclusiones sobre prosodia no deben extrapolarse sin verificación.
- Licencia Apache-2.0 heredada del modelo base; el repositorio no está afiliado ni respaldado por el equipo Qwen de Alibaba.
- Riesgo de alucinación: no aplica en el sentido habitual al ser un componente TTS, pero el contenido hablado depende por completo de la calidad del Thinker aportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hai15665/qwen3-omni-talker-voice-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Paper: https://arxiv.org/abs/2509.17765
- Repositorio de código y paper de Qwen3-Omni: https://github.com/QwenLM/Qwen3-Omni
- Driver y parche llama.cpp: https://github.com/haiyingxunge/qwen3-omni-voice
- Scripts de extraccion: https://github.com/tc-mb/llama.cpp-omni
- Implementacion de referencia: https://github.com/dgracey01/OmniLlama
- Benchmark de TTS: https://github.com/haiyingxunge/qwen3-omni-voice/blob/master/docs/tts-benchmark.md
