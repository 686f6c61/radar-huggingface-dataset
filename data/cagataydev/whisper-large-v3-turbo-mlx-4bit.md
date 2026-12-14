# cagataydev/whisper-large-v3-turbo-mlx-4bit

## Resumen

Whisper large v3 turbo en formato MLX con cuantizacion de 4 bits es una conversion del modelo de reconocimiento automatico del habla de OpenAI, publicada por el usuario cagataydev, orientada a la inferencia en hardware de Apple (chips de la serie M y dispositivos iOS). El modelo base, whisper-large-v3-turbo, es una variante optimizada del transformer encoder-decoder de Whisper que reduce el numero de capas del decodificador para acelerar la transcripcion manteniendo una calidad cercana a large-v3. Esta version cuantizada ocupa 463 MB en disco, frente a los aproximadamente 1,6 GB del modelo original en precision completa.

El problema que resuelve es la transcripcion de voz multilingue en entornos con recursos limitados: portatiles Mac y dispositivos moviles donde no es viable cargar el modelo sin cuantizar. La integracion con la libreria mlx-audio permite cargar el modelo y transcribir audio con pocas lineas de codigo. El modelo conserva la cobertura de idiomas del original, con mas de 90 lenguas declaradas en los metadatos, incluido el castellano.

La relevancia actual reside en la combinacion de una licencia permisiva (MIT), un tamano reducido y un ecosistema nativo para Apple Silicon, lo que facilita el despliegue de transcripcion local sin depender de servicios en la nube. La model card reporta una degradacion de precision pequena respecto al modelo sin cuantizar en las pruebas realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large v3 turbo), convertido a MLX y cuantizado |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper, segun el modelo base) |
| Tipos de cuantizacion | 4 bits (existe una version de 8 bits publicada por el mismo autor) |
| Idiomas soportados | mas de 90 idiomas, entre ellos es, en, zh, de, fr, ja, pt, it, ca, gl, eu y otros |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamano en disco | 463 MB (4 bits); 864 MB (8 bits) |
| Libreria | mlx / mlx-audio |
| Modelo base | openai/whisper-large-v3-turbo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenAI Whisper: un transformer encoder-decoder entrenado para transcripcion y traduccion de voz, con entrada de audio en ventanas de 30 segundos y decodificacion autorregresiva de tokens de texto. La variante turbo reduce el numero de capas del decodificador respecto a large-v3, lo que disminuye el coste computacional de la generacion a cambio de una perdida minima de calidad. Esta publicacion no reentrena el modelo: solo realiza la conversion a MLX y la cuantizacion a 4 bits, por lo que los datos de entrenamiento, el numero de tokens y el proceso de ajuste (incluido cualquier RLHF) corresponden integramente al modelo original de OpenAI.

La innovacion tecnica de esta version es la cuantizacion de pesos a 4 bits dentro del ecosistema MLX, que permite ejecutar el modelo en memoria unificada de Apple Silicon y en dispositivos iOS. La model card no detalla el esquema exacto de cuantizacion (por grupos, por canal, etc.) ni si se aplica a todas las capas del encoder y del decodificador. El autor reporta que la perdida de precision es moderada y que el modelo detecta el idioma automaticamente durante la transcripcion.

## Capacidades

- Transcripcion de voz a texto en mas de 90 idiomas, con deteccion automatica del idioma.
- Traduccion de voz a texto en ingles (capacidad heredada de Whisper).
- Procesamiento de audio en ventanas de 30 segundos, con manejo de audio de mayor duracion mediante segmentacion.
- Ejecucion local en Apple Silicon mediante MLX y mlx-audio.
- Uso en dispositivos iOS, segun las etiquetas del repositorio.
- No soporta tool calling ni function calling: es un modelo exclusivamente de reconocimiento del habla.
- No dispone de modo de razonamiento, vision ni audio generativo; su unica salida es texto transcrito.

## Casos de uso

- Transcripcion de reuniones en local: un portatil Mac con chip M puede cargar el modelo de 463 MB y transcribir grabaciones sin enviar audio a servicios externos, lo que simplifica el cumplimiento de privacidad.
- Subtitulado de video: el modelo genera texto con marcas temporales a partir de la segmentacion por ventanas, adecuado para pipelines de subtitulado en catalan, castellano, gallego o euskera.
- Aplicaciones iOS de dictado: al estar en formato MLX y ocupar menos de 500 MB, puede integrarse en apps moviles que transcriben notas de voz sin conexion.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones en varios idiomas para su posterior analisis de sentimiento o extraccion de temas.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos de escritorio Mac.
- Investigacion en procesamiento del habla: punto de partida ligero para experimentar con cuantizacion y comparar la degradacion de calidad frente al modelo sin cuantizar.
- Archivado y busqueda de audio: conversion de archivos de audio historicos a texto indexable en multiples idiomas.

## Benchmarks y rendimiento

La model card incluye una evaluacion de tasa de error de palabras (WER) sobre los primeros 100 clips de los conjuntos de test FLEURS, con audio limpio de frases leidas, usando mlx-audio 0.6.10 y deteccion automatica del idioma. Se ignoran mayusculas y puntuacion, y las cifras se comparan como porcentaje de palabras erroneas (menor es mejor).

| Version | Turco | Ingles |
|---|---|---|
| Original sin cuantizar | 6,3 % | 4,2 % |
| 8 bits | 6,0 % | 4,2 % |
| 4 bits (esta version) | 6,8 % | 4,2 % |

El autor advierte que, con solo 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks en la informacion disponible para otros idiomas ni para conjuntos como Common Voice o LibriSpeech.

## Requisitos de hardware

- VRAM/memoria: el archivo de pesos ocupa 463 MB; la memoria necesaria en tiempo de ejecucion es superior por los estados intermedios del encoder y del decodificador, aunque en la practica cabe holgadamente en la memoria unificada de cualquier Mac con 8 GB o mas.
- GPU recomendadas: chips de Apple de la serie M (M1 y posteriores); el modelo esta pensado para MLX, no para CUDA.
- GPU de consumo: si, en cualquier Mac con Apple Silicon; tambien en dispositivos iOS segun las etiquetas del repositorio.
- Opciones de despliegue: mlx-audio (carga y transcripcion), ecosistema MLX; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no estan orientados a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-mlx-4bit (este) | no disponible (463 MB en 4 bits) | ventanas de 30 s | mas de 90 | MIT | MLX safetensors |
| openai/whisper-large-v3-turbo | no disponible | ventanas de 30 s | mas de 90 | MIT | safetensors (PyTorch) |
| cagataydev/whisper-large-v3-turbo-mlx-8bit | no disponible (864 MB en 8 bits) | ventanas de 30 s | mas de 90 | MIT | MLX safetensors |

La comparacion con alternativas de otros ecosistemas (por ejemplo, modelos de reconocimiento del habla en formato GGUF para llama.cpp) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion de precision medible: en turco el WER sube del 6,3 % al 6,8 %, aunque en ingles no se observa diferencia en la muestra evaluada.
- La evaluacion se limita a 100 clips de audio limpio y leido en dos idiomas; el rendimiento en audio con ruido, acentos marcados o habla espontanea no esta documentado.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible en segmentos de silencio o ruido, especialmente en audio de baja calidad.
- Ventana de audio de 30 segundos: el audio mas largo requiere segmentacion externa, con el riesgo de cortes en frases.
- El modelo esta disenado para MLX; no es directamente utilizable en entornos CUDA sin conversion previa.
- Licencia MIT, que permite uso comercial, pero el autor no ofrece garantias sobre el modelo y la responsabilidad recae en el usuario.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre esta conversion concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/whisper-large-v3-turbo-mlx-4bit
- Version de 8 bits: https://huggingface.co/cagataydev/whisper-large-v3-turbo-mlx-8bit
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
