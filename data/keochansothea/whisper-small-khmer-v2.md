# keochansothea/whisper-small-khmer-v2

## Resumen

whisper-small-khmer-v2 es un modelo de reconocimiento automático del habla (ASR) obtenido mediante ajuste fino de openai/whisper-small sobre corpus en jemer (khmer). Lo publica el usuario keochansothea en Hugging Face, aunque la model card referencia el identificador seanghay/whisper-small-khmer-v2 y atribuye el ajuste a Seanghay Yath. El modelo resuelve la transcripción de audio en jemer, un idioma con relativamente pocos recursos y escasa cobertura en los sistemas ASR comerciales.

El modelo parte de la arquitectura Whisper Small de OpenAI, un transformer encoder-decoder con unos 241,7 millones de parámetros, y se ha entrenado con los conjuntos OpenSLR (SLR42), Google FLEURS (configuración km_kh) y km-speech-corpus. Su relevancia radica en que ofrece una alternativa abierta y con licencia Apache 2.0 para transcripción en jemer, integrable directamente en la librería transformers mediante el pipeline de automatic-speech-recognition.

El resultado declarado por el autor en el conjunto de test de Google FLEURS (km_kh) es un WER de 0,6165, lo que indica un margen amplio de mejora y sugiere que el modelo debe considerarse experimental más que listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper Small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion posterior con herramientas externas) |
| Idiomas soportados | Jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con PyTorch y JAX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper Small de OpenAI: un transformer encoder-decoder diseñado para ASR multilingüe, con una entrada de audio segmentada en ventanas de 30 segundos y salida de tokens de texto. El ajuste fino se ha realizado sobre tres fuentes de datos en jemer: OpenSLR (SLR42), Google FLEURS (km_kh) y seanghay/km-speech-corpus. La model card no detalla el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de regularización o aumentación de datos.

La model card indica que el modelo se generó automáticamente con el Trainer de Hugging Face (etiqueta generated_from_trainer) y que se alcanzó una pérdida de 0,26 en el conjunto de evaluación. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal ni técnicas de alineación específicas. La inferencia se realiza con el pipeline de transformers indicando el idioma `<|km|>` y la tarea `transcribe`.

## Capacidades

- Transcripción de audio a texto en jemer (reconocimiento automático del habla).
- Soporte de procesamiento por lotes (batch_size configurable en el pipeline).
- Integración directa con la librería transformers y compatibilidad con endpoints de Hugging Face (etiqueta endpoints_compatible).
- Compatibilidad con formatos de pesos PyTorch y JAX (safetensors).
- No se documentan capacidades de traducción, diarización de hablantes, puntuación automática, tool calling ni agentes.

## Casos de uso

- Transcripción de grabaciones en jemer para archivo y documentación: el modelo puede procesar audio en lotes mediante el pipeline de transformers, lo que permite digitalizar entrevistas, reuniones o material audiovisual en jemer con un coste de infraestructura bajo.
- Subtitulado automático de vídeo en jemer: integrado en un pipeline de postproducción, el modelo genera transcripciones que después pueden revisarse manualmente; su tamaño reducido permite ejecutarlo en GPU de gama media.
- Búsqueda por voz en aplicaciones para jemer: el modelo puede servir como componente ASR en aplicaciones de dictado o búsqueda por voz, siempre que se valide el WER en el dominio concreto de uso.
- Análisis de llamadas o atención al cliente en jemer: permite transcribir conversaciones para su posterior análisis de calidad o extracción de información, aunque el WER declarado (0,6165) exige revisión humana.
- Generación de corpus etiquetados para entrenamiento de modelos posteriores: las transcripciones pueden usarse como punto de partida para crear datasets de texto en jemer, con corrección humana posterior.
- Investigación en ASR de bajos recursos: el modelo sirve como línea base reproducible (licencia Apache 2.0, pesos abiertos) para experimentos de ajuste fino y comparación de técnicas en jemer.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset | Config | Split | Metrica | Valor |
|---|---|---|---|---|
| Google FLEURS | km_kh | test | WER | 0,6165 |

La model card también indica una pérdida de 0,26 en el conjunto de evaluación. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1 GB para los pesos (241,7 M de parámetros) más overhead de activaciones y audio; en la práctica, entre 1,5 y 2,5 GB según el tamaño de lote.
- En fp16/bf16, la VRAM necesaria se reduce a aproximadamente 0,5 GB para los pesos, más overhead; cabe holgadamente en GPU consumer como RTX 3060, RTX 4060 o superiores.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100 o H100 no son necesarias para este tamaño, aunque permiten mayor throughput en lotes grandes.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline), Hugging Face Inference Endpoints (etiqueta endpoints_compatible), y conversión a otros formatos mediante herramientas estándar; no se documentan instrucciones específicas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | WER FLEURS km_kh |
|---|---|---|---|---|---|
| whisper-small-khmer-v2 (este) | 241,7 M | Ventanas de 30 s | Jemer | Apache 2.0 | 0,6165 (declarado) |
| openai/whisper-small | 244 M | Ventanas de 30 s | Multilingüe (99 idiomas) | MIT | No disponible en la información |
| openai/whisper-medium | 769 M | Ventanas de 30 s | Multilingüe (99 idiomas) | MIT | No disponible en la información |

La comparativa se limita a los modelos base de la familia Whisper, ya que no se dispone de resultados de otros modelos ajustados específicamente a jemer en la información proporcionada. El modelo aquí descrito es más pequeño que whisper-medium y está especializado en un único idioma, lo que reduce su huella de memoria a costa de perder cobertura multilingüe.

## Limitaciones y advertencias

- El WER declarado en Google FLEURS (km_kh) es de 0,6165, un valor alto que indica que más de la mitad de las palabras pueden contener errores; no es adecuado para producción sin validación y corrección humana.
- El modelo está ajustado únicamente para jemer; no se garantiza un comportamiento correcto en otros idiomas.
- La model card se generó automáticamente y no documenta detalles del entrenamiento (número de épocas, hiperparámetros, composición exacta del dataset), lo que dificulta la reproducibilidad.
- Existe una discrepancia entre el ID del repositorio (keochansothea/whisper-small-khmer-v2) y el identificador usado en el ejemplo de la model card (seanghay/whisper-small-khmer-v2); conviene verificar cuál es el repositorio activo antes de integrarlo.
- No se documentan sesgos específicos, pero al tratarse de un ajuste sobre corpus limitados en jemer, es probable que el rendimiento varíe según el acento, el dialecto y la calidad del audio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper de OpenAI tiene su propia licencia MIT; conviene revisar ambas condiciones si se redistribuye.
- No se documentan mecanismos de mitigación de alucinaciones en ASR (por ejemplo, repeticiones o transcripciones inventadas en audio ruidoso), un riesgo conocido en modelos Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keochansothea/whisper-small-khmer-v2
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset OpenSLR: https://huggingface.co/datasets/openslr
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset km-speech-corpus: https://huggingface.co/datasets/seanghay/km-speech-corpus
