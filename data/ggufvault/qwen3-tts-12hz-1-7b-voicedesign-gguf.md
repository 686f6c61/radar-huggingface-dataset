# ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen3-TTS-12Hz-1.7B-VoiceDesign, un modelo de texto a voz (TTS) desarrollado por Alibaba Qwen y convertido a formato GGUF por ggufvault mediante llama.cpp. El modelo base emplea la arquitectura `Qwen3TTSForConditionalGeneration` (clase `qwen3_tts`) con aproximadamente 1.730 millones de parámetros según los metadatos del Hub (la model card indica 1,92B, discrepancia que conviene verificar en los pesos originales). La variante "12Hz" hace referencia a la frecuencia de muestreo de los tokens de audio del codec subyacente, y "VoiceDesign" indica que el modelo permite disenar y controlar la voz generada mediante instrucciones en lenguaje natural.

La relevancia de este repositorio es practica: ofrece versiones cuantizadas en K-Quant estatico (Q8_0, Q6_K, Q5_K_M y Q4_K_M) que reducen el peso de 3,5 GB en BF16 a entre 1,20 GB y 1,85 GB, permitiendo ejecutar el modelo en GPU de consumo (desde ~1,8 GB de VRAM en Q4_K_M) con llama.cpp, Ollama, LM Studio, Jan o KoboldCpp. La licencia Apache 2.0 facilita su uso comercial. El repositorio tiene 770 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, por lo que se trata de una cuantizacion reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3TTSForConditionalGeneration` (`qwen3_tts`), transformer para generacion de tokens de audio (TTS) |
| Parametros totales | 1.733.157.888 segun metadatos del Hub; la model card indica 1,92B (discrepancia no resuelta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de llama.cpp usan `-c 8192`, pero no se confirma como contexto nativo |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico via llama.cpp) |
| Idiomas soportados | no disponible (el tag `multilingual` sugiere soporte multilingue, sin lista concreta) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un sistema de texto a voz de Qwen con arquitectura `Qwen3TTSForConditionalGeneration`, disenado para generar tokens de audio a una frecuencia de 12 Hz (de ahi el sufijo "12Hz" del nombre). La variante VoiceDesign anade la capacidad de disenar la voz (timbre, estilo, caracteristicas) a partir de instrucciones textuales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; la model card del repositorio cuantizado no detalla el proceso de entrenamiento del modelo base.

La cuantizacion se realiza con llama.cpp mediante K-Quant estatico, generando cuatro niveles de precision. La model card del repositorio cuantizado incluye parametros de muestreo por defecto tomados de `generation_config.json`: `temperature=0.9`, `top_p=1.0`, `top_k=50` y `repetition_penalty=1.05`. El formato de prompt es ChatML con tokens de parada `<|im_start|>` y `<|im_end|>`, e incluye una variante documentada para tool calling con bloques `<tools>` y `<tool_call>`. Conviene senalar que la model card mezcla referencias a "reasoning & coding retention" propias de plantillas genericas de cuantizacion de LLM, lo que sugiere que parte del texto es plantilla y no especifica del modelo TTS.

## Capacidades

- Generacion de voz a partir de texto (text-to-speech) con tokens de audio a 12 Hz.
- Diseno de voz controlado por instrucciones en lenguaje natural (variante VoiceDesign).
- Soporte multilingue segun el tag `multilingual` del repositorio, aunque sin lista de idiomas confirmada.
- Formato de chat ChatML con tokens de parada `<|im_start|>` y `<|im_end|>`.
- Soporte documentado de tool calling y function calling mediante bloques `<tools>` y `<tool_call>` en el prompt.
- Compatibilidad con endpoints compatibles con OpenAI (tag `endpoints_compatible`).
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- No se documentan capacidades de vision, audio de entrada (ASR) ni modo de razonamiento explicito.

## Casos de uso

- Sintesis de voz para asistentes locales: el modelo puede generar audio hablado en un equipo sin GPU dedicada (Q4_K_M requiere ~1,8 GB de VRAM) integrándose en asistentes de escritorio con Ollama o llama.cpp.
- Diseno de voces personalizadas para prototipos: la variante VoiceDesign permite describir caracteristicas de la voz en el prompt, util para demos de personajes o narracion en proyectos de videojuegos y contenido.
- Generacion de audiolibros y narracion: con 1,7B parametros y cuantizacion Q6_K (~2,1 GB) se obtiene calidad cercana a BF16 para narracion de textos largos por lotes.
- Integracion en pipelines de CI/CD para pruebas de audio: al ser GGUF y ejecutable con llama-server, puede levantarse un endpoint compatible con OpenAI en contenedores para pruebas automatizadas de sintesis.
- Accesibilidad en aplicaciones web: lectura de contenido dinamico en voz alta para usuarios con discapacidad visual, desplegando el modelo en el servidor con llama-server y consumiendo el endpoint desde el frontend.
- Sistemas de atencion al cliente con respuestas habladas: combinado con un LLM de chat y tool calling, el modelo puede verbalizar respuestas generadas, aunque el contexto maximo real debe validarse antes de produccion.
- Generacion de avisos y locuciones dinamicas: anuncios de transporte, alertas o mensajes de voz generados en tiempo de ejecucion con baja huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye metricas objetivas (MOS, WER, latencia) ni comparaciones cuantitativas con el modelo base en BF16. Las afirmaciones cualitativas de la model card ("virtually indistinguishable from BF16", "near-perfect reasoning & coding retention") no estan respaldadas por datos y, en el caso de "reasoning & coding", parecen plantilla generica ajena a un modelo TTS.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la model card: Q4_K_M ~1,8 GB; Q5_K_M ~2,0 GB; Q6_K ~2,1 GB; Q8_0 ~2,5 GB.
- Cabe en cualquier GPU de consumo moderna: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, e incluso GPUs integradas con suficiente memoria compartida.
- GPU recomendadas para produccion: A100, H100 o L40S si se necesita alto throughput concurrente; para uso individual, cualquier RTX con >=4 GB de VRAM es suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Parametros de ejecucion sugeridos en la model card: `-ngl 99 -fa auto -c 8192 --temp 0.9 --top-p 1.0 --top-k 50 --repeat-penalty 1.05`.
- Latencia y throughput: no disponibles; no se han publicado mediciones de tiempo real (RTF) ni de tokens de audio por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (GGUF, este repo) | 1,73B (metadatos) / 1,92B (card) | no disponible | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Cuantizado por ggufvault, ejecutable en llama.cpp/Ollama |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | 1,73B / 1,92B | no disponible | Apache 2.0 | transformers/safetensors | Modelo original de Qwen, requiere transformers |
| Otros modelos TTS open source (p. ej. Kokoro, XTTS, Bark) | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas TTS en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Discrepancia en el numero de parametros: los metadatos del Hub indican 1.733.157.888 y la model card 1,92B; conviene verificar con los pesos reales antes de dimensionar infraestructura.
- La model card contiene texto de plantilla generica (menciones a "reasoning & coding retention") que no aplica a un modelo TTS, lo que reduce la fiabilidad de sus afirmaciones cualitativas.
- No hay benchmarks publicados (MOS, WER, latencia) ni validacion de la calidad de las cuantizaciones frente al modelo base en BF16.
- No se especifica la longitud de contexto nativa ni el maximo de texto por generacion; el valor `-c 8192` de los ejemplos es una configuracion de llama.cpp, no una garantia del modelo.
- No se detalla la lista de idiomas soportados ni la calidad por idioma.
- Riesgo de alucinacion y artefactos de audio no cuantificado; en TTS los fallos se manifiestan como prosodia incorrecta, ruido o cortes.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y las posibles restricciones del modelo base de Qwen.
- Repositorio con 0 likes y 770 descargas: cuantizacion reciente y poco validada por la comunidad; se recomienda evaluar la calidad de audio antes de usarla en produccion.
- El pipeline declarado es `text-generation`, lo que puede confundir a las herramientas de despliegue; el modelo es de sintesis de voz, no un LLM de chat generico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q4_K_M.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q8_0.gguf
