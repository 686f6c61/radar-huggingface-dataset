# ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, una variante de la familia Qwen3 orientada a sintesis de voz (TTS) con soporte de voces personalizadas a una frecuencia de muestreo de 12 kHz. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp, generando cuatro variantes K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base tiene 1.733.157.888 parametros segun los metadatos del Hub (la model card indica 1.92B), una arquitectura denominada `Qwen3TTSForConditionalGeneration` y licencia Apache 2.0.

El interes de esta publicacion radica en que permite ejecutar un modelo TTS de casi 2.000 millones de parametros en hardware de consumo, sin necesidad de GPU de datacenter, gracias a pesos de entre 1,20 GB (Q4_K_M) y 1,85 GB (Q8_0). El repositorio ocupa 5,9 GB en total e incluye los cuatro ficheros GGUF, lo que facilita la comparacion directa de calidad y consumo de memoria entre niveles de cuantizacion. La libreria declarada es transformers, aunque el pipeline etiquetado es text-generation, lo que refleja la doble naturaleza del modelo (backbone de lenguaje con cabeza TTS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (`qwen3_tts`) |
| Parametros totales | 1.733.157.888 (metadatos Hub); 1.92B segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-cli usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (Static K-Quants via llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3TTSForConditionalGeneration`, identificada internamente como `qwen3_tts`. Se trata de un modelo de generacion condicional que combina un backbone de lenguaje con capacidades de sintesis de voz, operando a 12 Hz de frecuencia de muestreo. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni sobre el dataset de entrenamiento del modelo original en la informacion proporcionada.

En cuanto al proceso de cuantizacion, la model card indica que se ha realizado mediante conversion Static K-Quant con llama.cpp. El corpus de calibracion empleado es `audio_speech_probes` (Audio-LLM & Neural TTS Prosody Corpus), compuesto por "Speech Prosody + Codec Dialogue + Anchor", disenado para calibrar TTS con backbone LLM y Audio-LLMs en puntuacion natural del habla, etiquetas de emocion, pausas y cadencias de dialogo. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, equivalentes a unos 20.480 tokens de calibracion. Los valores por defecto de generacion del modelo fuente son temperature=0.9, top_p=1.0, top_k=50 y repetition_penalty=1.05.

## Capacidades

- Sintesis de voz (text-to-speech) con soporte de voces personalizadas, segun el nombre del modelo base.
- Generacion de texto como backbone del sistema TTS.
- Soporte de formato de prompt ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Soporte de tool calling / function calling mediante bloques `<tools>` y `<tool_call>` en el prompt.
- Capacidad de control de prosodia, emocion y pausas gracias al corpus de calibracion empleado.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Sintesis de voz local en aplicaciones de escritorio: el modelo puede ejecutarse con Ollama o LM Studio en un equipo con 2-3 GB de VRAM o RAM, generando audio TTS sin depender de APIs en la nube.
- Asistentes conversacionales con voz personalizada: al soportar ChatML y tool calling, puede integrarse en un pipeline de agente donde el modelo gestione tanto el dialogo como la generacion de la respuesta hablada con una voz concreta.
- Generacion de audiolibros y narracion: la calibracion con corpus de prosodia y etiquetas de emocion permite generar locuciones con pausas y entonacion natural para contenido largo.
- Sistemas de atencion al cliente con voz sintetica: el modelo puede producir respuestas habladas en entornos de call center o IVR, con la ventaja de que los pesos Q4_K_M (1,20 GB) caben en GPUs de consumo como la RTX 3060 o superiores.
- Prototipado de interfaces de voz en investigacion: los cuatro niveles de cuantizacion permiten comparar el impacto de la compresion en la calidad del audio generado, usando Q8_0 (1,85 GB) como referencia casi identica a BF16.
- Integracion en pipelines de generacion de contenido multimedia: mediante llama.cpp serve con endpoint compatible con OpenAI, el modelo puede exponerse como servicio HTTP para generar narraciones en aplicaciones de video o podcasting.
- Evaluacion de modelos TTS en entornos sin GPU: con Q4_K_M y ~1,8 GB de RAM minima, es posible ejecutar el modelo en CPU para pruebas de calidad y validacion de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun la model card:
  - Q8_0 (1,85 GB): ~2,5 GB minimos.
  - Q6_K (1,51 GB): ~2,1 GB minimos.
  - Q5_K_M (1,35 GB): ~2,0 GB minimos.
  - Q4_K_M (1,20 GB): ~1,8 GB minimos.
- GPU recomendadas: no se especifican modelos concretos en la informacion; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 3060, RTX 4060, etc.) deberia poder cargar las variantes mas pequenas. GPUs de datacenter como A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en todas las variantes, incluidas GPUs de gama de entrada con 4 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`), Ollama (`ollama run hf.co/...`), LM Studio, Jan y Open WebUI. La model card incluye ejemplos con `-ngl 99` y `-fa auto` para descargar todas las capas en GPU y activar flash attention.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice (original) | 1.92B | no disponible | safetensors (transformers) | Apache 2.0 | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF (este) | 1.73B (metadatos) / 1.92B (card) | no disponible | GGUF (Q8_0 a Q4_K_M) | Apache 2.0 | Hugging Face |
| Alternativas TTS de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos TTS comparables en la informacion proporcionada. La comparativa mas directa es con el modelo base sin cuantizar, del que este repositorio es una conversion GGUF.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser una cuantizacion, hereda los del original.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en modelos TTS el riesgo se manifiesta como artefactos de audio o prosodia incorrecta.
- La cuantizacion Q4_K_M, aunque recomendada como "daily driver", puede degradar la calidad del audio respecto a Q8_0; la model card no aporta metricas objetivas de esta degradacion.
- El pipeline etiquetado como `text-generation` en el Hub puede no reflejar el uso real como TTS, lo que puede causar confusion en herramientas que filtren por pipeline.
- La longitud de contexto no esta documentada; el ejemplo de llama-cli usa `-c 8192`, pero no se confirma que sea el maximo soportado.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original antes de desplegar en produccion.
- El repositorio tiene 0 likes y 1305 descargas en el momento de la consulta; es una cuantizacion de terceros (ggufvault), no oficial de Qwen, por lo que la calidad de la conversion no esta avalada por el autor original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF/resolve/main/Qwen3-TTS-12Hz-1.7B-CustomVoice-Q4_K_M.gguf
