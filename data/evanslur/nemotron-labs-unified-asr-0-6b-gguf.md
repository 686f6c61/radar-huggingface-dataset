# evanslur/nemotron-labs-unified-asr-0.6b-gguf

## Resumen

Nemotron-Labs-Unified-ASR-0.6b es un modelo de reconocimiento automatico del habla (ASR) multilingue desarrollado por NVIDIA Labs, disenado para combinar inferencia offline y streaming en un unico modelo. Esta ficha describe la conversion a GGUF realizada por el usuario evanslur para su uso con la libreria transcribe.cpp, una release candidata vinculada a la issue #250 de dicho proyecto y no la distribucion canonica de handy-computer. El modelo base es un FastConformer-RNN-T transducer de aproximadamente 627 millones de parametros, entrenado sobre el dataset Granary con la misma composicion de datos que parakeet-tdt-0.6b-v3.

La relevancia practica de esta conversion reside en que permite ejecutar un modelo ASR de calidad cercana a la referencia NeMo en hardware modesto, con cuantizaciones que van desde los 2,51 GB en F32 hasta los 485 MB en Q4_K_M, manteniendo un WER practicamente identico entre todas las variantes en LibriSpeech test-clean. El modelo transcribe 25 idiomas europeos con puntuacion, mayusculas y marcas de tiempo a nivel de palabra, y utiliza un prompt de idioma concatenado a la salida del encoder para seleccionar la lengua objetivo en tiempo de inferencia.

Esta ficha se centra en la version GGUF y su ecosistema de ejecucion (transcribe.cpp), no en el modelo original de NVIDIA, aunque se reproduce la informacion relevante del modelo base cuando esta disponible. Es importante subrayar que se trata de un port offline: la ruta de streaming buffered del modelo upstream no esta incluida en esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNN-T transducer (encoder Conformer + decoder RNN-T) |
| Parametros totales | 626.702.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer-RNN-T transducer, una variante eficiente de Conformer para ASR que combina capas convolucionales y de atencion para capturar dependencias locales y globales. La salida del encoder se concatena con un prompt one-hot de idioma antes del joint de RNN-T, lo que permite condicionar la transcripcion al idioma objetivo sin necesidad de multiples cabeceras. El modelo soporta puntuacion y mayusculas, y produce marcas de tiempo a nivel de palabra.

El entrenamiento se realizo principalmente sobre el dataset Granary, con la misma composicion de datos que parakeet-tdt-0.6b-v3, segun indica la model card del modelo base. No se detallan en la informacion proporcionada el numero exacto de tokens de audio, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO, por lo que estos datos deben considerarse no disponibles. La innovacion principal del modelo original es la unificacion de inferencia offline y streaming (con latencia algoritmica minima de 160 ms) en un unico modelo; sin embargo, esta conversion GGUF solo implementa la ruta offline.

## Capacidades

- Transcripcion de voz a texto en 25 idiomas europeos con puntuacion y mayusculas.
- Marcas de tiempo a nivel de palabra mediante la opcion `--timestamps word`.
- Seleccion de idioma en tiempo de inferencia mediante prompt (`--language fr`, `--language es`, etc.) o modo automatico (`auto`) para deteccion agnostica de idioma.
- Manejo de audio de entrada a 16 kHz mono WAV (se requiere conversion previa con ffmpeg para otros formatos).
- Inferencia offline; la ruta de streaming buffered del modelo upstream no esta incluida en este port.
- Capacidad multilingue con soporte de BCP-47 para en-US, fr-FR y es-ES en la metadata.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar grabaciones completas en cualquiera de los 25 idiomas soportados y generar transcripciones con puntuacion y marcas de tiempo por palabra, utiles para alinear subtitulos o buscar fragmentos concretos.
- Generacion de subtitulos para video: gracias a las marcas de tiempo a nivel de palabra, se pueden generar ficheros SRT o VTT sincronizados, con la ventaja de que el modelo cabe en 485 MB en Q4_K_M y puede ejecutarse en portatiles.
- Atencion al cliente multilingue: transcripcion de llamadas en centros de soporte europeos con deteccion de idioma automatica o seleccion explicita, permitiendo analisis posterior de calidad y cumplimiento.
- Archivado y busqueda de audio: conversion de grandes volumenes de audio a texto indexable en 25 idiomas, con un modelo lo suficientemente pequeno como para procesar en lote en CPU o GPU modesta.
- Accesibilidad: generacion de transcripciones en tiempo casi real (modo offline) para personas con discapacidad auditiva en entornos donde no se requiere streaming de baja latencia.
- Investigacion en ASR multilingue: el modelo sirve como linea base reproducible para experimentos con FastConformer-RNN-T y para comparar el impacto de la cuantizacion en el WER, dado que las diferencias entre cuantizaciones son estadisticamente no significativas.
- Procesamiento en el borde (edge): con cuantizaciones de menos de 750 MB, puede desplegarse en dispositivos con recursos limitados para transcripcion local sin enviar audio a la nube.

## Benchmarks y rendimiento

La model card proporciona resultados de WER sobre LibriSpeech test-clean (2620 utterances, batch size 1, sin timestamps):

| Cuantizacion | Tamano | WER (LibriSpeech test-clean) |
|---|---:|---:|
| F32 | 2,51 GB | 1,7055% |
| F16 | 1,26 GB | 1,7036% |
| Q8_0 | 740 MB | 1,7017% |
| Q6_K | 611 MB | 1,6885% |
| Q5_K_M | 549 MB | 1,7055% |
| Q4_K_M | 485 MB | 1,6923% |

La referencia NeMo y F32 cometieron 901 errores cada una; las cuantizaciones cometieron entre 892 y 901 errores. El autor indica que estas diferencias estan muy dentro de los intervalos de confianza del 95% (aproximadamente 1,55-1,86%), por lo que las cuantizaciones estan estadisticamente empatadas con F32. Los resultados de FLEURS y la matriz de benchmarks en M4/M4 Max/Ryzen estan pendientes de publicacion. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en F32, 1,3 GB en F16, 740 MB en Q8_0, 611 MB en Q6_K, 549 MB en Q5_K_M y 485 MB en Q4_K_M (solo pesos; el consumo real depende del runtime).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con al menos 2-3 GB de VRAM libre puede alojar las cuantizaciones mas bajas.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transcribe.cpp (libreria nativa para la que se publica esta conversion); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles; la model card indica que la matriz de benchmarks en M4/M4 Max/Ryzen esta pendiente.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---:|---|---|---|---|
| nemotron-labs-unified-asr-0.6b (GGUF, esta ficha) | 627 M | 25 europeos | no disponible | OpenMDW-1.1 | GGUF |
| parakeet-tdt-0.6b-v3 | no disponible en la informacion | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible |
| parakeet-unified-en-0.6b | no disponible en la informacion | ingles | no disponible | no disponible | no disponible |

La model card menciona parakeet-tdt-0.6b-v3 y parakeet-unified-en-0.6b como modelos relacionados de la familia Parakeet, pero no proporciona sus especificaciones completas ni resultados comparativos, por lo que la comparativa detallada no esta disponible.

## Limitaciones y advertencias

- Esta es una release candidata para la issue #250 de transcribe.cpp, no la distribucion canonica de handy-computer; puede cambiar o retirarse.
- Solo incluye inferencia offline; la ruta de streaming buffered del modelo upstream no esta implementada.
- Requiere audio de entrada a 16 kHz mono WAV; otros formatos deben convertirse previamente con ffmpeg.
- El WER se ha validado unicamente en LibriSpeech test-clean (ingles); los resultados en FLEURS y en el resto de idiomas estan pendientes, por lo que el rendimiento multilingue no esta verificado en la informacion disponible.
- La validacion se realizo con un parche no commiteado (`validation-patch.diff`) sobre transcribe.cpp; el pin debe actualizarse tras el merge.
- Licencia OpenMDW-1.1: es necesario revisar los terminos completos en el modelo base para uso comercial.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; como todo modelo ASR, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- No se proporcionan datos sobre sesgos de genero, edad o dialecto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/evanslur/nemotron-labs-unified-asr-0.6b-gguf
- Modelo base: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b
- Commit del modelo base: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b/commit/023ce90
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Issue #250 de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/issues/250
- Parche de validacion: https://huggingface.co/evanslur/nemotron-labs-unified-asr-0.6b-gguf/resolve/main/validation-patch.diff
- Dataset Granary: https://huggingface.co/datasets/nvidia/Granary
- Modelo parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo parakeet-unified-en-0.6b: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper Conformer (arXiv:2005.08100): https://arxiv.org/abs/2005.08100
- Paper RNN-T (arXiv:2304.09325): https://arxiv.org/abs/2304.09325
- Paper adicional (arXiv:2505.13404): https://arxiv.org/abs/2505.13404
- Paper adicional (arXiv:2604.19079): https://arxiv.org/abs/2604.19079
