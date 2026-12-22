# dakotablake/Qwen3-TTS-12Hz-1.7B-CustomVoice

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice es un modelo de síntesis de voz (text-to-speech) end-to-end de 1.700 millones de parámetros desarrollado por Qwen (Alibaba), publicado en el Hub de Hugging Face bajo el repositorio dakotablake/Qwen3-TTS-12Hz-1.7B-CustomVoice. La variante CustomVoice ofrece control de estilo sobre un conjunto de nueve timbres predefinidos que cubren combinaciones de género, edad, idioma y dialecto, y permite ajustar tono, velocidad y expresión emocional mediante instrucciones en lenguaje natural.

El modelo se apoya en el tokenizador propio Qwen3-TTS-Tokenizer-12Hz, que comprime señales de audio a una frecuencia de 12 Hz y preserva información paralingüística y características del entorno acústico. Emplea una arquitectura de LM discreto con múltiples codebooks (multi-codebook LM) que evita los cuellos de botella de los esquemas tradicionales LM+DiT, y una arquitectura híbrida de generación en streaming de doble pista (Dual-Track) que permite emitir el primer paquete de audio tras un solo carácter de entrada.

Su relevancia actual radica en la combinación de baja latencia (hasta 97 ms de extremo a extremo según la model card), soporte de 10 idiomas y licencia Apache 2.0, lo que facilita su integración en aplicaciones de voz en tiempo real y en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LM discreto multi-codebook con tokenizador acústico Qwen3-TTS-Tokenizer-12Hz y generación en streaming Dual-Track |
| Parámetros totales | 1.916.676.352 (≈1,7 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura de modelo de lenguaje discreto con múltiples codebooks (multi-codebook LM) para modelar el audio de extremo a extremo, prescindiendo de un decodificador DiT independiente. La señal de voz se codifica mediante Qwen3-TTS-Tokenizer-12Hz, un tokenizador acústico propio que opera a 12 Hz y que, según la model card, logra una compresión eficiente preservando información paralingüística y ambiental. La reconstrucción del audio se realiza con una arquitectura ligera no-DiT.

La generación se apoya en una arquitectura híbrida de streaming de doble pista (Dual-Track hybrid streaming) que permite al mismo modelo operar en modo streaming y no-streaming. La model card indica que el modelo puede emitir el primer paquete de audio tras la entrada de un único carácter, con una latencia de síntesis extremo a extremo de hasta 97 ms. También incorpora comprensión del texto de entrada para ajustar de forma adaptativa tono, ritmo y expresión emocional, además de mostrar mayor robustez frente a texto de entrada ruidoso. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de voz a partir de texto con nueve timbres predefinidos que cubren género, edad, idioma y dialecto.
- Control de estilo mediante instrucciones en lenguaje natural: timbre, emoción, prosodia y velocidad.
- Generación en streaming con latencia muy baja (hasta 97 ms de extremo a extremo según la model card).
- Soporte multilingüe en 10 idiomas, incluido el español.
- Comprensión semántica del texto para adaptar la entonación y la expresión emocional.
- Robustez frente a texto de entrada ruidoso.
- Modo no-streaming para síntesis completa.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Asistentes de voz en tiempo real: la latencia de hasta 97 ms y el modo streaming permiten integrar el modelo en agentes conversacionales por voz con respuestas naturales y sin esperas perceptibles.
- Atención al cliente automatizada: los nueve timbres predefinidos y el control de emoción permiten asignar voces consistentes por marca o por tipo de consulta en flujos multi-turno.
- Audiolibros y narración: el ajuste de tono, ritmo y expresión emocional mediante instrucciones facilita generar narraciones con matices por personaje o por escena.
- Locución publicitaria y doblaje: el control de estilo permite producir variantes de una misma frase con distintas emociones y velocidades sin regrabar.
- Sistemas de accesibilidad: lectura de textos largos en 10 idiomas con voces configurables para usuarios con discapacidad visual.
- Generación de contenido para vídeo y pódcast: síntesis rápida de guiones con múltiples voces y estilos para producción de audio a escala.
- Integración en aplicaciones de telefonía o IVR: el bajo consumo de un modelo de 1,7 B y la licencia Apache 2.0 permiten desplegarlo en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,5 GB en safetensors; en precisión completa (fp16/bf16) se requiere aproximadamente 4 GB de VRAM, y en cuantizaciones de 8 bits o 4 bits podría reducirse a la mitad o menos (no se especifican cuantizaciones oficiales).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs de consumo como RTX 4090 o RTX 3090 en fp16, y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 6-8 GB de VRAM o más en fp16, aunque no se confirma en la documentación.
- Opciones de despliegue: la model card menciona el paquete qwen-tts y vLLM; también se ofrecen comandos de descarga mediante ModelScope y huggingface-cli. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia de síntesis extremo a extremo de hasta 97 ms en modo streaming según la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Streaming | Licencia |
|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice | ≈1,7 B | 10 | Sí | Apache 2.0 |
| Qwen3-TTS-12Hz-0.6B-CustomVoice | ≈0,6 B | 10 | Sí | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | ≈1,7 B | 10 | Sí | Apache 2.0 |
| Qwen3-TTS-12Hz-1.7B-Base | ≈1,7 B | 10 | Sí | Apache 2.0 |

La comparativa se limita a las variantes de la propia familia Qwen3-TTS descritas en la model card; no se dispone de datos de benchmarks ni de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo.
- Riesgo de alucinación no evaluado en la información disponible; en TTS, el riesgo se traduce en prosodia o pronunciación incorrectas.
- La model card no detalla limitaciones de longitud de contexto ni de idioma más allá de los 10 idiomas listados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del tokenizador Qwen3-TTS-Tokenizer-12Hz, que se distribuye como componente separado.
- El repositorio tiene solo 7 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una réplica o espejo no oficial (autor dakotablake) del modelo original de Qwen; se recomienda usar el repositorio oficial Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice.
- No se especifican cuantizaciones oficiales ni requisitos de hardware validados en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dakotablake/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Repositorio oficial en Hugging Face (referenciado en la model card): https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Tokenizador: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Paper (arXiv): https://arxiv.org/abs/2601.15621
- Imagen de introducción: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/qwen3_tts_introduction.png
- Diagrama de arquitectura: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/overview.png
