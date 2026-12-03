# Iscte-Sintra/KeaASRv2-LLM-1B_v2-ST-FLEURS

## Resumen

KeaASRv2-LLM-1B_v2-ST-FLEURS es un modelo de reconocimiento automático del habla (ASR) especializado en kabuverdianu (criollo de Cabo Verde, código ISO `kea`), desarrollado por el grupo Iscte-Sintra del ISCTE-IUL. Se trata de un fine-tune completo del modelo base `omniASR_LLM_1B_v2` de Meta, construido sobre la familia `wav2vec2_llama` que combina un encoder de voz con un decodificador de texto Llama. El modelo resuelve el problema de la transcripción de voz en una lengua de bajos recursos para la que apenas existen sistemas ASR entrenados.

La relevancia del modelo es doble: por un lado, aporta un sistema funcional para kabuverdianu con un WER del 18,08 % sobre la validación de FLEURS, y por otro, documenta de forma transparente el proceso de fine-tuning sobre una única GPU A100 de 80 GB, incluyendo la extensión del vocabulario con un fallback de bytes UTF-8 de 256 tokens derivado exclusivamente del texto de entrenamiento. El sufijo `ST` identifica la variedad de Santiago como aplicación prevista, aunque el propio autor advierte que no implica un rendimiento fuerte en esa variedad.

El modelo tiene 2.281.715.328 parámetros (el nombre "1B" corresponde a la familia upstream, no al recuento real) y se distribuye como un state dictionary completo en FP32 de aproximadamente 9,13 GB, con licencia Apache-2.0. La tarea es ASR autorregresivo, no CTC, y la condicionalidad de idioma se activa explícitamente mediante `kea_Latn` en cada ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `wav2vec2_llama` (encoder de voz + decodificador de texto Llama), ASR autorregresivo |
| Parametros totales | 2.281.715.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio máximo de entrenamiento: 960.000 muestras, 60 s a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; sin versiones GGUF/INT8 documentadas) |
| Idiomas soportados | kabuverdianu (`kea`, `kea_Latn`) |
| Licencia | Apache-2.0 (modelo); dataset fuente CC-BY-4.0 |
| Formato de pesos | state dictionary FP32 completo, ~9,13 GB (no LoRA/QLoRA) |
| Framework | Omnilingual ASR, fairseq2 |
| Vocabulario | 10.545 IDs de salida; 10.546 filas de embedding de entrada (incluye marcador LID) |
| Modelo base | `omniASR_LLM_1B_v2` (Meta), generación V2 |

## Arquitectura y entrenamiento

La arquitectura es `wav2vec2_llama`: un encoder de voz tipo wav2vec2 que alimenta un decodificador de texto Llama que genera la transcripción de forma autorregresiva. No es un modelo CTC; la pérdida real es entropía cruzada autorregresiva, aunque la receta upstream etiquete el campo como "CTC Loss". El fine-tuning es completo (no LoRA/QLoRA) y el extractor de características permanece congelado según la receta original. La condicionalidad de idioma se activa con `lang_embeddings_p=1.0` y `language_column_name="lang"` sobre el código `kea_Latn`.

Los datos provienen de `google/fleurs` (configuración `kea_cv`, revisión fijada `70bb2e84b976b7e960aa89f1c648e09c59f894dd`), usando `raw_transcription` en lugar de `transcription`. El conjunto de entrenamiento tiene 2.715 grabaciones y 10,5087 horas de audio; la validación, 366 grabaciones y 1,3235 horas; el test no se descargó ni evaluó. El vocabulario se extendió usando solo el texto de entrenamiento, con un fallback genérico de 256 tokens de bytes UTF-8; el texto de validación y test no se usó para cosechar vocabulario. Se preservan mayúsculas, acentos, puntuación y espacios originales.

El entrenamiento se ejecutó en una única NVIDIA A100 de 80 GB con AdamW (betas 0,9/0,98, epsilon 1e-8, weight decay 0), learning rate máximo de 1e-5, precisión FP32 con autocast BF16, acumulación de gradiente de 8 microbatches y batching dinámico por longitud de hasta 960.000 muestras por microbatch. El schedule original es tri-etapa (10 % warmup, 40 % hold, 50 % decaimiento exponencial). Tras agotar el presupuesto temporal en el paso 2.500, se realizaron 500 actualizaciones de continuación reanudando los momentos de AdamW y el orden de datos, pero preservando pesos y la cola de decaimiento original: es continuación de pesos, no reanudación exacta del estado de entrenamiento. Total: 3.000 actualizaciones, semilla 2, selección por menor WER de validación con intervalo de 250 pasos.

## Capacidades

- Transcripción de voz a texto en kabuverdianu (`kea_Latn`) a partir de audio mono a 16 kHz.
- Reconocimiento autorregresivo con decodificación basada en Llama, no CTC.
- Condicionalidad de idioma explícita mediante marcador LID en la entrada.
- Manejo de texto con mayúsculas, acentos, puntuación y espacios preservados.
- Fallback de bytes UTF-8 para caracteres fuera del vocabulario extendido (decodificación inválida como U+FFFD).
- Procesamiento de audio de hasta 60 segundos por muestra (960.000 muestras a 16 kHz).
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción de archivos de audio de kabuverdianu para preservación lingüística: el modelo convierte grabaciones de 16 kHz en texto con un WER del 18,08 % sobre lectura, adecuado para digitalizar corpus orales de la comunidad caboverdiana.
- Subtitulado de contenido audiovisual en criollo caboverdiano: con audio mono a 16 kHz y segmentos de hasta 60 segundos, permite generar subtítulos para vídeos divulgativos o educativos en esta lengua.
- Investigación en ASR de bajos recursos: sirve como punto de partida reproducible para experimentar con extensión de vocabulario y fine-tuning completo sobre FLEURS, con hiperparámetros y runs de W&B documentados.
- Atención al ciudadano en servicios públicos de Cabo Verde: transcripción de llamadas o mensajes de voz para su procesamiento posterior, siempre que se acepte el caveat de rendimiento débil en habla espontánea de Santiago.
- Documentación clínica o administrativa dictada: para transcripción de notas de voz en entornos controlados con audio limpio y vocabulario acotado, donde el CER del 5,04 % sobre lectura es aceptable.
- Evaluación comparativa de modelos ASR multilingües: el checkpoint permite medir la transferencia de `omniASR_LLM_1B_v2` a una lengua de bajos recursos y comparar con alternativas sobre el mismo split de FLEURS.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros) sobre FLEURS Kabuverdianu, configuración `kea_cv`, split de validación, revisión `70bb2e84b976b7e960aa89f1c648e09c59f894dd`:

| Metrica | Valor |
|---|---|
| WER (%) validación con referencias exactas | 18,0758 |
| CER (%) validación con referencias exactas | 5,0427 |
| Ediciones de palabra / palabras de referencia | 1.379 / 7.629 |
| Ediciones de carácter / caracteres de referencia | 2.230 / 44.222 |
| Ejemplos de validación | 366 |
| Pérdida de validación registrada | 0,4306855 |
| WER (%) KEA_AUDIO Santiago | 58,7154 |
| CER (%) KEA_AUDIO Santiago | 30,4869 |
| Clips KEA_AUDIO Santiago | 284 |

El WER usa palabras separadas por espacios; el CER usa puntos de código Unicode incluyendo espacios, sin minúsculas, sin eliminación de acentos ni normalización Unicode. Son resultados de conjunto de desarrollo, no de test retenido. El conjunto KEA_AUDIO Santiago (58,72 % WER) refleja la debilidad de la transferencia a habla experta de esa variedad.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP32 ocupan ~9,13 GB; se recomienda al menos 12-16 GB de VRAM para margen de activaciones y audio de entrada.
- GPU recomendadas: NVIDIA A100 80 GB (usada en entrenamiento), H100, o GPUs con 24 GB o más (RTX 3090, RTX 4090, A10G) para inferencia.
- Cabe en GPU de consumo con 24 GB en FP32; en GPUs de 16 GB requeriría cuantización, que no está documentada para este checkpoint.
- Opciones de despliegue: fairseq2 con la librería Omnilingual ASR (https://github.com/facebookresearch/omnilingual-asr); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `omniASR_LLM_1B_v2` de Meta es el punto de comparación natural (misma arquitectura y familia), pero no se han facilitado sus métricas sobre FLEURS kabuverdianu en esta ficha. Alternativas como MMS o Whisper fine-tuneados a kabuverdianu no están documentadas en la información disponible.

| Modelo | Parametros | Contexto | WER FLEURS kea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeaASRv2-LLM-1B_v2-ST-FLEURS | 2,28 B | audio 60 s | 18,08 % (validación) | Apache-2.0 | Hugging Face |
| `omniASR_LLM_1B_v2` (base) | no disponible | no disponible | no disponible | no disponible | dl.fbaipublicfiles.com |
| Alternativas ASR kabuverdianu | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento en habla espontánea de Santiago es débil: 58,72 % WER y 30,49 % CER en KEA_AUDIO Santiago, frente al 18,08 % en lectura de FLEURS.
- Los resultados son de conjunto de desarrollo (validación), no de test retenido; no se evaluó el split de test.
- El sufijo `ST` indica la variedad prevista, pero el autor advierte explícitamente que no implica buen rendimiento en Santiago.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados o vocabulario fuera del corpus de entrenamiento (10,5 horas).
- La continuación del entrenamiento no reanudó el estado exacto de optimizador y data-reader, lo que puede introducir diferencias respecto a un entrenamiento continuo.
- El vocabulario se extendió solo con texto de entrenamiento; caracteres ausentes caen al fallback UTF-8 y las secuencias inválidas se decodifican como U+FFFD.
- La licencia Apache-2.0 permite uso comercial del modelo, pero el dataset fuente FLEURS es CC-BY-4.0 y requiere atribución.
- No hay versiones cuantizadas ni soporte documentado para motores de inferencia habituales (vLLM, llama.cpp, Ollama), lo que limita el despliegue en entornos estándar.
- El modelo solo soporta kabuverdianu; no es multilingüe ni admite otros idiomas sin fine-tuning adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Iscte-Sintra/KeaASRv2-LLM-1B_v2-ST-FLEURS
- Modelo base (pesos Meta): https://dl.fbaipublicfiles.com/mms/omniASR-LLM-1B-v2.pt
- Repositorio Omnilingual ASR: https://github.com/facebookresearch/omnilingual-asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Run inicial de entrenamiento (W&B): https://wandb.ai/iscteiul/LLM-CCV-Speech
- Run de continuación final (W&B): https://wandb.ai/iscteiul/LLM-CCV-Speech/runs/9di3exgw
