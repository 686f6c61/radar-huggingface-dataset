# houlahoula/houla-iron-maiden-0.8b-GGUF

## Resumen

houla-iron-maiden-0.8b es un modelo de lenguaje de 752 millones de parametros derivado de Qwen/Qwen3.5-0.8B mediante un ajuste fino con LoRA (rank 32, 3 epocas, learning rate 0.0002) sobre un corpus tematico centrado en la banda britanica de heavy metal Iron Maiden: datos sobre sus miembros, discografia, canciones, giras y las historias detras de los temas, ademas de letras originales escritas en el estilo del grupo. Lo desarrolla el usuario houlahoula como proyecto de fan no oficial, sin vinculacion con la banda ni su management.

El modelo resuelve un problema acotado: ofrecer respuestas rapidas y localizables sobre un dominio muy concreto en un tamano que cabe en practicamente cualquier equipo. El corpus de entrenamiento se genero por destilacion desde un modelo profesor mayor (mistral-small-latest), que redacto 1520 respuestas a partir de una ficha de hechos y una guia de estilo, repartidas por categorias (banda 80, miembros 200, albumes 240, canciones 200, directos 120, composicion 600, preguntas trampa 80).

La innovacion tecnica destacable es la recuperacion del cabezal MTP (Multi-Token Prediction) de Qwen3.5 tras el ajuste fino. Al fusionar el adaptador LoRA con transformers, la capa MTP se pierde, y el cabezal original predice peor sobre el modelo ajustado. El autor lo reentrena con el modelo congelado para que aprenda a predecir la salida de este modelo concreto, habilitando decodificacion especulativa en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5) con cabezal MTP para decodificacion especulativa |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (cabezal MTP), Q4_K_M con MTP integrado en Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 752 millones de parametros. Sobre el se aplico un ajuste fino supervisado con LoRA de rank 32 durante 3 epocas con learning rate 0.0002, tras lo cual el adaptador se fusiono con los pesos base y el resultado se cuantizo a Q4_K_M. El razonamiento esta desactivado: la plantilla de chat nunca abre un bloque con etiquetas think.

El corpus de entrenamiento consta de 1520 respuestas generadas por el modelo profesor mistral-small-latest a partir de una ficha de hechos y una guia de estilo sobre Iron Maiden. No se emplearon letras reales de la banda: las canciones del corpus son textos originales que imitan la estructura, el narrador, los temas y las imagenes caracteristicas del grupo. La innovacion principal es el reentrenamiento del cabezal MTP: con el modelo ajustado congelado, el cabezal aprende a predecir lo que este modelo escribe, mediante divergencia KL sobre las respuestas del corpus y un learning rate bajo. La aceptacion medida en 60 ejemplos reservados (10597 tokens) sube del 64% del cabezal original al 70% del reentrenado.

## Capacidades

- Generacion de texto conversacional en ingles sobre Iron Maiden: hechos de la banda, miembros, albumes, canciones, giras e historias detras de los temas.
- Composicion de letras originales en el estilo de la banda (estructura, narrador, tematica e imagenes), sin reproducir letras reales.
- Respuesta a preguntas factuales del dominio, incluidas preguntas trampa incluidas en el corpus de entrenamiento.
- Decodificacion especulativa mediante cabezal MTP reentrenado, con ganancia de velocidad dependiente del hardware.
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Consulta rapida de discografia: un aficionado pregunta que album siguio a Piece of Mind o quien compuso un tema concreto y obtiene respuesta en milisegundos en local, sin depender de la nube.
- Generacion de letras homenaje: compositores o creadores de contenido piden textos originales en el estilo del grupo para proyectos propios, con la ventaja de que el modelo no reproduce letras con derechos.
- Chatbot tematico para una comunidad de fans: integrado en un bot de Discord o Telegram, gestiona conversaciones multi-turno sobre la banda con una ventana de 8192 tokens.
- Prototipado de asistentes de nicho: sirve como banco de pruebas para validar pipelines de ajuste fino con LoRA y destilacion desde un modelo profesor antes de escalar a modelos mayores.
- Demostracion de decodificacion especulativa: util como ejemplo didactico de reentrenamiento de cabezales MTP y comparacion de aceptacion entre cabezal original y reentrenado en llama.cpp.
- Inferencia en hardware modesto: al ocupar aproximadamente 1,4 GB en Q4_K_M, puede desplegarse en equipos sin GPU dedicada para tareas de generacion de texto de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de velocidad y aceptacion de decodificacion especulativa en llama-server con 12 prompts, decodificacion greedy y maximo de 400 tokens:

| Variante | tok/s | Aceleracion | Borradores | Aceptados | Aceptacion | Mismo texto |
|---|---|---|---|---|---|---|
| baseline | 366,9 | x1,00 | — | — | — | 12/12 |
| n-gram | 366,6 | x1,00 | — | — | — | 12/12 |
| MTP original | 317,1 | x0,86 | 342 | 147 | 43% | 11/12 |
| MTP reentrenado | 355,8 | x0,97 | 309 | 159 | 51% | 11/12 |
| MTP integrado | 369,8 | x1,01 | 309 | 159 | 51% | 11/12 |

En la medicion offline sobre 60 ejemplos reservados (10597 tokens), la aceptacion del cabezal original es del 64% y la del reentrenado del 70%. El autor advierte que ambas cifras no son comparables entre si porque llama-server descarta el resto del borrador al primer fallo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,4 GB para el archivo Q4_K_M; el bundle con MTP integrado ocupa un tamano similar pero con la capa del cabezal en Q8_0.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (GTX 1050 Ti en adelante, RTX 3060, RTX 4090) e incluso en equipos integrados.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama y llama.app, segun la model card.
- Latencia y throughput: 366,9 tok/s en la configuracion baseline medida por el autor; la decodificacion especulativa con cabezal reentrenado alcanza x0,97 y el bundle x1,01, por lo que la ganancia depende del hardware y debe medirse en cada equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| houla-iron-maiden-0.8b | 752 M | 8192 | en | apache-2.0 | GGUF | Ajuste tematico Iron Maiden con MTP reentrenado |
| Qwen/Qwen3.5-0.8B (base) | 752 M | no disponible | multilingue | apache-2.0 | safetensors, GGUF | Modelo generalista sin especializacion tematica |
| mistral-small-latest (profesor) | no disponible | no disponible | multilingue | no disponible | API | Modelo profesor usado para destilar el corpus |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoria mas alla de la relacion con su modelo base.

## Limitaciones y advertencias

- Modelo pequeno: puede confundir fechas, formaciones o listas de canciones y afirmarlas con seguridad; conviene verificar los hechos antes de usarlos.
- Las canciones generadas imitan un estilo y no son letras reales de la banda; no deben presentarse como tales.
- Riesgo de alucinacion inherente a un modelo de 752 millones de parametros ajustado sobre un corpus de 1520 respuestas.
- Capacidad multilingue limitada al ingles; las preguntas en otros idiomas pueden degradar la calidad.
- Proyecto de fan no oficial, sin vinculacion ni respaldo de Iron Maiden ni de su management.
- La licencia apache-2.0 permite uso comercial, pero el contenido tematico sobre la banda puede estar sujeto a derechos de marca; el autor no ofrece garantias al respecto.
- La ganancia de la decodificacion especulativa no es universal: en la propia medicion del autor, el cabezal original rinde por debajo del baseline (x0,86) y el reentrenado apenas empata (x0,97), por lo que debe medirse en el hardware de destino.
- Las herramientas que no reconocen cabezales MTP pueden rechazar el archivo con el prompter integrado.

## Enlaces

- Hugging Face: https://huggingface.co/houlahoula/houla-iron-maiden-0.8b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
