# Eyesix/gemma-4-26B-A4B-it-eoc-GGUF

## Resumen

`Eyesix/gemma-4-26B-A4B-it-eoc-GGUF` es una cuantizacion en formato GGUF del modelo `google/gemma-4-26B-A4B-it`, publicada por el usuario Eyesix dentro de la serie EoC (Eyesix on Consumer). El objetivo declarado de la serie es reducir la huella de memoria de modelos open-weight de referencia para que sean utilizables en hardware de consumo, en concreto en sistemas con 16 GB de memoria unificada, sin perder capacidad en tareas cotidianas.

El modelo base es un Gemma 4 de Google con 25 233 142 046 parametros totales, segun los metadatos del Hub, y una nomenclatura A4B que indica 4 000 millones de parametros activos, lo que sugiere una arquitectura Mixture of Experts dispersa. El artefacto publicado ocupa 10,70 GB (10 699,3 MB) en un unico fichero GGUF pensado para llama.cpp y Ollama.

Su relevancia ahora es acotada: es una publicacion reciente (28 de diciembre de 2026) con 0 descargas y 0 likes, sin benchmark ni detalles de cuantizacion en la model card. Sirve, sobre todo, para ejecutar localmente un modelo de la familia Gemma 4 de 26B totales en equipos con 16 GB de RAM/VRAM compartida, algo que el peso original en BF16 (aproximadamente 50 GB) no permite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; el modelo base usa nomenclatura MoE (A4B) sobre transformer |
| Parametros totales | 25 233 142 046 (segun metadatos del Hub) |
| Parametros activos | No disponible de forma explicita; la nomenclatura A4B sugiere aproximadamente 4 000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (un unico fichero GGUF de 10,70 GB; el tipo de cuantizacion no se especifica) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 en metadatos; heredada de la Gemma 4 License de Google |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La model card no documenta arquitectura, datos de entrenamiento, tokens vistos ni proceso de alineacion (RLHF, DPO o similar). Lo unico deducible es que el modelo base es `google/gemma-4-26B-A4B-it`, un instruct-tuned de la familia Gemma 4 con 25,2 mil millones de parametros totales y una designacion A4B que, por convencion en este tipo de nombrado, corresponde a 4 mil millones de parametros activos por token en una arquitectura de mezcla de expertos.

La innovacion aportada por esta publicacion no esta en el entrenamiento, sino en el empaquetado: un GGUF de 10,70 GB que comprime los pesos del modelo base hasta un tamano manejable en un equipo de 16 GB de memoria unificada. No se detalla metodo de cuantizacion, calibracion ni perdida de calidad asociada. Existe un repositorio hermano, `Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF`, orientado a una huella aun menor, sin datos tecnicos publicados aqui.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline declarado: `text-generation`, tag `conversational`).
- Compatibilidad declarada con endpoints y con el ecosistema llama.cpp / Ollama (`endpoints_compatible`, tags `llama.cpp`, `ollama`, `gguf`).
- Razonamiento, codigo, matematicas, tool calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada; se desconocen las capacidades efectivas del modelo base Gemma 4 26B A4B it a partir de esta ficha.
- Modo thinking, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil o mini-PC con 16 GB de memoria unificada: el GGUF de 10,70 GB cabe en memoria junto con el sistema operativo y deja margen para el contexto activo, permitiendo ejecutar un modelo de 26B totales sin GPU dedicada.
- Prototipado de aplicaciones de chat con Ollama: la linea `ollama run hf.co/Eyesix/gemma-4-26B-A4B-it-eoc-GGUF` permite levantar un endpoint de generacion de texto en minutos para pruebas internas con `endpoints_compatible`.
- Integracion en pipelines de llama.cpp para generacion offline por lotes: `llama-cli` con `-ngl 99 -fa on` permite procesar prompts en entornos sin conexion a servicios en la nube.
- Evaluacion comparativa de cuantizaciones GGUF: util como punto de referencia de la serie EoC frente a otros builds del mismo modelo base y frente al repositorio `eoc-min` para medir el compromiso entre tamano y calidad.
- Despliegue en entornos con CPU y memoria unificada, como estaciones de trabajo Apple Silicon o mini-PC ARM/x86 con GPU integrada, donde un modelo de 50 GB en BF16 no es viable.
- Base para ajuste fino ligero posterior o experimentos de investigacion sobre modelos MoE con activacion de 4B parametros, siempre que el formato GGUF se convierta antes a pesos compatibles con el flujo de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero pesa 10,70 GB; con KV cache y overhead de ejecucion se recomienda al menos 12-14 GB de memoria disponible, y 16 GB de memoria unificada es el objetivo declarado por el autor.
- GPU recomendadas: no disponibles; la model card solo menciona sistemas de 16 GB de memoria unificada.
- Cabida en GPU de consumo: probablemente cabe en GPUs de 16 GB (por ejemplo RTX 4080, RTX 4060 Ti de 16 GB) y previsiblemente no en tarjetas de 8 GB o 12 GB con ese unico fichero; no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp (`llama-cli -m gemma-4-26B-A4B-it-eoc.gguf -ngl 99 -fa on`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-26B-A4B-it-eoc-GGUF`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Eyesix eoc-GGUF | Eyesix eoc-min-GGUF | google/gemma-4-26B-A4B-it | Alternativas de 7-8B en GGUF |
|---|---|---|---|---|
| Parametros totales | 25,2B (metadatos) | No disponible | 25,2B | Tipicamente 7-8B |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Tamano del artefacto | 10,70 GB | No disponible | No disponible (pesos originales) | 4-5 GB en Q4/Q5 |
| Licencia | apache-2.0 / Gemma 4 License | No disponible | Gemma 4 License | Variable |
| Rendimiento | Sin benchmarks publicados | Sin benchmarks publicados | Sin datos en esta informacion | Sin datos en esta informacion |
| Disponibilidad | 0 descargas, 0 likes | Repositorio hermano | Original de Google | Amplia |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay forma de verificar que la cuantizacion conserve la calidad del modelo base.
- Tipo de cuantizacion no declarado: se desconoce si es Q4_K_M, Q5_K_M u otra variante, lo que impide estimar la perdida de precision.
- Licencia ambigua en la practica: los metadatos declaran apache-2.0, pero la model card remite a la Gemma 4 License de Google; conviene revisar los terminos del modelo base antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: inherentes al modelo base y no documentados; no hay secciones que describan sesgos conocidos ni datos de seguridad.
- Idiomas y contexto: no disponibles, por lo que no se puede afirmar que el modelo mantenga un buen comportamiento en castellano ni con ventanas largas.
- Repositorio recien creado, con 0 descargas y 0 likes, y autor individual sin verificacion: la integridad y la reproducibilidad del build GGUF no estan auditadas.
- No hay informacion sobre herramientas de evaluacion, version de llama.cpp recomendada ni de cuantizacion de la capa de atencion.

## Enlaces

- Hugging Face: https://huggingface.co/Eyesix/gemma-4-26B-A4B-it-eoc-GGUF
- Repositorio hermano: https://huggingface.co/Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
