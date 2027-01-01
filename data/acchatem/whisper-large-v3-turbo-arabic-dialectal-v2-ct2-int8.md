# AccHatem/whisper-large-v3-turbo-arabic-dialectal-v2-ct2-int8

## Resumen

`whisper-large-v3-turbo-arabic-dialectal-v2-ct2-int8` es una version cuantizada a INT8 y convertida a CTranslate2 del modelo de reconocimiento automatico del habla `oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2`, que a su vez deriva de `openai/whisper-large-v3-turbo` con ajuste fino orientado a dialectos del arabe. Lo publica el usuario AccHatem en Hugging Face y su proposito es ofrecer una variante ligera (0,8 GB de repositorio) directamente consumible por faster-whisper.

El modelo resuelve transcripcion de audio en arabe, incluyendo variantes dialectales, con el coste computacional reducido que aporta la cuantizacion INT8 en el runtime CTranslate2. Es relevante porque Whisper large-v3-turbo reduce los decodificadores respecto a large-v3 (32 capas de decodificador frente a 32 en el original, pero con solo 4 capas en turbo segun la arquitectura publica de OpenAI) y, combinado con INT8, permite inferencia en CPU o en GPU de gama media sin renunciar a un encoder grande.

No se aporta informacion sobre el proceso de ajuste fino dialectal, el numero de parametros exacto tras la conversion ni metricas de error (WER/CER) en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder con encoder de audio y decoder autoregresivo), convertida a CTranslate2 |
| Parametros totales | no disponible (hereda el tamano de whisper-large-v3-turbo; no se indica cifra exacta en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper de 30 s por segmento; no confirmado en la ficha) |
| Tipos de cuantizacion | INT8 (pesos cuantizados a entero de 8 bits) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (model.bin) para faster-whisper; tokenizer de `openai/whisper-large-v3-turbo` |

## Arquitectura y entrenamiento

La arquitectura base es Whisper large-v3-turbo de OpenAI: un encoder que procesa espectrogramas Mel de audio y un decoder transformer que genera tokens de texto, con soporte multilingue y tareas de transcripcion y traduccion en el modelo original. Sobre esa base, el modelo `oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2` aplica un ajuste fino orientado a dialectos del arabe, aunque la informacion disponible no detalla el dataset, el numero de pasos ni si se empleo RLHF/DPO u otro metodo de alineacion.

La contribucion de esta ficha concreta es puramente de despliegue: los pesos del modelo dialectal se convierten a CTranslate2 y se cuantizan a INT8, y se sustituyen los ficheros del tokenizer por los de `openai/whisper-large-v3-turbo`. No hay entrenamiento adicional en este paso, segun la model card. No se documentan innovaciones como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Reconocimiento automatico del habla en arabe, con enfasis en variantes dialectales segun el ajuste fino del modelo base.
- Transcripcion de audio a texto (pipeline `automatic-speech-recognition`).
- Ejecucion mediante faster-whisper sobre runtime CTranslate2, con pesos INT8 para menor huella de memoria.
- Compatible con el ecosistema de Whisper (decodificacion por segmentos de audio).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponibles (es un modelo ASR, no un LLM generativo de proposito general).
- Capacidades multilingues: limitadas al arabe segun la etiqueta `language: ar`; no se declaran otros idiomas.
- Vision, audio-audio u otras modalidades mas alla del ASR: no disponibles.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en arabe: el modelo convierte grabaciones de audio en texto para analitica de calidad y deteccion de incidencias, aprovechando el ajuste a dialectos y la ejecucion economica en INT8.
- Subtitulado y transcripcion de contenido audiovisual arabe: generation de subtitulos para videos, podcasts o medios regionales, con faster-whisper gestionando segmentacion y marcas de tiempo.
- Sistemas de dictado y notas por voz para usuarios araboparlantes: integracion en aplicaciones de escritorio o movil que envian audio al endpoint de inferencia y reciben texto.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de archivos historicos para construir indices de texto buscable en plataformas de medios o archivos judiciales y administrativos.
- Generacion de actas y resumenes de reuniones: transcripcion previa del audio que alimenta un LLM posterior para extraer acciones y resumenes; el modelo INT8 reduce el coste por hora de audio.
- Investigacion linguistica y estudios de dialectologia: procesamiento de corpus orales arabes para analisis de variantes dialectales, con despliegue en CPU o GPU de gama media.
- Pipelines de accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos con recursos limitados, gracias a la reduccion de memoria del formato CTranslate2 INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la ficha; el repositorio ocupa 0,8 GB en disco con pesos INT8, por lo que la inferencia en GPU requiere del orden de 1-2 GB de VRAM mas el overhead de activaciones y buffers de audio.
- GPU recomendadas: no se especifican; por tamano y cuantizacion, cualquier GPU con 2-4 GB de VRAM es candidata, incluidas consumer como GTX 1650 o RTX 3060, ademas de A100/H100 para despliegues de alto rendimiento.
- Cabe en consumer GPU: si, previsiblemente en GPUs de gama media con 2 GB o mas de VRAM; no se da confirmacion numerica en la ficha.
- Opciones de despliegue: faster-whisper (runtime CTranslate2) es el soporte declarado; tambien puede emplearse la libreria CTranslate2 directamente. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AccHatem/whisper-large-v3-turbo-arabic-dialectal-v2-ct2-int8 | no disponible | 30 s por segmento (estandar Whisper, no confirmado) | Apache 2.0 | CTranslate2 INT8 | Dialectos arabes, cuantizado |
| oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2 | no disponible | 30 s por segmento (estandar Whisper, no confirmado) | no disponible en la informacion | safetensors/transformers (presumible) | Modelo base sin cuantizar |
| openai/whisper-large-v3-turbo | no disponible (arquitectura turbo) | 30 s por segmento (estandar Whisper) | Apache 2.0 | safetensors/transformers | Multilingue general, sin especializacion dialectal |
| openai/whisper-large-v3 | no disponible | 30 s por segmento | Apache 2.0 | safetensors/transformers | Multilingue, mayor coste que turbo |

## Limitaciones y advertencias

- Sesgos conocidos: los derivados de Whisper y del dataset de ajuste fino dialectal; la informacion disponible no detalla la composicion del corpus ni su cobertura dialectal.
- Riesgo de alucinacion: Whisper puede generar texto en silencios o segmentos ambiguos; con cuantizacion INT8 puede aumentar ligeramente el error respecto al modelo en precision completa, aunque no hay datos en la ficha.
- Limitaciones de contexto o idioma: etiquetado solo para arabe (`ar`); no se garantiza rendimiento en otros idiomas ni en variantes dialectales no representadas en el ajuste fino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las condiciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: no hay benchmarks publicados ni validacion reproducible; el tokenizer pertenece a `openai/whisper-large-v3-turbo`, por lo que la compatibilidad con el modelo dialectal debe verificarse en pruebas propias; el modelo no ha sido entrenado ni evaluado en este paso de conversion.
- No se proporcionan datos sobre latencia, throughput ni consumo de memoria medidos.

## Enlaces

- Hugging Face: https://huggingface.co/AccHatem/whisper-large-v3-turbo-arabic-dialectal-v2-ct2-int8
- Modelo base: https://huggingface.co/oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
