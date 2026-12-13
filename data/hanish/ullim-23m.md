# Hanish/ullim-23m

## Resumen

Ullim-23m es un modelo de síntesis de voz (text-to-speech) de pequeno tamano desarrollado por el usuario Hanish, publicado en Hugging Face como un fine-tuning del modelo base kyutai/pocket-tts. Con 23.017.650 parametros totales (aproximadamente 23 millones), esta disenado especificamente para inferencia en dispositivo (on-device), incluyendo CPU, lo que lo situa en la categoria de modelos TTS ultraligeros orientados a despliegues con recursos muy limitados.

El modelo esta especializado en dos idiomas: coreano (ko) e ingles (en), y anade capacidades de clonacion de voz y streaming sobre la base de Pocket TTS de Kyutai. El entrenamiento se ha realizado sobre los datasets seastar105/emilia-yodas-ko-filtered-pocket-tts (una seleccion filtrada de Emilia YODAS en coreano) y nvidia/hifitts-2, lo que sugiere un enfasis en datos de habla coreana de alta calidad combinados con un corpus multilingue de referencia.

Su relevancia actual reside en la combinacion de un tamano minimo (repo de 0.1 GB, pesos en safetensors), soporte de clonacion de voz y streaming, y la posibilidad de ejecutarse en CPU sin GPU dedicada. Esto lo hace atractivo para aplicaciones embebidas, asistentes locales y prototipos de TTS multilingue donde el coste computacional y la latencia son criticos. El acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de kyutai/pocket-tts) |
| Parametros totales | 23.017.650 (aprox. 23 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que es un fine-tuning del modelo base kyutai/pocket-tts, un sistema TTS de Kyutai disenado para inferencia ligera en dispositivo. El modelo se distribuye en formato safetensors con un total de 23.017.650 parametros, lo que confirma una arquitectura compacta orientada a eficiencia mas que a maxima calidad de sintesis.

El entrenamiento se ha realizado sobre dos conjuntos de datos: seastar105/emilia-yodas-ko-filtered-pocket-tts, una version filtrada del corpus Emilia YODAS centrada en coreano, y nvidia/hifitts-2, un corpus TTS multilingue de alta calidad. No se especifican en la informacion proporcionada el numero de tokens, las horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones posteriores. Tampoco se detallan innovaciones tecnicas concretas mas alla de las inherentes al modelo base (streaming y clonacion de voz). El articulo asociado es arxiv:2509.06926.

## Capacidades

- Sintesis de voz (text-to-speech) en coreano e ingles.
- Clonacion de voz a partir de muestras de referencia.
- Generacion en streaming, adecuada para aplicaciones de baja latencia.
- Inferencia en dispositivo, incluida CPU, gracias a su tamano reducido.
- Modelo ligero (23 M de parametros, repo de 0.1 GB) apto para entornos con memoria limitada.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede ejecutarse en CPU dentro de dispositivos con recursos limitados (por ejemplo, Raspberry Pi o moviles) para generar respuestas habladas en coreano o ingles sin depender de la nube, gracias a sus 23 M de parametros.
- Lectura de contenido en aplicaciones moviles: integracion como motor TTS local para leer noticias, mensajes o interfaces de usuario en coreano e ingles, con streaming para reducir la latencia percibida.
- Prototipos de clonacion de voz: uso de las capacidades de voice cloning para generar voces personalizadas en demos, juegos o aplicaciones de accesibilidad, partiendo de muestras cortas de referencia.
- Sistemas de atencion al cliente con voz: generacion de respuestas habladas en tiempo real en pipelines de IVR o chatbots telefonicos, donde el streaming y la ejecucion en CPU abaratan el coste por minuto.
- Accesibilidad y lectura asistida: conversion de texto a voz para personas con discapacidad visual o dificultades de lectura, en entornos sin GPU y con requisitos de privacidad (procesamiento local).
- Localizacion de contenido multimedia: doblaje o generacion de pistas de audio en coreano e ingles para videos y tutoriales, usando clonacion de voz para mantener la identidad vocal del narrador.
- Investigacion en TTS ligero: base para experimentos academicos sobre modelos pequenos de sintesis de voz, fine-tuning multilingue y evaluacion de calidad en regimen on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; con 23 M de parametros y pesos en safetensors, el modelo ocupa del orden de decenas de MB en memoria, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no se especifican; por su tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente, aunque el modelo esta pensado para CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: la libreria indicada es pocket-tts; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Hanish/ullim-23m | 23 M | ko, en | no disponible | CC-BY-4.0 | Fine-tuning de pocket-tts, on-device, gated |
| kyutai/pocket-tts | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva ullim-23m |
| Alternativas TTS ligeras | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Cobertura limitada a dos idiomas (coreano e ingles); no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinacion y artefactos en la sintesis: como todo modelo TTS, puede producir pronunciaciones incorrectas, prosodia antinatural o ruido en entradas fuera de dominio.
- La clonacion de voz plantea riesgos de suplantacion de identidad y uso indebido; debe emplearse con consentimiento explicito y mecanismos de verificacion.
- No se documentan sesgos especificos, pero al entrenarse sobre corpus concretos (Emilia YODAS coreano filtrado e HiFiTTS-2) puede heredar sesgos de acento, genero o estilo de esos datasets.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base kyutai/pocket-tts, que pueden imponer restricciones adicionales.
- No hay informacion publica sobre benchmarks, latencia o calidad subjetiva (MOS), lo que dificulta evaluar su idoneidad en produccion sin pruebas propias.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-13), por lo que carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanish/ullim-23m
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Dataset coreano: https://huggingface.co/datasets/seastar105/emilia-yodas-ko-filtered-pocket-tts
- Dataset HiFiTTS-2: https://huggingface.co/datasets/nvidia/hifitts-2
- Articulo asociado: https://arxiv.org/abs/2509.06926
