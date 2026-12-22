# Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX

## Resumen

Audio8-TTS-Realistic-0.6b ROCmFPX es una cuantizacion en formato GGUF del modelo de sintesis de voz Edge0/Audio8-TTS-Realistic-0.6b, publicada por el usuario Harsha001 para el fork ROCmFPX de llama.cpp. Se trata de un modelo TTS multilingue de aproximadamente 0,5 mil millones de parametros (497.473.504 pesos segun los metadatos del Hub) que convierte texto en audio a 44,1 kHz mediante un esquema de tokens de audio discretos. Su interes principal es que permite ejecutar sintesis de voz realista en C++ nativo (ggml), sin Python ni PyTorch, sobre CPU, Vulkan (incluido AMD Strix Halo) y CUDA.

La arquitectura se divide en tres componentes: un modelo de texto tipo Qwen2 de 24 capas que predice el token principal de cada trama de audio (21,5 tramas por segundo), un code predictor de 4 capas que completa los otros 9 codigos de la trama y un decodificador de audio (codec arktts) que reconstruye la onda a 44,1 kHz. El repositorio incluye cuantizaciones de 4, 6 y 8 bits junto con un fichero mmproj en BF16 obligatorio para el predictor y el decodificador.

Es relevante ahora porque demuestra que un TTS multilingue de 0,6B puede desplegarse en hardware de consumo y en placas integradas como Strix Halo con un runtime ligero, manteniendo una fidelidad muy alta frente a la referencia en PyTorch (coseno de logits de texto de 0,99949 en la cuantizacion Q6_K). El autor advierte de que los ficheros del repositorio se eliminaran en las proximas semanas, por lo que la disponibilidad futura de los pesos no esta garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto tipo Qwen2 (24 capas) + code predictor (4 capas) + decodificador de audio arktts |
| Parametros totales | 497.473.504 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX (8 bits), Q6_K ROCmFPX (6 bits, recomendada), Q4_0 ROCmFP4 STRIX (4 bits); mmproj en BF16 |
| Idiomas soportados | zh, en, ja, ko, de, fr, es, it, ru, ar, fi, hi, id, ms, nl, no, pl, pt, sv, th, tr, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp / ROCmFPX) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de TTS autoregresivo basado en tokens de audio discretos. El modelo de texto, de arquitectura similar a Qwen2 con 24 capas, lee el texto de entrada y selecciona el token de habla principal de cada trama; cada trama corresponde a 1/21,5 de segundo de audio. Un code predictor de 4 capas, incluido en el fichero mmproj, completa los 9 codigos restantes de cada trama, y el decodificador de audio del codec arktts transforma los 10 codigos por trama en audio PCM a 44,1 kHz. El muestreo sigue los ajustes de la referencia: top-k 50, top-p 0,9, temperatura 0,7 y una regla RAS contra repeticiones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la model card proporcionada. La innovacion destacable de esta publicacion no esta en el entrenamiento, sino en el empaquetado: las cuantizaciones ROCmFPX incorporan escalas por tensor que requieren el fork ROCmFPX de llama.cpp (commit 8a705e2f7 o posterior) y aprovechan kernels especificos para AMD. El autor reporta una verificacion con teacher forcing frente a la referencia en PyTorch: el coseno de los logits de texto es 0,99949 en Q6_K, 0,99987 en Q8_0 y 0,9952 en Q4_0; el decodificador de audio alcanza un coseno de 0,9999998.

## Capacidades

- Sintesis de voz multilingue en 25 idiomas y variantes, incluidos chino, ingles, japones, coreano, aleman, frances, espanol, italiano, ruso, arabe, hindi, portugues y cantonés (yue).
- Generacion de audio a 44,1 kHz con una duracion maxima de aproximadamente 47 segundos por llamada (1024 tramas).
- Control de reproducibilidad mediante semilla: la misma semilla produce el mismo audio.
- Seleccion automatica del idioma a partir del texto de entrada; no existe un parametro de cambio de idioma.
- No soporta clonacion de voz a partir de una grabacion de referencia en este runtime; el modelo habla con su propia voz.
- No dispone de tool calling, modo de razonamiento ni capacidades de vision o audio de entrada; es exclusivamente texto a voz.

## Casos de uso

- Narracion de contenidos en varios idiomas: el modelo permite generar locuciones en cualquiera de los 25 idiomas soportados escribiendo el texto en el idioma deseado, con calidad verificada por transcripcion automatica en ingles.
- Asistentes de voz en dispositivos integrados: al ejecutarse en C++ nativo sobre Vulkan o CPU, puede integrarse en placas como AMD Strix Halo o sistemas embebidos sin dependencias de Python ni PyTorch.
- Generacion de audiolibros y podcasts: con hasta 47 segundos por llamada, se pueden encadenar segmentos para producir narraciones largas de forma reproducible usando semillas fijas.
- Prototipado de interfaces conversacionales: util para equipos que necesitan un TTS ligero en pipelines de prueba con requisitos de latencia bajos y sin GPU dedicada.
- Accesibilidad y lectura de contenido: conversion de articulos o documentacion a audio en multiples idiomas para usuarios con discapacidad visual.
- Sistemas de anuncios y avisos dinamicos: generacion bajo demanda de mensajes hablados en entornos con recursos limitados, aprovechando el tamano reducido de los ficheros (0,35-0,52 GB para el modelo de texto).
- Evaluacion e investigacion en TTS: el repositorio incluye comparativas de fidelidad frente a PyTorch que sirven como referencia para estudiar el impacto de la cuantizacion en modelos de sintesis de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona unicamente metricas de fidelidad frente a la referencia en PyTorch con teacher forcing (frase de prueba en ingles, 113 tramas):

| Modelo de texto (mmproj BF16) | Coseno de logits de texto | Aciertos de token semantico | Aciertos del code predictor |
|---|---|---|---|
| F32 (mmproj F32) | 0,9999993 | 114 / 114 | 1010 / 1017 |
| BF16 | 0,999997 | 114 / 114 | 1008 / 1017 |
| Q8_0 | 0,99987 | 113 / 114 | 963 / 1017 |
| Q6_K ROCmFPX | 0,99949 | 105 / 114 | 930 / 1017 |
| Q4_0 ROCmFP4 STRIX | 0,9952 | 93 / 114 | 720 / 1017 |

El decodificador de audio alcanza un coseno de 0,9999998 frente a PyTorch. Whisper transcribe palabra por palabra la salida libre de todos los ficheros del repositorio en ingles (dos frases, varias semillas); el autor indica que otros idiomas no se han probado todavia. La velocidad solo se ha medido en una CPU con carga, y no hay cifras de rendimiento en GPU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,35-0,52 GB para el modelo de texto segun cuantizacion, mas 0,58 GB para el mmproj BF16; en total, alrededor de 1 GB de memoria para el conjunto.
- GPU recomendadas: cualquier GPU compatible con Vulkan (AMD Strix Halo y otras) o CUDA; el autor no publica cifras de rendimiento por GPU.
- Cabe holgadamente en GPU de consumo: el conjunto completo ocupa cerca de 1 GB, por lo que es viable en tarjetas con 4 GB o menos de VRAM.
- Opciones de despliegue: ROCmFPX (fork de llama.cpp) con el binario llama-tts; el runtime funciona en CPU, Vulkan y CUDA. No se mencionan integraciones con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que la velocidad se midio en una CPU con carga y que se solicitan cifras de la comunidad para GPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, la alternativa mas directa es el modelo base sin cuantizar Edge0/Audio8-TTS-Realistic-0.6b (mismos parametros, licencia Apache 2.0, ejecucion en PyTorch), frente al cual esta version ofrece un runtime C++ nativo y ficheros de menor tamano (0,35-0,52 GB) a cambio de una fidelidad ligeramente inferior en las cuantizaciones mas agresivas. No se han identificado en la informacion disponible otros modelos TTS multilingues de tamano similar con los que comparar parametros, contexto o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero la calidad de la sintesis puede degradarse en idiomas distintos del ingles, que es el unico verificado con Whisper.
- Limitacion de duracion: cada llamada genera como maximo unos 47 segundos de audio (1024 tramas), por lo que textos largos requieren segmentacion manual.
- Sin clonacion de voz: el runtime no soporta clonacion a partir de una grabacion de referencia; el modelo usa una voz fija.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el runtime ROCmFPX se basa en llama.cpp (MIT) y las cuantizaciones requieren un commit concreto del fork (8a705e2f7 o posterior).
- Disponibilidad: el autor anuncia que los ficheros del repositorio se eliminaran en una o dos semanas desde el 13 de diciembre de 2026, por lo que los pesos pueden no estar disponibles a medio plazo.
- Caveat de produccion: la fidelidad de las cuantizaciones de 4 bits cae de forma notable (93/114 aciertos semanticos frente a 114/114 en F32), por lo que en produccion se recomienda Q6_K o Q8_0.
- Idiomas no verificados: solo el ingles ha sido validado con transcripcion automatica; el resto de los 25 idiomas carece de evaluacion publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Realistic-0.6b
- Runtime ROCmFPX: https://github.com/HV3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
