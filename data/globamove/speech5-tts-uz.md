# GlobaMove/speech5-tts-uz

## Resumen

GlobaMove/speech5-tts-uz es un checkpoint de síntesis de voz (text-to-speech) para uzbeko, publicado por GlobaMove y derivado mediante fine-tuning de microsoft/speecht5_tts. El modelo convierte texto en uzbeko en un espectrograma acústico; para obtener la forma de onda final es necesario combinarlo con una incrustación de hablante (speaker embedding) y un vocoder compatible, como SpeechT5 HiFi-GAN de Microsoft.

El checkpoint conserva los pesos y ficheros de procesador originales del proyecto Yorkinjon/speech5-tts-uz, con 144.433.890 parámetros y un tamaño de repositorio de 0,6 GB. Está distribuido en formato safetensors bajo licencia MIT y es compatible con la librería transformers y con endpoints de inferencia.

Su relevancia radica en que el uzbeko es un idioma con escasa cobertura en sistemas TTS de código abierto; este modelo ofrece una base funcional para integrar síntesis de voz en aplicaciones en ese idioma, aunque con documentación de evaluación limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con componentes de modelado acústico) |
| Parametros totales | 144.433.890 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | uzbeko (uz) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en SpeechT5 de Microsoft, una arquitectura encoder-decoder de tipo transformer diseñada para tareas de habla, que en esta variante se especializa en text-to-speech: el texto de entrada se tokeniza y el decoder genera un espectrograma mel que posteriormente debe convertirse en audio mediante un vocoder externo (SpeechT5 HiFi-GAN). El checkpoint no incluye el vocoder ni la incrustación de hablante, que deben aportarse por separado.

El fine-tuning se realizó sobre microsoft/speecht5_tts con los siguientes hiperparámetros: learning rate 0,0001, batch size de entrenamiento 4, batch size de evaluación 2, acumulación de gradientes de 8 pasos (batch efectivo 32), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 100 pasos de warmup, 500 pasos de entrenamiento totales y precisión mixta nativa (AMP), con semilla 42. La pérdida de validación descendió de 0,5481 en el paso 100 a 0,4780 en el paso 500. El conjunto de datos de evaluación no está especificado en la model card.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en uzbeko, generando espectrogramas acústicos.
- Conversión a audio realizable mediante vocoder externo compatible (SpeechT5 HiFi-GAN).
- Control de la voz mediante incrustaciones de hablante (speaker embeddings) suministradas por el usuario.
- Integración con la librería transformers (SpeechT5Processor y SpeechT5ForTextToSpeech).
- Compatibilidad con endpoints de inferencia del Hub.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión ni audio de entrada.

## Casos de uso

- Locución de contenidos en uzbeko: generar audio narrado para artículos, noticias o material educativo a partir de texto, usando una incrustación de hablante autorizada y el vocoder HiFi-GAN.
- Sistemas de accesibilidad: convertir texto en voz para lectores de pantalla o interfaces de asistencia en uzbeko, aprovechando que el modelo opera offline y bajo licencia MIT.
- Atención al cliente con respuestas pregrabadas dinámicamente: sintetizar mensajes de voz personalizados en uzbeko dentro de flujos IVR o chatbots de voz, combinando el modelo con un motor de diálogo.
- Audiolibros y pódcast automatizados: procesar textos largos por fragmentos y encadenar los espectrogramas generados para producir narraciones completas.
- Señalización y avisos en transporte o comercio: generar anuncios de voz en uzbeko para megafonía o aplicaciones móviles, con voces autorizadas.
- Prototipado de investigación en TTS de bajos recursos: servir como punto de partida para experimentos de fine-tuning adicional o evaluación de técnicas de síntesis en lenguas túrquicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una pérdida de evaluación de 0,4780 sobre un conjunto de datos no especificado, y advierte explícitamente de que la pérdida por sí sola no establece la precisión de pronunciación ni la naturalidad del audio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,5 GB en precisión completa (fp32) para el checkpoint de 144 millones de parámetros; el vocoder HiFi-GAN añade una cantidad reducida adicional.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funcionan tarjetas consumer como GTX 1650, RTX 3060 o RTX 4090, así como A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales.
- Opciones de despliegue: transformers (Python), endpoints de inferencia del Hub; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que no son habituales para modelos TTS de esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlobaMove/speech5-tts-uz | 144,4 M | no disponible | Pérdida de validación 0,4780 (dataset no especificado) | MIT | Hugging Face |
| microsoft/speecht5_tts | no disponible | no disponible | Modelo base multilingüe de referencia | MIT | Hugging Face |
| Yorkinjon/speech5-tts-uz | no disponible | no disponible | Checkpoint original del que deriva este | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo genera espectrogramas, no audio final: requiere un vocoder externo (por ejemplo, SpeechT5 HiFi-GAN) y una incrustación de hablante compatible para producir forma de onda.
- El conjunto de evaluación no está especificado, por lo que no hay evidencia publicada sobre precisión de pronunciación o naturalidad.
- Solo soporta uzbeko; no se documenta cobertura multilingüe.
- Riesgo de alucinación o artefactos acústicos en textos fuera de dominio; no se han publicado análisis de sesgos.
- Restricción ética: deben usarse únicamente voces para las que se tenga permiso de síntesis, según indica la model card.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Yorkinjon, cuya licencia no está indicada en la información disponible.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/GlobaMove/speech5-tts-uz
- Checkpoint original: https://huggingface.co/Yorkinjon/speech5-tts-uz/tree/907bf237c1b0f79b24088851193d7b679b26f095
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder recomendado: https://huggingface.co/microsoft/speecht5_hifigan
- Perfil del autor: https://huggingface.co/GlobaMove
- Perfil del autor original: https://huggingface.co/Yorkinjon
