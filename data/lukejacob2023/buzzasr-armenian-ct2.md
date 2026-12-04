# LukeJacob2023/buzzasr-armenian-ct2

## Resumen

BuzzASR Armenian — CTranslate2 (float16) es una conversion al formato CTranslate2 del modelo de reconocimiento automatico del habla BuzzASR/armenian, desarrollado por Shivam Singh, Aditya Yadavalli, Catherine Arnett y Alex Warstadt en el marco del proyecto BuzzASR, una coleccion de mas de 100 modelos monolingues de ASR. El modelo original parte de openai/whisper-large-v3 y se ha ajustado finamente para el armenio (codigo de idioma `hy`), de modo que esta version hereda esa especializacion pero en un formato optimizado para inferencia.

La conversion la firma LukeJacob2023 y no altera los pesos mas alla del cambio de formato y la cuantizacion a float16 mediante `ct2-transformers-converter`. El resultado es un repositorio de 3,1 GB pensado para usarse con faster-whisper o CTranslate2, lo que reduce el coste de despliegue frente a la version original en transformers y permite servir transcripcion en GPU con latencia baja.

Su relevancia actual reside en cubrir una lengua con poca representacion en los sistemas ASR multilingues (el armenio), ofreciendo una via practica de transcripcion para desarrolladores que necesitan integrar ASR armenio en produccion con un stack ligero y una licencia permisiva (MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), convertido a CTranslate2 |
| Parametros totales | no disponible (heredados de whisper-large-v3, ~1550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | float16 (unica variante publicada en este repo) |
| Idiomas soportados | armenio (`hy`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido con ct2-transformers-converter); compatible con faster-whisper |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder de la familia Whisper, en concreto whisper-large-v3, ajustado finamente por el equipo de BuzzASR para el armenio. La model card no detalla el volumen de datos de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo original BuzzASR/armenian y no se reproduce en esta conversion.

La innovacion tecnica de esta ficha es el cambio de formato: los pesos se han convertido a CTranslate2 con cuantizacion float16, lo que habilita la inferencia con faster-whisper y reduce el uso de memoria y el tiempo de decodificacion respecto a la ejecucion en PyTorch. No se han modificado los pesos mas alla de la conversion, por lo que las capacidades de transcripcion son las del modelo BuzzASR/armenian original.

## Capacidades

- Reconocimiento automatico del habla (ASR) en armenio, con salida de texto y marcas temporales por segmento.
- Transcripcion de audio de hasta 30 segundos por ventana, con encadenamiento de segmentos para audios mas largos mediante faster-whisper.
- Deteccion de actividad de voz y segmentacion temporal, ya que faster-whisper devuelve `start` y `end` por segmento.
- Inferencia en GPU con `compute_type="float16"` y en CPU con tipos de computo alternativos de CTranslate2.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en armenio: faster-whisper permite procesar audios largos segmento a segmento y devolver marcas temporales utiles para generar actas o subtitulos.
- Generacion de subtitulos para video en armenio: la salida con `start` y `end` por segmento se puede volcar directamente a formatos SRT o VTT en un pipeline de postproduccion.
- Atencion al cliente con voz en armenio: el modelo transcribe las llamadas para alimentar un sistema de analitica o de resumen posterior, aprovechando la licencia MIT para uso comercial.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de un catalogo de audio armenio para indexar y permitir busqueda por texto.
- Investigacion linguistica y sociolinguistica: obtencion de transcripciones de corpus orales en armenio para analisis de vocabulario, sintaxis o variacion dialectal.
- Accesibilidad: conversion de contenido hablado en armenio a texto para personas con discapacidad auditiva o para entornos con ruido donde la lectura es preferible.
- Integracion en aplicaciones moviles o de escritorio: al ser una conversion CTranslate2, puede desplegarse con faster-whisper en entornos con recursos limitados frente a la version transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo derivado de whisper-large-v3 en float16, se requiere aproximadamente 3 GB de VRAM para los pesos; el consumo real depende del tamaño de lote y de la implementacion de faster-whisper.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para float16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son adecuadas, con mayor throughput en las de gama alta.
- Cabe en GPU de consumo: si, en tarjetas de gama media con 4 GB o mas de VRAM en float16.
- Opciones de despliegue: faster-whisper (recomendado por el autor), CTranslate2 directamente, y en general cualquier stack que consuma modelos CTranslate2. No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, que no estan orientados a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BuzzASR Armenian — CTranslate2 (este) | ~1550 M (heredados de whisper-large-v3) | ventana de 30 s por segmento | armenio (`hy`) | MIT | CTranslate2 float16 |
| BuzzASR/armenian (original) | ~1550 M (heredados de whisper-large-v3) | ventana de 30 s por segmento | armenio (`hy`) | MIT | safetensors / transformers |
| openai/whisper-large-v3 | ~1550 M | ventana de 30 s por segmento | multilingue | MIT | safetensors, CTranslate2 |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento comparado entre ellos.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en armenio (`hy`); no se debe esperar un rendimiento correcto en otras lenguas.
- La model card no documenta sesgos especificos ni evaluaciones de robustez frente a acentos, ruido o habla espontanea; se desconoce su comportamiento en dominios alejados de los datos de entrenamiento.
- Riesgo de alucinacion: como todo modelo de ASR generativo, puede producir texto plausible que no corresponde al audio, especialmente en segmentos con ruido o silencio.
- La cuantizacion a float16 puede introducir diferencias menores frente a los pesos originales en precisión completa; no se han publicado metricas de esa degradacion.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia y las condiciones del modelo original BuzzASR/armenian y de whisper-large-v3, de los que deriva.
- El repositorio tiene muy pocas descargas y likes, y no se han publicado evaluaciones independientes; conviene validar el modelo en el dominio concreto antes de llevarlo a produccion.
- No se documentan requisitos de version de faster-whisper o CTranslate2; es necesario comprobar la compatibilidad del formato con la version instalada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LukeJacob2023/buzzasr-armenian-ct2
- Modelo base: https://huggingface.co/BuzzASR/armenian
- Modelo del que deriva el base: https://huggingface.co/openai/whisper-large-v3
- Paper de BuzzASR: https://arxiv.org/abs/2609.09554
