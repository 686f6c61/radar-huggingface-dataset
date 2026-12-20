# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw es una cuantizacion EXL3 de 2,5 bits por peso (con `mul1` codebook y tasas semienteras) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por Honkware. El objetivo es reducir el modelo base a 13,1 GB en disco y unos 8,3 GiB de VRAM, de modo que pueda ejecutarse en GPU de consumo de 12-16 GB manteniendo una degradacion de perplexidad del +8,72 % frente al modelo sin cuantizar (PPL 6,63 frente a 6,09 en `wiki2, 10x2048`).

El modelo base pertenece a la familia Muse-Glimmer 1.5, orientada a tareas multimodales (`image-text-to-text`), programacion agentica y uso de herramientas (`tool-use`). Esta variante "Uncensored" elimina las capas de rechazo del modelo original. La cuantizacion emplea atencion fusionada Q/K/V/G y un suelo de atencion completa NoPE de al menos 4 bits, y esta pensada para ejecutarse con ExLlamaV3 (>= 1.7.5), TabbyAPI o text-generation-webui.

Es relevante ahora porque permite desplegar un modelo de 30B multimodal en hardware de consumo con perdida controlada, y porque incluye un conjunto de "drafters" DFlash-2 para decodificacion especulativa que aceleran la inferencia en el mismo rango de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con atencion completa NoPE y atencion fusionada Q/K/V/G; detalles exactos no disponibles |
| Parametros totales | 30B en el modelo base; 6.511.782.272 parametros en los pesos cuantizados del repo |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,5 bpw (SC, `mul1` codebook); la coleccion ofrece 2.0, 3.0, 3.5, 4.0, 5.0 y 6.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EXL3 (safetensors), libreria `exllamav3` |
| Tamano del repo | 13,1 GB |
| VRAM estimada | 8,3 GiB |
| Modelo base | OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se detalla es la receta de cuantizacion: formato EXL3 con codebook `mul1`, tasas semienteras, atencion fusionada Q/K/V/G y un suelo de atencion completa NoPE de >= 4 bits. La cuantizacion se evaluo en `wiki2, 10x2048` frente a la referencia sin cuantizar (PPL 6,09), obteniendo PPL 6,63 y KL media de 0,1217 para 2,5 bpw.

La innovacion tecnica destacable de este repo es el soporte de decodificacion especulativa mediante "drafters" DFlash-2 (modelos asistente cuantizados en EXL3 de 1,4 a 3,0 GB), disenados para emparejarse con el modelo principal en `exllamav3 >= 1.7.5` o TabbyAPI.

## Capacidades

- Generacion de texto conversacional en pipeline `image-text-to-text`.
- Procesamiento multimodal de imagen y texto (entrada image-text).
- Programacion agentica (`agentic-coding`) y razonamiento multi-paso.
- Uso de herramientas y function calling (`tool-use`).
- Variante "Uncensored": sin capas de rechazo del modelo original.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en un IDE o CLI mediante TabbyAPI (servidor compatible con OpenAI) para autocompletar, refactorizar y explicar codigo sin salir de la maquina, gracias a sus capacidades de `agentic-coding` y `tool-use`.
- Agentes autonomos con herramientas: con soporte de function calling, puede orquestar llamadas a APIs, ejecutar comandos y encadenar pasos en tareas de automatizacion sobre un servidor local.
- Analisis de imagenes en local: al ser un modelo `image-text-to-text`, permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas sin enviar datos a la nube.
- Atencion al cliente conversacional: su formato conversacional y su naturaleza sin censura permiten gestionar dialogos multi-turno en dominios sensibles donde los filtros estandar bloquean respuestas legitimas.
- Generacion de contenido sin restricciones editoriales: util para investigacion sobre seguridad, red teaming y evaluacion de modelos, donde se necesita un modelo que no rechace solicitudes por politica.
- Despliegue en estaciones de trabajo de 12-16 GB: con 8,3 GiB de VRAM, cabe en GPUs de consumo como RTX 4070 Ti o RTX 4080, lo que permite prototipado local de aplicaciones multimodales.
- Aceleracion con decodificacion especulativa: emparejando el modelo con un drafter DFlash-2 de 1,4-3,0 GB se reduce la latencia en entornos con VRAM ajustada.

## Benchmarks y rendimiento

La model card proporciona metricas de cuantizacion (KL y PPL) frente al modelo sin cuantizar, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Metrica | 2.0 bpw | 2.5 bpw (este repo) | 3.0 bpw | 3.5 bpw | 4.0 bpw | 5.0 bpw | 6.0 bpw |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tamano | 11,4 GB | 13,1 GB | 14,6 GB | 16,2 GB | 17,8 GB | 20,9 GB | 24,1 GB |
| VRAM | 6,8 GiB | 8,3 GiB | 9,8 GiB | 11,4 GiB | 12,7 GiB | 15,7 GiB | 18,6 GiB |
| med KL | 0,1015 | 0,0395 | 0,0195 | 0,0101 | 0,0057 | 0,0018 | 0,0005 |
| mean KL | 0,2701 | 0,1217 | 0,0626 | 0,0350 | 0,0249 | 0,0082 | 0,0149 |
| p95 KL | 1,0544 | 0,4812 | 0,2333 | 0,1347 | 0,1017 | 0,0316 | 0,0342 |
| PPL | 7,52 | 6,63 | 6,33 | 6,20 | 6,12 | 6,12 | 6,03 |
| Delta PPL | +23,38 % | +8,72 % | +3,90 % | +1,79 % | +0,49 % | +0,34 % | -1,00 % |

Evaluado en `wiki2, 10x2048` frente a la referencia sin cuantizar (PPL 6,09). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,3 GiB para este repo de 2,5 bpw; el rango de la coleccion va de 6,8 GiB (2,0 bpw) a 18,6 GiB (6,0 bpw).
- GPU recomendadas: no disponibles de forma explicita; por VRAM, encaja en RTX 4070 Ti, RTX 4080, RTX 4090, y GPUs de datacenter como A100 o H100 con amplio margen.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB; con el drafter DFlash-2 (1,4-3,0 GB) conviene disponer de 16 GB o mas.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.5) via API Python, TabbyAPI (servidor compatible con OpenAI) y text-generation-webui con el loader ExLlamaV3. No es compatible con llama.cpp, Ollama ni TGI al ser formato EXL3.
- Latencia y throughput: no disponibles; la decodificacion especulativa con drafters DFlash-2 (1,4-3,0 GB) esta soportada para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw | 30B (6,51B en pesos) | no disponible | EXL3 2,5 bpw | Apache-2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw | 30B | no disponible | EXL3 4,0 bpw | Apache-2.0 | Hugging Face (Honkware) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | BF16 (sin cuantizar) | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant (drafter) | no disponible | no disponible | EXL3 / BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en tareas frente a modelos de otras familias; la comparativa se limita a variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw introduce una degradacion medible: +8,72 % de PPL y KL media de 0,1217 frente al modelo sin cuantizar; para tareas sensibles a la precision conviene subir a 3,5-4,0 bpw.
- El modelo base es "Uncensored": no aplica capas de rechazo, por lo que puede generar contenido danino o inapropiado; requiere filtros y supervision en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card.
- Longitud de contexto e idiomas soportados: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Compatibilidad restringida: solo funciona con el ecosistema ExLlamaV3 (ExLlamaV3, TabbyAPI, text-generation-webui); no es portable a llama.cpp, Ollama ni TGI.
- El repo tiene muy pocas descargas (8) y ningun "like", por lo que no hay validacion comunitaria extensa.
- La fecha de creacion indicada (2026-12-20) es posterior a la fecha actual; conviene verificar la integridad y procedencia del artefacto.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9040
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter DFlash-2 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter DFlash-2 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter DFlash-2 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
