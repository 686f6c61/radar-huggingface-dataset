# mouthfool/wav2vec2-large-lv60-spanish-phone

## Resumen

mouthfool/wav2vec2-large-lv60-spanish-phone es un modelo de reconocimiento de fonemas (phone recogniser) para espanol, derivado por fine-tuning de facebook/wav2vec2-lv-60-espeak-cv-ft. El modelo emite tokens en alfabeto fonetico internacional (IPA) usando el mismo vocabulario que su modelo base, y fue entrenado por el autor (mouthfool) para el juego de pronunciacion "Mouthful", cuyo objetivo es detectar que sonidos ha pronunciado el jugador.

Se trata de un modelo de 315,8 millones de parametros con arquitectura wav2vec2 (transformer encoder sobre representaciones de audio), especializado en transcripcion fonetica en lugar de transcripcion ortografica. El fine-tuning se realizo sobre aproximadamente 78 horas de datos abiertos: FLEURS espanol (latinoamerica, CC BY 4.0) y Common Voice espanol (CC0), sin corpus privados ni de investigacion restringida.

Su relevancia radica en que cubre una tarea poco frecuente en espanol (reconocimiento de fonemas IPA) con licencia Apache-2.0 y datos de entrenamiento completamente abiertos, lo que facilita su uso en aplicaciones de ensenanza de pronunciacion, evaluacion de acento y sistemas de feedback fonetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (encoder transformer sobre audio) |
| Parametros totales | 315.840.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente de la configuracion de wav2vec2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | facebook/wav2vec2-lv-60-espeak-cv-ft |
| Tamano del repositorio | 1,3 GB |
| Datasets de entrenamiento | google/fleurs, mozilla-foundation/common_voice_17_0 |
| Tarea | reconocimiento de fonemas (phone recognition) con tokens IPA |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2 de Facebook AI: un extractor de caracteristicas convolucional sobre la forma de onda de audio seguido de un encoder transformer que produce representaciones contextualizadas, y una cabeza de clasificacion token a token sobre el vocabulario de fonemas IPA de eSpeak NG heredado del modelo base. El modelo base facebook/wav2vec2-lv-60-espeak-cv-ft fue preentrenado con Libri-Light y ajustado con Common Voice (CC0).

El fine-tuning realizado por mouthfool utilizo aproximadamente 78 horas de audio abierto: FLEURS espanol (latinoamerica, CC BY 4.0, de Google) y Common Voice espanol (CC0, de Mozilla). El autor declara explicitamente que no se entreno con ningun corpus privado o de solo investigacion. Las transcripciones de referencia para el calculo de error se generaron con eSpeak NG, lo que introduce una dependencia del etiquetado fonetico de esa herramienta.

## Capacidades

- Reconocimiento de fonemas en espanol con salida en tokens IPA (mismo vocabulario que el modelo base).
- Transcripcion fonetica de audio de voz continua, no solo de palabras aisladas.
- Evaluacion de pronunciacion: permite comparar la secuencia de fonemas emitida con una transcripcion esperada.
- Deteccion de sonidos concretos pronunciados por un hablante (caso de uso original del juego Mouthful).
- No soporta generacion de texto, razonamiento, codigo ni tool calling: es un modelo discriminativo de audio.
- No dispone de modo thinking, vision ni audio generativo.
- Capacidad multilingue limitada al espanol.

## Casos de uso

- Juegos y aplicaciones de pronunciacion: el modelo compara los fonemas detectados con los esperados para dar feedback al jugador, tal como se usa en Mouthful.
- Ensenanza de espanol como lengua extranjera: permite senalar que fonemas concretos pronuncia mal un estudiante y generar correcciones especificas por sonido.
- Evaluacion automatica de acento y fluidez: la secuencia IPA detectada puede compararse con una referencia para calcular metricas de error fonetico (el autor reporta 23,1 % de phone error rate en FLEURS).
- Sistemas de feedback en lectura en voz alta: detectar omisiones o sustituciones de fonemas en ejercicios de lectura infantil.
- Investigacion en fonetica computacional: generacion de transcripciones IPA alineadas con audio para estudios de variacion dialectal en espanol.
- Preprocesado para pipelines de sintesis o reconocimiento: la salida IPA puede alimentar sistemas de evaluacion de calidad de TTS o de normalizacion fonetica.
- Prototipado de asistentes de diccionario: dado un audio, devolver la transcripcion fonetica para busqueda o indexacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Phone error rate (PER) | 23,1 % | FLEURS (contra transcripciones de eSpeak NG) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB de pesos mas activaciones; cabe holgadamente en GPUs consumer.
- VRAM estimada en fp16/bf16: alrededor de 0,7 GB de pesos; apto para RTX 3060, RTX 4090 y cualquier GPU con 4 GB o mas.
- Tambien puede ejecutarse en CPU para inferencia por lotes pequenos, con mayor latencia.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI (no disponibles para este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthfool/wav2vec2-large-lv60-spanish-phone | 315,8 M | Reconocimiento de fonemas IPA (es) | no disponible | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-lv-60-espeak-cv-ft | no disponible | Reconocimiento de fonemas IPA multilingue | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos de phone recognition en espanol | no disponible | Reconocimiento de fonemas | no disponible | no disponible | no disponible |

El modelo es un fine-tuning del segundo, por lo que su comparacion natural es con el modelo base: mismo vocabulario IPA y misma arquitectura, pero especializado en espanol con datos FLEURS y Common Voice. No se dispone de datos de benchmarks comparativos con otras alternativas.

## Limitaciones y advertencias

- El phone error rate de 23,1 % en FLEURS es moderado; no es adecuado para transcripcion fonetica de precision clinica o linguistica sin revision humana.
- Las etiquetas de referencia se generaron con eSpeak NG, por lo que el modelo hereda los sesgos y simplificaciones de esa herramienta.
- Entrenado solo con espanol de FLEURS (latinoamerica) y Common Voice; puede degradarse con variedades dialectales poco representadas.
- No es un modelo generativo: no produce texto, codigo ni respuestas; cualquier uso fuera de reconocimiento fonetico requiere modelos adicionales.
- Licencia Apache-2.0: permite uso comercial, pero obliga a conservar el aviso de licencia y los creditos del autor y del modelo base al redistribuir.
- El autor indica que no se uso ningun corpus privado o de investigacion restringida, lo que reduce riesgos de licencia, pero no elimina posibles sesgos de los datasets abiertos subyacentes.
- Modelo con muy pocas descargas (23) y sin likes: no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wav2vec2-large-lv60-spanish-phone
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
