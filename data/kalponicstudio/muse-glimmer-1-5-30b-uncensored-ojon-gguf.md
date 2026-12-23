# KalponicStudio/Muse-Glimmer-1.5-30B-Uncensored-Ojon-GGUF

## Resumen

Muse Glimmer 1.5 30B Uncensored Ojon Mixed es una recompresión en precisión mixta (receta "Ojon") de un modelo de lenguaje de 30.000 millones de parámetros sin censura, publicada por KalponicStudio en formato GGUF. El modelo original procede de Meta (`meta-models/Muse-Glimmer-1.5-30B`), los pesos sin censura de `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` (Apache-2.0) y el fichero de partida es el cuantizado Q8_0 de `aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF`.

El objetivo de esta variante es reducir el peso en disco de 29,6 GB (Q8_0) a 14,76 GB manteniendo una fidelidad medida de 0,0314 de KLD medio frente a Q8 y un 93,4 % de coincidencia en el token top-1, lo que permite ejecutar un modelo de 30B en GPU de consumo con 24 GB de VRAM. Es relevante para inferencia local porque demuestra que una cuantización mixta agresiva puede acercarse a la calidad de Q6_K (22,87 GB) con un 35 % menos de tamaño.

El autor lo marca explícitamente como trabajo en progreso ("work in progress"): medido, pero no ampliamente cualificado. No son pesos oficiales de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 30B; la model card no detalla arquitectura) |
| Parametros totales | 30B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta "Ojon Mixed" (14,76 GB); fichero de partida Q8_0 (29,61 GB); comparador Q6_K (22,87 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Muse-Glimmer-1.5-30B-Ojon-Mixed.gguf`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (tipo de transformer, número de capas, atención, etc.), ni los datos de entrenamiento, ni si hubo RLHF o DPO. Lo único documentado es el proceso de recompresión: KalponicStudio aplica una receta de precisión mixta denominada "Ojon" sobre el fichero Q8_0 de 29.612.982.368 bytes procedente de `aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF`.

La fidelidad de la recompresión se midió el 2026-12-19 sobre un fragmento de wikitext-2 con calibración sobre un corpus propio del autor. Los resultados son: KLD medio de 0,0314 y 93,4 % de coincidencia en el token top-1 frente a Q8, comparado con 0,0020 de KLD y 98,4 % de coincidencia para un Q6_K local de 22,87 GB. El autor advierte que estas métricas miden fidelidad de compresión, no capacidad del modelo.

## Capacidades

- Generación de texto (pipeline `text-generation`); la model card indica que solo se probó texto.
- Modelo sin censura ("uncensored"): los pesos derivan de una variante sin filtros de `OpenUncensored`.
- Capacidades de razonamiento, código, matemáticas, visión o audio: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el fichero de 14,76 GB cabe en tarjetas de 24 GB (probado en Intel Arc B60 24 GB), lo que permite ejecutar un modelo de 30B en un equipo de escritorio sin servidor dedicado.
- Prototipado de aplicaciones de texto con modelos sin censura: útil para experimentar con prompts que un modelo alineado rechazaría, en entornos de investigación controlados.
- Evaluación de técnicas de cuantización: el par de métricas KLD y coincidencia top-1 frente a Q8 permite comparar recetas de compresión en condiciones reproducibles.
- Despliegue con llama.cpp y motores derivados: al ser GGUF, se integra en el ecosistema llama.cpp; el autor lo probó con su motor Twarok.
- Generación de texto en pipelines offline: para tareas por lotes donde el coste de API no es viable y se acepta una fidelidad algo inferior a Q6_K a cambio de menos memoria.
- Benchmarking comparativo de motores locales: el autor lo usó en "Model Show EP09" (cuatro modelos locales, ocho tareas reales de aplicación, un intento cada una), donde obtuvo 3,4 puntos y quedó segundo de cuatro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de fidelidad de cuantización:

| Metrica | Q6_K local (22,87 GB) | Ojon Mixed (14,76 GB) |
|---|---:|---:|
| KLD medio vs Q8 (wikitext-2) | 0,0020 | 0,0314 |
| Coincidencia token top-1 | 98,4 % | 93,4 % |

## Requisitos de hardware

- VRAM estimada: el fichero pesa 14,76 GB; con overhead de contexto y KV cache se necesita aproximadamente 16-20 GB de VRAM, aunque el autor no publica una cifra exacta.
- GPU probada: Intel Arc B60 de 24 GB, con el motor Twarok (basado en llama.cpp).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (Arc B60; por extensión, gamas de 24 GB como RTX 3090/4090, aunque no verificado por el autor).
- Opciones de despliegue: llama.cpp y motores basados en él (Twarok, verificado). Otros motores (vLLM, Ollama, TGI) no han sido verificados según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored Ojon Mixed (este) | 30B | 14,76 GB | no disponible | apache-2.0 | Cuantización mixta, KLD 0,0314 vs Q8 |
| aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF (Q8_0) | 30B | 29,61 GB | no disponible | apache-2.0 | Fichero de partida, máxima fidelidad |
| Comparador Q6_K local | 30B | 22,87 GB | no disponible | apache-2.0 | KLD 0,0020 vs Q8 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | no disponible | apache-2.0 | Pesos sin cuantizar de origen |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Trabajo en progreso: el autor indica explícitamente que está "medido, pero no ampliamente cualificado"; no debe tratarse como versión estable de producción.
- No son pesos oficiales de Meta; la cadena de derivación (Meta → OpenUncensored → aimlapi → KalponicStudio) implica que las garantías de calidad del modelo original no se heredan automáticamente.
- La variante "uncensored" elimina filtros de seguridad: riesgo de generar contenido dañino o inapropiado; requiere supervisión y políticas de uso claras.
- Pérdida de fidelidad medible: KLD de 0,0314 frente a 0,0020 del Q6_K y 93,4 % de coincidencia top-1; puede degradar tareas sensibles a precisión.
- El KLD se midió en un fragmento de wikitext-2 con calibración en un corpus propio del autor; no es una medida de capacidad general ni extrapolable a todos los dominios.
- Solo se probó generación de texto; no hay verificación de otras capacidades.
- Solo se verificó con el motor Twarok en Intel Arc B60; el comportamiento en otros motores y GPUs es desconocido.
- Idiomas soportados no disponibles: riesgo de rendimiento desigual fuera del inglés.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos intermedios de la cadena de derivación.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/KalponicStudio/Muse-Glimmer-1.5-30B-Uncensored-Ojon-GGUF
- Modelo original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Fichero de partida Q8_0: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Motor Twarok (llama.cpp): https://github.com/jony100200/Twarok
- Vídeo "Model Show EP09": enlace YouTube no disponible en la información proporcionada (la model card contiene un marcador `YOUTUBE_LINK`)
