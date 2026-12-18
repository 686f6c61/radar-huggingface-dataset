# iTheresaApocalypse/GameDojo-4B

## Resumen

GameDojo-4B es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario iTheresaApocalypse, orientado a la actuacion como agente interactivo en videojuegos y a tareas de computer-use. El modelo parte de una arquitectura Qwen3.5 con capacidad image-text-to-text y se entrena sobre el conjunto de datos y benchmark GameDojo, desarrollado por un consorcio academico formado por la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad Nacional de Singapur, la Universidad de Hong Kong y la Universidad de Macao. La ficha del modelo enlaza cuatro articulos en arXiv (2611.30771, 2605.09965, 2610.28698 y 2611.18397), lo que indica que el modelo forma parte de una linea de investigacion sobre agentes en tiempo real en videojuegos.

El modelo resuelve el problema de dotar a un VLM compacto (4.539.265.536 parametros, aproximadamente 4,5 mil millones) de capacidades de decision secuencial en entornos de juego: interpretar fotogramas de pantalla, mantener estado de la partida y emitir acciones de control. Su relevancia actual radica en que los agentes computer-use y game-agent son una linea activa de investigacion, y este modelo ofrece un checkpoint abierto de tamano contenido (repo de 9,1 GB) que puede ejecutarse en hardware de consumo o en una unica GPU de datacenter.

La informacion disponible es limitada: no se especifican la licencia, los idiomas soportados, la longitud de contexto, los tipos de cuantizacion ni resultados de benchmarks. Esta ficha documenta lo que la model card y los metadatos del Hub permiten confirmar, marcando explicitamente como "no disponible" el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen/Qwen3.5-4B; detalles de atencion no disponibles |
| Parametros totales | 4.539.265.536 (aprox. 4,5 B) |
| Parametros activos | No aplica (no es MoE segun los metadatos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B (finetune) |
| Pipeline | image-text-to-text |
| Dataset de entrenamiento | THUSI-Lab/GameDojo |
| Descargas / likes | 486 descargas, 8 likes |
| Fecha de creacion / actualizacion | 2026-11-21 / 2026-12-18 |

## Arquitectura y entrenamiento

GameDojo-4B es un ajuste fino del modelo base Qwen/Qwen3.5-4B, segun el campo `base_model_relation: finetune` de la model card. El modelo base pertenece a la familia Qwen3.5, una arquitectura transformer multimodal con soporte de entrada de imagen y texto (pipeline `image-text-to-text`). Los metadatos del Hub confirman un total de 4.539.265.536 parametros de pesos completos y un repositorio de 9,1 GB, coherente con pesos en precision alta (probablemente bf16/fp16) mas ficheros auxiliares.

El entrenamiento se realiza sobre el dataset THUSI-Lab/GameDojo, asociado al benchmark GameDojo descrito en el articulo arXiv 2611.30771 ("GameDojo: Benchmarking Real-Time Interactive Agents in Video Games"). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o aprendizaje por refuerzo especifico para agentes. Tampoco se documentan innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La model card enlaza ademas otros tres articulos de arXiv (2605.09965, 2610.28698 y 2611.18397) cuya relacion exacta con este checkpoint no se explicita en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text), lo que permite interpretar fotogramas de pantalla o capturas de juego.
- Actuacion como game-agent: el modelo esta etiquetado como `game-agent` y `computer-use`, orientado a emitir acciones de control en entornos de videojuego.
- Razonamiento interactivo en tiempo real: segun el titulo del benchmark asociado, esta disenado para agentes interactivos en tiempo real en videojuegos.
- Conversacion multi-turno: etiqueta `conversational` en los metadatos del Hub.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible`, lo que sugiere despliegue mediante la infraestructura de endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan especificados.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Vision: si, por el pipeline image-text-to-text.
- Audio: no disponible.

## Casos de uso

- Agente de juego automatizado: el modelo puede recibir capturas de pantalla del juego y emitir acciones de control, integrándose en un bucle de percepcion-accion para tareas de navegacion, recoleccion de objetos o resolucion de objetivos simples. Su tamano de 4,5 B permite ejecutarlo en una GPU de consumo, lo que facilita iterar sobre politicas de agente en local.
- Evaluacion de agentes computer-use: sirve como checkpoint de referencia para reproducir o comparar resultados del benchmark GameDojo, ya que se entrena sobre el dataset THUSI-Lab/GameDojo y esta vinculado al articulo 2611.30771.
- Investigacion en agentes interactivos en tiempo real: util como punto de partida para experimentos de razonamiento secuencial con retroalimentacion visual, dado que el modelo base Qwen3.5-4B aporta capacidades multimodales y el finetune anade el dominio de juego.
- Prototipado de automatizacion de interfaces graficas: al estar etiquetado como `computer-use`, puede emplearse para tareas de control de GUI en entornos simulados, aunque la informacion sobre tool calling no esta confirmada.
- Asistente conversacional multimodal: la etiqueta `conversational` y el pipeline image-text-to-text permiten usarlo en dialogos con imagenes adjuntas, por ejemplo para describir o analizar capturas.
- Despliegue en endpoints gestionados: la etiqueta `endpoints_compatible` indica que puede servirse a traves de endpoints de Hugging Face, util para demos o evaluaciones remotas sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza el benchmark GameDojo (dataset THUSI-Lab/GameDojo y articulo arXiv 2611.30771), pero no incluye tablas de resultados numericos para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano, un modelo de 4,5 B en bf16/fp16 requiere aproximadamente 9-10 GB de VRAM solo para pesos, mas memoria para el contexto y las imagenes; en cuantizacion de 8 bits rondaria 5-6 GB y en 4 bits unos 3-4 GB. Estos calculos son estimaciones genericas y no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de consumo como RTX 4090 (24 GB) en bf16 y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: probablemente si en GPUs con 12 GB o mas en cuantizacion, pero no confirmado.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles con Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un caveat critico antes de cualquier despliegue en produccion.
- Idiomas no especificados: no se puede asumir soporte multilingue ni calidad en castellano.
- Longitud de contexto no disponible: limita el diseno de conversaciones largas o de historiales extensos de acciones.
- Riesgo de alucinacion: no se documenta; al ser un finetune de un VLM de 4,5 B, es esperable una tasa de error no despreciable en tareas de percepcion fina, pero no hay datos confirmados.
- Sesgos conocidos: no disponible.
- Entrenamiento sobre un dataset especifico de videojuegos: el modelo puede generalizar peor fuera del dominio GameDojo; no se documenta la composicion del dataset ni su cobertura.
- Sin resultados de benchmarks publicados en la informacion disponible: no se puede verificar el rendimiento real frente a otros agentes.
- Modelo de autor individual (iTheresaApocalypse) sobre un base de Qwen: conviene verificar la procedencia y reproducibilidad del finetune antes de uso en produccion.
- No se confirma soporte de tool calling ni de agentes multi-paso fuera del dominio de juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iTheresaApocalypse/GameDojo-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset y benchmark: https://huggingface.co/datasets/THUSI-Lab/GameDojo
- Pagina del proyecto GameDojo: https://gamedojo-benchmark.github.io/
- Repositorio GitHub: https://github.com/THUSI-Lab/GameDojo
- Articulo principal en arXiv: https://arxiv.org/abs/2611.30771
- Articulo en Hugging Face Papers: https://huggingface.co/papers/2611.30771
- Articulos adicionales citados en los metadatos: https://arxiv.org/abs/2605.09965, https://arxiv.org/abs/2610.28698, https://arxiv.org/abs/2611.18397
