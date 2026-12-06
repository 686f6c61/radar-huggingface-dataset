# mradermacher/Dreamer-72B-GGUF

## Resumen

Dreamer-72B es un modelo de lenguaje multimodal (texto e imagen) desarrollado por el grupo OSU NLP de la Universidad Estatal de Ohio, distribuido originalmente bajo el identificador `osunlp/Dreamer-72B`. Esta ficha describe la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El modelo cuenta con 72.706.203.648 parametros (aproximadamente 72,7 mil millones) y esta pensado para tareas conversacionales con entrada multimodal.

La relevancia de esta publicacion radica en que traduce un modelo de 72B originalmente en safetensors (formato pesado, orientado a GPU de datacenter) a una familia completa de cuantizaciones GGUF que van desde Q2_K (29,9 GB) hasta Q8_0 (77,4 GB), ademas de un proyector multimodal `mmproj-fp16` de 1,5 GB que habilita la parte de vision. Esto abre la puerta a desplegar un modelo multimodal de gran tamano en estaciones de trabajo con una o varias GPU consumer, o incluso en CPU con suficiente RAM.

La licencia Apache 2.0 y la compatibilidad con endpoints estandar de transformers facilitan su integracion en pipelines existentes. No obstante, la informacion publica sobre arquitectura interna, datos de entrenamiento y resultados de benchmarks es muy limitada en la model card disponible, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal texto-imagen; detalles internos no publicados en la informacion disponible) |
| Parametros totales | 72.706.203.648 (aproximadamente 72,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj-fp16; variantes imatrix en el repo i1 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `osunlp/Dreamer-72B`. La model card del repositorio cuantizado unicamente indica que se trata de un modelo multimodal (tag `multimodal`) y que los pesos originales estaban en formato transformers/safetensors antes de la conversion a GGUF. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

El proceso de cuantizacion realizado por mradermacher sigue el flujo habitual de llama.cpp: conversion desde pesos Hugging Face (`convert_type: hf`), generacion de cuantizaciones estaticas y publicacion de un proyector multimodal separado (`mmproj-fp16`, 1,5 GB) que debe cargarse junto al modelo para habilitar la entrada de imagenes. Existe ademas un repositorio complementario con cuantizaciones ponderadas/imatrix (`Dreamer-72B-i1-GGUF`), que suelen ofrecer mejor relacion calidad/tamano que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de dialogos multi-turno.
- Procesamiento de entrada multimodal (imagen + texto) mediante el proyector `mmproj-fp16`.
- Razonamiento y respuesta a instrucciones en formato conversacional (tag `conversational`).
- Compatibilidad con endpoints estandar de transformers y con el ecosistema GGUF (llama.cpp y derivados).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Asistencia conversacional multimodal en local: desplegar el modelo con llama.cpp u Ollama para responder preguntas sobre imagenes (capturas, diagramas, fotos) en un equipo con GPU consumer, usando la cuantizacion Q4_K_M (47,5 GB) y el proyector mmproj.
- Analisis de documentacion tecnica escaneada: introducir capturas de pantalla o diagramas de arquitectura junto a una pregunta en texto para obtener explicaciones, aprovechando la entrada multimodal y la ventana conversacional.
- Prototipado de asistentes de accesibilidad: describir imagenes o leer contenido visual para usuarios con discapacidad visual, ejecutando el modelo en hardware propio sin depender de APIs externas.
- Investigacion academica sobre modelos multimodales: comparar el comportamiento de las distintas cuantizaciones (Q2_K frente a Q8_0) sobre el mismo modelo base para estudiar la degradacion por cuantizacion en tareas vision-lenguaje.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse localmente, permite procesar imagenes y texto sensibles sin enviarlos a servicios en la nube.
- Generacion de descripciones y etiquetado de imagenes a escala: usar el modelo en lote para producir descripciones en ingles de un corpus de imagenes, con la cuantizacion Q4_K_S (44,0 GB) como compromiso velocidad/calidad.
- Base para fine-tuning o experimentacion: partir de los pesos GGUF o del modelo base safetensors para adaptaciones especificas en ingles, dado que la licencia Apache 2.0 no restringe el uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K ~29,9 GB; Q3_K_M ~37,8 GB; IQ4_XS ~40,3 GB; Q4_K_M ~47,5 GB; Q5_K_M ~54,5 GB; Q6_K ~64,4 GB; Q8_0 ~77,4 GB. Anadir ~1,5 GB para el proyector multimodal `mmproj-fp16`.
- GPU recomendadas: para Q4_K_M se necesita al menos una GPU con 48 GB (A6000, A100 80GB, H100) o repartir entre varias GPU. Para Q2_K/Q3_K es posible con 2x RTX 4090 (24 GB cada una) usando offloading parcial.
- GPU consumer: no cabe en una unica RTX 4090 (24 GB) en ninguna cuantizacion; las opciones mas pequenas (Q2_K, Q3_K_S) requieren al menos dos GPU de 24 GB o combinacion GPU+CPU con RAM abundante (64-96 GB).
- Despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (koboldcpp, LM Studio). Para el modelo base en safetensors, vLLM o TGI si el modelo es compatible (no confirmado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato GGUF disponible |
|---|---|---|---|---|---|
| Dreamer-72B (esta ficha) | ~72,7B | no disponible | Si | Apache 2.0 | Si (mradermacher) |
| Llama 3.3 70B | 70B | 128K | No | Llama 3.3 Community | Si |
| Qwen2.5-VL-72B | 72B | 128K | Si | Apache 2.0 (segun version) | Si |
| InternVL2.5-78B | 78B | no disponible | Si | MIT (segun version) | Parcial |

Nota: los datos de los modelos comparables se ofrecen como referencia de categoria; no se dispone de resultados de benchmarks de Dreamer-72B para una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Idioma: el modelo declara unicamente ingles (`language: en`), por lo que su rendimiento en castellano no esta garantizado.
- Ausencia de benchmarks publicos: no hay datos verificables de MMLU, HumanEval, GSM8K ni evaluaciones multimodales en la informacion disponible, lo que impide validar su calidad frente a alternativas.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; no se han publicado evaluaciones de fidelidad factual.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la model card disponible.
- Contexto: se desconoce la longitud maxima de contexto, lo que dificulta planificar su uso en tareas de contexto largo.
- Cuantizacion: las versiones Q2_K y Q3_K introducen degradacion de calidad notable; para produccion se recomienda Q4_K_M o superior, lo que eleva los requisitos de memoria por encima de 47 GB.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `osunlp/Dreamer-72B` y de los datos de entrenamiento originales.
- Repositorio con pocas descargas (89) y sin likes: menor validacion comunitaria que modelos equivalentes mas establecidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Dreamer-72B-GGUF
- Modelo base: https://huggingface.co/osunlp/Dreamer-72B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Dreamer-72B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Dreamer-72B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
