# hojreh/Quds-v4-xl-unified

## Resumen

Quds v4 xl unified es un modelo de reconocimiento automatico del habla (ASR) para persian (farsi) desarrollado por el usuario hojreh, orientado de forma especifica al dominio de estudios islamicos: recitacion del Coran, tafsir y fiqh (jurisprudencia). El modelo se presenta como la version "pro" de Quds v4, con mejoras declaradas en precision, robustez frente al ruido y la capacidad de operar en modo offline y en streaming dentro de un mismo modelo unificado.

La arquitectura declarada en las etiquetas es FastConformer hibrido con decodificador RNNT, un esquema habitual en modelos ASR de alta eficiencia que combina un encoder convolucional-auto-atentivo con decodificacion transductora. El modelo esta etiquetado para el idioma persian (`fa`) y su pipeline es `automatic-speech-recognition`. Su relevancia actual radica en cubrir un nicho poco atendido por los modelos ASR multilingues genericos: vocabulario tecnico y religioso persian con transcripcion precisa y marcas de tiempo.

La informacion publica disponible es limitada: no se especifican parametros, longitud de contexto de audio, formatos de pesos ni licencia, y el acceso al modelo parece gestionarse mediante solicitud por correo electronico a traves de la seccion Community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrido con decodificador RNNT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persian (fa) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo se etiqueta como FastConformer hibrido con RNNT. FastConformer es una variante del encoder Conformer que reduce el coste computacional mediante subsampling agresivo de la secuencia de entrada, lo que permite procesar audio de mayor duracion con menor huella de memoria. El termino "hibrido" en este contexto suele indicar que el modelo combina decodificacion CTC y RNNT (Transducer), lo que permite elegir entre una decodificacion rapida y sin dependencias (CTC) o una decodificacion con mayor precision (RNNT).

La model card menciona que la version unificada soporta inferencia offline y en streaming en un unico modelo, y que incluye soporte de marcas de tiempo (tag `timestamp`). No se han publicado datos sobre el numero de tokens de audio utilizados en el entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste supervisado o tecnicas de aumento de datos para robustez frente al ruido.

## Capacidades

- Reconocimiento automatico del habla en persian (farsi), con transcripcion de audio a texto.
- Generacion de marcas de tiempo (timestamps) alineadas con el texto transcrito.
- Inferencia en modo offline y en modo streaming dentro del mismo modelo.
- Robustez frente a ruido declarada por el autor, orientada a transcripcion en entornos ruidosos.
- Cobertura de vocabulario especializado en estudios islamicos: Coran, tafsir y fiqh.
- Salida de metricas de evaluacion orientadas a ASR: WER, SW-WER y CER.
- No se declara soporte de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de recitacion del Coran: el modelo puede convertir grabaciones de recitacion en texto con marcas de tiempo, lo que facilita la alineacion con el texto coranico y la busqueda por versiculos.
- Indexacion y busqueda de sermones y clases religiosas: con timestamps y transcripcion en persian, se puede construir un indice buscable de audio de tafsir y fiqh para consulta posterior.
- Subtitulado automatico de contenido religioso en persian: la generacion de timestamps permite producir subtitulos sincronizados para videos de charlas o clases.
- Asistencia a estudiantes de ciencias islamicas: transcripcion de lecciones orales para generar apuntes y material de estudio en persian.
- Transcripcion en entornos ruidosos: la robustez frente al ruido declarada lo hace adecuado para grabaciones de campo, mezquitas o aulas con acustica deficiente.
- Procesamiento en streaming de audio en directo: la modalidad streaming permite transcripcion casi en tiempo real de retransmisiones o eventos.
- Pipelines de archivado documental: conversion masiva de archivos de audio historicos en persian a texto estructurado con marcas temporales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el dataset `hojreh/hawza-asr-eval-v2` (no verificados):

| Metrica | Valor |
|---|---|
| Test WER | 0.120 (12%) |
| Test SW-WER | 0.095 (9.5%) |
| Test CER | 0.063 (6.3%) |

El SW-WER (según el paper arXiv:2505.21230) es una metrica de tasa de error por palabra orientada a segmentacion o ventanas, y el CER es la tasa de error por caracter, relevante en persian por la escritura cursiva y las variantes ortograficas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni formatos de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se especifican; el modelo se distribuye mediante solicitud en la seccion Community, por lo que no consta disponibilidad en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni licencia de este modelo, por lo que la comparativa cuantitativa no es posible. Como referencia cualitativa de la categoria ASR persian:

| Modelo | Enfoque | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quds v4 xl unified | FastConformer hibrido RNNT, dominio islamico | fa | no disponible | solicitud via Community |
| Whisper (OpenAI) | Encoder-decoder transformer | multilingue (incluye fa) | MIT | abierta |
| Modelos ASR persian de terceros | variable | fa | variable | variable |

## Limitaciones y advertencias

- No se publica licencia, lo que impide determinar si el uso comercial esta permitido; es un bloqueo critico para produccion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El modelo esta especializado en un dominio concreto (estudios islamicos) y su rendimiento fuera de ese dominio no esta documentado.
- Solo se declara soporte para persian; no hay evidencia de cobertura multilingue.
- No se especifican parametros, contexto de audio maximo ni formatos de pesos, lo que dificulta la planificacion de despliegue.
- El acceso parece requerido mediante solicitud por correo, lo que anade una dependencia operativa externa.
- Riesgo de alucinacion en transcripcion de audio ruidoso o con vocabulario fuera del dominio de entrenamiento; no hay datos de evaluacion en condiciones adversas mas alla de la afirmacion del autor.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hojreh/Quds-v4-xl-unified
- Version base Quds v4 (ONNX): https://huggingface.co/hojreh/Quds-v4-onnx
- Dataset de evaluacion: https://huggingface.co/datasets/hojreh/hawza-asr-eval-v2
- Discusiones / solicitud de acceso: https://huggingface.co/hojreh/Quds-v4-pro/discussions
- Paper SW-WER: https://arxiv.org/abs/2505.21230
