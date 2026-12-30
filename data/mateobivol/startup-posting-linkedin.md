# mateobivol/startup-posting-linkedin

## Resumen

Startup Posting LLM — Linkedin (`mateobivol/startup-posting-linkedin`) es un adaptador LoRA publicado en Hugging Face por el usuario `mateobivol`, entrenado mediante QLoRA de 4 bits con la libreria Unsloth sobre el modelo base `unsloth/Mistral-Small-3.2-24B-Instruct-2506-unsloth-bnb-4bit`. Su proposito es generar publicaciones de LinkedIn con estilo de fundador o empleado de startup, a partir de un corpus curado de posts virales.

El adaptador se distribuye como repositorio PEFT de aproximadamente 0.4 GB, con pesos en safetensors, y no incluye los pesos completos del modelo base. Esta disenado para convivir con adaptadores hermanos (`startup-posting-instagram` y `startup-posting-twitter`) sobre el mismo modelo base compartido, lo que permite cambiar de plataforma en caliente sin recargar el modelo.

Su relevancia es limitada y experimental: se trata de un ajuste muy pequeno (388 ejemplos de entrenamiento y 70 de validacion), con cero descargas y cero likes en el momento de la consulta, y sin resultados de benchmarks publicados. Es util como ejemplo reproducible de un pipeline QLoRA de bajo coste para generacion de texto de marketing, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer Mistral Small de tipo decoder-only; el adaptador usa rango r=16 y alpha=32 |
| Parametros totales | No disponible para el adaptador; el modelo base es Mistral Small 3.2 de 24 mil millones de parametros (dato derivado del nombre del modelo base) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento en QLoRA de 4 bits (bitsandbytes); el adaptador en si se publica en safetensors sin cuantizar. No se documentan otros formatos |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio PEFT, ~0.4 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre Mistral Small 3.2 24B Instruct (version 2506), cargado en cuantizacion de 4 bits mediante Unsloth. El entrenamiento se realizo con QLoRA: rango r=16, alpha=32, tasa de aprendizaje 0.0001, 2 epocas, NEFTune con valor 5.0 y enmascaramiento de perdida solo sobre la respuesta (response-only loss masking), de forma que el modelo aprende a generar la publicacion pero no a reproducir la instruccion.

El conjunto de datos consta de 388 ejemplos de entrenamiento y 70 de validacion, descritos por el autor como publicaciones virales curadas de fundadores y empleados de startups, con "0 AI-slop hits". Las metricas reportadas son `train_loss=1.6164` y `eval_loss=1.7671`, con un pico de VRAM de 58.28 GB durante el entrenamiento en una NVIDIA A100-SXM4-80GB. No se detalla la composicion del dataset, el numero de tokens vistos ni si se aplico RLHF o DPO; el ajuste es exclusivamente supervisado (SFT).

## Capacidades

- Generacion de texto orientada a publicaciones de LinkedIn con tono de startup (fundador, empleado, anuncio de producto, reflexion de crecimiento).
- Escritura creativa y de marketing, segun las etiquetas del repositorio (`creative-writing`, `startup-marketing`, `linkedin`).
- Cambio en caliente entre adaptadores por plataforma: el autor indica compatibilidad de hot-swap con los adaptadores hermanos de Instagram y Twitter sobre el mismo modelo base.
- Capacidades heredadas del modelo base Mistral Small 3.2 24B Instruct (razonamiento, codigo, multilingue, tool calling): no verificadas ni documentadas por el autor en esta ficha; deben considerarse no garantizadas tras el ajuste.
- No se documentan modo de pensamiento, vision, audio ni soporte explicito de function calling en el adaptador.

## Casos de uso

- Generacion de borradores de publicaciones de LinkedIn para fundadores: el adaptador recibe un tema o un hito (por ejemplo, una ronda de financiacion) y produce un texto con el estilo aprendido del corpus de posts virales.
- Calendario editorial de una startup: generacion por lotes de variantes de un mismo anuncio para pruebas A/B de encabezados y ganchos, con el modelo base cargado una sola vez y el adaptador LoRA aplicado por peticion.
- Comunicacion de contrataciones: redaccion de posts de "estamos contratando" a partir de una descripcion de puesto, manteniendo el registro de marca del fundador.
- Difusion de releases de producto: conversion de notas de version tecnicas en publicaciones divulgativas para la audiencia de LinkedIn del equipo.
- Aprendizaje interno de tono de marca: uso como referencia o comparacion frente a textos escritos por el equipo, para definir guias de estilo de la compania.
- Experimentacion academica o de prototipado: ejemplo reproducible de pipeline QLoRA con Unsloth y PEFT para evaluar el coste y las metricas de un ajuste de dominio muy acotado (menos de 400 ejemplos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas por el autor son de entrenamiento:

| Metrica | Valor |
|---|---|
| train_loss | 1.6164 |
| eval_loss | 1.7671 |
| Pico de VRAM en entrenamiento | 58.28 GB (NVIDIA A100-SXM4-80GB) |
| Ejemplos de entrenamiento / validacion | 388 / 70 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia derivada, el modelo base tiene 24 mil millones de parametros; en cuantizacion de 4 bits requiere del orden de 13-16 GB de VRAM para los pesos, mas la cache KV, cifra no confirmada por el autor.
- GPU de datacenter: el entrenamiento se ejecuto en una NVIDIA A100-SXM4-80GB con un pico de 58.28 GB de VRAM.
- GPU de consumo: no disponible; no se documenta si el adaptador se ha probado en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: PEFT sobre el modelo base con Transformers y bitsandbytes (4 bits) es el flujo documentado implicitamente por la libreria `peft`; vLLM con adaptadores LoRA, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.
- Almacenamiento: el adaptador ocupa aproximadamente 0.4 GB en safetensors; el modelo base debe descargarse aparte.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la busqueda proporcionada. Como referencia interna del propio autor, existen dos adaptadores hermanos sobre el mismo modelo base:

| Modelo | Modelo base | Metodo | Licencia |
|---|---|---|---|
| mateobivol/startup-posting-linkedin | Mistral-Small-3.2-24B-Instruct-2506 (unsloth, 4 bits) | LoRA / QLoRA 4 bits, r=16 | apache-2.0 |
| mateobivol/startup-posting-instagram | Mistral-Small-3.2-24B-Instruct-2506 (unsloth, 4 bits) | LoRA / QLoRA 4 bits | no disponible |
| mateobivol/startup-posting-twitter | Mistral-Small-3.2-24B-Instruct-2506 (unsloth, 4 bits) | LoRA / QLoRA 4 bits | no disponible |

No se dispone de datos de parametros, contexto ni rendimiento para estos adaptadores hermanos mas alla de la mencion del autor.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy reducido (388 ejemplos): alto riesgo de sobreajuste al estilo del corpus y baja generalizacion a temas o formatos no vistos; el `eval_loss` (1.7671) es superior al `train_loss` (1.6164).
- No hay resultados de benchmarks ni evaluaciones humanas publicadas; el rendimiento real en generacion de posts no esta verificado.
- Riesgo de alucinacion de metricas de negocio, cifras de facturacion o hitos de producto en el texto generado: el modelo no tiene acceso a datos verificados de la empresa y debe revisarse cualquier publicacion antes de difundirla.
- Sesgo heredado del modelo base y del corpus curado de "posts virales": posible sobre-representacion de cierto tono de hustle o de estilo anglosajon de LinkedIn; no se documenta mitigacion.
- Idiomas soportados no disponibles: no se garantiza la calidad fuera del idioma dominante del corpus de entrenamiento.
- Longitud de contexto no disponible en esta ficha: los posts de LinkedIn tienen limite de caracteres, pero el adaptador no documenta su comportamiento en entradas largas.
- Licencia apache-2.0 declarada en el repositorio del adaptador; el uso comercial debe cumplir ademas la licencia del modelo base Mistral Small y los terminos de Unsloth, no detallados aqui.
- Requiere el modelo base completo para funcionar: el repositorio de 0.4 GB no es autonomo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni soporte del autor mas alla de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mateobivol/startup-posting-linkedin
- Modelo base: https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506-unsloth-bnb-4bit
- Adaptador hermano (Instagram): https://huggingface.co/mateobivol/startup-posting-instagram
- Adaptador hermano (Twitter): https://huggingface.co/mateobivol/startup-posting-twitter
- Perfil del autor: https://huggingface.co/mateobivol
