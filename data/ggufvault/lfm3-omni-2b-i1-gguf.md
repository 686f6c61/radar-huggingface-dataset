# ggufvault/LFM3-Omni-2B-i1-GGUF

## Resumen

LFM3-Omni-2B-i1-GGUF es una cuantización en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario ggufvault. Se trata de una variante cuantizada con el método i1 (iMatrix) en niveles IQ4_NL, IQ4_XS e IQ3_M, pensada para ejecutar el modelo en local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base, desarrollado por Liquid AI, es un modelo "omni" de 2,17 mil millones de parámetros que combina procesamiento de texto, visión y audio, incluyendo capacidad de speech-to-speech, orientado a despliegue en dispositivos edge.

La relevancia de esta publicación radica en que permite ejecutar un modelo multimodal completo (texto, imagen, audio) en hardware de consumo, algo poco habitual en la categoría omni. El autor mantiene además una colección paralela con cuantizaciones K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en ggufvault/LFM3-Omni-2B-GGUF. El repositorio ocupa 3,1 GB y acumula 3.552 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (lfm3_omni) |
| Parametros totales | 2,17B (1.728.801.600 según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1/iMatrix); K-Quants estándar en repo separado |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Lfm3OmniForConditionalGeneration`, identificada como `lfm3_omni`, un modelo multimodal de Liquid AI que integra entradas de texto, imagen, vídeo y audio, con soporte de salida de audio (`<|audio_out|>`). La model card de esta cuantización no detalla la arquitectura interna (transformer, híbrido, SSM, etc.) ni el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esos datos corresponden al modelo base LiquidAI/LFM3-Omni-2B y no están disponibles en la información proporcionada.

El proceso de cuantización sí está documentado: se usó llama.cpp con cuantizaciones no lineales IQ* y protección de tensores de salida y embeddings en Q8_0, con perfil `sota_protect`. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid: chat, herramientas, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibración). La plantilla de chat es ChatML (estilo Qwen, "thinking-ready"), con etiquetas think opcionales y tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y soporte de modo thinking opcional.
- Procesamiento multimodal: imagen (`<|image|>`), vídeo (`<|video|>`) y audio (`<|audio|>`).
- Salida de audio mediante el token especial `<|audio_out|>`, lo que habilita speech-to-speech.
- Tool calling / function calling con formato `<tool_call>` en la plantilla de chat.
- Soporte multilingüe en ocho idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés y coreano.
- Orientado a razonamiento multi-paso mediante el modo thinking y a uso en agentes conversacionales.
- Compatible con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp/Ollama/LM Studio.

## Casos de uso

- Asistente de voz en local: el modelo acepta audio de entrada y genera salida de audio (`<|audio_out|>`), por lo que puede integrarse en un pipeline de speech-to-speech sin depender de la nube, con la ventaja de privacidad y latencia baja en hardware de consumo.
- Atención al cliente multimodal: puede gestionar conversaciones multi-turno con imágenes o audio adjuntos (capturas, notas de voz) gracias a la plantilla ChatML y al soporte de contenido estructurado.
- Descripción y análisis de imágenes en edge: con cuantización IQ4_NL o IQ4_XS cabe en GPU de consumo y permite etiquetado automático de imágenes o accesibilidad visual en dispositivos locales.
- Agentes con tool calling: el formato `<tool_call>` y el modo thinking permiten construir agentes que invocan funciones externas (APIs, búsqueda, cálculo) en flujos multi-paso.
- Transcripción y resumen de audio: la entrada de audio combinada con generación de texto permite transcribir y resumir reuniones o notas de voz sin salir del dispositivo.
- Generación y asistencia de código en local: la calibración incluyó código Python y el modelo soporta chat de código; puede usarse como asistente de programación en IDE con LM Studio o Ollama.
- Prototipado de asistentes multilingües: los ocho idiomas soportados permiten desplegar un asistente común para equipos internacionales sin modelos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para 2,17B parámetros, IQ4_NL/IQ4_XS rondan 1,3-1,5 GB de pesos; IQ3_M baja a aproximadamente 1,1-1,2 GB. Con overhead de contexto y buffers de llama.cpp, el consumo total se sitúa en torno a 2-3 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y en iGPU modernas con memoria compartida. En A100/H100 se ejecuta sin problema pero resulta sobredimensionada.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más; también en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B (i1-GGUF) | 2,17B | no disponible | texto, imagen, vídeo, audio | other | GGUF en HF |
| LiquidAI/LFM3-Omni-2B (base) | 2,17B | no disponible | texto, imagen, vídeo, audio | other | safetensors en HF |
| ggufvault/LFM3-Omni-2B-GGUF (K-Quants) | 2,17B | no disponible | texto, imagen, vídeo, audio | other | GGUF en HF |
| Otros modelos omni de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos omni de tamaño similar no está disponible en la información proporcionada; las tres variantes listadas comparten base y solo difieren en el método de cuantización.

## Limitaciones y advertencias

- La licencia es `other`: es necesario consultar los términos del modelo base LiquidAI/LFM3-Omni-2B antes de cualquier uso comercial.
- Al ser una cuantización IQ3_M/IQ4_XS, puede haber pérdida de calidad frente al modelo base en tareas de razonamiento y multimodalidad; se recomienda IQ4_NL para producción.
- Riesgo de alucinación inherente a modelos de 2B parámetros, especialmente en contextos largos o tareas de conocimiento factual.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse una ventana amplia.
- El soporte de audio y visión en llama.cpp depende de la versión del runtime y de la integración de los proyectores multimodales; puede no funcionar en todas las interfaces (Ollama, LM Studio) con la misma completitud.
- Los idiomas soportados son ocho; el español no figura en la lista, por lo que el rendimiento en castellano puede ser inferior al de inglés.
- Los parámetros de muestreo por defecto del modelo base son `temperature=0`, `top_k=1`, `repetition_penalty=1.0` (decodificación determinista); conviene ajustarlos para tareas creativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
