# ggufvault/cohere-transcribe-2.0-i1-GGUF

## Resumen

ggufvault/cohere-transcribe-2.0-i1-GGUF es una coleccion de cuantizaciones GGUF en formato i1 (iMatrix) del modelo CohereLabs/cohere-transcribe-2.0, un modelo de reconocimiento automatico del habla (ASR) y transcripcion orientado a la generacion de texto con marcas de tiempo a nivel de palabra. Lo publica ggufvault, un tercero especializado en cuantizacion, y esta pensado para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura CohereAsrV2ForConditionalGeneration (cohere_asr_v2), con 2.15B parametros y una ventana de contexto que no se detalla en la informacion disponible. Soporta ocho idiomas declarados (ar, de, el, en, es, fr, it y ja), aunque la plantilla de chat del tokenizer base enumera catorce idiomas adicionales (ko, nl, pl, pt, vi y zh entre ellos). Se distribuye con licencia Apache 2.0.

Su relevancia para desarrolladores reside en que ofrece ASR multilingue con deteccion automatica de idioma, alineamiento forzado y transcripcion en modo verbatim o clean, desde un unico archivo GGUF de apenas 0.09 GB en cuantizacion IQ4_XS, lo que permite desplegarlo en hardware de consumo sin GPU dedicada de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CohereAsrV2ForConditionalGeneration (cohere_asr_v2), disenada para ASR generativo |
| Parametros totales | 2.15B (151.024.640 pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (variante i1 iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano `ggufvault/cohere-transcribe-2.0-GGUF` |
| Idiomas soportados | Ar, de, el, en, es, fr, it, ja (la plantilla del tokenizer base admite ademas ko, nl, pl, pt, vi y zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo base es un sistema de transcripcion generativa basado en un decodificador `CohereAsrV2ForConditionalGeneration` que produce el texto transcrito a partir de entrada de audio, con soporte de marcas de tiempo a nivel de palabra y alineamiento forzado segun las etiquetas del repositorio. La informacion proporcionada no detalla el encoder de audio, el numero de capas ni el esquema completo de atencion, por lo que estos datos se consideran no disponibles.

Las cuantizaciones de esta publicacion se generaron con llama.cpp aplicando cuantizacion no lineal IQ con proteccion de tensores de salida/embedding (perfil `sota_protect`) y un corpus de calibracion mixto de chat, herramientas, codigo y chain-of-thought. Ese corpus combina `calibration_datav5.txt` de bartowski con `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, usando 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). Se desconoce si el modelo base paso por RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ocho idiomas declarados y hasta catorce en la plantilla base.
- Deteccion automatica del idioma cuando no se especifica en el prompt (`<|unklang|>`).
- Dos modos de transcripcion: `verbatim` (fiel al audio) y `clean` (transcripcion depurada).
- Generacion de marcas de tiempo a nivel de palabra y alineamiento forzado (`word-timestamps`, `forced-alignment`).
- Compatible con la API de `transformers` (pipeline `text-generation`) y con servidores que usan la plantilla Jinja2 incrustada (`--jinja`).
- Ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documentan en la informacion disponible capacidades de vision, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion offline de grabaciones confidenciales: el modelo, cuantizado en IQ4_XS (0.09 GB), se ejecuta completamente en local con llama.cpp u Ollama, evitando enviar audio sensible a servicios en la nube.
- Subtitulado de video con marcas de tiempo: las etiquetas `word-timestamps` y `forced-alignment` permiten generar subtitulos alineados con el audio para editores y plataformas de video.
- Notas de reuniones multilingues: el modelo detecta automaticamente el idioma y demuestra transcribir reuniones en ingles, espanol, aleman o frances sin configurar el idioma de entrada.
- Analisis de llamadas a atencion al cliente: se puede procesar lotes de grabaciones en servidores modestos (menos de 1 GB de RAM/VRAM) y clasificar transcripciones en pipelines posteriores.
- Transcripcion accesible en aplicaciones de escritorio: la integracion en LM Studio o Jan permite ofrecer dictado y transcripcion en una aplicacion sin API externa.
- Aplicaciones de investigacion en linguistica: el modo `verbatim` con alineamiento forzado permite analisis foneticos o de pausas en audio transcrito con precision temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara compatibilidad con el `hf-asr-leaderboard`, aunque no incluye metricas propias ni comparativas numéricas.

## Requisitos de hardware

- VRAM/RAM estimada para IQ4_XS: aproximadamente 0.7 GB minimos; IQ4_NL ronda el mismo orden de magnitud (ficha del autor). El archivo IQ4_XS ocupa 0.09 GB en disco.
- Cabe con holgura en cualquier GPU de consumo (RTX 3060, RTX 4090, incluso iGPU) y tambien en CPUs modernas mediante llama.cpp.
- No se requiere GPU dedicada: el modelo esta disenado para ejecucion local en Ollama, LM Studio o llama.cpp.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La variante transformes puede cargarse con el pipeline `text-generation` de Hugging Face.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion GGUF | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/cohere-transcribe-2.0-i1-GGUF | 2.15B | No disponible | IQ4_NL, IQ4_XS, IQ3_M | Apache 2.0 | Cuantizacion iMatrix con proteccion de tensores; 8 idiomas declarados |
| CohereLabs/cohere-transcribe-2.0 | 2.15B | No disponible | No (pesos originales) | Apache 2.0 | Modelo base; requiere transformers y mayor memoria |
| ggufvault/cohere-transcribe-2.0-GGUF | 2.15B | No disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Variante con cuantizacion K-quant estandar |

No se dispone de comparativas numericas frente a otros modelos ASR en la informacion disponible.

## Limitaciones y advertencias

- No se publican resultados de benchmarks propios de la cuantizacion, por lo que la perdida de precision frente al modelo base no esta cuantificada.
- El pipeline declarado es `text-generation` en lugar de `automatic-speech-recognition`, lo que implica que el uso con `transformers` puede requerir adaptaciones manuales de la plantilla de chat.
- La plantilla Jinja2 exige exactamente un bloque de texto de usuario con `language` y `transcript_mode`; entradas mal formadas lanzaran una excepcion.
- El modo `verbatim` y el alineamiento forzado pueden presentar derivas en audio ruidoso o con multiples hablantes solapados; no hay datos de robustez publicados.
- Los idiomas declarados en el repositorio difieren de los de la plantilla base (8 frente a 14); conviene verificar el soporte real del tokenizer antes de usarlos en produccion.
- Las cuantizaciones IQ3_M pueden degradar la calidad en transcripciones con acentos marcados; el autor recomienda IQ4_XS como equilibrio.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, aunque el modelo base debe seguir los terminos de CohereLabs y las condiciones del corpus de calibracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF
- Repositorio del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante con cuantizacion K-quant: https://huggingface.co/ggufvault/cohere-transcribe-2.0-GGUF
- Archivo recomendado IQ4_XS: https://huggingface.co/ggufvault/cohere-transcribe-2.0-i1-GGUF/resolve/main/cohere-transcribe-2.0.i1-IQ4_XS.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5 y https://huggingface.co/datasets/openai/gsm8k
