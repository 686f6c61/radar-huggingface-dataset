# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF es la version cuantizada en formato GGUF del modelo multimodal `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, desarrollado por el Allen Institute for AI (allenai) y convertida a GGUF por el usuario divinetribe. Se trata de un modelo de 9.197 millones de parametros con arquitectura `Qwen3_5ForConditionalGeneration`, disenado para tareas de image-text-to-text (entrada de imagen y texto, salida de texto) y pensado para ejecutarse en llama.cpp y todo su ecosistema (Ollama, LM Studio, Jan, koboldcpp, llama-server).

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de ~9B en hardware de consumo (Nvidia, AMD, Apple Silicon o incluso CPU), incluyendo vision mediante un archivo proyector `mmproj` separado. El repositorio ofrece cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q6_K y Q8_0) con tamanos que van de 5,8 GB a 9,8 GB, lo que facilita el despliegue local en equipos con 16-24 GB de RAM o VRAM.

El modelo base fue ajustado con SFT (supervised fine-tuning) por allenai, y esta variante mantiene la licencia `other` del original. No se dispone de informacion sobre el dataset de entrenamiento ni sobre el numero de tokens utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); tambien existe build MLX 4-bit separada |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai) |
| Formato de pesos | GGUF (llama.cpp); proyector de vision en `mmproj-...-F16.gguf` |
| Tamano del repo | 59,0 GB |
| Libreria | gguf |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `Qwen3_5ForConditionalGeneration`, una familia de transformers multimodales que combina un backbone de lenguaje con un codificador de vision y un proyector para alinear representaciones imagen-texto. El modelo base `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026` fue sometido a un ajuste supervisado (SFT) por parte de allenai; sin embargo, no se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La conversion a GGUF se realizo con llama.cpp (commit `859587a`) mediante `convert_hf_to_gguf.py` a BF16 y posteriormente `llama-quantize`. La parte de vision requiere cargar el archivo proyector `mmproj-LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-F16.gguf` junto al modelo principal; en LM Studio y Ollama se detecta automaticamente desde el repositorio, mientras que en llama.cpp debe pasarse explicitamente con `--mmproj`. Existe tambien una build MLX 4-bit separada para Apple Silicon.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Comprension de imagenes (image-text-to-text): descripcion de escenas, identificacion de formas, colores y texto presente en la imagen.
- Razonamiento aritmetico basico (verificado con la pregunta "17 x 23" -> 391 en las pruebas del autor).
- Capacidad multimodal: entrada combinada de imagen y texto.
- Soporte de despliegue via llama.cpp, Ollama, LM Studio, Jan, koboldcpp y llama-server.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de informacion sobre tool calling, function calling, modo thinking, audio u otras capacidades avanzadas.

## Casos de uso

- Asistente local multimodal en escritorio: el modelo puede procesar capturas de pantalla o imagenes junto con preguntas en lenguaje natural, ejecutandose en un portatil con 16 GB de RAM (Q4_K_M) o 24 GB (Q8_0), lo que lo hace adecuado para flujos de trabajo offline sin enviar datos a la nube.
- Descripcion automatica de imagenes en pipelines de accesibilidad: dado un lote de imagenes, el modelo genera descripciones textuales que pueden alimentar alt-text o indices de busqueda; el proyector `mmproj` permite integrarlo en llama-server con una unica llamada multimodal.
- Analisis de documentos con imagenes embebidas: al soportar entrada image-text-to-text, puede extraer texto y contexto visual de capturas o diagramas en procesos de revision documental.
- Prototipado de agentes conversacionales locales: con 9B de parametros y cuantizacion Q4_K_M, cabe en GPUs de consumo (RTX 4090, Apple M-series con 16 GB unificados) y sirve para iterar sobre prompts y flujos de chat antes de pasar a modelos mayores.
- Evaluacion rapida de modelos multimodales en investigacion: el repositorio ofrece cuatro cuantizaciones con tamanos y velocidades documentadas, lo que permite comparar el impacto de la cuantizacion en calidad (Q4_K_M vs Q8_0) sobre una misma tarea de vision y texto.
- Despliegue en entornos con CPU o GPU AMD: al ser GGUF compatible con ROCm y Vulkan, puede ejecutarse en estaciones de trabajo sin CUDA, con llama-server y el proyector de vision cargado, para tareas de clasificacion o descripcion de imagenes de baja latencia.
- Uso en aplicaciones de escritorio tipo LM Studio/Jan: el modelo se integra como backend local para interfaces de chat con soporte de imagenes, sin requerir infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor documenta unicamente dos pruebas cualitativas ejecutadas en llama-server sobre un MacBook Pro M5 de 128 GB con decodificacion greedy:

| Prueba | Resultado | Estado |
|---|---|---|
| Texto: "What is 17 times 23? Reply with just the number." | 391 | pass |
| Vision: descripcion de imagen (circulo rojo, cuadrado azul, texto "MLX 42") | Descripcion correcta de formas, colores y texto | pass |

Rendimiento medido en Apple M5 (128 GB) segun el autor:

| Cuantizacion | Tamano | Memoria recomendada | Velocidad texto | Velocidad con imagen |
|---|---|---|---|---|
| Q4_K_M | 5,8 GB | 16 GB | 20,0 tok/s | 31,6 tok/s |
| Q5_K_M | 6,7 GB | 16 GB | 37,6 tok/s | no disponible |
| Q6_K | 7,6 GB | 16 GB | 17,4 tok/s | no disponible |
| Q8_0 | 9,8 GB | 24 GB | 10,5 tok/s | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 16 GB para Q4_K_M, Q5_K_M y Q6_K; 24 GB para Q8_0 (segun la tabla del autor).
- GPU recomendadas: no se especifican modelos concretos, pero el autor indica compatibilidad con Nvidia (CUDA), AMD (ROCm/Vulkan), Apple (Metal) y CPU.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090 o Apple Silicon con memoria unificada de 16 GB); las cuantizaciones Q4_K_M y Q5_K_M son las mas adecuadas para 16 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/divinetribe/...:Q4_K_M`), LM Studio, Jan, koboldcpp; build MLX 4-bit separada para Apple Silicon.
- Requisito adicional para vision: cargar el archivo `mmproj-LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-F16.gguf` (en llama.cpp con `--mmproj`).
- Latencia y throughput estimados: 20,0 tok/s en texto y 31,6 tok/s con imagen para Q4_K_M en M5; 37,6 tok/s en Q5_K_M; 17,4 tok/s en Q6_K; 10,5 tok/s en Q8_0 (todas en texto sobre M5).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el propio repositorio menciona la variante MLX 4-bit del mismo modelo (`divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit`) como alternativa para Apple Silicon, pero no se ofrecen datos comparativos de rendimiento frente a otros modelos de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B (GGUF, este) | ~9,2B | no disponible | other | GGUF | Hugging Face (divinetribe) |
| LitAgent-Single-SFT-9B (MLX 4-bit) | ~9,2B | no disponible | other | MLX | Hugging Face (divinetribe) |
| Modelo base allenai | ~9,2B | no disponible | other | safetensors (presumible) | Hugging Face (allenai) |

## Limitaciones y advertencias

- Licencia `other`: es necesario revisar los terminos del modelo base `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026` antes de cualquier uso comercial, ya que la ficha no detalla las restricciones concretas.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de errores en tareas de razonamiento o vision.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones largas ni el limite maximo de tokens de entrada.
- La parte de vision depende de cargar correctamente el archivo `mmproj`; sin el, el modelo funciona solo como modelo de texto.
- Las pruebas documentadas por el autor son cualitativas (dos preguntas) y no sustituyen una evaluacion sistematica; el rendimiento en produccion puede variar.
- El repositorio ocupa 59,0 GB en total, por lo que la descarga completa requiere espacio en disco considerable aunque solo se use una cuantizacion.
- No hay informacion sobre tool calling ni integracion con agentes, por lo que no debe asumirse su soporte en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante MLX 4-bit: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
