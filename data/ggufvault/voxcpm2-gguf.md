# ggufvault/VoxCPM2-GGUF

## Resumen

VoxCPM2 es un modelo de síntesis de voz (text-to-speech) desarrollado por OpenBMB, distribuido originalmente en Hugging Face bajo licencia Apache 2.0. Este repositorio concreto, `ggufvault/VoxCPM2-GGUF`, es una conversión cuantizada a formato GGUF realizada por el usuario ggufvault mediante llama.cpp, pensada para despliegue local en herramientas como Ollama, LM Studio, Jan o cualquier runtime compatible con GGUF. La model card etiqueta el pipeline como `text-generation` y menciona explícitamente capacidades de TTS, clonación de voz, diseño de voz y difusión, lo que indica que el modelo base está orientado a la generación de audio a partir de texto más que a la generación de texto puro.

El modelo base declara 2.290 millones de parámetros según la model card del cuantizador, aunque los metadatos del Hub para los pesos completos indican 1.471.744.128 parámetros (aproximadamente 1,47 mil millones). Esta discrepancia no se resuelve en la información disponible y conviene tenerla en cuenta. El repositorio contiene únicamente una cuantización Q8_0 de 1,57 GB, que según el autor es prácticamente indistinguible de BF16.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de voz multilingüe en hardware de consumo, con una huella de memoria de aproximadamente 2,2 GB de VRAM o RAM. No obstante, la información publicada es escasa: no se detallan datos de entrenamiento, benchmarks ni arquitectura interna más allá de las etiquetas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas mencionan diffusion y transformer; sin detalle) |
| Parámetros totales | 2,29 B según model card; 1.471.744.128 según metadatos del Hub (discrepancia no resuelta) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en los ejemplos de llama.cpp y en el Modelfile de Ollama; no confirmado como máximo oficial) |
| Tipos de cuantización | Q8_0 publicado; la model card menciona Q6_K, Q5_K_M y Q4_K_M como métodos soportados, pero solo Q8_0 está disponible en el repo |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo base. Las etiquetas de la model card incluyen `diffusion`, `text-to-speech`, `voice-cloning` y `voice-design`, lo que sugiere un componente de difusión para la generación de audio, probablemente combinado con un transformer para el procesamiento de texto. El pipeline declarado en el Hub es `text-generation`, lo que puede reflejar una clasificación automática poco precisa para un modelo de TTS.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card del cuantizador se limita a describir el proceso de conversión a GGUF con llama.cpp, sin aportar detalles sobre el entrenamiento del modelo original. No hay información sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, según las etiquetas del repositorio.
- Clonación de voz (voice cloning), indicada en las etiquetas.
- Diseño de voz (voice design), es decir, generación de voces con características definidas por el usuario.
- Soporte multilingüe para ocho idiomas: chino, inglés, árabe, birmano, danés, neerlandés, finés y francés.
- Generación de audio mediante un componente de difusión (etiqueta `diffusion`).
- Compatibilidad con formato de chat ChatML (`<|im_start|>` / `<|im_end|>`), lo que permite su uso en interfaces conversacionales.
- Soporte de tool calling nativo a través de `--jinja` en llama-server, según la model card del cuantizador (aplicable al runtime, no necesariamente al modelo).
- No se documentan capacidades de razonamiento, código, matemáticas ni visión.

## Casos de uso

- Locución automatizada de artículos y contenidos web: el modelo puede convertir texto en audio multilingüe con una ventana de contexto de 8192 tokens, adecuada para fragmentos largos de texto antes de la síntesis.
- Generación de audiolibros y pódcast: con soporte de clonación de voz, se puede mantener una voz consistente a lo largo de capítulos extensos, siempre que se gestione el contexto por segmentos.
- Asistentes de voz locales para aplicaciones de escritorio: al ejecutarse en Ollama o llama.cpp con aproximadamente 2,2 GB de memoria, es viable integrarlo en un asistente personal sin depender de la nube.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual o dificultades de lectura, con soporte para varios idiomas europeos y asiáticos.
- Doblaje y localización de contenidos: el soporte de ocho idiomas permite generar pistas de voz en distintos idiomas a partir de un mismo guion, útil en producción de vídeo o formación corporativa.
- Prototipado de interfaces de voz: desarrolladores que necesitan probar flujos conversacionales con voz sintética pueden desplegar el modelo en LM Studio o Jan y conectarlo a una API compatible con OpenAI.
- Investigación en síntesis de voz: al ser un modelo abierto con licencia Apache 2.0 y pesos GGUF, sirve como base para experimentos de clonación y diseño de voz en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,2 GB para la cuantización Q8_0 (1,57 GB de pesos más margen para caché KV).
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM efectiva; tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. También funciona en CPU.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante API compatible con OpenAI.
- Latencia y throughput: no disponibles. Al ser un modelo de audio, la latencia dependerá de la duración del audio generado y no solo del número de tokens de texto.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con otros modelos de TTS del mismo tamaño. La model card no incluye comparaciones ni benchmarks frente a alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- Discrepancia en el número de parámetros: la model card declara 2,29 B y los metadatos del Hub indican 1,47 B; conviene verificar antes de dimensionar infraestructura.
- Solo se publica la cuantización Q8_0; las cuantizaciones Q6_K, Q5_K_M y Q4_K_M mencionadas en la model card no están disponibles en el repositorio.
- La clasificación del pipeline como `text-generation` puede inducir a error: el modelo está orientado a TTS, no a generación de texto convencional.
- No hay información sobre sesgos, calidad de la clonación de voz ni robustez ante textos largos o dominios especializados.
- Riesgo de alucinación y artefactos de audio: no documentado, pero inherente a los modelos generativos de audio.
- La clonación de voz plantea riesgos éticos y legales (suplantación de identidad, deepfakes); la licencia Apache 2.0 no exime del cumplimiento de normativas de protección de datos y derechos de imagen.
- El contexto máximo real no está confirmado; los 8192 tokens son el valor usado en los ejemplos, no una especificación oficial.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base antes de un despliegue en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Archivo Q8_0: https://huggingface.co/ggufvault/VoxCPM2-GGUF/resolve/main/VoxCPM2-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantizaciones GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
