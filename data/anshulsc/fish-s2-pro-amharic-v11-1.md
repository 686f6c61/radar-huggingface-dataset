# anshulsc/Fish-S2-Pro-Amharic-v11.1

## Resumen

Fish S2-Pro Amharic v11.1 es un modelo de texto a voz (TTS) expresivo y bilingüe amárico-inglés con capacidad de clonación de voz zero-shot, desarrollado por anshulsc como ajuste fino del modelo base fishaudio/s2-pro. Resuelve la síntesis de voz natural en amárico —un idioma con recursos limitados y fonología compleja, incluidas las geminaciones consonánticas— cubriendo además la alternancia de código (code-switching) amárico-inglés típica del habla real en Etiopía.

Con 4.561.852.416 parámetros (~4,56 mil millones) y una frecuencia de muestreo de salida de 44,1 kHz, el modelo se construye sobre una arquitectura Qwen3-Omni (etiqueta fish_qwen3_omni) con decodificación dual autorregresiva (Slow-AR y Fast-AR). La versión v11.1 parte del checkpoint v10.0 DPO y añade 9,77 horas (4.041 clips filtrados) de habla espontánea amárica de YODAS-3.1, seguido de un ajuste por preferencias RPO-DPO con selección best-of-8 orientada a la inteligibilidad (Native-SQUIM) y a la expresividad prosódica.

Su relevancia actual radica en que combina una CER de estudio del 1,55 % en amárico, una tasa de error del 0,00 % en inglés, cero inversiones de género en una auditoría de 40 clips (8 voces × 5 emociones) y un normalizador de texto contextual (amharic_tn.py) para números de teléfono, horas etíopes y cantidades en birr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fish_qwen3_omni (dual autorregresiva: Slow-AR + Fast-AR acústica de 4 capas), decoder de códec |
| Parametros totales | 4.561.852.416 (~4,56 mil millones) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (safetensors en BF16 es el formato distribuido; el repo contiene 358 tensores BF16) |
| Idiomas soportados | am (amárico), en (inglés), con soporte de code-switching |
| Licencia | fish-audio-research-license (etiqueta Hub: license:other) |
| Formato de pesos | safetensors (merged BF16) + codec.pth; script auxiliar amharic_tn.py |

## Arquitectura y entrenamiento

El modelo se construye sobre fishaudio/s2-pro y emplea una topología dual autorregresiva (Slow-AR en el backbone, con decodificación acústica Fast-AR y embeddings de codebook). En v11.1 el Slow-AR se entrena con LoRA (rango 64) en las 36 capas, de forma conjunta con el decodificador acústico Fast-AR de 4 capas descongelado y los embeddings de codebook. El checkpoint final está fusionado capa por capa sobre los 358 tensores BF16, con paridad de recarga verificada (max_abs_diff = 0,000000), de modo que actúa como reemplazo directo (drop-in) del modelo base.

El entrenamiento se divide en dos fases: primero un SFT dual autorregresivo (1.200 pasos) sobre 9,77 horas (4.041 clips) de habla espontánea amárica de YODAS-3.1, equilibrando dominios con el ancla del profesor v10 y datos de replay expresivos e inglés; a continuación, un ajuste por preferencias RPO-DPO con selección best-of-8 que optimiza conjuntamente la inteligibilidad del reconocedor automático de voz en amárico, la calidad Native-SQUIM y la dinámica de tono (F0) espontánea. No se informa del número total de tokens ni de la composición completa del dataset.

## Capacidades

- Síntesis de texto a voz expresiva en amárico e inglés a 44,1 kHz.
- Clonación de voz zero-shot: reproducción de la voz de referencia a partir de un audio de muestra.
- Control de emociones y prosodia expresiva; 8 voces de estudio demostradas en 5 emociones (40 clips).
- Alternancia de código (code-switching) amárico-inglés, incluyendo cláusulas en inglés sin modificar.
- Paralingüística y prosodia espontánea (rango de F0 IQR de 2,54 semitonos en estudio, 2,23 en el set de retos).
- Normalización de texto contextual para números etíopes: teléfonos (0911-452-890), OTP, cantidades en birr con céntimos (850.50 ብር) y horas etíopes (3:30 ሰዓት → ሶስት ሰዓት ተኩል).
- Manejo de geminaciones consonánticas del amárico (CER de geminación del 1,96 %).
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada distinto de la referencia de voz.

## Casos de uso

- Atención al cliente en amárico: un asistente de voz que lee confirmaciones, resuelve dudas y reproduce consistentemente la voz de marca a partir de un clip de referencia, gracias a la clonación zero-shot y a la CER del 0,95 % en clips no-whisper.
- Sistemas de megafonía y noticias locales: locución de boletines con PROSODIA natural (CER de noticias emitidas del 4,20 %), adecuada para emisoras o servicios informativos en Etiopía.
- Aplicaciones de accesibilidad: lectura en voz alta de mensajes, correos y artículos para usuarios amáricohablantes, con muestra de 44,1 kHz.
- IVR y asistencia telefónica con lectura de números: el normalizador amharic_tn.py dicta dígito a dígito teléfonos y OTP (CER de teléfonos del 4,46 %), lo que encaja en confirmaciones bancarias o de telecomunicaciones.
- Contenido educativo y e-learning: generación de lecciones locutadas en amárico con voz estable y consistente entre sesiones.
- Localización de productos digitales: sustitución de textos en inglés por locuciones amáricas manteniendo la identidad de voz del personaje, aprovechando el 0,00 % de WER en inglés.
- Asistentes con alternancia de código: entornos bilingües donde el usuario mezcla amárico e inglés en una misma frase, con cambios de idioma preservados (CER de code-switch del 57,56 %, limitación a considerar en producción).
- Publicidad y audiolibros: voces emocionales con amplio rango de tono (2,54 st F0 IQR en estudio) para narración expresiva.

## Benchmarks y rendimiento

Suite 1 — Emociones de estudio y bilingüe (Selam + Dawit, 11 prompts expresivos × 2 voces):

| Modelo | Amh CER ↓ | Amh SIM ↑ | Native-SQUIM ↑ | Amh F0 IQR (st) | Amh ΔF0 ↓ | EN WER ↓ | EN SIM ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fish S2-Pro Amharic v10.0 DPO | 1,97 % | 0,9068 | 3,949 | 2,30 st | 0,77 st | 0,00 % | 0,7945 |
| Fish S2-Pro Amharic v11.0 DPO | 1,48 % | 0,9034 | 3,941 | 2,58 st | 1,10 st | 0,00 % | 0,7903 |
| Fish S2-Pro Amharic v11.1 DPO (este repo) | 1,55 % | 0,9049 | 3,987 | 2,54 st | 1,20 st | 0,00 % | 0,7886 |

Suite 2 — Auditoría de género (8 voces × 5 emociones, 40 clips, v11.1 DPO):

| Metrica | Valor |
|---|---:|
| Inversiones de género | 0 / 40 |
| Amárico (no-whisper, 24 clips) CER | 0,95 % |
| Amárico WavLM SIM | 0,8941 |
| Amárico F0 IQR | 2,72 st |
| Amárico ΔF0 | 1,03 st |
| Inglés (no-whisper, 8 clips) WER | 0,00 % |
| Inglés WavLM SIM | 0,8814 |

Suite 3 — Set de retos con 20 prompts nativos nuevos (sin solapamiento con entrenamiento ni Suite 1):

| Modelo | Amh nativo CER ↓ | SIM ↑ | Native-SQUIM ↑ | F0 IQR (st) | Geminación ↓ | Num+Tlf+Hora ↓ | Chat+Noticias ↓ | Code-Switch ↓ | Inglés ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| OmniVoice Stage 3b (profesor 24 kHz) | 12,01 % | 0,9033 | 4,081 | 5,59 st | 5,36 % | 26,78 % | 2,41 % | 62,44 % | 30,14 % |
| Fish S2-Pro Amharic v10.0 DPO | 5,97 % | 0,9019 | 4,005 | 2,02 st | 3,75 % | 10,40 % | 3,46 % | 59,58 % | 13,70 % |
| Fish S2-Pro Amharic v11.0 DPO | 7,11 % | 0,9030 | 3,950 | 2,20 st | 3,14 % | 14,61 % | 2,90 % | 55,56 % | 13,70 % |
| Fish S2-Pro Amharic v11.1 DPO (este repo) | 5,59 % | 0,9011 | 3,940 | 2,23 st | 1,96 % | 11,61 % | 2,98 % | 57,56 % | 13,70 % |

Desglose de la Suite 3 para v11.1 DPO: CER de chat conversacional del 1,75 %, CER de números de teléfono del 4,46 %, CER de horas etíopes del 4,68 % y CER de noticias emitidas del 4,20 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publican cifras oficiales; con ~4,56 mil millones de parámetros, en BF16 se requieren aproximadamente 9-11 GB de VRAM, y en cuantización de 8 bits o 4 bits (adaptando el checkpoint a GGUF) se reduce a un rango aproximado de 5-6 GB (estimación no documentada por el autor).
- GPU recomendadas: no disponible en la model card; por tamaño, una GPU con 16 GB (por ejemplo, RTX 4080/4090) permitiría inferencia BF16 con margen.
- ¿Cabe en GPU de consumo? Sí: el tamaño de parámetros es compatible con GPUs de 12-16 GB en BF16, aunque el autor no ofrece TPU/VRAM recomendados ni pruebas de latencia.
- Opciones de despliegue: el repo no documenta despliegue específico; al tratarse de un checkpoint safetensors con código Fish Audio (codec.pth) la vía natural es el runtime de Fish Audio/s2-pro. No consta soporte verificado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad Amárico (CER nativo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish S2-Pro Amharic v11.1 (este repo) | 4,56 mil millones | no disponible | 5,59 % (5,97 % v10, 7,11 % v11.0) | fish-audio-research-license | Hugging Face, 0 descargas, 0 likes |
| OmniVoice Stage 3b (profesor, 24 kHz) | no disponible | no disponible | 12,01 % | no disponible | usado como profesor en el entrenamiento |
| Fish S2-Pro Amharic v10.0 DPO (duplexSpeech) | no disponible | no disponible | 5,97 % | no disponible | Hugging Face |
| fishaudio/s2-pro (base) | coincide con el fine-tune (según merged 358/358 tensores) | no disponible | no se reporta CER en amárico | fish-audio-research-license | Hugging Face |

## Limitaciones y advertencias

- Licencia fish-audio-research-license: está etiquetada como investigación; no se afirma permiso de uso comercial, por lo que debe revisarse el archivo LICENSE.md antes de desplegar en producción.
- La CER de code-switching en el set de retos (57,56 %) y la de inglés profundo (13,70 %) son altas; no es fiable para alternancia de idiomas frecuente.
- El CER de números de teléfono (4,46 %), horas (4,68 %) y la categoría número+teléfono+hora (11,61 %) son mejores que en v10/v11.0 solo en parte; hay que validar en los datos concretos de producción.
- La calidad Native-SQUIM bajó ligeramente de v10.0 (4,005) a v11.1 (3,940) en el set de retos, aunque mejoró en estudio (3,987); existe un compromiso entre expresividad y calidad.
- Riesgo de alucinación y artefactos de prosodia en entradas fuera de dominio, dado el bajo número de clips usados en la fase SFT (4.041).
- El modelo es una adaptación de fine-tuning de terceros (anshulsc) sin descargas ni validación pública (0 descargas, 0 likes), lo que limita la evidencia externa de robustez.
- Etiquetas think no están documentadas para este modelo.
- No se documenta contexto, cuantizaciones soportadas ni requisitos de hardware oficiales; toda planificación de producción debe hacerse con pruebas empíricas propias.
- Solo inglês y amárico; no cubre otras lenguas de Etiopía (oromo, tigriña).

## Enlaces

- Hugging Face: https://huggingface.co/anshulsc/Fish-S2-Pro-Amharic-v11.1
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Checkpoint anterior (v10.0 DPO): https://huggingface.co/duplexSpeech/Fish-S2-Pro-Amharic-v10
- Otros enlaces (papers, blogs, repos, demos): no disponible en la información proporcionada.
