# ggufvault/LFM3-Omni-2B-i1-GGUF

## Resumen

LFM3-Omni-2B-i1-GGUF es una recopilación de ficheros GGUF cuantizados del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario ggufvault. Se trata de una cuantización de tipo "i1" (iMatrix) generada con llama.cpp, orientada al despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base es una variante de 2,17B parámetros (1.728.801.600 parámetros en los metadatos del Hub) con arquitectura `Lfm3OmniForConditionalGeneration`, perteneciente a la familia LFM3 de Liquid AI.

El modelo combina procesamiento de texto, visión, audio y speech-to-speech, con un enfoque explícitamente orientado a dispositivos edge. Soporta ocho idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés y coreano) y utiliza una plantilla de chat ChatML de estilo Qwen, con soporte de etiquetas think para razonamiento opcional. El repositorio ocupa 3,1 GB en total y acumula 3.058 descargas.

Su relevancia radica en que permite ejecutar un modelo omni (texto, imagen, audio y habla) en hardware local con cuantizaciones agresivas no lineales (IQ3_M, IQ4_XS, IQ4_NL), protegiendo tensores de salida y embeddings con Q8_0. La licencia es "other", por lo que las restricciones concretas deben consultarse en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (lfm3_omni), multimodal omni |
| Parametros totales | 2,17B (metadatos del Hub: 1.728.801.600) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con proteccion de tensores Q8_0 en salida y embeddings) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp), con chat template Jinja2 embebida |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Lfm3OmniForConditionalGeneration` (identificador `lfm3_omni`), una arquitectura omni de la familia LFM3 de Liquid AI diseñada para procesar entradas de texto, imagen, audio y vídeo y generar salidas de texto y audio. La model card de esta cuantización no detalla el número de capas, atención (si es completa o lineal), ni la composición del dataset de preentrenamiento, por lo que esos datos quedan como no disponibles en la información proporcionada.

En cuanto al proceso de cuantización, ggufvault emplea un corpus de calibración propio denominado `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool, código y cadena de pensamiento). La composición incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración son `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibración. El perfil es `sota_protect` con protección de tensores de salida y embeddings a Q8_0, y los valores de muestreo por defecto del modelo base son `temperature=0`, `top_k=1` y `repetition_penalty=1.0`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Soporte multimodal omni: procesamiento de imagen, vídeo y audio, y generación de audio de salida (`<|audio_out|>`).
- Speech-to-speech nativo (según las etiquetas del modelo base).
- Tool calling y function calling mediante el bloque `<tool_call>` en la plantilla de chat.
- Modo de razonamiento opcional mediante etiquetas think (parámetros `enable_thinking` y `preserve_thinking` en la plantilla Jinja2).
- Multilingüe en ocho idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés y coreano.
- Compatible con runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente de voz local en dispositivos edge: el modelo base acepta audio de entrada y produce salida de audio, por lo que puede implementar un bucle speech-to-speech completo en una Raspberry Pi o un portátil sin conexión a la nube.
- Atención al cliente con soporte de herramientas: la plantilla ChatML incluye `<tool_call>`, de modo que el modelo puede invocar APIs (consultas de pedidos, cambios de reserva) en un flujo conversacional de varios turnos.
- Transcripción y resumen multimodal: combinar audio e imagen (capturas, documentos escaneados) para generar resúmenes en el idioma del usuario entre los ocho soportados.
- Razonamiento matemático en local: el corpus de calibración incluye `gsm8k` y las etiquetas think permiten activar cadena de pensamiento para problemas aritméticos sin enviar datos fuera del dispositivo.
- Generación y asistencia de código offline: con soporte de `python_code_instructions` en la calibración, puede usarse en IDE con OpenAI-compatible endpoints (Ollama, LM Studio) para autocompletado y explicación de fragmentos.
- Prototipado de agentes en investigación: 2,17B parámetros y cuantización IQ3_M permiten ejecutar pruebas de agentes multi-paso con tool calling en una GPU de consumo, útil para iterar pipelines antes de pasar a modelos mayores.
- Despliegue de moderación o etiquetado multimodal en entornos con privacidad: al ejecutarse en local con llama.cpp, los datos de imagen y audio no salen del entorno, lo que encaja en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,6 GB con IQ3_M, 1,5-2,0 GB con IQ4_XS e IQ4_NL (el repo pesa 3,1 GB en total con todos los ficheros, pero cada cuantización individual es menor).
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, Apple Silicon M-series con 8 GB unificados).
- GPU recomendadas: cualquier GPU con soporte CUDA, ROCm o Metal; no requiere A100 ni H100. Para batch alto se recomienda RTX 4090 o A10G.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repo indica compatibilidad con endpoints de tipo OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-i1-GGUF (este) | 2,17B | no disponible | Texto, imagen, vídeo, audio, speech-to-speech | other | GGUF, llama.cpp/Ollama/LM Studio |
| LFM3-Omni-2B (base) | 2,17B | no disponible | Igual que la cuantización | other | Hugging Face (pesos originales) |
| LFM3-Omni-2B-GGUF (K-quants) | 2,17B | no disponible | Igual | other | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M |

Las alternativas comparables sugeridas por el propio repositorio son el modelo base LFM3-Omni-2B y la variante K-quant estándar publicada por ggufvault. No se dispone de datos de contexto ni de benchmarks para comparar frente a otros modelos omni de tamaño similar.

## Limitaciones y advertencias

- Licencia `other`: las condiciones de uso comercial y redistribución deben verificarse en la model card de `LiquidAI/LFM3-Omni-2B`; no se detallan en esta cuantización.
- Riesgo de alucinación inherente a un modelo de 2,17B parámetros, especialmente en contextos largos o tareas de razonamiento complejo.
- Cuantizaciones IQ3_M e IQ4_XS pueden degradar la calidad en tareas de percepción visual y audio frente a Q4_K_M o superiores.
- La model card no documenta longitud de contexto ni ventana de audio/imagen máxima; conviene validar empíricamente antes de producción.
- Los ficheros son cuantizaciones no oficiales de un tercero (ggufvault); los comportamientos y plantillas pueden diferir del modelo base.
- Los valores de muestreo por defecto (`temperature=0`, `top_k=1`) son deterministas y pueden no ser adecuados para todas las tareas; ajústalos según el caso de uso.
- El soporte de tool calling depende de que el runtime respete la plantilla Jinja2 embebida y `--jinja` en llama.cpp.
- No hay garantía de mantenimiento continuado del repositorio de cuantización.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Variante K-quant de ggufvault: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración Bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset OpenHermes 2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de instrucciones de código Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
