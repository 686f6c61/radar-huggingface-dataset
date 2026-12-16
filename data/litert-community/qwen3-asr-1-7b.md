# litert-community/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Qwen (Alibaba) y convertido por la comunidad litert-community al formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo (on-device) con el runtime LiteRT-LM de Google. El modelo combina un codificador de audio de 24 capas con un modelo de lenguaje Qwen3 de 28 capas, con un total de 2,04 mil millones de parámetros, y produce transcripciones con etiqueta de idioma integrada.

La relevancia de esta conversión radica en que empaqueta audio de entrada y texto de salida en un único archivo optimizado para ejecutarse en hardware de borde (teléfonos, dispositivos embebidos) sin necesidad de servicios en la nube. El modelo soporta 30 idiomas y 22 dialectos chinos según la model card original, y esta ficha se ha evaluado en inglés, mandarín y japonés. La versión de 30 segundos fue reescrita el 17 de noviembre de 2026 para optimizar el grafo de prefill/decode en GPU, manteniendo todos los pesos sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de 24 capas + modelo de lenguaje Qwen3 de 28 capas |
| Parametros totales | 2,04 B |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (KV cache) |
| Tipos de cuantizacion | LM int8 dinámico (pesos) con tabla de embeddings int8; codificador de audio fp16 con cómputo fp32 |
| Idiomas soportados | 30 idiomas: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos componentes: un codificador de audio de 24 capas que procesa ventanas de 30 segundos o 15 segundos (según el archivo) a partir de PCM de 16 kHz, y un modelo de lenguaje Qwen3 de 28 capas que genera la transcripción. El front-end de audio calcula el espectrograma log-mel internamente (STFT, banco de filtros Slaney y normalización). El codificador convierte cada ventana en un número fijo de tokens de audio: 390 tokens para el archivo de 30 segundos y 195 para el de 15 segundos.

El formato de salida del modelo es `language <nombre><asr_text><transcript>`, lo que permite identificar el idioma de forma automática o forzarlo añadiendo un ítem de texto `language Chinese<asr_text>` al mensaje. El prompt utilizado por la plantilla es `<|im_start|>user<|audio_start|>` + audio + `<|audio_end|><|im_end|><|im_start|>assistant\n`, correspondiente a la exportación de Qwen3-ASR de litert-torch. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) con transcripción de audio a texto.
- Identificación automática del idioma de entrada, con etiqueta `language <nombre>` en la salida.
- Forzado de idioma mediante un ítem de texto en el mensaje (`language Chinese<asr_text>`), que hace que el modelo escriba solo la transcripción.
- Soporte de 30 idiomas y 22 dialectos chinos según la model card original.
- Procesamiento de clips de hasta 30 segundos (archivo de 30 s) o hasta 15 segundos por ventana (archivo de 15 s, con clips más largos procesados en múltiples ventanas).
- Ejecución en dispositivo (on-device) mediante el runtime LiteRT-LM, sin necesidad de cambios en el runtime.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión o audio más allá del ASR.

## Casos de uso

- Transcripción en tiempo real en aplicaciones móviles: el modelo puede ejecutarse en el CPU o GPU de un teléfono (por ejemplo, Galaxy S26) con el runtime LiteRT-LM, transcribiendo clips de hasta 30 segundos sin conexión a la nube, lo que es adecuado para aplicaciones de notas de voz o subtitulado local.
- Subtitulado de vídeo y audio en dispositivos de borde: con el archivo de 15 segundos, los clips de hasta 15 segundos consumen la mitad del trabajo de codificador y prefill que el archivo de 30 segundos, lo que lo hace adecuado para transcripción de segmentos cortos en dispositivos con recursos limitados.
- Asistentes de voz multilingües: el modelo identifica automáticamente el idioma de entrada (30 idiomas soportados) y transcribe, lo que permite integrarlo en asistentes que atienden usuarios en varios idiomas sin configurar el idioma manualmente.
- Transcripción de reuniones y llamadas en dispositivos locales: la ventana de 30 segundos y la KV cache de 1024 tokens permiten procesar segmentos de conversación de forma incremental, manteniendo la privacidad al no enviar audio a servidores externos.
- Aplicaciones de accesibilidad: transcripción de voz a texto en tiempo real para personas con discapacidad auditiva, ejecutándose localmente en el dispositivo con latencia medida de 28,5 a 28,8 tokens/s en GPU de Galaxy S26.
- Procesamiento de audio en entornos sin conectividad: el formato `.litertlm` y el runtime LiteRT-LM permiten desplegar el modelo en dispositivos embebidos o en modo avión, adecuado para aplicaciones de campo o entornos aislados.
- Forzado de idioma en pipelines de transcripción: añadiendo `language Chinese<asr_text>` al mensaje se obtiene solo la transcripción en el idioma especificado, útil en pipelines donde el idioma de origen es conocido y se quiere evitar la etiqueta de idioma en la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona métricas de rendimiento en dispositivo: en un Galaxy S26 (SM-S942Q) con CPU de 4 hilos y LiteRT-LM 0.17.1, el archivo de 30 segundos decodificó entre 28,5 y 28,8 tokens/s en la primera de tres iteraciones tras un prefill de 512 tokens con el archivo reescrito para GPU (LiteRT-LM v0.19.0), frente a 25,4-26,4 tokens/s del archivo anterior. También se reportan tasas de error de carácter (CER) del 6,65 % en mandarín y 6,06 % en japonés con la plantilla de chat del checkpoint, y 8 de 50 clips en mandarín etiquetados como `English` con transcripción en chino.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de 30 segundos ocupa 2,69 GB y el de 15 segundos 2,70 GB en disco; el modelo está cuantizado a int8 para el LM y fp16 para el codificador de audio, por lo que la memoria necesaria en ejecución es del orden de 2-3 GB.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo está diseñado para GPU integradas en dispositivos móviles (se probó en Galaxy S26).
- Cabe en GPU de consumo: sí, por el tamaño del archivo (aproximadamente 2,7 GB), es viable en GPU de consumo con al menos 4 GB de VRAM, aunque no se han publicado pruebas en GPU de escritorio.
- Opciones de despliegue: runtime LiteRT-LM (versiones 0.17.1 a 0.19.2 probadas), con API Kotlin (`litertlm-android`) para Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,5-28,8 tokens/s en GPU de Galaxy S26 en la primera iteración tras prefill de 512 tokens (archivo de 30 s reescrito); las iteraciones posteriores pueden verse ralentizadas por el límite térmico de la GPU del teléfono. No se proporcionan datos de latencia para el archivo de 15 segundos en la información disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (ASR on-device) ni resultados de benchmarks que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está diseñado para clips de hasta 30 segundos (archivo de 30 s) o ventanas de 15 segundos (archivo de 15 s); los clips de más de 30 segundos no se probaron con ninguno de los dos archivos.
- La salida incluye la etiqueta `language <nombre>` que debe separarse en `<asr_text>` para obtener solo la transcripción; en las pruebas, un clip en inglés (dos en la ejecución en GPU) devolvió `language None` seguido de la transcripción en inglés.
- Con la plantilla de chat del checkpoint, 8 de 50 clips en mandarín se etiquetaron como `English` con transcripción en chino, lo que indica posibles errores de identificación de idioma.
- El archivo de 15 segundos no tiene el grafo GPU del 17 de noviembre de 2026 y conserva la forma de grafo anterior.
- El archivo reescrito para GPU solo se probó con LiteRT-LM 0.19.0 a 0.19.2; no se probaron runtimes anteriores con él.
- Los mensajes de sistema son ignorados por la plantilla.
- El rendimiento en iteraciones posteriores puede degradarse por el límite térmico de la GPU del dispositivo.
- No se dispone de información sobre sesgos conocidos ni sobre restricciones adicionales de licencia (la licencia es Apache 2.0, que permite uso comercial).
- El modelo está orientado a ASR; no se dispone de información sobre otras capacidades (razonamiento, código, tool calling) en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3-ASR-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
