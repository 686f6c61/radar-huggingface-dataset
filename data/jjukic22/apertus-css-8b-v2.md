# JJukic22/Apertus-CSS-8B-V2

## Resumen

Apertus-CSS-8B-V2 es un adaptador LoRA multimodal desarrollado por JJukic22 para un hackathon de la aseguradora sanitaria suiza CSS. Se construye sobre el modelo fundacional Apertus 1.5 8B de Swiss AI y anade capacidades especificas de comprension de habla en aleman suizo, clasificacion de dialectos regionales, normalizacion de audio a aleman estandar y respuesta a preguntas fundamentadas en el dominio de seguros. El adaptador es compacto, de aproximadamente 53 MB, con unos 13,63 millones de parametros entrenables, y se entreno en el supercomputador Clariden del CSCS con aceleradores NVIDIA GH200.

El modelo resuelve un problema concreto: el aleman suizo carece de ortografia estandar y presenta una fuerte variacion dialectal (basel, aargau, bern, zuerich), lo que degrada los sistemas ASR convencionales y complica la atencion automatizada en dominios regulados como el sanitario. El adaptador aborda cinco tareas simultaneas mediante un SFT multi-tarea: transcripcion de audio, clasificacion de dialecto, normalizacion de audio, QA fundamentado sobre texto y generacion de respuestas conscientes del dialecto.

Es relevante ahora por su enfoque en infraestructura soberana (entrenado en Suiza sobre un modelo fundacional suizo) y por sus mejoras reportadas frente al modelo base, aunque todas las metricas proceden de un conjunto de validacion sintetico y el autor lo califica explicitamente como prototipo experimental de hackathon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Apertus 1.5 8B multimodal (transformer multimodal con encoder de audio congelado) + adaptador LoRA |
| Parametros totales | no disponible (modelo base de 8B; adaptador de ~13,63 M parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | de (aleman estandar), gsw (aleman suizo; variantes basel, aargau, bern, zuerich) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Metodo de ajuste | LoRA SFT multi-tarea (rank 32, alpha 64, dropout 0.05) |
| Modulos objetivo | q_proj, v_proj |
| Tamano del adaptador | ~53 MB |
| Precision de entrenamiento | BF16 base, FP32 parametros entrenables |
| Infraestructura | CSCS Clariden, NVIDIA GH200 |
| Framework | PyTorch, Transformers, PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo Apertus 1.5 8B Multimodal de Swiss AI, que combina un transformer de lenguaje con un encoder de audio que permanece congelado durante el ajuste. El entrenamiento utiliza LoRA multi-tarea con rango 32 y alpha 64 sobre los modulos de atencion q_proj y v_proj, con un total de 13,63 millones de parametros entrenables. La configuracion incluye 3 epocas, learning rate 5e-5, AdamW con weight decay 0.01, scheduler coseno, 36 pasos de warmup, acumulacion de gradiente de 8, clipping de 1.0 y semilla 42, sumando 720 pasos de optimizador.

El dataset de entrenamiento (Don69andrea/css-dialekt-trainingsdaten) contiene 1920 ejemplos de entrenamiento y 240 de validacion repartidos en cinco tareas: transcripcion de audio (400/50), clasificacion de dialecto (400/50), normalizacion de audio (400/50), QA fundamentado sobre texto (400/50) y traduccion de dialecto (320/40). Los datos son grabaciones sinteticas generadas con Piper y dialogos de seguros tambien sinteticos. La separacion entre splits se hizo por identificadores semanticos y hashes de audio, pero las identidades de voz sintetica se solapan entre splits, lo que puede inflar los resultados de clasificacion de dialecto. La perdida de validacion bajo de 1,187 (base) a 0,565 (epoca 3), una reduccion relativa del 52,4 %. El entrenamiento completo duro 950,25 segundos con un pico de memoria de GPU de 23,71 GiB.

## Capacidades

- Transcripcion de audio en aleman estandar y en dialectos suizos (basel, aargau, bern, zuerich).
- Clasificacion de dialecto regional a partir de audio.
- Normalizacion de audio: conversion de habla dialectal a texto en aleman estandar.
- QA fundamentado sobre texto en el dominio de seguros sanitarios.
- Generacion de respuestas conscientes del dialecto (traduccion de dialecto).
- Procesamiento multimodal (audio + texto) heredado del modelo base Apertus 1.5 8B.
- Capacidades de texto del modelo base (generacion, razonamiento, codigo) potencialmente conservadas, aunque no evaluadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a de y gsw; frances e italiano no incluidos en el entrenamiento.

## Casos de uso

- Atencion al cliente en aseguradoras sanitarias suizas: el adaptador transcribe consultas telefonicas en dialecto suizo y las normaliza a aleman estandar para alimentar un sistema de respuesta fundamentada, reduciendo la barrera dialectal en el primer contacto.
- Triaje telefonico automatizado: combinado con el modelo base, permite clasificar la variante dialectal del interlocutor y adaptar la respuesta generada al registro regional, mejorando la experiencia en cantones con fuerte identidad linguistica.
- Transcripcion de llamadas para cumplimiento normativo: la mejora de WER y CER frente al modelo base (de 172,21 % a 50,25 % en WER) hace viable generar actas y registros auditables de conversaciones en aleman suizo.
- Asistente de agentes para pymes sanitarias: un voicebot que entiende dialecto y responde en aleman estandar puede desplegarse sobre infraestructura soberana suiza, un requisito frecuente en el sector regulado.
- Enriquecimiento de bases de conocimiento: la tarea de QA fundamentado permite construir un RAG sobre documentacion de seguros y responder preguntas con citas al texto fuente.
- Investigacion en dialectologia computacional: el adaptador sirve como punto de partida para estudiar variacion regional y evaluar ASR en aleman suizo, aunque con la cautela de los datos sinteticos.
- Prototipado rapido en hackathons: su tamano de 53 MB permite iterar y desplegar adaptadores sobre el modelo base sin reentrenar el encoder de audio.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de validacion sintetico (no datos independientes de hablantes reales).

| Metrica | Base | V1 | V2 |
|---|---:|---:|---:|
| WER de transcripcion | 172,21 % | 89,83 % | 50,25 % |
| CER de transcripcion | 151,47 % | 67,56 % | 21,14 % |
| WER de normalizacion | 99,88 % | 72,17 % | 42,61 % |
| CER de normalizacion | 82,09 % | 53,92 % | 24,14 % |
| Precision de clasificacion de dialecto | 20 % | 20 % | 76 % |
| Limites de tokens alcanzados en transcripcion | 6/50 | 0/50 | 0/50 |

Clasificacion de dialecto por variedad (10 grabaciones sinteticas por clase):

| Variedad | Base | V2 |
|---|---:|---:|
| Aleman estandar | 100 % | 90 % |
| Basel | 0 % | 70 % |
| Aargau | 0 % | 60 % |
| Bern | 0 % | 100 % |
| Zuerich | 0 % | 60 % |
| Global | 20 % | 76 % |

Transcripcion por variedad en V2:

| Variedad | WER | CER |
|---|---:|---:|
| Aleman estandar | 15,53 % | 7,49 % |
| Basel | 65,22 % | 26,60 % |
| Aargau | 55,56 % | 26,76 % |
| Bern | 58,39 % | 21,93 % |
| Zuerich | 56,52 % | 23,88 % |

Latencia de generacion medida en NVIDIA GH200:

| Tarea | Latencia media |
|---|---:|
| Clasificacion de dialecto | 0,20 s |
| Normalizacion de audio | 1,81 s |
| Transcripcion de audio | 2,03 s |

Estas latencias excluyen la sobrecarga completa del pipeline de voicebot, la recuperacion y la sintesis de voz. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el entrenamiento alcanzo un pico de 23,71 GiB en GH200 con BF16. La inferencia del modelo base de 8B en BF16 requiere aproximadamente 16-18 GB de VRAM, mas el adaptador de 53 MB.
- GPU recomendadas: NVIDIA GH200 (usada en entrenamiento), A100, H100 para despliegue en produccion.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en BF16; en cuantizaciones de 8 o 4 bits podria caber en GPUs de 12-16 GB, aunque no se proporcionan datos de cuantizacion.
- Opciones de despliegue: Transformers con la revision especifica del fork de Swiss AI (`swiss-ai/transformers@3797303dda74844e3d1f8977ff5518bb91f818b4`), PEFT, accelerate y soundfile. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI para este adaptador multimodal.
- Latencia y throughput: latencias medias de 0,20 s (clasificacion), 1,81 s (normalizacion) y 2,03 s (transcripcion) en GH200, excluyendo el resto del pipeline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus-CSS-8B-V2 | 8B base + 13,63 M adaptador | no disponible | ASR y QA en aleman suizo dialectal | no disponible | Hugging Face (adaptador) |
| Apertus-v1.5-8B-SFT (base) | 8B | no disponible | Modelo fundacional multimodal suizo | no disponible | Hugging Face |
| Whisper large-v3 | ~1,55 B | 30 s de audio por ventana | ASR multilingue | MIT | Abierto |
| Otros adaptadores dialectales suizos | no disponible | no disponible | ASR dialectal | no disponible | no disponible |

La comparacion con Whisper es orientativa: Whisper es un modelo ASR dedicado y multilingue, mientras que este adaptador se apoya en un modelo multimodal de 8B con capacidades adicionales de QA y generacion. No se dispone de datos comparativos directos entre ambos en aleman suizo en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los resultados proceden de un conjunto de validacion sintetico; no hay evaluacion con hablantes reales.
- Las identidades de voz sintetica se solapan entre splits, por lo que la precision de clasificacion de dialecto (76 %) podria reflejar reconocimiento de voz mas que reconocimiento dialectal generalizable.
- Las transcripciones de referencia y los dialogos generados no han sido verificados completamente por revisores humanos.
- El adaptador solo cubre las variantes basel, aargau, bern y zuerich; no incluye Valais, Suiza Central, frances ni italiano.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Es un prototipo experimental de hackathon, sin garantias de robustez ni mantenimiento.
- El encoder de audio permanece congelado, lo que limita la adaptacion acustica profunda a nuevos dialectos o condiciones de ruido.
- El WER en dialectos (55-65 %) sigue siendo alto en terminos absolutos, aunque muy inferior al del modelo base.
- Riesgo de alucinacion en la tarea de QA fundamentado no cuantificado.
- Requiere una revision especifica del fork de Transformers de Swiss AI, lo que complica la integracion en stacks estandar.
- La variacion ortografica del aleman suizo puede influir en WER y CER; su contribucion no se ha cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JJukic22/Apertus-CSS-8B-V2
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/Don69andrea/css-dialekt-trainingsdaten
- Fork de Transformers de Swiss AI: https://github.com/swiss-ai/transformers
- Swiss AI (organizacion): https://huggingface.co/swiss-ai
