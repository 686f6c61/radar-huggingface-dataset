# jorge-menjivar/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign es un modelo de síntesis de voz (text-to-speech) de la familia Qwen3-TTS, desarrollado por Alibaba Cloud, que permite definir la voz mediante una instrucción en lenguaje natural en lugar de seleccionar un altavoz predefinido. Esta ficha cubre la conversión a formato GGUF publicada por el usuario jorge-menjivar, pensada para su uso con llama.cpp y runtimes compatibles.

La conversión mantiene los pesos originales sin cambios más allá de la cuantización y la reempaquetación al formato de llama.cpp. Se distribuye en dos componentes: un archivo "talker" (el modelo de texto, en Q4_K_M) y un archivo `mmproj` (predictor de códigos y decodificador de códec, en BF16), que deben usarse conjuntamente.

Con 1.733.157.888 parámetros en los pesos completos y un repositorio de 2,8 GB, el modelo está orientado a despliegue local en CPU o GPU de gama media, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto tipo transformer (talker) con predictor de códigos y decodificador de códec (code2wav), operando a 12 Hz |
| Parametros totales | 1.733.157.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (talker estándar), i1-Q4_K_M (talker con importance matrix); mmproj en BF16 |
| Idiomas soportados | No disponible (la model card muestra un ejemplo en inglés con `--tts-lang english`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-VoiceDesign es un sistema de síntesis de voz de Alibaba Cloud que genera audio a una tasa de 12 Hz mediante un componente "talker" que procesa texto y produce tokens de códec, seguido de un predictor de códigos y un decodificador de códec (code2wav) que convierte esos tokens en forma de onda. La variante VoiceDesign permite describir la voz deseada en lenguaje natural, en lugar de depender de un altavoz de referencia o de un conjunto cerrado de voces.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a GGUF se realizó con llama.cpp en el commit `b8d32bd`, incluyendo un parche local a `conversion/qwen3tts.py` para checkpoints sin encoder de altavoz (CustomVoice y VoiceDesign). La cuantización Q4_K_M usa Q4_K para matrices y `token_embd`, Q6_K para `attn_v`, `ffn_down` en 14 de las 28 capas y `output`, y F32 para las normas. La variante i1 aplica una importance matrix generada con `llama-imatrix` sobre un corpus de texto, aunque su beneficio real en este modelo no se ha medido porque el talker procesa principalmente tokens de códec.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) con tasa de 12 Hz.
- Diseño de voz mediante instrucción en lenguaje natural (VoiceDesign).
- Generación de audio en formato WAV a través de `llama-tts`.
- Compatible con runtimes que construyan el prompt upstream con el turno de instrucción antes del texto.
- Soporte de idiomas: no disponible (se muestra un ejemplo con `--tts-lang english`).
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso.

## Casos de uso

- **Locución y narración personalizada**: el modelo permite describir la voz (tono, timbre, estilo) en lenguaje natural, lo que facilita generar narraciones con una voz consistente sin depender de grabaciones de referencia.
- **Prototipado de asistentes de voz**: al ejecutarse en llama.cpp en CPU o GPU de gama media, sirve para validar flujos de texto a voz en local antes de pasar a un despliegue en producción.
- **Generación de audiolibros y contenido educativo**: la cuantización Q4_K_M reduce el peso del talker a aproximadamente 1 GB, lo que permite sintetizar frases en equipos sin GPU dedicada.
- **Integración en pipelines de CI/CD de audio**: al ser un GGUF compatible con llama.cpp, puede incorporarse a scripts de prueba que verifiquen la síntesis de frases fijas y comparen la transcripción resultante con Qwen3-ASR.
- **Pruebas de accesibilidad**: generación de avisos y mensajes hablados en aplicaciones donde se requiera una voz configurable por instrucción.
- **Evaluación comparativa de cuantizaciones**: la disponibilidad de archivos Q4_K_M estándar e i1-Q4_K_M permite medir el impacto de la importance matrix en la calidad del audio sintetizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única verificación documentada es cualitativa: con `llama-tts` en CPU, usando cada archivo talker y una frase en inglés, Qwen3-ASR-1.7B transcribió ambas salidas palabra por palabra.

## Requisitos de hardware

- **VRAM estimada**: el talker Q4_K_M ocupa 1.035.971.520 bytes (aproximadamente 1 GB) y el `mmproj` BF16 ocupa 676.507.744 bytes (aproximadamente 0,68 GB); el total ronda los 1,7 GB de pesos.
- **GPU recomendadas**: no se especifican en la información disponible; por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, así como en A100 o H100 para despliegues de mayor concurrencia.
- **CPU**: la verificación del autor se realizó en CPU con `llama-tts`, por lo que es viable sin GPU.
- **Opciones de despliegue**: llama.cpp (`llama-tts`), con archivos talker y `mmproj`; también es compatible con runtimes que construyan el prompt upstream con el turno de instrucción.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (GGUF, esta ficha) | 1.733.157.888 | No disponible | Apache 2.0 | GGUF (llama.cpp) | Voz por instrucción en lenguaje natural; cuantizado a Q4_K_M |
| Qwen3-TTS-12Hz-1.7B-Base (GGUF de ggml-org) | 1.7B (aprox.) | No disponible | Apache 2.0 | GGUF (llama.cpp) | Variante Base con ruta de referencia de altavoz; misma colocación de tensores Q4_K_M según el autor |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (original) | 1.733.157.888 | No disponible | Apache 2.0 | Pesos originales (Hugging Face) | Pesos sin cuantizar; requiere el runtime original de Qwen3-TTS |

## Limitaciones y advertencias

- La conversión no está hecha ni afiliada por el equipo de Qwen; es una conversión de terceros de los pesos originales.
- En el commit de llama.cpp indicado, `llama-tts` no permite pasar la instrucción de descripción de voz, por lo que el modelo elige una voz sin control del usuario salvo que se use un runtime que construya el prompt upstream.
- El parche local al convertidor omite el encoder de referencia del tokenizador de voz, que solo es utilizable en la ruta de referencia de altavoz (variante Base).
- La importance matrix de la variante i1 se calculó sobre texto, mientras que el talker procesa principalmente tokens de códec; no se ha medido si mejora la calidad.
- No hay información sobre idiomas soportados más allá del ejemplo en inglés.
- No hay datos de sesgos, riesgo de alucinación en audio ni evaluación cuantitativa de calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `LICENSE` copiado de QwenLM/Qwen3-TTS (Copyright 2026 Alibaba Cloud).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jorge-menjivar/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- GGUF de referencia de la variante Base: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Licencia original: https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b8d32bd4fb5af838843a6616776b9a44dc3ac0b3
- Corpus de calibración: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8/2c64bb691316d32915b188e495754ef34931ae71
