# arraypress/audio-voice-isolator

## Resumen

`arraypress/audio-voice-isolator` es una conversión del modelo de aislamiento de voz `inworld/voice-isolator-v1.5` de Inworld AI a formato Core AI (`.aimodel`), pensada para ejecutarse en macOS 27 sobre Apple Silicon. El modelo original es un sistema de mejora de voz y supresión de ruido que, dada una grabación, conserva la voz principal y elimina ruido y música. La conversión no reentrena ni poda el modelo: mantiene los pesos originales en float16 y los empaqueta para inferencia en GPU mediante Metal.

El artefacto ocupa 129 MB y declara un pico de memoria de 2,1 GB. Se distribuye con la librería Swift `swift-voice-isolator` (MIT), que no requiere Python, y expone una única función `main` con entradas de espectro STFT, máscara temporal y política de voz. Es relevante para desarrolladores de macOS que necesitan limpieza de audio local sin dependencias de Python ni servicios en la nube.

El modelo no es una versión general de Inworld: solo incluye la rama de voz hablada (política `speech`), no la de canto (`vocals`). La información disponible no incluye tamaño de parámetros, contexto ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es una red neuronal de aislamiento de voz; se menciona una recurrencia en capas Mamba) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica / no disponible (procesa ventanas de 8 segundos de audio a 48 kHz mono) |
| Tipos de cuantizacion | float16 (pesos); normas, recurrencia y último paso en 32 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI, macOS 27); el modelo base usa `denoiser.safetensors` |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura del modelo base, pero sí indica que las capas de recurrencia son de tipo Mamba y que la conversión sustituye esa recurrencia por una rutina Metal dentro del modelo, siguiendo la implementación de Inworld. La entrada es un espectro STFT (`torch.stft`, ventana Hann de 2048 puntos, hop 480, centrado) con forma `801 × 1025 × 2` en float32, junto con una máscara `keep` de frames con sonido y un vector `policy` de dos valores (`[1, 0]` para el hablante principal, `[0, 1]` para todos los interlocutores). La salida es una corrección aditiva sobre el espectro que deja la voz.

La conversión mantiene los pesos originales sin reentrenar ni podar, pero reduce la precisión a float16 y ejecuta las normas, la recurrencia y el último paso en 32 bits; los resultados de la recurrencia se transportan 64 veces más pequeños al siguiente norm para evitar desbordamientos en 16 bits. El modelo procesa ventanas de 8 segundos con solapamiento de 2 segundos y crossfade. La fidelidad declarada frente a la implementación CPU en float32 de Inworld es de 71 dB de diferencia (8 s, hablante principal y todos) y 61 dB (10,5 s a 44,1 kHz con remuestreo y crossfade) en un M3 Max.

No se proporcionan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO. La model card remite al `NOTICE` de Inworld para los datos de entrenamiento.

## Capacidades

- Aislamiento de voz en audio: conserva la voz principal y elimina ruido y música.
- Modo de conversación: la política `both` mantiene a todos los interlocutores de una conversación.
- Procesamiento de audio a 48 kHz mono en ventanas de 8 segundos con solapamiento y crossfade para grabaciones más largas.
- Salida separada: devuelve la voz aislada y el residuo (`result.rest`) con lo eliminado.
- Ejecución local en GPU de Apple Silicon mediante Core AI y Metal.
- Integración con Swift sin Python (`swift-voice-isolator`).
- No soporta canto (política `vocals` de Inworld no incluida).
- No se documentan capacidades de tool calling, agentes, visión ni multilingüismo.

## Casos de uso

- Limpieza de grabaciones de voz en aplicaciones macOS: el modelo elimina ruido de fondo y música de una grabación de hasta 8 segundos por ventana, con crossfade en grabaciones largas, y encaja en apps nativas que no pueden depender de Python.
- Eliminación de música de fondo en podcasts o entrevistas: la política `both` mantiene a todos los interlocutores, útil cuando hay más de un hablante en una conversación.
- Preprocesado para transcripción: aislar la voz antes de enviar el audio a un motor ASR reduce errores por ruido y música.
- Edición de vídeo en macOS: extraer la voz limpia de una pista de audio para mezclarla con nueva música o efectos.
- Comunicaciones y llamadas: supresión de ruido en grabaciones de llamadas o reuniones antes de archivarlas o transcribirlas.
- Recuperación de audio con residuo: usar `result.rest` para conservar el ruido o la música eliminada en casos de postproducción.
- Prototipos de investigación en Apple Silicon: evaluar el aislamiento de voz con una API Swift mínima y sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una tabla de fidelidad frente a la implementación CPU en float32 de Inworld:

| Prueba | Diferencia |
|---|---|
| 8 segundos, hablante principal | 71 dB |
| 8 segundos, todos los interlocutores | 71 dB |
| 10,5 segundos a 44,1 kHz con remuestreo y crossfade | 61 dB |

## Requisitos de hardware

- VRAM/pico de memoria: 2,1 GB según la model card; tamaño del artefacto 129 MB.
- GPU recomendadas: Apple Silicon con macOS 27; la prueba de fidelidad se realizó en un M3 Max. No se probó en otros chips.
- Cabe en GPU de consumo: sí, en Apple Silicon compatible; no se indican modelos concretos de Mac.
- Despliegue: Core AI (`.aimodel`) mediante `swift-voice-isolator` en Swift; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arraypress/audio-voice-isolator` | no disponible | no aplica (ventanas de 8 s) | no disponible (solo fidelidad frente a Inworld: 71 dB) | Apache 2.0 | Hugging Face + `swift-voice-isolator` |
| `inworld/voice-isolator-v1.5` | no disponible | no aplica | referencia de fidelidad | Apache 2.0 | Hugging Face + código en GitHub |
| Otros modelos de aislamiento de voz | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo incluye la política de voz hablada; el canto (`vocals`) no está en la conversión.
- Procesa ventanas de 8 segundos de audio a 48 kHz mono; las grabaciones más largas requieren solapamiento de 2 segundos y crossfade.
- Ejecución exclusiva en GPU y en macOS 27 con Core AI; no se probó en chips distintos del M3 Max.
- Precisión reducida a float16 en los pesos, con normas y recurrencia en 32 bits; la fidelidad frente a Inworld es de 61-71 dB según el caso.
- La conversión no está afiliada ni respaldada por Inworld; el crédito del modelo corresponde a Inworld AI.
- Licencia Apache 2.0, igual que la publicación de Inworld; revisar `LICENSE` y el `NOTICE` de Inworld para los datos de entrenamiento.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma; al ser un modelo de audio, no aplican las advertencias típicas de modelos de texto.
- No disponible información sobre latencia, throughput ni rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/arraypress/audio-voice-isolator
- Modelo base: https://huggingface.co/inworld/voice-isolator-v1.5
- Código de Inworld: https://github.com/inworld-ai/voice-isolator
- Librería Swift: https://github.com/arraypress/swift-voice-isolator
- Script de exportación: `Tools/export_coreai.py` en `swift-voice-isolator`
- Checksum de `denoiser.safetensors`: sha256 `1cd585365e4a1666c8ea6b016eaabf083bba4bf580ba97ef1f44965e0c890744`
