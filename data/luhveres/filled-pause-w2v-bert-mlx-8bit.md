# Luhveres/filled-pause-w2v-bert-mlx-8bit

## Resumen

`Luhveres/filled-pause-w2v-bert-mlx-8bit` es una conversion cuantizada a 8 bits en formato MLX del modelo `classla/wav2vecbert2-filledPause`, originalmente desarrollado por Peter Rupnik, Nikola Ljubesic, Ivan Porupski y Darinka Verdonik. El modelo resuelve un problema concreto de procesamiento de habla: la deteccion de pausas llenas (sonidos como "eee", "um", "uh") a nivel de tramas de audio de 20 ms, una tarea de clasificacion binaria por trama relevante para transcripcion automatica, analisis de fluidez verbal y estudios de produccion oral.

La arquitectura subyacente es Wav2Vec2-BERT, derivada de `facebook/w2v-bert-2.0` y afinada posteriormente para la tarea de deteccion de pausas llenas. El modelo cuenta con 164,5 millones de parametros totales, y esta version concreta reduce el peso del repositorio de 2,3 GB en float32 (PyTorch) a 618 MB mediante cuantizacion de las capas lineales del encoder a 8 bits con group size 64, manteniendo el resto de pesos en float16.

Su relevancia actual radica en que permite ejecutar en hardware Apple (via MLX) un modelo de analisis acustico de habla sin necesidad de GPU dedicada, con una huella de memoria aproximadamente cuatro veces menor que la version original en float32. Se distribuye bajo licencia Apache 2.0, la misma que el modelo base, y no se ha realizado ningun reentrenamiento durante la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT (encoder basado en transformer con convoluciones; fine-tune de facebook/w2v-bert-2.0) |
| Parametros totales | 164.471.618 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por tramas de 20 ms; entrada de 160 caracteristicas log-mel por trama) |
| Tipos de cuantizacion | 8 bits en capas lineales del encoder (group size 64); resto en float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo es una conversion de un fine-tune de `facebook/w2v-bert-2.0`, un modelo de reconocimiento de habla auto-supervisado que combina un extractor de caracteristicas convolucional con un encoder transformer. La tarea especifica (clasificacion de pausas llenas por trama) se aprendio en el modelo base `classla/wav2vecbert2-filledPause`, que emite dos clases por cada trama de 20 ms de audio, siendo la clase 1 indicativa de pausa llena.

La conversion a MLX no implico entrenamiento alguno. Los cambios realizados fueron: conversion de pesos de PyTorch float32 a MLX; cuantizacion a 8 bits (group size 64) de las capas lineales dentro del encoder, manteniendo el resto en float16; almacenamiento de convoluciones pointwise como capas lineales; eliminacion del parametro `masked_spec_embed` (usado solo en entrenamiento); y renormalizacion de los nombres de pesos (`wav2vec2_bert.`, `encoder.` y `feature_projection.` eliminados). La entrada del modelo son 160 caracteristicas log-mel por trama de 20 ms a 16 kHz mono, igual que en el extractor de caracteristicas original.

## Capacidades

- Clasificacion binaria por trama de audio (pausa llena / no pausa llena) a resolucion de 20 ms.
- Deteccion de pausas llenas ("eee", "um", "uh") en audio de habla.
- Entrada de caracteristicas log-mel (160 por trama) a partir de audio mono de 16 kHz.
- Procesamiento local en hardware Apple mediante MLX.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No dispone de modo thinking ni capacidades de vision o audio mas alla de la clasificacion descrita.

## Casos de uso

- **Preprocesado de transcripcion automatica**: el modelo puede marcar las tramas con pausas llenas antes o despues de un ASR para decidir si eliminarlas, como ayuda en la limpieza de transcripciones de entrevistas y conversaciones.
- **Analisis de fluidez verbal en investigacion linguistica**: la clasificacion a nivel de trama (20 ms) permite cuantificar la frecuencia y duracion de pausas llenas en grabaciones de hablantes para estudios de produccion oral.
- **Evaluacion de lengua en examenes orales**: integrado en aplicaciones de evaluacion automatica, el modelo detecta pausas llenas como indicador de fluidez o de planificacion discursiva.
- **Etiquetado y anotacion semiautomatica de corpus**: los resultados por trama sirven para preanotar corpus de habla y reducir el trabajo manual de anotadores.
- **Procesado en local en equipos Apple**: al estar en formato MLX y ocupar 618 MB, puede ejecutarse en Mac sin GPU dedicada ni conexion a red, lo que encaja en pipelines de analisis acustico en local.
- **Analisis de calidad de grabaciones**: la deteccion de pausas llenas puede aportar senales sobre ritmo y separacion de intervenciones en grabaciones de reuniones.
- **Integracion en sistemas de analisis de conversacion**: la salida por trama de 20 ms ofrece una base temporal fina para segmentar turnos y detectar transiciones entre hablantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no reporta metricas de evaluacion para la version cuantizada a 8 bits ni para el modelo base.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 618 MB en disco; en memoria durante la inferencia debe considerarse un espacio adicional para activaciones, aunque no disponible en cifras exactas.
- GPU recomendadas: orientado a hardware Apple con soporte MLX (chips de la familia M). No se indica requisito de GPU NVIDIA.
- Cabe en GPU de consumo: si, el tamano reducido (aproximadamente 0,6 GB de pesos) es compatible con la memoria unificada de cualquier Mac moderno; en GPUs de consumo con conexion MLX no aplica.
- Opciones de despliegue: MLX (libreria declarada); el repositorio contiene solo pesos y requiere una implementacion MLX de Wav2Vec2-BERT para ejecutarse. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luhveres/filled-pause-w2v-bert-mlx-8bit | 164.471.618 | 160 log-mel por trama de 20 ms | 8 bits + float16 (MLX) | Apache 2.0 | Hugging Face (MLX, solo pesos) |
| classla/wav2vecbert2-filledPause | no disponible | misma entrada (log-mel 16 kHz) | float32 (PyTorch, 2,3 GB) | no disponible en la informacion | Hugging Face |
| facebook/w2v-bert-2.0 | no disponible | audio 16 kHz (Wav2Vec2-BERT) | no disponible | no disponible en la informacion | Hugging Face |

El modelo comparado mas directo es su base `classla/wav2vecbert2-filledPause`, del cual esta version difiere por el formato (MLX frente a PyTorch) y la cuantizacion (8 bits frente a float32). Frente a `facebook/w2v-bert-2.0`, el modelo aqui descrito presenta la tarea especifica de deteccion de pausas llenas. No se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan sesgos en la informacion disponible.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la clasificacion por trama puede producir falsos positivos o negativos en audio con ruido o habla no coincidente con la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles en la informacion; no se documenta la cobertura linguistica del fine-tune.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; la licencia original del fine-tune no aparece detallada en la informacion, aunque la model card indica que coincide con Apache 2.0.
- El repositorio contiene unicamente pesos: no es ejecutable por si mismo, requiere una implementacion MLX de Wav2Vec2-BERT.
- La cuantizacion a 8 bits puede introducir degradacion en la precision de clasificacion frente al modelo original en float32; no se han publicado metricas que lo cuantifiquen.
- Conversion realizada por LUHVERES sin afiliacion con los autores originales; no existe endoso oficial.
- Uso en produccion: al no haber benchmarks publicados ni documentacion sobre el rendimiento tras cuantizar, conviene validar la precision en el dominio concreto de aplicacion antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Luhveres/filled-pause-w2v-bert-mlx-8bit
- Modelo base: https://huggingface.co/classla/wav2vecbert2-filledPause
- Modelo original de arquitectura: https://huggingface.co/facebook/w2v-bert-2.0
- Repositorio MLX: https://github.com/ml-explore/mlx
- DOI del modelo base: https://doi.org/10.57967/hf/6732
