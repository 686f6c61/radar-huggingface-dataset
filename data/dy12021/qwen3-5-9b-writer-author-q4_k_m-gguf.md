# dy12021/Qwen3.5-9B-Writer-Author-Q4_K_M-GGUF

## Resumen

`dy12021/Qwen3.5-9B-Writer-Author-Q4_K_M-GGUF` es un modelo de generacion de texto en chino especializado en escritura creativa (original y continuacion), derivado de `Qwen/Qwen3.5-9B-Base` mediante un ajuste fino QLoRA por segmentos y posterior cuantizacion a Q4_K_M. Lo publica el usuario `dy12021` bajo licencia Apache 2.0 y esta orientado a la generacion de narrativa en chino: relatos, dialogos multi-turno y continuacion de textos existentes.

El modelo resuelve un problema concreto: disponer de un generador de prosa en chino que responda a instrucciones de escena (relaciones entre personajes, punto de vista narrativo, punto de corte) sin necesidad de aportar un borrador previo. Se distribuye como un unico archivo GGUF de 5.681.010.560 bytes (unos 5,68 GB), cargable con versiones de `llama.cpp` que soporten Qwen3.5 (el autor indica la build b13141).

Es relevante ahora porque demuestra un flujo completo de personalizacion de un modelo base de 9B: QLoRA, optimizacion con politica en linea (PPO) asistida por un discriminador independiente y cuantizacion a Q4_K_M para inferencia local. El repositorio solo contiene el modelo de texto; no incluye vision, audio ni la interfaz `/v1/express` del proyecto asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B-Base); no se detalla en la model card |
| Parametros totales | No disponible (el nombre indica 9B, pero no se verifica en la informacion proporcionada) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-9B-Writer-Author-Q4_K_M.gguf`, 5.681.010.560 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B-Base` y se ajusta mediante QLoRA por segmentos; tras el ajuste se fusionan los adaptadores y se cuantiza el resultado a Q4_K_M. La model card no detalla la arquitectura interna del base (tipo de atencion, capas, dimensiones) ni el numero de tokens de entrenamiento.

El entrenamiento incluye optimizacion con politica en linea (PPO) sobre el checkpoint publicado `author-ppo-d2600`, en la que un discriminador independiente y restricciones de tarea puntuan candidatos generados para un mismo enunciado. El autor advierte que las cifras de entrenamiento recogidas en su repositorio de resultados corresponden al proyecto en su conjunto, no exclusivamente a este checkpoint. El repositorio solo distribuye el modelo de texto; la logica adicional del servicio experimental (interfaz `/v1/express`) no forma parte del GGUF.

## Capacidades

- Generacion de texto narrativo en chino a partir de un titulo, un inicio o una escena.
- Continuacion de textos existentes: el autor indica que se pegue el fragmento previo tras la marca "开头已经有了，往下写：".
- Dialogo multi-turno y escritura de escenas con varios personajes.
- Generacion por escenas para textos largos, con verificacion manual de personajes y linea temporal por parte del usuario.
- Modo de razonamiento desactivable mediante `chat_template_kwargs.enable_thinking: false` (etiquetas think propias de la familia Qwen3.5).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni otras modalidades.

## Casos de uso

- Generacion de relatos cortos en chino: a partir de un enunciado con relaciones entre personajes, punto de vista y punto de corte, el modelo produce prosa directamente sin borrador previo, que es el flujo para el que fue entrenado.
- Continuacion de novelas o seriales: pegando el fragmento previo tras la marca indicada por el autor, el modelo prolonga la narracion manteniendo el tono; el autor recomienda generar por escenas y revisar coherencia de personajes y cronologia.
- Escritura de dialogos: el ejemplo de la model card pide un dialogo padre-hijo de menos de 150 caracteres sobre una mudanza; el modelo responde con turnos de conversacion, util para guiones o ficcion dialogada.
- Generacion de variantes de una misma escena: con `temperature` ajustable (el ejemplo usa 0 para decodificacion greedy) se pueden producir distintas versiones de una escena para seleccion posterior.
- Prototipado de asistentes de escritura en chino: el modelo expone una API compatible con OpenAI (`/v1/chat/completions`) via `llama-server`, lo que permite integrarlo en herramientas de escritura sin infraestructura adicional.
- Inferencia local en equipos sin GPU dedicada: al ser un GGUF Q4_K_M de unos 5,68 GB, puede ejecutarse en CPU con `-ngl 0`, adecuado para pruebas y uso personal en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye un unico ejemplo de salida en decodificacion greedy y el propio autor advierte que no permite estimar la tasa de exito; ademas senala que en ese ejemplo la referencia a "电脑" y "电脑包" resulta poco clara y que en temas realistas pueden aparecer detalles inventados.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 5,68 GB; la model card indica que la inferencia requiere memoria adicional, sin cifra concreta.
- GPU recomendadas: no disponible. El autor no especifica modelos de GPU; solo indica que si falta VRAM se reduzca `-ngl` y que en CPU pura se use `-ngl 0`.
- Cabe en GPU de consumo: no disponible como afirmacion del autor; por tamano de archivo (5,68 GB) requeriria al menos una GPU con esa capacidad mas overhead, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: `llama.cpp` (build b13141 probada por el autor) mediante `llama-server`; el modelo es compatible con endpoints (`endpoints_compatible` en los tags). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. El ejemplo de despliegue usa `-c 4096 -ngl 99 --jinja` y `max_tokens: 320`, sin mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, y no se identifican alternativas equivalentes en la documentacion del repositorio.

## Limitaciones y advertencias

- Solo soporta chino (`zh`); no se documenta capacidad multilingue.
- El autor reconoce que en el ejemplo publicado hay referencias poco claras ("电脑" frente a "电脑包") y que pueden aparecer detalles ficticios en temas realistas.
- La decodificacion greedy del ejemplo no permite estimar la tasa de exito del modelo.
- El repositorio solo contiene el modelo de texto: no incluye la interfaz `/v1/express` ni la logica del servicio experimental del proyecto `chinese-writer-skill`.
- Las cifras de entrenamiento del repositorio de resultados corresponden al proyecto en su conjunto, no exclusivamente a este checkpoint.
- El conteo de parametros no esta verificado en la informacion proporcionada; no deben inferirse tamano de pesos ni VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse `LICENSE` y `NOTICE` del repositorio para las modificaciones y atribuciones.
- El modelo se publica con 3 descargas y 0 likes; no hay evidencia de validacion por parte de la comunidad.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que dependan de esas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dy12021/Qwen3.5-9B-Writer-Author-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Proyecto de skill asociado: https://github.com/dy12021/chinese-writer-skill
- Registro de entrenamiento y comparativa de escenas: https://github.com/dy12021/chinese-writer-skill/blob/main/RESULTS.md
- `llama.cpp` (releases, build b13141 probada): https://github.com/ggml-org/llama.cpp/releases
