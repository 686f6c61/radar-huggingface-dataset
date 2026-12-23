# kabcnd/Kenzan-Nemotron-3.5-Transcribe-30B-A4B-PinGrid3-GGUF

## Resumen

Kenzan-Nemotron-3.5-Transcribe-30B-A4B-PinGrid3-GGUF es una cuantizacion GGUF de terceros del modelo NVIDIA Nemotron-3.5-Transcribe-30B-A4B, orientada a reconocimiento automatico del habla (ASR) y diarizacion de hablantes. El autor de la cuantizacion es el usuario kabcnd, y el modelo base procede de nvidia. La ficha del Hub declara 783.857.231 parametros en los metadatos de pesos, un tamano de repositorio de 11,8 GB y una arquitectura de tipo nemotron-h-moe con cuantizacion ternaria (ptq1_0) y transformada de Hadamard.

El interes practico de esta variante es que empaqueta un modelo ASR de gran tamano en un formato GGUF pensado para Apple Silicon y Metal, con el objetivo declarado de ejecutarse en un Mac mini de 16 GB de memoria unificada. Esto la convierte en una opcion relevante para transcripcion local y privada en hardware de consumo, sin depender de GPUs de datacenter.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es mitnc-1.0 y el modelo soporta, segun las etiquetas, contenido multilingue con enfasis en ingles y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron-h-moe (transformer con mezcla de expertos, segun etiquetas del Hub) |
| Parametros totales | 783.857.231 (metadatos de pesos del Hub); el nombre del modelo indica 30B-A4B, dato no verificado en la informacion proporcionada |
| Parametros activos | no disponible (el nombre sugiere A4B, es decir, unos 4B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternaria (ptq1_0) con transformada de Hadamard; GGUF |
| Idiomas soportados | multilingue, ingles (en), ruso (ru) |
| Licencia | mitnc-1.0 (etiqueta license:other en el Hub) |
| Formato de pesos | GGUF |
| Tarea / pipeline | automatic-speech-recognition (ASR, speech-to-text, diarizacion) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B |
| Tamano del repositorio | 11,8 GB |
| Descargas | 1869 |
| Likes | 0 |
| Fecha de creacion | 2026-11-16 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es NVIDIA Nemotron-3.5-Transcribe-30B-A4B, un modelo de la familia Nemotron orientado a transcripcion de voz. Las etiquetas del Hub lo clasifican como nemotron-h-moe, lo que apunta a una arquitectura de mezcla de expertos (MoE) de la familia Nemotron H. El nombre 30B-A4B sugiere aproximadamente 30.000 millones de parametros totales con unos 4.000 millones activos por token, aunque este dato no aparece confirmado en los metadatos proporcionados.

La variante publicada por kabcnd aplica una cuantizacion posterior al entrenamiento de tipo ternario (ptq1_0) combinada con una transformada de Hadamard, una tecnica habitual para reducir el impacto de valores atipicos en cuantizaciones de muy baja precision. El resultado se empaqueta en GGUF con soporte declarado para Apple Silicon y Metal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla de las implicitas en la arquitectura MoE y en el esquema de cuantizacion.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en modo pipeline automatic-speech-recognition.
- Diarizacion de hablantes, segun las etiquetas del Hub.
- Soporte multilingue con enfasis declarado en ingles y ruso.
- Ejecucion local en Apple Silicon mediante Metal, con objetivo de encajar en 16 GB de memoria unificada.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada distinto de voz, ni modos de razonamiento especiales.

## Casos de uso

- Transcripcion local de reuniones en un Mac mini de 16 GB: el modelo, en formato GGUF con cuantizacion ternaria, esta disenado para ejecutarse en Apple Silicon con Metal, lo que permite transcribir audio sin enviar datos a servicios en la nube.
- Generacion de actas con identificacion de hablantes: la capacidad de diarizacion permite separar intervenciones en grabaciones multi-participante y asociar cada fragmento de texto a su hablante.
- Subtitulado y transcripcion de contenido en ingles y ruso: el soporte multilingue declarado (en, ru) lo hace adecuado para flujos de subtitulado en esos idiomas.
- Procesamiento por lotes de archivos de audio en estaciones de trabajo: el formato GGUF permite integrarlo en herramientas de inferencia local para transcribir carpetas completas de grabaciones de forma desatendida.
- Prototipado de asistentes de voz con privacidad por diseno: al ejecutarse en hardware de consumo, encaja en escenarios donde la normativa exige que el audio no salga del dispositivo.
- Evaluacion comparativa de cuantizaciones ternarias: el repositorio sirve como referencia para medir la degradacion de calidad de un modelo ASR MoE al pasar a ptq1_0 con Hadamard frente al modelo base en precision completa.
- Investigacion en ASR multilingue: util para experimentar con modelos Nemotron de transcripcion en entornos con recursos limitados de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 11,8 GB, por lo que la inferencia requiere al menos esa cantidad de memoria mas el overhead del runtime; el autor orienta el modelo a un Mac mini de 16 GB de memoria unificada.
- GPU recomendadas: no se especifican GPU de datacenter (A100, H100) en la informacion proporcionada; el soporte declarado se centra en Apple Silicon con Metal.
- Cabe en GPU de consumo: si, segun las etiquetas, en equipos Apple Silicon con 16 GB de memoria unificada; no hay datos sobre GPUs NVIDIA de consumo.
- Opciones de despliegue: formato GGUF, compatible con runtimes de inferencia GGUF (llama.cpp, Ollama y similares); no se confirma soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Nemotron-3.5-Transcribe-30B-A4B-PinGrid3-GGUF | 783.857.231 (metadatos); nombre indica 30B-A4B | no disponible | ASR y diarizacion | mitnc-1.0 | Gated en Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (modelo base) | no disponible | no disponible | ASR y diarizacion | no disponible | Hugging Face (referenciado como base) |
| Otras variantes GGUF de modelos ASR | no disponible | no disponible | ASR | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Cuantizacion ternaria: la precision ptq1_0 con Hadamard puede introducir degradacion en la calidad de transcripcion frente al modelo base; no hay benchmarks publicados que cuantifiquen esa perdida.
- Cobertura idiomatica limitada: solo se declaran multilingue, ingles y ruso; el rendimiento en castellano no esta documentado.
- Parametros inconsistentes: los metadatos del Hub indican 783.857.231 parametros mientras el nombre del modelo sugiere 30B-A4B; conviene verificar el modelo base antes de planificar despliegues.
- Licencia mitnc-1.0: es una licencia no estandar; deben revisarse sus terminos antes de uso comercial.
- Sin likes ni evaluaciones de la comunidad (0 likes), lo que reduce la evidencia externa sobre su calidad.
- Riesgo de alucinacion en transcripcion: como todo modelo ASR generativo, puede producir texto plausible no presente en el audio, especialmente con ruido o audio de baja calidad; no hay datos publicados sobre tasas de error.
- No se dispone de informacion sobre sesgos conocidos, limites de longitud de audio ni requisitos de formato de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Nemotron-3.5-Transcribe-30B-A4B-PinGrid3-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
