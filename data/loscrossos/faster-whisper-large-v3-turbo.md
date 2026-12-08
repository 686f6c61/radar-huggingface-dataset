# loscrossos/faster-whisper-large-v3-turbo

## Resumen

`loscrossos/faster-whisper-large-v3-turbo` es una conversion al formato CTranslate2 del modelo de reconocimiento automatico del habla (ASR) `openai/whisper-large-v3-turbo`. No se trata de un modelo entrenado desde cero, sino de un artefacto derivado: el autor (loscrossos) ha aplicado la herramienta `ct2-transformers-converter` sobre los pesos originales de OpenAI para producir un paquete compatible con CTranslate2 y con el runtime faster-whisper, lo que permite inferencia mas rapida y con menor consumo de memoria que la implementacion original en PyTorch.

El modelo subyacente, Whisper large-v3-turbo, es una variante optimizada de Whisper large-v3 en la que se ha reducido el numero de capas del decoder de 32 a 4, manteniendo el encoder intacto. Esto rebaja drasticamente el coste computacional de la decodificacion (que es la fase dominante en transcripcion) a cambio de una perdida minima de precision en la mayoria de idiomas. El resultado es un modelo de transcripcion y traduccion de voz con una ventana de audio de 30 segundos por segmento, entrenado sobre cientos de miles de horas de audio multilingue.

La relevancia de esta ficha concreta es practica: el repo ocupa 1,6 GB (pesos en FP16), tiene licencia MIT y esta pensado para desplegarse en produccion con faster-whisper. Es util para quien necesite transcripcion multilingue de bajo coste en CPU o GPU consumer sin pasar por la conversion manual. Cabe senalar que el repo tiene 0 descargas y 0 likes en el momento de la consulta, y que su fecha de creacion indicada (2026-12-08) resulta anomala; conviene verificar la procedencia antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), convertido a CTranslate2 |
| Parametros totales | 809 M (variante turbo: encoder large-v3 con decoder reducido a 4 capas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento; 448 tokens de posicion en el decoder |
| Tipos de cuantizacion | float16 en el repo; CTranslate2 permite int8, int8_float16, int8_bfloat16, float32 en carga via `compute_type` |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Whisper soporta ~99 idiomas) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, `tokenizer.json`, `preprocessor_config.json`, `vocabulary.json`) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper: un encoder Transformer que procesa espectrogramas mel logaritmicos de 80 canales sobre ventanas de 30 segundos, y un decoder autorregresivo que genera tokens de texto con marcas de tiempo. La variante turbo reduce el decoder de 32 a 4 capas, lo que disminuye el numero de parametros de aproximadamente 1,55 G (large-v3) a unos 809 M y acelera la inferencia de forma notable, especialmente en GPU. La conversion a CTranslate2 no modifica la arquitectura, solo el formato de pesos y el grafo de ejecucion, habilitando kernels optimizados, cuantizacion en carga y ejecucion en CPU con int8.

Los datos de entrenamiento corresponden al modelo original de OpenAI: el modelo card de origen indica que Whisper large-v3-turbo se entreno con el mismo corpus que large-v3 (del orden de 5 millones de horas de audio debilmente supervisado, con aproximadamente 1 millon de horas etiquetadas en idiomas adicionales). No se documento RLHF ni DPO; el ajuste final es supervisado sobre transcripciones. La model card de esta conversion no aporta informacion adicional sobre el dataset ni sobre el proceso de entrenamiento.

## Capacidades

- Transcripcion de voz a texto multilingue (el modelo base soporta decenas de idiomas; el listado exacto no esta disponible en la informacion proporcionada).
- Traduccion de voz a texto al ingles desde otros idiomas (tarea `translate` de Whisper).
- Deteccion automatica de idioma y de actividad de voz.
- Generacion de marcas de tiempo a nivel de segmento y de palabra (esta ultima via faster-whisper).
- Diarizacion no nativa; requiere pipeline externo (por ejemplo, pyannote).
- No soporta tool calling ni function calling: es un modelo ASR, no un LLM de proposito general.
- No soporta agentes ni razonamiento multi-paso.
- No procesa vision ni audio mas alla de la ventana de 30 s por segmento (faster-whisper gestiona el troceado de audios largos).
- Ejecutable en CPU con cuantizacion int8 y en GPU con float16.

## Casos de uso

- Transcripcion de reuniones y actas: faster-whisper trocea audios largos en segmentos de 30 s y este modelo, al tener un decoder de solo 4 capas, mantiene latencias bajas en grabaciones de una o varias horas incluso en CPU.
- Subtitulado automatico de video: la generacion de marcas de tiempo por segmento y palabra permite producir ficheros SRT/VTT con alineacion razonable, integrable en pipelines de postproduccion.
- Atencion al cliente con analitica de llamadas: transcripcion por lotes de grabaciones telefonicas para extraer texto y alimentar clasificadores o resumenes posteriores; el bajo coste por hora de audio lo hace viable a escala.
- Busqueda y indexacion de contenido hablado: conversion de podcasts, webinars y archivos de audio a texto para motores de busqueda o RAG, aprovechando la licencia MIT para uso comercial sin restricciones.
- Traduccion de contenido hablado al ingles: la tarea `translate` permite generar subtitulos en ingles a partir de audio en otros idiomas sin pipeline separado de traduccion.
- Asistentes de voz en dispositivos con recursos limitados: la cuantizacion int8 de CTranslate2 permite ejecutar el modelo en CPU de portatiles o en mini-PC, sin GPU dedicada.
- Investigacion en ASR: punto de partida reproducible para fine-tuning o para comparativas de latencia frente a Whisper large-v3 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas de WER ni comparativas; para cifras del modelo base conviene consultar la model card de `openai/whisper-large-v3-turbo` y el paper de Whisper.

## Requisitos de hardware

- VRAM estimada en float16: en torno a 1,6-2 GB para los pesos, mas overhead de activaciones y cache; en la practica cabe en GPUs con 4 GB o mas.
- En int8 (CPU o GPU): aproximadamente 0,8-1 GB de memoria, apto para equipos con 4 GB de RAM.
- GPU recomendadas: cualquier GPU con soporte CUDA desde GTX 1660 en adelante; RTX 3060/4060 y superiores ofrecen buena relacion coste/velocidad; A100/H100 solo tienen sentido para despliegues de alto throughput por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (RTX 20/30/40, Apple Silicon via CPU/Metal con limitaciones).
- Opciones de despliegue: faster-whisper (runtime principal), CTranslate2 directamente, WhisperX, contenedores tipo wyoming-faster-whisper, integraciones en Home Assistant y servidores HTTP propios.
- Latencia y throughput: no disponibles en la informacion proporcionada; como referencia cualitativa, la variante turbo es varias veces mas rapida que large-v3 en decodificacion por su decoder reducido, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| loscrossos/faster-whisper-large-v3-turbo (esta ficha) | ~809 M | 30 s/segmento | MIT | CTranslate2 FP16 | Conversion no oficial, 0 descargas |
| openai/whisper-large-v3-turbo | ~809 M | 30 s/segmento | MIT | safetensors (PyTorch) | Modelo original de OpenAI |
| openai/whisper-large-v3 | ~1,55 G | 30 s/segmento | MIT | safetensors (PyTorch) | Mayor precision, mayor coste |
| Systran/faster-whisper-large-v3 | ~1,55 G | 30 s/segmento | MIT | CTranslate2 | Conversion de referencia mantenida por Systran |

No se dispone de datos de rendimiento comparativo (WER, latencia) en la informacion proporcionada para cuantificar las diferencias entre estas variantes.

## Limitaciones y advertencias

- Repo no oficial: es una conversion de un tercero, no publicada por OpenAI ni por Systran; conviene verificar la integridad de los pesos antes de usarla en produccion.
- Cero descargas y cero likes, y fecha de creacion anomala (2026-12-08): indicios de que el repo puede no estar validado por la comunidad.
- Riesgo de alucinacion: Whisper tiende a inventar texto en silencios, musica o audio con ruido; conviene activar `vad_filter` en faster-whisper.
- La variante turbo pierde algo de precision frente a large-v3 en idiomas de bajos recursos y en audio con acentos marcados; el modelo base no garantiza calidad uniforme en los ~99 idiomas que declara.
- Ventana fija de 30 s por segmento: audios mas largos requieren troceado gestionado por el runtime.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor de la conversion no ofrece garantias.
- Sin soporte de tool calling ni de tareas de razonamiento: no debe emplearse como LLM generico.
- La model card no documenta el listado de idiomas ni metricas de calidad; cualquier decision de produccion deberia acompanarse de una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loscrossos/faster-whisper-large-v3-turbo
- Modelo original: https://huggingface.co/openai/whisper-large-v3-turbo
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper (Systran): https://github.com/systran/faster-whisper
- Fork de Mobius Labs de faster-whisper: https://github.com/mobiusml/faster-whisper
- Documentacion de cuantizacion de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
