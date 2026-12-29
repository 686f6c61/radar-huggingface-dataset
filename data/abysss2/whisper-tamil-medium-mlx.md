# abysss2/whisper-tamil-medium-mlx

## Resumen

`abysss2/whisper-tamil-medium-mlx` es una conversion a MLX del modelo `vasista22/whisper-tamil-medium` (Vasista Sai Lodagala, Speech Lab, IIT Madras), un Whisper medium ajustado para reconocimiento automatico del habla en tamil. El repositorio no reentrena pesos: adapta los pesos originales, publicados solo para `transformers`, al formato nativo de Apple Silicon que consume `mlx-whisper`, con el mismo comportamiento de decodificacion.

El modelo resuelve un problema concreto: los Whisper generalistas tienen un rendimiento pobre en tamil (el autor reporta 89 errores por cada 100 palabras con `whisper-large-v3-turbo` sobre habla tamil cotidiana), y el ajuste de IIT Madras corrige esa brecha. La version MLX mantiene la precision del original (WER 57,94 frente a 57,96 en 500 clips) y reduce el coste en Mac: 2,5 veces mas rapido y 2,23 GB de memoria GPU frente a 3,06 GB.

Es relevante para dictado y transcripcion offline y privada en Mac con Apple Silicon, con clips de hasta 30 segundos. El repositorio ocupa 1,5 GB en float16 (764M parametros) y existe una variante de 8 bits de 0,82 GB con la misma precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) convertido a MLX |
| Parametros totales | 764M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s (decoder con 448 tokens de posicion, 3 ocupados por el prompt) |
| Tipos de cuantizacion | float16 (1,53 GB) y 8 bits (0,82 GB, repo `whisper-tamil-medium-mlx-8bit`) |
| Idiomas soportados | tamil (ta) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (libreria `mlx` / `mlx-whisper`); no compatible con `transformers` |
| Modelo base | vasista22/whisper-tamil-medium |
| Libreria de inferencia | mlx-whisper (probado con 0.4.3 y MLX 0.33.0) |
| Tarea | automatic-speech-recognition (ASR) |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

Se trata de un encoder-decoder transformer de la familia Whisper en tamano medium (764M parametros). El autor de este repositorio solo realiza la conversion de pesos a MLX; el entrenamiento y el ajuste al tamil corresponden a `vasista22/whisper-tamil-medium`, del Speech Lab del IIT Madras. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica del repositorio esta en la configuracion de decodificacion recomendada para tamil, que evita congelaciones y bucles: `temperature=0.0` (una sola pasada greedy, en lugar de reintentos a temperaturas crecientes que empeoraron 530 de 1.007 clips reintentados), un tope de tokens por ventana de 30 s (`sample_len=min(445, int(24 + 25 * min(seconds, 30)))`, frente al limite fijo de 224 de `mlx-whisper` que truncaba 141 clips del benchmark) y `condition_on_previous_text=False` para evitar la propagacion de errores entre ventanas. El repo incluye ademas una funcion de limpieza (`clean_transcript` en `decoding.py`) que reduce repeticiones de hasta 4 palabras repetidas mas de dos veces consecutivas y elimina palabras en alfabetos distintos del tamil y el latino.

## Capacidades

- Reconocimiento automatico del habla en tamil (ASR), con salida en escritura tamil.
- Transcripcion offline y privada: el audio no sale del equipo.
- Ejecucion nativa en Apple Silicon mediante MLX, con menor uso de memoria que el original.
- Compatibilidad con cualquier formato de audio que lea ffmpeg, convertido a 16 kHz mono.
- Procesamiento de clips de hasta 30 segundos por ventana.
- Salida de palabras extranjeras en alfabeto tamil (por ejemplo, "ஸ்கூல்" en lugar de "school").
- No soporta tool calling, agentes, vision ni audio a traves de API de chat: es un modelo ASR puro.

## Casos de uso

- Dictado en Mac: aplicacion de escritorio tipo Pesu que transcribe voz a texto tamil en tiempo real, aprovechando la ejecucion local en Apple Silicon sin conexion a red.
- Transcripcion privada de reuniones o entrevistas en tamil: al no enviar audio a servidores externos, encaja en entornos con requisitos de confidencialidad; requiere dividir el audio en segmentos de 30 s o menos.
- Subtitulado de contenido en tamil: generacion de transcripciones para videos cortos o clips de menos de 30 segundos, con la configuracion de decodificacion recomendada para evitar bucles.
- Procesamiento por lotes en portatiles Mac: transcripcion de bancos de audios cortos (encuestas, notas de voz) con 2,5 veces menos tiempo y 2,23 GB de GPU frente a la version `transformers`.
- Prototipado de pipelines ASR en tamil: investigadores que quieran evaluar el modelo de IIT Madras sin depender de CUDA, usando `mlx-whisper` y los scripts del repositorio GitHub.
- Archivado de audio historico en tamil: conversion de grabaciones en tamil hablado en Tamil Nadu a texto buscable, con la advertencia de validar los clips largos por ventanas.
- Integracion en aplicaciones de accesibilidad: transcripcion local para personas con dificultades auditivas en dispositivos Mac, sin coste de API y con latencia de aproximadamente un segundo por clip segun el autor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor | Dataset |
|---|---|---|
| WER | 59,38 | IndicVoices (tamil, split valid, 5.276 clips) |
| CER | 26,07 | IndicVoices (tamil, split valid) |

Comparaciones reportadas por el autor en el texto de la model card:

| Modelo | WER (IndicVoices tamil) | Notas |
|---|---|---|
| whisper-tamil-medium-mlx | 59,38 (57,94 en el subconjunto de 500 clips) | Conversion MLX del ajuste de IIT Madras |
| vasista22/whisper-tamil-medium | 57,96 (subconjunto de 500 clips) | Original en `transformers`; misma precision, 2,5 veces mas lento |
| whisper-large-v3-turbo | 89 (errores por 100 palabras en habla tamil cotidiana) | Generalista, mucho peor en tamil |

El autor advierte de que el benchmark es duro (habla tamil mayormente no guionizada) y por eso ambos numeros son altos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM/GPU unificada: 2,23 GB en float16 durante la inferencia (frente a 3,06 GB del original); la variante de 8 bits ocupa 0,82 GB en disco.
- GPU: disenado para Apple Silicon (M1, M2, M3, M4 y posteriores); no esta probado ni pensado para GPUs NVIDIA o AMD.
- No requiere GPU dedicada: cabe en cualquier Mac con Apple Silicon, incluso en configuraciones base de memoria unificada.
- Despliegue: `mlx-whisper` (probado con 0.4.3 y MLX 0.33.0). No es compatible con vLLM, llama.cpp, Ollama ni TGI; para CUDA debe usarse el modelo original `vasista22/whisper-tamil-medium` con `transformers`.
- Latencia: aproximadamente un segundo por clip segun el autor; con la configuracion recomendada ningun clip del benchmark supero los 10 segundos (con los ajustes por defecto de `mlx-whisper`, 840 clips superaron 10 s y el mas lento tardo 29,6 s).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER tamil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abysss2/whisper-tamil-medium-mlx | 764M | Ventanas de 30 s | 59,38 (IndicVoices) | Apache-2.0 | MLX / Apple Silicon |
| vasista22/whisper-tamil-medium | 764M | Ventanas de 30 s | 57,96 (mismos 500 clips) | Apache-2.0 | `transformers`, multiplataforma |
| whisper-large-v3-turbo | no disponible (large turbo) | Ventanas de 30 s | 89 errores por 100 palabras (habla cotidiana) | Apache-2.0 (familia Whisper) | `transformers`, `mlx-whisper`, `whisper.cpp` |
| whisper-tamil-medium-mlx-8bit | 764M (8 bits) | Ventanas de 30 s | misma precision que el float16 segun el autor | Apache-2.0 | MLX / Apple Silicon, 0,82 GB |

## Limitaciones y advertencias

- Sesgo linguistico: solo tamil; no incluye otros idiomas de la India ni ingles como lengua de salida.
- Escritura: las palabras inglesas se escriben en alfabeto tamil, no en letras latinas.
- Cobertura geografica: probado sobre tamil hablado en Tamil Nadu; el tamil de Sri Lanka no se ha testeado.
- Duracion: clips de mas de 30 segundos no estan cubiertos por la evaluacion; el autor recomienda validar la decodificacion por ventanas.
- Riesgo de alucinacion y bucles: sin la configuracion recomendada (`temperature=0.0`, `sample_len`, `condition_on_previous_text=False`) aparecen repeticiones y truncamientos; los reintentos por defecto empeoraron 530 de 1.007 clips y alargaron 840 por encima de 10 s.
- Metricas no verificadas: los valores de WER y CER del model-index estan marcados como `verified: false` y fueron declarados por el autor.
- Licencia: Apache-2.0, igual que el original; uso comercial permitido siempre que se respete la licencia y se atribuya el trabajo base de IIT Madras.
- Portabilidad: los pesos en formato MLX no se pueden cargar en `transformers`, vLLM ni llama.cpp; para entornos CUDA hay que usar el modelo original.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el 29 de diciembre de 2026; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abysss2/whisper-tamil-medium-mlx
- Variante 8 bits: https://huggingface.co/abysss2/whisper-tamil-medium-mlx-8bit
- Modelo base: https://huggingface.co/vasista22/whisper-tamil-medium
- Repositorio GitHub con codigo, scripts y resultados por clip: https://github.com/Abishek-V/whisper-tamil-medium-mlx
- Aplicacion Pesu (dictado en tamil para Mac): https://github.com/Abishek-V/pesu
- MLX: https://github.com/ml-explore/mlx
- mlx-whisper en PyPI: https://pypi.org/project/mlx-whisper/
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
