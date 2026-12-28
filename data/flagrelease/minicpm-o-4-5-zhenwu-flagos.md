# FlagRelease/MiniCPM-o-4.5-zhenwu-FlagOS

## Resumen

MiniCPM-o-4.5-Zhenwu-FlagOS es la variante de despliegue del modelo omni-modal MiniCPM-o 4.5 adaptada por la comunidad Zhongzhi FlagOS para hardware no NVIDIA (chip PPU-ZW810E). El modelo combina un codificador de vision SigLIP2, un codificador de audio Whisper-medium, un modulo TTS CosyVoice2 y un LLM de texto de nivel Qwen3-8B, con aproximadamente 9.371.787.666 parametros totales.

La propuesta principal de esta variante es la portabilidad: FlagOS actua como capa de software unificada multi-chip y permite ejecutar el modelo con vLLM 0.32.0 sobre el chip Zhenwu mediante imagen Docker preconfigurada, sin tener que portar manualmente las operaciones criticas. La validacion publicada muestra una degradacion minima frente a la version nativa NVIDIA: 90,7 frente a 90,8 en MMBench-en y 72,6 frente a 72,73 en MMStar.

Es relevante ahora porque demuestra que modelos omni-modales de tamano medio (9B) pueden ejecutarse en stacks aceleradores alternativos con paridad casi total de rendimiento, lo que abre la evaluacion de esta familia fuera del ecosistema CUDA. El contexto configurado en el servidor de referencia es de 40.960 tokens y los pesos se publican en BF16 (repositorio de 22,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Omni-modal: LLM de texto tipo Qwen3-8B + codificador de vision SigLIP2 + codificador de audio Whisper-medium + modulo TTS CosyVoice2 |
| Parametros totales | 9.371.787.666 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (configuracion de referencia en vLLM via `--max-model-len 40960`) |
| Tipos de cuantizacion | BF16 (formato de referencia del despliegue); no disponible si hay cuantizaciones adicionales publicadas |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX; requiere `trust-remote-code` (custom_code) |

## Arquitectura y entrenamiento

MiniCPM-o 4.5 es un modelo end-to-end omni-modal que integra cuatro componentes: un LLM de texto de nivel Qwen3-8B como nucleo de razonamiento, un codificador visual SigLIP2 para imagenes y video de alta resolucion, un codificador de audio Whisper-medium para entrada de voz y un modulo de sintesis de voz CosyVoice2 para salida hablada. El conjunto suma unos 9B de parametros. El modelo admite dos modos de operacion, instruct y thinking (modo de razonamiento extendido con etiquetas think).

No se ha publicado en la informacion disponible el detalle del entrenamiento: numero de tokens, composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla de la integracion multimodal y del soporte de modos instruct/thinking. La variante FlagOS anade, fuera del modelo, una capa de software (FlagTree, FlagGems, plugin vLLM-FL) que traduce las operaciones a los kernels del chip Zhenwu, con una lista de operaciones excluidas de FlagGems que caen al backend nativo.

## Capacidades

- Generacion de texto y razonamiento en dos modos: instruct y thinking (etiquetas think).
- Comprension de imagenes de alta resolucion y de video.
- Interaccion de voz end-to-end: reconocimiento automatico de habla (Whisper-medium) y sintesis de voz (CosyVoice2).
- Comprension de audio como modalidad de entrada.
- Conversacion multi-turno servida mediante API compatible con OpenAI (`/v1/chat/completions`).
- Entrada multimodal combinada texto + imagen en la misma peticion, incluida imagen en base64.
- Capacidades multilingues limitadas a chino e ingles.
- Integracion con clientes de terceros como AnythingLLM.
- No se documenta tool calling, function calling ni orquestacion de agentes en la informacion disponible.

## Casos de uso

- Atencion al cliente por voz: el modelo puede recibir audio del usuario (Whisper-medium), razonar el contexto conversacional y responder con voz sintetizada (CosyVoice2), todo en una sola peticion, lo que reduce la latencia frente a encadenar ASR, LLM y TTS por separado.
- Analisis de imagenes en produccion: descripcion, extraccion de informacion y preguntas sobre imagenes de alta resolucion usando SigLIP2; el servidor vLLM acepta la imagen en base64 dentro de la API OpenAI, por lo que la integracion en un backend existente es directa.
- Comprension de video: resumen de contenido y preguntas sobre secuencias de video para aplicaciones de revision de contenido o indexado audiovisual.
- Despliegue sobre hardware no NVIDIA: uso de la variante Zhenwu-FlagOS en equipos con PPU-ZW810E cuando no se dispone de GPU NVIDIA, con paridad de rendimiento verificada en MMBench-en (90,7) y MMStar (72,6).
- Asistente multimodal en escritorio o web: integracion con AnythingLLM para conversaciones locales con entrada de imagen y texto, orientado a entornos con requisitos de privacidad.
- Generacion de voz para accesibilidad: lectura de contenido textual e imagenes para usuarios con discapacidad visual, usando el modulo TTS integrado.
- Chatbot bilingue chino-ingles: atencion a usuarios en ambos idiomas con conversaciones de hasta 40.960 tokens de contexto, suficiente para historiales largos o documentos extensos.

## Benchmarks y rendimiento

| Metrica | MiniCPM-o-4.5-Nvidia-Origin | MiniCPM-o-4.5-Zhenwu-FlagOS |
|---|---:|---:|
| MMBench-en | 90,8 | 90,7 |
| MMStar | 72,73 | 72,6 |

La linea base NVIDIA procede de FlagEval (https://flageval.baai.ac.cn/#/eval/detail?id=3779). No se han publicado mas resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia documentado: 1 x PPU-ZW810E con formato BF16 y tensor-parallel-size 1.
- Marco de inferencia de referencia: vLLM 0.32.0 con plugin FlagOS (FlagTree 0.7.0+ppu3.6, FlagGems 5.5.0.dev0+g317b7632, plugin-FL 0.5.0-dev).
- VRAM estimada: no disponible en la informacion proporcionada; con 9,37B de parametros en BF16 los pesos ocupan aproximadamente 18,7 GB, a los que hay que sumar la cache KV del contexto (hasta 40.960 tokens) y los modulos de vision/audio.
- GPU NVIDIA recomendadas, compatibilidad con GPU de consumo (RTX 4090 y similares), latencia y throughput: no disponible.
- Opciones de despliegue: contenedor Docker `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:minicpm-o-4.5-zhenwu-20261217` con vLLM; descarga via ModelScope. No se documenta soporte de llama.cpp, Ollama ni TGI para esta variante.
- Parametros de servidor sugeridos en la model card: `--max-model-len 40960`, `--gpu-memory-utilization 0.9`, `--max-num-batched-tokens 2048`, `--enforce-eager`, `--trust-remote-code`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-4.5-Zhenwu-FlagOS | 9,37B | 40.960 tokens | Texto, imagen, video, audio, TTS | Apache 2.0 | Hugging Face y ModelScope |
| MiniCPM-o-4.5-Nvidia-Origin | 9,37B | No disponible | Texto, imagen, video, audio, TTS | No disponible | Linea base NVIDIA en FlagEval |
| Otras alternativas omni-modales | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo permite comparar la variante FlagOS con su linea base NVIDIA original. No se dispone de datos para comparar con modelos omni-modales de otros desarrolladores.

## Limitaciones y advertencias

- El modelo solo declara soporte de chino e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a modelos de lenguaje de 9B, especialmente en tareas de razonamiento y extraccion de datos de imagenes o audio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La variante FlagOS depende de una imagen Docker especifica y de un conjunto de variables de entorno y exclusiones de operadores (`VLLM_FL_FLAGOS_BLACKLIST_APPEND`) que deben mantenerse tal cual para reproducir los resultados; cualquier cambio puede degradar el rendimiento o provocar fallos.
- Requiere `trust-remote-code`, lo que implica ejecutar codigo personalizado del repositorio; conviene revisar y fijar versiones en entornos de produccion.
- La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion adicionales mas alla de las habituales, pero la licencia se aplica a los pesos publicados y no necesariamente a los componentes subyacentes (SigLIP2, Whisper-medium, CosyVoice2) que conviene verificar por separado.
- La informacion de rendimiento es escasa (solo dos benchmarks); no hay datos de latencia, throughput ni calidad de TTS/ASR.
- El repositorio tiene un numero muy bajo de descargas y likes, facto que reduce la evidencia de uso en comunidad; conviene validar en propio entorno antes de produccion.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran ejecucion de herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-4.5-zhenwu-FlagOS
- FlagEval (linea base NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3779
- AnythingLLM: https://anythingllm.com/
- Imagen Docker FlagOS: harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:minicpm-o-4.5-zhenwu-20261217
- Repositorio ModelScope: FlagRelease/MiniCPM-o-4.5-zhenwu-FlagOS (misma organizacion)
