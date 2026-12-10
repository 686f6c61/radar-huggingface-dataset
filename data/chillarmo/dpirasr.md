# Chillarmo/DpirASR

## Resumen

DpirASR es un modelo de reconocimiento automatico del habla (ASR) especializado en armenio oriental, desarrollado por el usuario Chillarmo y publicado en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo Qwen/Qwen3-ASR-0.6B-hf, la variante de 0,6 mil millones de parametros de la familia Qwen3 orientada a transcripcion de audio. El modelo resultante cuenta con 782.426.112 parametros reales segun los pesos en safetensors y un repositorio de 1,6 GB.

El objetivo del modelo es cubrir la transcripcion de voz en armenio oriental (codigo de idioma `hy`), un idioma de bajos recursos en el ecosistema ASR comparado con ingles, castellano o chino. Al partir de un modelo base multilingue de Qwen, el ajuste busca adaptar las capacidades de transcripcion al dominio fonetico y lexico del armenio sin entrenar desde cero.

Es relevante ahora porque los modelos ASR de ~0,6B parametros permiten despliegue en hardware modesto y se integran facilmente en pipelines de transformers, ademas de ser compatibles con endpoints. La licencia Apache 2.0 facilita su uso comercial, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento de voz, segun modelo base) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio (hy), armenio oriental |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-ASR-0.6B-hf, la arquitectura ASR de la familia Qwen3, que combina un codificador de audio con un decodificador de lenguaje para producir transcripciones. El ajuste fino se realizo sobre este modelo base para especializarlo en armenio oriental, segun indica la etiqueta `base_model:finetune:Qwen/Qwen3-ASR-0.6B-hf`.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de horas de audio utilizadas, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias del modelo base Qwen3-ASR. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Reconocimiento automatico del habla en armenio oriental (transcripcion audio a texto).
- Modelo especializado en un unico idioma (`hy`), sin cobertura multilingue declarada.
- Compatible con la libreria transformers y con endpoints compatibles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio generativo ni modo thinking.
- Capacidad de traduccion, resumen o comprension semantica del texto transcrito: no disponible.

## Casos de uso

- Transcripcion de reuniones en armenio oriental: el modelo puede convertir grabaciones de audio en texto para actas y resumenes posteriores, aprovechando su especializacion en el idioma.
- Subtitulado automatico de contenido audiovisual armenio: integrable en pipelines que procesan audio y generan ficheros de subtitulos para plataformas de video.
- Atencion al cliente en armenio: transcripcion de llamadas o mensajes de voz para su analisis y enrutamiento en centros de soporte.
- Archivado y busqueda de material oral: conversion de entrevistas, podcasts o archivos historicos en armenio a texto indexable.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos de habla armenia.
- Investigacion linguistica: creacion de corpus textuales a partir de audio en armenio oriental para estudios foneticos y lexicos.
- Integracion en aplicaciones moviles o de escritorio: al ser un modelo de ~0,6B parametros, puede desplegarse en infraestructura modesta para dictado por voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~782M parametros, en precision FP16 requeriria aproximadamente 1,6 GB solo para pesos, mas overhead de activaciones y audio; en cuantizacion de 8 bits o 4 bits el consumo se reduce considerablemente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: probable por el tamano del modelo, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chillarmo/DpirASR | 782.426.112 | no disponible | armenio (hy) | apache-2.0 | gated |
| Qwen/Qwen3-ASR-0.6B-hf (base) | ~0,6B | no disponible | multilingue (segun modelo base) | no disponible en esta ficha | publico |
| Whisper large-v3 (referencia ASR) | ~1,55B | 30 s de audio por ventana | multilingue | MIT | publico |

La comparativa con Whisper se ofrece como referencia de categoria ASR; no se dispone de datos de rendimiento comparativo entre DpirASR y estos modelos.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Especializacion monocultural y monoidioma: solo declara armenio oriental (`hy`); su rendimiento en otros idiomas o variantes del armenio no esta documentado.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede generar texto incorrecto en audio con ruido, acentos marcados o vocabulario tecnico.
- Sesgos desconocidos: no se documenta la composicion del dataset de ajuste, por lo que no puede evaluarse el sesgo demografico, dialectal o de dominio.
- Sin datos de benchmarks: no hay evidencia publicada de WER (word error rate) ni comparaciones objetivas.
- Uso comercial: la licencia Apache 2.0 lo permite, pero deben revisarse las condiciones del acceso gated y las del modelo base Qwen.
- Madurez: con 14 descargas y 1 like en el momento de la consulta, es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chillarmo/DpirASR
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
