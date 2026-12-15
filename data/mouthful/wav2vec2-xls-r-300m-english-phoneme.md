# mouthful/wav2vec2-xls-r-300m-english-phoneme

## Resumen

mouthful/wav2vec2-xls-r-300m-english-phoneme es un modelo de reconocimiento fonetico del ingles americano desarrollado por mouthful, un proyecto orientado a un juego de pronunciacion. Se trata de un ajuste fino (fine-tuning) del modelo facebook/wav2vec2-lv-60-espeak-cv-ft, que a su vez deriva de la arquitectura wav2vec2 de 300 millones de parametros de XLS-R, preentrenada con Libri-Light y ajustada con Common Voice.

El modelo resuelve una tarea concreta: transcribir audio de habla en una secuencia de 42 simbolos IPA (fonemas), en lugar de texto ortografico. Esta representacion fonetica es util para aplicaciones donde importa como se pronuncia una palabra y no solo que palabra es. El ajuste se realizo sobre 60 horas de LibriSpeech train-clean-100, con etiquetas derivadas del diccionario de pronunciacion CMU mapeadas a IPA.

Es relevante por su especializacion y su bajo error: reporta un phone error rate del 1,06 % en LibriSpeech dev-clean, una cifra muy competitiva para un modelo de este tamano. Su licencia Apache-2.0 y su formato safetensors lo hacen directamente desplegable en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R, transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | 315.481.770 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente de la entrada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision completa) |
| Idiomas soportados | ingles (en, variante americana) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2 de XLS-R: un extractor de caracteristicas convolucional seguido de un encoder transformer que procesa representaciones de audio auto-supervisadas. El modelo base, facebook/wav2vec2-lv-60-espeak-cv-ft, fue preentrenado con Libri-Light y ajustado con Common Voice (CC0), y emplea un vocabulario de fonemas espeak.

El ajuste realizado por mouthful consistio en reentrenar la cabeza de clasificacion sobre 60 horas de LibriSpeech train-clean-100 (CC BY 4.0, OpenSLR 12), utilizando como etiquetas las pronunciaciones del CMU Pronouncing Dictionary (licencia BSD-style) mapeadas a IPA. El vocabulario de salida son 42 tokens IPA para ingles americano. El autor indica explicitamente que no se uso TIMIT ni ningun otro corpus con licencia restrictiva. No se reporta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento fonetico de habla en ingles americano: convierte audio en una secuencia de 42 simbolos IPA.
- Transcripcion a nivel de fonema, adecuada para evaluar pronunciacion.
- Procesamiento de audio de entrada (wav2vec2), no de texto.
- No es un modelo generativo de texto ni un asistente conversacional.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio generativo ni modo thinking.
- Monolingue: unicamente ingles.

## Casos de uso

- Evaluacion de pronunciacion en aplicaciones educativas: el modelo transcribe el audio del estudiante a fonemas IPA y permite comparar la secuencia obtenida con la pronunciacion de referencia del diccionario, detectando errores concretos de sonido.
- Juegos de pronunciacion (caso original de Mouthful): el modelo escucha lo que dice el jugador y determina que sonidos ha emitido, habilitando mecanicas de juego basadas en fonetica.
- Sistemas de feedback de acento e idioma: al disponer de fonemas en lugar de texto, permite senalar que fonema se ha pronunciado mal en lugar de solo mostrar una transcripcion incorrecta.
- Investigacion en fonetica computacional: util para alinear audio con transcripciones foneticas y estudiar variacion acustica en corpus de habla inglesa.
- Deteccion de errores de articulacion en terapia del habla: comparando la salida del modelo con la secuencia fonetica esperada de una palabra objetivo.
- Componente previo en pipelines de reconocimiento de voz: la transcripcion fonetica puede alimentar un modulo de lexico o un sistema de correccion para tareas de ASR en dominios restringidos.
- Analisis de calidad de grabaciones: el phone error rate puede usarse como metrica objetiva para evaluar la inteligibilidad de audio sintetico o grabado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Phone error rate (PER) | 1,06 % | LibriSpeech dev-clean (held-out) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; estos no aplican a un modelo de reconocimiento fonetico.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en precision completa (fp32), coherente con los 315 millones de parametros y el tamano del repositorio. En fp16 rondaria los 650 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; modelos como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime y cualquiera de los entornos compatibles con modelos wav2vec2 de Hugging Face. No se mencionan integraciones especificas con vLLM, llama.cpp u Ollama (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthful/wav2vec2-xls-r-300m-english-phoneme | 315 M | Reconocimiento de fonemas IPA (en) | Audio | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-lv-60-espeak-cv-ft | ~300 M | Reconocimiento de fonemas (multilingue, espeak) | Audio | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-base-960h | ~95 M | ASR (texto) en ingles | Audio | Apache-2.0 | Hugging Face |
| openai/whisper-small | ~244 M | ASR (texto) multilingue | Audio (30 s) | MIT | Hugging Face |

El modelo de mouthful se diferencia de los ASR clasicos (wav2vec2-base-960h, Whisper) en que su salida es fonetica y no ortografica, y de su modelo base en que esta especializado en ingles americano con un vocabulario IPA reducido de 42 tokens y un PER muy bajo en LibriSpeech dev-clean.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse con LibriSpeech (habla de audiolibros en ingles americano) puede degradarse con acentos no estadounidenses, ruido de fondo o habla espontanea.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir secuencias de fonemas plausibles aunque incorrectas en audio ruidoso o fuera de dominio.
- Limitaciones de contexto o idioma: solo ingles americano; no soporta otros idiomas ni variantes dialectales no representadas en los datos de ajuste.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribucion, pero el autor pide conservar el aviso de licencia y los creditos de LibriSpeech, CMU Pronouncing Dictionary y el modelo base.
- Caveat para produccion: el modelo no ha sido entrenado con TIMIT ni corpus con licencias restrictivas, lo que facilita su uso comercial; aun asi, conviene validar el PER en el dominio concreto de despliegue antes de ponerlo en produccion.
- El pipeline no esta declarado en el Hub (campo pipeline: no disponible), por lo que la integracion debe hacerse manualmente con la clase correspondiente de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouthful/wav2vec2-xls-r-300m-english-phoneme
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Dataset LibriSpeech (OpenSLR 12): https://www.openslr.org/12
- CMU Pronouncing Dictionary: http://www.speech.cs.cmu.edu/cgi-bin/cmudict
