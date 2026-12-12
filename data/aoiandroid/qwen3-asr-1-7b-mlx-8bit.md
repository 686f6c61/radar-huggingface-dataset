# aoiandroid/qwen3-asr-1.7b-mlx-8bit

## Resumen

Qwen3-ASR-1.7B-MLX-8bit es una conversion a 8 bits para MLX del modelo de reconocimiento automatico del habla (ASR) Qwen3-ASR-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba. Este repositorio concreto, publicado por el usuario aoiandroid, es un espejo (mirror) de la conversion oficial de mlx-community, mantenido como respaldo de los ficheros que utiliza el proyecto TranslateBlue por si el repositorio upstream deja de estar disponible. No aporta modificaciones propias sobre el modelo original.

El modelo resuelve la tarea de transcripcion de audio a texto y esta empaquetado en formato MLX, el framework de Apple Silicon, lo que lo hace adecuado para inferencia local en equipos Mac con chip de la serie M. Con 2.038.052.480 parametros reales (segun los safetensors) y un peso de repositorio de 2,5 GB en cuantizacion de 8 bits, se situa en la gama de modelos ASR de tamano medio que pueden ejecutarse en hardware de consumo.

La relevancia de esta ficha es doble: por un lado documenta un modelo ASR moderno de la familia Qwen3; por otro, advierte de que el repositorio es un espejo sin model card tecnica propia, por lo que los detalles de arquitectura, entrenamiento y evaluacion deben consultarse en el repositorio upstream de mlx-community y en la documentacion oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de la familia Qwen3, pesos en formato MLX) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); no se documentan otras variantes en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con tokenizer.json, vocab.json, merges.txt, preprocessor_config.json y chat_template.json |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en la informacion proporcionada. El repositorio es un espejo de la conversion MLX 8-bit de mlx-community sobre Qwen3-ASR-1.7B de Alibaba Qwen, y la model card del espejo remite explicitamente al repositorio upstream para detalles de arquitectura, entrenamiento y uso previsto. Por la nomenclatura (qwen3_asr) y el pipeline de audio, se trata de un modelo de reconocimiento del habla, pero no se confirman detalles como tipo de encoder de audio, numero de capas, tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO.

Tampoco se documentan innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible. Cualquier afirmacion al respecto requeriria consultar la model card original de Qwen3-ASR-1.7B y la de mlx-community/Qwen3-ASR-1.7B-8bit.

## Capacidades

- Reconocimiento automatico del habla: transcripcion de audio a texto, segun la tarea implícita en el identificador qwen3_asr y el pipeline de audio.
- Procesamiento de audio mediante preprocessor_config.json incluido en el repositorio.
- Inferencia en Apple Silicon a traves del framework MLX, con pesos ya convertidos a 8 bits.
- Plantilla de chat incluida (chat_template.json), lo que sugiere un formato de conversacion estructurado para las peticiones.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking, vision o audio generativo adicional: no disponible.

## Casos de uso

- Transcripcion local en macOS: ejecutar el modelo con MLX en un Mac con chip M para transcribir reuniones o notas de voz sin enviar audio a servicios en la nube, gracias a los pesos ya cuantizados a 8 bits.
- Subtitulado de videos: integrar el modelo en un pipeline que extraiga audio con ffmpeg y genere subtitulos en formato SRT, aprovechando la inferencia local para evitar costes por minuto de API.
- Respaldo de infraestructura para TranslateBlue: el proposito declarado del espejo es servir de copia de seguridad de los ficheros que usa ese proyecto, de modo que un cambio o caida del repositorio upstream no rompa el pipeline.
- Prototipado de aplicaciones de voz: usar el modelo como componente ASR en demos de asistentes o dictado dentro de entornos de desarrollo en Apple Silicon, con tiempos de puesta en marcha bajos al no requerir GPU dedicada.
- Investigacion en ASR: emplear la variante MLX 8-bit como referencia para comparar precision y latencia frente a la version en otros formatos (por ejemplo, pesos originales en bf16 o GGUF) en hardware de Apple.
- Archivado y busqueda de audio: transcribir grandes volumenes de grabaciones en local y despues indexar el texto resultante para busqueda semantica, manteniendo los datos sensibles fuera de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 2,5 GB en 8 bits; se recomienda al menos 4-6 GB de memoria unificada libre para margen de trabajo del runtime MLX.
- GPU recomendadas: no disponible para CUDA; el formato MLX esta orientado a Apple Silicon (serie M1, M2, M3, M4 y variantes Pro, Max y Ultra).
- Compatibilidad con GPU de consumo NVIDIA: no aplicable al formato MLX; para RTX 4090, A100 o H100 habria que usar la version original del modelo en otro runtime.
- Opciones de despliegue: MLX (mlx-lm / mlx-audio segun el pipeline ASR); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| aoiandroid/qwen3-asr-1.7b-mlx-8bit (este) | 2.038.052.480 | no disponible | Apache 2.0 | safetensors MLX 8-bit | Hugging Face, espejo |
| mlx-community/Qwen3-ASR-1.7B-8bit | no disponible | no disponible | Apache 2.0 | safetensors MLX 8-bit | Hugging Face, upstream |
| Qwen3-ASR-1.7B (original) | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face, upstream de Alibaba Qwen |

No se dispone de datos de rendimiento comparado (WER, latencia) en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas como Whisper u otros modelos ASR.

## Limitaciones y advertencias

- El repositorio es un espejo sin model card tecnica propia: no documenta arquitectura, idiomas, limites de contexto ni evaluacion; hay que remitirse al upstream.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos de acento, idioma o dominio.
- Riesgo de alucinacion y errores de transcripcion: inherente a cualquier modelo ASR; no se aportan tasas de error (WER) que permitan cuantificarlo.
- Limitaciones de idioma: no se listan idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano ni en otros idiomas sin pruebas propias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo original Qwen3-ASR-1.7B en su repositorio upstream.
- Dependencia de Apple Silicon: el formato MLX no es portable a GPUs NVIDIA ni a CPU convencional sin conversion previa.
- Cuantizacion a 8 bits: puede introducir una perdida de precision frente a los pesos originales; no se documenta la degradacion medida.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad, lo que refuerza la recomendacion de usar el upstream como fuente principal.

## Enlaces

- Repositorio del espejo: https://huggingface.co/aoiandroid/qwen3-asr-1.7b-mlx-8bit
- Repositorio upstream de la conversion MLX: https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-8bit
- Modelo original de Alibaba Qwen: no disponible en la informacion proporcionada (referenciado en la model card como Qwen3-ASR-1.7B)
- Framework MLX: no disponible en la informacion proporcionada
