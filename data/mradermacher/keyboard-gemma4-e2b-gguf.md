# mradermacher/keyboard-gemma4-e2b-GGUF

## Resumen

`mradermacher/keyboard-gemma4-e2b-GGUF` es la version cuantizada en formato GGUF del modelo `makes-sense/keyboard-gemma4-e2b`, un modelo afinado por Makes Sense a partir de la familia Gemma 4 (variante e2b) y orientado a tareas de teclado: autocompletado de texto y correccion de erratas (typo correction). El modelo original se ha entrenado sobre el dataset `makes-sense/keyboard-train` empleando GRPO (Group Relative Policy Optimisation), una tecnica de aprendizaje por refuerzo, y esta etiquetado con terminos como `halo`, `white-circle` y `conversational`.

Los metadatos del Hub indican 4.628.569.635 parametros de pesos completos, lo que situa al modelo en la gama de ~4,6 mil millones de parametros, coherente con el sufijo e2b de Gemma 4. El repositorio GGUF ocupa 49,4 GB en total porque incluye 13 cuantizaciones distintas mas dos ficheros `mmproj` (suplemento multimodal), lo que indica que el modelo original tiene capacidad de procesamiento de imagenes.

Su relevancia practica radica en que ofrece un modelo especializado en asistencia de escritura (autocompletado y correccion) con licencia Apache 2.0, distribuido en cuantizaciones que van desde 3,1 GB (Q2_K) hasta 9,4 GB (f16), lo que permite desplegarlo en portatiles y equipos de consumo con llama.cpp u Ollama. A fecha de la ficha acumula 1750 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante e2b); detalles internos no disponibles |
| Parametros totales | 4.628.569.635 (~4,6 mil millones) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo original en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base `makes-sense/keyboard-gemma4-e2b` deriva de la familia Gemma 4 de Google en su variante e2b y ha sido afinado por Makes Sense sobre el dataset `makes-sense/keyboard-train`. La model card del repositorio cuantizado no detalla la arquitectura interna del transformer (numero de capas, dimensiones de atencion, tipo de atencion), por lo que esos datos no estan disponibles. La presencia de ficheros `mmproj` en el repositorio GGUF confirma que el modelo original soporta entrada multimodal (imagenes), aunque la especializacion declarada es texto: `keyboard`, `autocomplete` y `typo-correction`.

El entrenamiento incluye una fase de aprendizaje por refuerzo con GRPO, segun las etiquetas de la model card. Las etiquetas `halo` y `white-circle` aparecen asociadas al modelo, pero no se documenta su significado en la informacion disponible. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO. El cuantizador, mradermacher, indica que las cuantizaciones son estaticas y que, en el momento de la publicacion, no habia cuantizaciones ponderadas o imatrix disponibles.

## Capacidades

- Autocompletado de texto orientado a entradas de teclado: el modelo esta especializado en sugerir continuaciones de texto mientras el usuario escribe.
- Correccion de erratas: deteccion y correccion de errores tipograficos, segun las etiquetas `typo-correction`.
- Generacion de texto conversacional: la etiqueta `conversational` indica que el modelo puede mantener turnos de conversacion.
- Procesamiento multimodal: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica soporte de entrada de imagenes en el modelo base, aunque la model card no detalla las capacidades de vision.
- Uso en ingles unicamente: el campo `language` del Hub solo declara `en`.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado en editores de texto y IDE: el modelo puede integrarse mediante llama.cpp o un servidor GGUF para sugerir continuaciones de frases o lineas mientras el usuario escribe, aprovechando su especializacion en `autocomplete` y su tamano de ~4,6 mil millones de parametros, manejable en portatiles.
- Correccion ortografica en formularios web: desplegado en el backend de una aplicacion de formularios, el modelo puede revisar y corregir erratas en campos de texto libre antes de enviarlos, gracias a su entrenamiento especifico en `typo-correction`.
- Asistencia de escritura en aplicaciones de mensajeria: el modelo puede generar sugerencias de respuesta y corregir errores en chats de soporte o mensajeria interna, en un contexto de solo ingles.
- Extension de navegador para corrector de textos: gracias a las cuantizaciones Q4_K_M (3,5 GB) y Q3_K_M (3,3 GB), puede ejecutarse localmente en un navegador con backend local (por ejemplo, llama.cpp con servidor HTTP) sin enviar datos a la nube.
- Transcripcion y limpieza de notas: combinando la capacidad multimodal del `mmproj` (f16 o Q8_0) con la correccion de erratas, puede extraer texto de capturas de pantalla y corregir errores tipograficos en el resultado.
- Prototipado rapido de asistentes de escritura en investigacion: con licencia Apache 2.0 y cuantizaciones desde 3,1 GB, es util para experimentos academicos de evaluacion de modelos de asistencia de escritura en entornos con recursos limitados.
- Despliegue en entornos sin GPU dedicada: las cuantizaciones Q4_K_S y Q4_K_M (3,5 GB) permiten inferencia en CPU con llama.cpp u Ollama para casos de uso de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: segun la cuantizacion, desde ~3,1 GB (Q2_K) hasta ~9,4 GB (f16) solo para los pesos, mas overhead de contexto KV-cache (no disponible el tamano de contexto, por lo que no se puede estimar con precision).
- Cabe en GPU de consumo: si. Las cuantizaciones Q4_K_M y Q4_K_S (3,5 GB) caben en GPUs de 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2060); Q8_0 (5,0 GB) y f16 (9,4 GB) requieren 8-12 GB o mas (RTX 3070/4070 o superiores).
- GPU recomendadas: para produccion con alta concurrencia, A100 40/80 GB o H100; para equipos de desarrollo, RTX 4090 (24 GB) o RTX 4070 Ti; para entornos modestos, RTX 3060 12 GB o incluso CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, servidores GGUF compatibles con la API de OpenAI (el tag `endpoints_compatible` sugiere compatibilidad con endpoints); vLLM y TGI no estan confirmados para GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| mradermacher/keyboard-gemma4-e2b-GGUF | ~4,6 B | no disponible | Autocompletado y correccion de erratas (en) | Apache 2.0 | GGUF |
| makes-sense/keyboard-gemma4-e2b (modelo base) | ~4,6 B | no disponible | Autocompletado y correccion de erratas (en) | Apache 2.0 | transformers/safetensors |
| Modelos Gemma de Google de tamano similar | no disponible | no disponible | Proposito general | no disponible | no disponible |
| Modelos especializados en asistencia de escritura | no disponible | no disponible | Autocompletado/correccion | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer comparativas numericas con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`en`); su uso en castellano u otros idiomas no esta validado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: al ser un modelo afinado con GRPO sobre un dataset especifico de teclado, puede generar sugerencias incorrectas o inventadas fuera de su dominio de entrenamiento; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Longitud de contexto: no disponible; esto limita la planificacion de aplicaciones que requieran ventanas largas.
- Cuantizaciones estaticas: el cuantizador advierte de que las cuantizaciones ponderadas o imatrix no estaban disponibles en el momento de la publicacion; las cuantizaciones de baja precision (Q2_K, Q3_K_M) pueden degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base `makes-sense/keyboard-gemma4-e2b` y la familia Gemma 4 no impongan terminos adicionales (Google suele publicar terminos de uso propios para Gemma; revisar antes de produccion).
- Capacidad multimodal: los ficheros `mmproj` estan presentes, pero la model card no detalla que tareas de vision soporta ni su calidad.
- Fecha de creacion reciente (14 de diciembre de 2026) y escaso historial de validacion (0 likes), por lo que la madurez del modelo en produccion es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/keyboard-gemma4-e2b-GGUF
- Modelo base: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#keyboard-gemma4-e2b-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
