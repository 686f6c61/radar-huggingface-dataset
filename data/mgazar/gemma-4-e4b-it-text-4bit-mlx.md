# mgazar/gemma-4-E4B-it-text-4bit-mlx

## Resumen

`mgazar/gemma-4-E4B-it-text-4bit-mlx` es una copia cuantizada a 4 bits, solo texto, del modelo `google/gemma-4-E4B-it` de Google, empaquetada en formato MLX para Macs con Apple Silicon. La publica el usuario mgazar como componente del asistente de voz Shams, un proyecto que ejecuta reconocimiento de voz, generacion de respuestas y sintesis de voz completamente en local en un Mac de 16 GB.

El problema que resuelve es de huella de memoria: la version original cuantizada (`mlx-community/gemma-4-E4B-it-qat-4bit`) ocupa 6,8 GB en disco y empujaba a macOS a usar swap cuando convivia con los modelos de voz. Esta version elimina los codificadores de audio (0,6 GB) y vision (0,34 GB) y recuantiza las capas feed-forward de 8 a 4 bits, reduciendo el tamano a 4,2 GB y el pico de memoria a 4,85 GB, con una velocidad de generacion de 42 tokens/s frente a 27 tokens/s del original en un Apple M5.

Es relevante para desarrolladores que despliegan LLMs en portatiles Apple con memoria limitada y para quienes necesitan un modelo conversacional con buen rendimiento en arabe egipcio sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, segun modelo base); no se detalla en la model card |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afines, grupos de 64 (todas las capas) |
| Idiomas soportados | Arabe (con enfasis en arabe egipcio) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); tamano del repo 4,2 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `google/gemma-4-E4B-it` ni sus datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de derivacion: se parte de `mlx-community/gemma-4-E4B-it-qat-4bit`, se carga solo el modelo de texto con `mlx-lm`, se eliminan las claves `audio_config` y `vision_config` de `config.json`, y se recuantizan las capas `QuantizedLinear` que estaban a 8 bits: se desquantizan a bfloat16 y se vuelven a cuantizar a 4 bits con `group_size=64` y modo afine, igual que el resto de capas. El script completo de conversion se incluye en la model card.

La innovacion practica es la combinacion de tres decisiones: eliminar los encoders multimodales, homogeneizar toda la red a 4 bits y mantener el formato MLX nativo, lo que permite cargar el modelo directamente con `mlx-lm` en Apple Silicon sin conversion adicional.

## Capacidades

- Generacion de texto conversacional multi-turno en arabe egipcio e ingles.
- Memoria de conversaciones previas: en una prueba guionizada respondio 6 de 6 preguntas sobre una llamada anterior, frente a 5 de 6 con Gemma 4 E2B.
- Razonamiento y comprension del lenguaje heredados del modelo base Gemma 4 E4B-it (no se detallan capacidades especificas en la model card).
- Servido mediante API compatible con OpenAI a traves de `mlx_lm.server`.
- Soporte de modo thinking del modelo base, desactivable con `--chat-template-args '{"enable_thinking": false}'`.
- Sin capacidades de vision ni audio: los encoders correspondientes fueron eliminados.
- No se documenta soporte de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Asistente de voz local en Mac: es el caso de uso original. El modelo genera las respuestas de Shams en arabe egipcio junto a modelos de STT y TTS, cabiendo en 16 GB de RAM sin swap.
- Chat conversacional offline con privacidad: al ejecutarse integramente en el dispositivo, ninguna conversacion sale a internet, lo que lo hace adecuado para entornos con requisitos de confidencialidad.
- Aplicaciones en arabe egipcio: pocos modelos abiertos de este tamano tienen un rendimiento medido en dialecto egipcio; sirve para atencion al cliente o asistentes personales en esa variante.
- Despliegue en portatiles Apple Silicon de gama media: con 4,85 GB de pico de memoria cabe en Macs de 16 GB junto a otras aplicaciones, y genera a 42 tokens/s en un M5.
- Prototipado rapido con API OpenAI-compatible: `mlx_lm.server` expone el modelo como endpoint local para integrarlo en pipelines existentes sin cambiar el codigo cliente.
- Evaluacion de cuantizacion: sirve como referencia para estudiar el impacto de bajar capas de 8 a 4 bits en calidad conversacional, aunque el autor advierte que no se ha medido en benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones de eficiencia en un Apple M5 con 16 GB y mlx-lm 0.32.2:

| Metrica | Este modelo | `gemma-4-E4B-it-qat-4bit` |
|---|---|---|
| Tamano en disco | 4,2 GB | 6,8 GB |
| Velocidad de generacion | 42 tokens/s | 27 tokens/s |
| Memoria pico | 4,85 GB | 6,5 GB |
| Primera frase en streaming | 0,34 s (mediana) | No disponible |

Ademas, en una prueba guionizada de memoria conversacional: 6 de 6 preguntas correctas frente a 5 de 6 con Gemma 4 E2B. En valoraciones ciegas de conversaciones en arabe egipcio, las respuestas del modelo fuente se prefirieron a las de Gemma 4 E2B; las de esta copia "se leen igual" pero no se valoraron por separado.

## Requisitos de hardware

- VRAM/RAM unificada: pico medido de 4,85 GB en inferencia; el repo ocupa 4,2 GB en disco.
- Hardware objetivo: Macs con Apple Silicon (M1 o posteriores) y macOS 14 o superior, segun los requisitos del proyecto Shams.
- Medicion de referencia: Apple M5 con 16 GB, 42 tokens/s y primera frase en 0,34 s (mediana).
- No es compatible con GPU NVIDIA/AMD: el formato MLX es especifico de Apple Silicon.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` con API compatible con OpenAI). No se mencionan vLLM, llama.cpp ni Ollama.
- Cabe en Macs de 16 GB junto a modelos de voz, que es precisamente el escenario para el que se creo.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Velocidad | Memoria pico | Licencia | Notas |
|---|---|---|---|---|---|
| `mgazar/gemma-4-E4B-it-text-4bit-mlx` | 4,2 GB | 42 tokens/s | 4,85 GB | Apache 2.0 | Solo texto, 4 bits en todas las capas |
| `mlx-community/gemma-4-E4B-it-qat-4bit` | 6,8 GB | 27 tokens/s | 6,5 GB | Apache 2.0 | Modelo fuente; feed-forward a 8 bits; incluye encoders |
| Gemma 4 E2B | No disponible | No disponible | No disponible | Apache 2.0 (segun modelo base) | Peor memoria conversacional (5/6 frente a 6/6) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: no acepta imagenes ni audio porque los encoders fueron eliminados.
- La recuantizacion de las capas feed-forward de 8 a 4 bits puede costar precision; el autor lo advierte explicitamente y no lo ha medido.
- No hay evaluacion en benchmarks estandar, por lo que el impacto real en calidad es desconocido.
- El rendimiento en arabe egipcio esta respaldado solo por una prueba guionizada de 6 preguntas y valoraciones ciegas no cuantificadas.
- Cobertura linguistica limitada a arabe e ingles segun la model card.
- Exclusivo para Apple Silicon con MLX: no se puede desplegar en CUDA ni en CPU generica sin conversion.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan mitigaciones.
- Sesgos no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base de Google.

## Enlaces

- Hugging Face: https://huggingface.co/mgazar/gemma-4-E4B-it-text-4bit-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo fuente de la cuantizacion: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-4bit
- Proyecto Shams para Mac: https://huggingface.co/mgazar/shams-mac
- Script de instalacion de Shams: https://huggingface.co/mgazar/shams-mac/resolve/main/install.sh
