# FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored-MLX-6bit

## Resumen

Dextra-1.5-26B-A4B-G4-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored, un modelo multimodal de tipo image-text-to-text orientado a agentes de interfaz grafica (GUI agents) y computer use. El identificador indica una arquitectura Gemma 4 con 26B parametros totales y 4B activos (patron MoE, siguiendo la nomenclatura A4B), en una variante "Uncensored" y "pure-vision", aunque estos detalles provienen del nombre y de los tags, no de una model card verificada.

Lo relevante ahora es que el paquete se publica especificamente para Apple Silicon mediante la libreria MLX, con pesos en safetensors cuantizados a 6 bits. Esto lo hace candidato para flujos de control de interfaz en equipos Mac con memoria unificada, algo que los formatos GGUF o las implementaciones CUDA no cubren con la misma naturalidad. Su licencia Apache 2.0 facilita el uso comercial si se cumplen las condiciones del acceso restringido.

La ficha se basa en los metadatos indexados del repositorio: no hay model card publica con detalles de entrenamiento ni benchmarks, por lo que varias especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (segun tags), probablemente transformer MoE; no verificable en detalle |
| Parametros totales | 26B (segun nombre del repositorio; recuento no verificado por la plataforma) |
| Parametros activos | 4B (segun sufijo A4B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (6-bit) |
| Modalidad | image-text-to-text (vision pura, segun tags) |
| Libreria | mlx (mlx-vlm) |
| Tamano del repositorio | 22.6 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

Los tags indican la familia Gemma 4 y la libreria mlx-vlm, lo que implica un modelo multimodal con torre de vision acoplada a un transformer de lenguaje. El sufijo A4B sugiere una arquitectura Mixture-of-Experts de 26B parametros totales con 4B activos por token, pero no hay documentacion que confirme el numero de expertos, el esquema de enrutamiento ni la dimension de la capa oculta. Tampoco hay datos sobre datos de entrenamiento, numero de tokens, composicion del corpus ni si se uso RLHF o DPO.

Este repositorio concreto es una artefacto de cuantizacion, no un modelo entrenado desde cero: transforma los pesos del base_model FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored a 6 bits para ejecucion en Apple Silicon. La etiqueta "pure-vision" y la especializacion "gui-agent" y "computer-use" indican que el modelo de origen fue ajustado para tareas de vision sobre capturas de pantalla, con el calificativo "Uncensored" indicando la ausencia de filtros de rechazo.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Comprension de capturas de pantalla y elementos de interfaz, orientada a computer use y GUI agents.
- Soporte de conversacion multi-turno (tag conversational).
- Funcionamiento local en Apple Silicon mediante MLX y mlx-vlm.
- Variante "Uncensored": sin las restricciones de seguridad habituales en modelos instructivos de origen comerciales.
- Tool calling y function calling: no disponible en la informacion.
- Modo de razonamiento o thinking: no disponible en la informacion.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatizacion de escritorio en macOS: el modelo puede recibir capturas de pantalla y proponer acciones sobre la interfaz (clic, escritura, navegacion), ejecutandose localmente con MLX en un Mac con memoria unificada. La cuantizacion a 6 bits reduce la huella respecto al modelo original.
- Agente de navegador para pruebas E2E: interpretar el estado visual de una pagina web y generar los pasos siguientes en un flujo de automatizacion, aprovechando la especializacion computer-use.
- Asistente de accesibilidad: describir y operar aplicaciones a partir de imagenes de la pantalla, con conversacion multi-turno para mantener el contexto de la tarea.
- Prototipado de agentes GUI en investigacion: al ser Apache 2.0 y ejecutable en local, sirve para experimentar con politicas de control de interfaz sin depender de APIs externas.
- Automatizacion de tareas administrativas repetitivas: leer formularios y dialogos en pantalla y completar campos, con el modelo actuando como planificador visual.
- Entornos con requisitos de privacidad: procesar capturas de pantalla que contienen datos sensibles sin enviarlas a servidores externos, al ejecutarse en el propio Mac.
- Evaluacion de riesgos de modelos sin censura: al ser una variante "Uncensored", puede usarse en estudios academicos sobre seguridad y alineamiento de agentes visuales, con las precauciones correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 22.6 GB en 6 bits; el espacio de memoria unificado necesario en ejecucion debe contemplar ademas el estado de la torre de vision, el cache KV y los buffers de MLX. No se dispone de cifras verificadas de VRAM o memoria maxima.
- Plataforma objetivo: Apple Silicon (tags apple-silicon), ejecutado con la libreria MLX y mlx-vlm. No se indica compatibilidad con CUDA ni con GPUs de escritorio convencionales.
- Encaje en equipos de consumo: por el tamano del repo (22.6 GB), se requiere un Mac con memoria unificada de 32 GB o superior para operar con margen razonable; una configuracion de 24 GB puede resultar ajustada al sumar cache y vision. Dato estimado, no publicado.
- Opciones de despliegue: libreria mlx / mlx-vlm sobre macOS. No hay indicacion de soporte para vLLM, llama.cpp, Ollama o TGI para esta cuantizacion concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dextra-1.5-26B-A4B-G4-Uncensored-MLX-6bit | 26B (4B activos, segun nombre) | no disponible | MLX safetensors 6-bit | Apache 2.0 | Gated en HF, 0 descargas, 0 likes |
| FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored (base) | 26B (4B activos, segun nombre) | no disponible | safetensors sin cuantizar | no disponible en esta ficha | En HF (modelo base declarado) |
| Otros agentes GUI de vision (p. ej. familias Qwen2.5-VL, UI-TARS) | no disponible para comparacion directa en esta ficha | no disponible | GGUF, safetensors, MLX | variable segun modelo | no disponible en esta ficha |

La comparativa con alternativas queda limitada: no hay datos de rendimiento ni de contexto del modelo, y no consta informacion verificada de competidores en la busqueda disponible.

## Limitaciones y advertencias

- No existe model card con detalles de entrenamiento, datasheet, evaluacion de sesgos ni benchmarks; todo lo relativo a calidad y seguridad es desconocido.
- La variante "Uncensored" probablemente genera contenido que los modelos alineados rechazarian: no es apta para produccion sin capas de moderacion propias.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el repositorio.
- El nombre declara 26B totales y 4B activos, pero la plataforma marca el recuento de parametros como no verificado; no debe inferirse el tamano real de memoria a partir de esas cifras.
- La cuantizacion a 6 bits puede degradar la precision en tareas de vision fina sobre interfaces con texto pequeno, en comparacion con el modelo base.
- Compatibilidad limitada a MLX (Apple Silicon); no hay formatos GGUF ni soporte CUDA indicados para este repositorio.
- El modelo soporta "vision pura": sin evidencia de capacidad de audio, video o tool calling.
- Idiomas soportados no disponibles: no hay garantia de buen rendimiento en castellano.
- Repositorio recien creado (0 descargas, 0 likes): no hay validacion comunitaria de que los pesos carguen correctamente.
- Licencia Apache 2.0 con condiciones de acceso gated: revisar los terminos adicionales del autor antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored-MLX-6bit
- Modelo base declarado: https://huggingface.co/FerroLoop/Dextra-1.5-26B-A4B-G4-Uncensored
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Modelos Gemma de Google: https://ai.google.dev/gemma
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
