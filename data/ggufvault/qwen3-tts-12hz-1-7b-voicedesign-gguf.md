# ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign es un modelo de síntesis de voz (text-to-speech) de la familia Qwen3-TTS, desarrollado por Alibaba Qwen y publicado en Hugging Face con licencia Apache 2.0. Este repositorio concreto, `ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF`, no es el modelo original, sino una conversión a formato GGUF con cuantización estática K-Quant realizada por el usuario ggufvault, pensada para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base, `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign`, emplea la arquitectura `Qwen3TTSForConditionalGeneration` (tipo `qwen3_tts`) y tiene aproximadamente 1,73 mil millones de parámetros en los metadatos del Hub (la model card indica 1,92B). Su nombre sugiere una tasa de muestreo de 12 kHz y una variante orientada al diseño de voces ("VoiceDesign"), es decir, a la generación de voz a partir de una descripción textual del timbre o estilo. Su relevancia actual radica en que permite desplegar TTS en hardware de consumo mediante ficheros de entre 1,20 GB (Q4_K_M) y 1,85 GB (Q8_0).

Hay una inconsistencia notable que conviene tener presente: el repositorio está etiquetado y configurado en el Hub como `pipeline: text-generation` y `library_name: transformers`, y la model card incluye formato de prompt ChatML, soporte de *tool calling* y ejemplos de razonamiento y código, que son propios de un modelo de texto, no de un TTS. En ausencia de información adicional, se documentan ambos aspectos: las funcionalidades de TTS que indica el nombre del modelo base y las capacidades de texto que declara explícitamente la model card del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (`qwen3_tts`); tipo transformer, detalles internos no disponibles |
| Parámetros totales | 1.733.157.888 (metadatos del Hub); la model card indica 1,92B |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los ejemplos de llama.cpp usan `-c 8192`, valor de ejemplo, no especificación oficial) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estática vía llama.cpp) |
| Idiomas soportados | No disponible (la etiqueta `multilingual` aparece en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (además de safetensors en el modelo base) |

Tamaños de fichero y requisitos mínimos declarados por el autor:

| Cuantización | Tamaño | RAM/VRAM mínima | Notas del autor |
|---|---:|---:|---|
| Q8_0 | 1,85 GB | ~2,5 GB | Calidad muy alta, prácticamente indistinguible de BF16 |
| Q6_K | 1,51 GB | ~2,1 GB | Calidad muy alta, recomendada |
| Q5_K_M | 1,35 GB | ~2,0 GB | Calidad alta, equilibrio de memoria, recomendada |
| Q4_K_M | 1,20 GB | ~1,8 GB | Mejor relación velocidad/calidad (~4,85 bpw), la más popular |

Tamaño total del repositorio: 5,9 GB. Valores por defecto de muestreo de la `generation_config.json` origen: `temperature=0.9`, `top_p=1.0`, `top_k=50`, `repetition_penalty=1.05`.

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3TTSForConditionalGeneration`, identificada con el tipo `qwen3_tts` en el ecosistema llama.cpp. Se trata presumiblemente de un transformer autorregresivo adaptado a la generación de tokens de audio para TTS, con una tasa de 12 kHz según el nombre del modelo; sin embargo, no se dispone de detalles sobre el número de capas, dimensión oculta, mecanismo de atención, códec o vocoder, ni sobre si incorpora innovaciones como atención lineal o decodificación especulativa.

Tampoco hay información disponible sobre los datos de entrenamiento: número de tokens, composición del corpus, idiomas de entrenamiento, ni si se aplicó RLHF, DPO o algún ajuste posterior. Lo único documentado en este repositorio es el proceso de cuantización: conversión a GGUF mediante K-Quant estática con llama.cpp, generando los cuatro niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M a partir de los pesos originales de `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign`. La model card advierte que los ficheros grandes pueden estar divididos en shards `00001-of-0000N.gguf` y que solo debe pasarse el primer shard a llama.cpp, Ollama o LM Studio.

## Capacidades

- Síntesis de voz (text-to-speech) orientada al diseño de voces: según el nombre del modelo base, genera audio a partir de texto y, presumiblemente, de descripciones de estilo de voz. No se detalla el uso concreto de las etiquetas de diseño de voz.
- Generación de texto genérica: el repositorio está configurado como `text-generation` y la model card muestra ejemplos de prompts de texto en formato ChatML.
- Razonamiento y código: la model card cita "razonamiento y coding retention" al describir los niveles de cuantización, aunque no aporta datos medidos.
- Soporte de tool calling / function calling: la model card documenta el formato de prompt con bloque `<tools>` y respuesta `<tool_call>`, con el esquema JSON de herramientas en el mensaje de sistema.
- Multi-turno y agentes: al usar ChatML con roles `system`/`user`/`assistant` y tokens de parada `<|im_end|>` y `<|im_start|>`, admite conversaciones multi-turno; no hay documentación específica de razonamiento multi-paso.
- Multilingüe: etiqueta `multilingual` en los tags, sin lista de idiomas confirmada.
- Modo thinking: no se menciona en la información disponible.
- Visión o audio de entrada: no disponible (solo se documenta salida de audio TTS).

## Casos de uso

- Generación de voz local en aplicaciones de escritorio: usar el fichero Q4_K_M (1,20 GB) con Ollama o LM Studio para convertir texto en audio sin depender de servicios en la nube, con requisitos de memoria de unos 1,8 GB.
- Audiolibros y narración con estilos de voz diferenciados: el sufijo "VoiceDesign" sugiere la posibilidad de controlar el timbre mediante descripción textual, lo que permitiría generar voces distintas por personaje desde un único modelo de 1,7B.
- Integración en pipelines de preproducción de audio para vídeo o pódcasts: cuantizaciones Q6_K o Q8_0 (1,51–1,85 GB) ofrecen calidad máxima para lotes offline en una GPU de consumo.
- Asistentes de voz embebidos en dispositivos con recursos limitados: el nivel Q4_K_M, con 1,20 GB de pesos y mínimos de ~1,8 GB, encaja en mini-PC, Raspberry Pi 5 con 8 GB o portátiles sin GPU dedicada.
- Servidores compatibles con OpenAI mediante llama-server: el flag `--port 8080` y la etiqueta `endpoints_compatible` permiten exponer el modelo como API HTTP y conectarlo a clientes que hablen el protocolo OpenAI.
- Pruebas de prototipado con tool calling en texto: si se confirma el comportamiento de texto, el formato ChatML con `<tools>` y `<tool_call>` sirve para experimentar con agentes sencillos que invocan funciones definidas por JSON.
- Evaluación comparativa de cuantizaciones para TTS: el repositorio incluye los cuatro niveles K-Quant, útil para medir la degradación perceptual de Q4_K_M frente a Q8_0 en un mismo corpus de frases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo ofrece valoraciones cualitativas del autor sobre la retención de calidad ("prácticamente indistinguible de BF16", "near-perfect reasoning & coding retention"), sin métricas objetivas como MMLU, HumanEval, GSM8K ni métricas de TTS como MOS, WER o RTF.

## Requisitos de hardware

- VRAM/RAM mínima para inferencia según el autor: ~2,5 GB con Q8_0, ~2,1 GB con Q6_K, ~2,0 GB con Q5_K_M y ~1,8 GB con Q4_K_M.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090) puede cargar los cuatro niveles; con Q4_K_M basta una GPU de 2 GB de VRAM si se permite un pequeño desbordamiento a RAM del sistema.
- GPU de datacenter: A100, H100 o L40S son innecesarias por tamaño, pero permiten paralelizar muchas solicitudes concurrentes si el servidor lo soporta.
- Despliegue: llama.cpp (CLI y `llama serve`), Ollama (`ollama run hf.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI. No se menciona compatibilidad con vLLM ni TGI.
- Opciones de aceleración: `-ngl 99` para descargar todas las capas en GPU y `-fa auto` para atención Flash en los ejemplos del autor.
- Latencia y throughput: no disponibles. En TTS, la tasa de 12 kHz del nombre del modelo sugiere audio de menor calidad que 24 kHz, pero no hay mediciones de tiempo real (RTF) publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (GGUF, este repo) | 1,73B (1,92B según model card) | No disponible | Sin benchmarks; valoraciones cualitativas del autor | Apache 2.0 | GGUF en Hugging Face; llama.cpp, Ollama, LM Studio |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (original) | 1,73B | No disponible | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Otros modelos TTS de ~1–2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (TTS de tamaño similar) en el material proporcionado, por lo que la comparativa se limita al propio modelo base y sus cuantizaciones.

## Limitaciones y advertencias

- Inconsistencia de metadatos: el repositorio se publica con `pipeline: text-generation` y capacidades de chat, tool calling y código, mientras que el nombre del modelo base indica un sistema TTS. Conviene verificar con pruebas propias qué hace realmente el GGUF antes de integrarlo en producción.
- Riesgo de alucinación y artefactos: como cualquier modelo generativo de audio o texto, puede producir salidas incorrectas, voces inestables o texto inventado; sin benchmarks ni métricas de calidad no se puede acotar el riesgo.
- Idiomas: solo existe la etiqueta `multilingual`; no se especifica qué idiomas están soportados ni su calidad relativa.
- Longitud de contexto: no documentada; los ejemplos de llama.cpp usan 8192 tokens como valor de lanzamiento, no como límite oficial.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar avisos de copyright y licencia; el modelo base es de Alibaba Qwen, por lo que conviene revisar también las condiciones del repositorio original.
- Cuantización: las pérdidas de calidad de Q4_K_M y Q5_K_M no han sido medidas objetivamente en TTS; para producción sensible al timbre, usar Q6_K o Q8_0.
- Ficheros divididos: si los pesos se distribuyen en shards, hay que descargar todos y pasar solo el primero al runtime.
- Sin información de entrenamiento: no se conocen sesgos de datos, composición del corpus ni procedencia de las voces, lo que dificulta evaluar sesgos o problemas de derechos sobre las voces generadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Fichero Q8_0: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/blob/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/blob/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/blob/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q5_K_M.gguf
- Fichero Q4_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q4_K_M.gguf
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
