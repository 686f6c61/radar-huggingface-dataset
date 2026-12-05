# DontHash/neptrans-v4-ct2

## Resumen

NepTrans v4 es un modelo de reconocimiento automático del habla (ASR) especializado en nepalí e inglés, incluyendo conversaciones con alternancia de código (code-switching) entre ambos idiomas. Lo desarrolla el usuario independiente DontHash como un fine-tune de OpenAI Whisper large-v3 mediante LoRA de rango 16, y se distribuye en formato CTranslate2 con cuantización `int8_float16` para su uso directo con faster-whisper sin necesidad de descargar el modelo base ni configurar PEFT.

El modelo resuelve un nicho concreto: la transcripción de audio nepalí real, donde el habla coloquial mezcla nepalí e inglés (préstamos, términos técnicos, cambios de frase a mitad de oración). Whisper large-v3 original tiene un rendimiento limitado en nepalí y prácticamente nulo en detección de code-switching a nivel de palabra; este fine-tune ajusta los módulos de atención y las capas feed-forward del encoder y decoder para mejorar en ese dominio.

Con aproximadamente 1.55 mil millones de parámetros y una ventana de contexto de audio de 30 segundos por segmento (herencia directa de la arquitectura Whisper), el modelo está pensado para transcripción local, autoalojada y revisable por humanos: notas en borrador, entrevistas y subtítulos. El repositorio pesa 1.6 GB e incluye los pesos ya fusionados en CTranslate2, además de un script auxiliar de transcripción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 encoder-decoder (transformer) |
| Parámetros totales | aproximadamente 1.55B (modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana nativa de Whisper) |
| Tipos de cuantización | `int8_float16` (almacenado), `int8` para CPU |
| Idiomas soportados | nepalí (`ne`) e inglés (`en`), con code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, `tokenizer.json`, `preprocessor_config.json`, vocabulario) |
| Modelo base | openai/whisper-large-v3 (revisión 06f233fe06e710322aca913c1bc4249a0d71fce1) |
| Método de fine-tune | LoRA, rango 16, alpha 32, dropout 0.05 |
| Módulos LoRA | `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2` |
| Características de audio | 16 kHz, 128 bins mel |
| Versión | v4.0.0 (20 de octubre de 2026) |
| Tamaño del repo | 1.6 GB (pesos principales aproximadamente 1.55 GB / 1.45 GiB) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con atención estándar, preprocesado de audio a 16 kHz con 128 bins mel y decodificación autorregresiva de tokens de texto. El fine-tune se aplicó mediante LoRA de rango 16 y alpha 32 sobre los módulos de atención (`q_proj`, `k_proj`, `v_proj`, `out_proj`) y las capas feed-forward (`fc1`, `fc2`), con dropout 0.05. Los pesos resultantes se fusionaron y exportaron a CTranslate2 con cuantización `int8_float16`, de modo que el artefacto distribuido es autocontenido.

El manifiesto de entrenamiento de la v4 contiene 21.470 clips y 49,094 horas: 8.075 clips (aproximadamente 34,09 horas) de habla conversacional nepalí y nepalí-inglés resegmentada, y 13.395 clips (aproximadamente 15,00 horas) de habla leída nepalí curada de OpenSLR-54. La composición lingüística del manifiesto es de 14.473 clips solo en nepalí, 6.613 clips de lengua mixta y 38 clips adicionales (la información proporcionada se interrumpe en este punto). No se detalla en la información disponible si hubo RLHF, DPO ni el número total de tokens de audio procesados.

## Capacidades

- Transcripción de voz a texto en nepalí e inglés, incluyendo conversaciones con alternancia de código entre ambos idiomas.
- Detección automática de idioma sobre los primeros 30 segundos de audio (no es detección de code-switching a nivel de palabra).
- Selección manual de idioma (`language="ne"`) para forzar el comportamiento de escritura y reconocimiento en grabaciones lideradas por nepalí.
- Generación de marcas de tiempo por segmento, útiles para subtítulos y para la revisión humana de transcripciones.
- Ejecución local en CPU (`int8`) o GPU NVIDIA (`int8_float16`) mediante faster-whisper.
- Salida en texto plano o JSON con segmentos temporizados a través del script auxiliar incluido.
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio más allá de la transcripción; es un modelo ASR puro.

## Casos de uso

- Transcripción de entrevistas y notas de voz en nepalí: el modelo está entrenado sobre habla conversacional resegmentada, por lo que maneja mejor que Whisper base las pausas, muletillas y cambios de tema propios de una entrevista; la salida se revisa después por un humano.
- Subtitulado de vídeo con marcas de tiempo: el script incluido permite generar JSON con segmentos temporizados (`--json-output`) que se pueden convertir a SRT para vídeos en nepalí o con mezcla nepalí-inglés.
- Reuniones técnicas con code-switching: en contextos donde los hablantes alternan nepalí e inglés (términos de ingeniería, nombres de producto), el fine-tune sobre 6.613 clips de lengua mixta está diseñado específicamente para ese patrón.
- Autoalojamiento con soberanía de datos: al ejecutarse con faster-whisper en hardware propio y sin llamadas a servicios externos, encaja en organizaciones que no pueden enviar audio a APIs de terceros.
- Despliegue en hardware modesto: la verificación de la release se hizo en una RTX 2050 con 4 GiB de VRAM en `int8_float16`, lo que permite prototipado en portátiles consumer; para producción en CPU se usa `int8`.
- Integración en aplicaciones propias: el modelo se carga dentro del proceso de la aplicación del usuario (API, servicio de transcripción interna), de modo que autenticación, almacenamiento y control de concurrencia quedan en manos del desarrollador.
- Pipeline offline en entornos sin red: la descarga única con `hf download` y la carga con `local_files_only=True` permiten operar en máquinas aisladas una vez transferidos los ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una verificación funcional de la release (Windows, RTX 2050 de 4 GiB, `int8_float16` en GPU e `int8` en CPU) sobre clips cortos, sin métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan aproximadamente 1.55 GB en `int8_float16`; la verificación oficial se realizó con 4 GiB de VRAM en una RTX 2050, aunque el autor aclara que no es una garantía de VRAM mínima para todas las cargas.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA 12 y cuDNN 9 que soporte CTranslate2; para producción con concurrencia se recomiendan A100, H100 o L40S, aunque no se publican cifras de throughput.
- GPU consumer: cabe en tarjetas con 4 GiB o más (RTX 2050 verificada); tarjetas de 8-24 GiB (RTX 3060, 4060, 4090) permiten mayor tamaño de batch y beam size.
- CPU: funciona con `device="cpu"` y `compute_type="int8"`; requiere RAM suficiente y es más lento, sin garantía de tiempo real.
- Opciones de despliegue: faster-whisper 1.2.1 con ctranslate2 4.8.1 (versiones verificadas); el modelo también puede cargarse dentro de una API propia. No se mencionan vLLM, TGI ni Ollama (no aplican a CTranslate2/Whisper).
- Latencia y throughput: no disponibles; dependen del tamaño de batch, beam size, duración del audio y concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NepTrans v4 (este) | aproximadamente 1.55B | 30 s por segmento | ne, en (code-switching) | Apache 2.0 | CTranslate2 int8_float16 |
| openai/whisper-large-v3 | aproximadamente 1.55B | 30 s por segmento | 99 idiomas, nepalí limitado | Apache 2.0 | safetensors, Transformers |
| DontHash/neptrans-v4-lora | aproximadamente 1.55B + adaptador | 30 s por segmento | ne, en | Apache 2.0 | adaptador PEFT (requiere base) |

La comparación con otros fine-tunes específicos de nepalí no está disponible en la información proporcionada. Frente a Whisper large-v3 original, la diferencia principal es el ajuste LoRA sobre 49,094 horas de audio nepalí y mixto, además del empaquetado CTranslate2 listo para faster-whisper; frente al adaptador LoRA del mismo autor, este repositorio evita la descarga del modelo base y la configuración de PEFT.

## Limitaciones y advertencias

- La detección automática de idioma usa solo los primeros 30 segundos y no detecta code-switching a nivel de palabra; forzar `language="ne"` puede cambiar la escritura y el reconocimiento.
- El rendimiento en grabaciones ruidosas, acentos no representados en el corpus (OpenSLR-54 es habla leída) o dominios muy técnicos no está documentado y puede degradarse.
- No se han publicado métricas de WER ni evaluaciones independientes; la única verificación es funcional y sobre clips cortos.
- Riesgo de alucinación típico de Whisper en segmentos con silencio, música o audio ininteligible; se recomienda `condition_on_previous_text=False` y revisión humana.
- El modelo está pensado para transcripción revisable, no para uso legal, médico o de accesibilidad sin supervisión.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir el modelo base de OpenAI.
- El repositorio no incluye endpoint alojado ni servicio de inferencia; red, autenticación y concurrencia son responsabilidad de la aplicación que lo integre.
- La información del manifiesto de entrenamiento está incompleta en la documentación disponible (la composición lingüística se corta en 38 clips), por lo que no se puede verificar el balance exacto del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DontHash/neptrans-v4-ct2
- Adaptador LoRA del mismo autor: https://huggingface.co/DontHash/neptrans-v4-lora
- Código y guía de autoalojamiento: https://github.com/DontHash/neptrans-asr
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de Whisper (arXiv 2212.04356): https://arxiv.org/abs/2212.04356
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Guía de instalación GPU de faster-whisper: https://github.com/SYSTRAN/faster-whisper#gpu
