# abdouaziz/songhai-v2

## Resumen

songhai-v2 es un modelo de reconocimiento automatico del habla (ASR) obtenido mediante fine-tuning de openai/whisper-small, publicado por el usuario abdouaziz en Hugging Face. Se trata, por tanto, de una adaptacion de la arquitectura encoder-decoder de Whisper (transformer con atencion completa) orientada a una tarea y un dominio concretos que la model card no especifica: el autor no documenta el conjunto de datos de entrenamiento, los idiomas objetivo ni el uso previsto.

El modelo cuenta con 241.734.912 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia practica es limitada: con 131 descargas, cero likes y una model card generada automaticamente por el Trainer de Hugging Face sin completar, debe considerarse un experimento de fine-tuning mas que un modelo listo para produccion.

El dato mas relevante para evaluarlo es su WER de 0,6368 sobre el conjunto de evaluacion declarado, una tasa de error muy alta que sugiere un dominio o una lengua con recursos escasos, o un conjunto de validacion particularmente dificil. Cualquier evaluacion seria requiere reproducir ese WER sobre datos propios antes de plantear su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper small procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-small: un encoder de audio que convierte espectrogramas log-Mel en representaciones y un decoder autorregresivo que genera tokens de texto, con atencion cruzada entre ambos. Whisper-small dispone de 12 capas en encoder y decoder, anchura de 768 y 12 cabezas de atencion, y se entreno originalmente sobre 680.000 horas de audio debilmente supervisado multilingue.

El fine-tuning se realizo con el Trainer de Hugging Face (Transformers 4.46.3, PyTorch 2.4.0, Datasets 3.6.0) durante 3000 pasos, con batch de 32, tasa de aprendizaje 1e-5, scheduler lineal con 300 pasos de calentamiento, semilla 42, optimizador AdamW y precision mixta nativa AMP. El autor no especifica el dataset de entrenamiento ni su composicion, no menciona tecnicas de aumento de datos ni de RLHF (no aplicables a ASR) y no documenta ninguna innovacion tecnica adicional.

## Capacidades

- Transcripcion de voz a texto (pipeline automatic-speech-recognition) sobre audio de hasta 30 segundos por ventana.
- Deteccion de idioma y transcripcion multilingue heredadas de Whisper small, aunque el autor no confirma que idiomas conserva tras el fine-tuning.
- Generacion de marcas de tiempo a nivel de segmento, funcion estandar del decoder de Whisper.
- Traduccion de voz a texto en ingles, capacidad nativa de Whisper small no verificada en este checkpoint.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede procesar audio dividido en ventanas de 30 s, aunque su WER de 0,6368 en evaluacion hace imprescindible una validacion previa con audio del mismo dominio.
- Subtitulado automatico de contenido audiovisual en un idioma concreto: util si el fine-tuning se realizo sobre una lengua de bajos recursos, escenario tipico de modelos con WER elevado en validacion.
- Prototipado de pipelines ASR en investigacion: sirve como punto de partida para comparar con whisper-small base y medir la ganancia del fine-tuning en un corpus propio.
- Generacion de transcripciones para busqueda y indexacion de archivos de audio: el formato de salida con marcas de tiempo facilita alinear texto y audio.
- Preprocesado de datos para entrenar otros modelos: transcripcion masiva de audio para construir corpus de texto, siempre con revision humana dado el nivel de error.
- Experimentos academicos de adaptacion de dominio: su licencia Apache 2.0 y su tamano contenido permiten reproducir el fine-tuning en una sola GPU consumer.

## Benchmarks y rendimiento

El autor declara un unico resultado en la model card; el model-index no incluye entradas adicionales.

| Metrica | Valor |
|---|---|
| WER (conjunto de evaluacion) | 0,6368 |
| Loss de evaluacion | 0,1844 |

Evolucion del WER durante el entrenamiento segun la model card: 1,0269 en el paso 250, 0,6890 en el 750, 0,5 en el 1500, 0,4775 en el 2000 y 0,6368 en el 2750. El minimo observado es 0,4775, por lo que el checkpoint final no es el mejor en WER. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241,7 M de parametros) mas el overhead de activaciones y del procesador de audio.
- VRAM estimada en fp16: alrededor de 0,5 GB de pesos; en int8, unos 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas para throughput alto: A100, H100 o L4 para servir muchas peticiones concurrentes con vLLM (soporte ASR limitado) o TGI.
- Opciones de despliegue: transformers con pipeline("automatic-speech-recognition"), inference endpoints de Hugging Face (el modelo esta marcado como endpoints_compatible), whisper.cpp o faster-whisper si se convierten los pesos.
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| songhai-v2 | 241,7 M | 30 s por ventana | 0,6368 (evaluacion propia) | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s por ventana | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | 30 s por ventana | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s por ventana | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparacion directa con whisper-small base es la mas informativa: mismo numero de parametros y misma arquitectura, de modo que cualquier diferencia de WER en un corpus propio mide exactamente la ganancia del fine-tuning. No se dispone de cifras de WER de los modelos base en la informacion proporcionada.

## Limitaciones y advertencias

- WER de 0,6368 en el conjunto de evaluacion del autor: mas de la mitad de las palabras mal transcritas en ese conjunto, lo que desaconseja su uso directo en produccion sin validacion.
- Model card incompleta: el autor no documenta dataset, idiomas, dominio ni uso previsto, por lo que se desconoce que lenguas conserva y cuales ha degradado el fine-tuning.
- Riesgo alto de alucinacion en pasajes de silencio o ruido, comportamiento conocido de la familia Whisper.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no se puede evaluar el sesgo por acento, genero o dialecto.
- El checkpoint final no es el de menor WER (0,4775 en el paso 2000), lo que sugiere sobreajuste o ruido en la validacion.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantias y de documentacion traslada todo el riesgo de calidad al integrador.
- Sin mantenimiento aparente: cero likes, 131 descargas y actualizacion el mismo dia de la creacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdouaziz/songhai-v2
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper: https://github.com/openai/whisper
- Documentacion de transformers para ASR: https://huggingface.co/docs/transformers/tasks/asr
