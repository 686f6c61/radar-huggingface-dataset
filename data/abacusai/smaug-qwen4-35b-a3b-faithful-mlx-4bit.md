# abacusai/Smaug-Qwen4-35B-A3B-Faithful-MLX-4bit

## Resumen

Smaug-Qwen4-35B-A3B-Faithful-MLX-4bit es la compilacion cuantizada a 4 bits en formato MLX del modelo Smaug-Qwen4-35B-A3B-Faithful, desarrollado por Abacus.AI. Se trata de una modificacion de `Qwen/Qwen4-35B-A3B` en la que se ha fusionado un DIAL (Dynamic Inference-Time Activation Levels), es decir, un pequeno fichero de niveles de activacion que altera el comportamiento del modelo sin necesidad de un fine-tune, un adaptador o un system prompt. El resultado declarado es una reduccion de la tasa de alucinacion medida con HHEM sobre el conjunto publico de Vectara del 5.49 % al 0.60 %.

El modelo combina una arquitectura MoE (`qwen4_moe`) con capacidades de vision, ya que su pipeline es `image-text-to-text`. La nomenclatura indica 35B de parametros totales y aproximadamente 3B activos por token, aunque el recuento de parametros de Hugging Face figura como no verificado. Esta build concreta esta pensada para Mac con Apple silicon: los pesos ocupan 32.14 GB en el repositorio y se generaron con cuantizacion afin de 4 bits y grupo de 64 desde los pesos bf16 usando mlx-vlm 0.8.6 y MLX 0.33.0, manteniendo el codificador de vision en bf16.

Su relevancia para desarrolladores es doble: por un lado, ofrece un mecanismo de control de fidelidad en tiempo de inferencia (DIAL) aplicable a tareas de resumen y respuesta condicionada a una pasaje, con las etiquetas think desactivadas; por otro, demuestra un flujo de despliegue local en hardware Apple con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`qwen4_moe`), con codificador de vision; idioma de inferencia multimodal (`image-text-to-text`) |
| Parametros totales | 35B segun la nomenclatura del nombre (recuento de parametros sin verificar) |
| Parametros activos | ~3B segun la nomenclatura del nombre (no disponible como dato verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin, group size 64; codificador de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (32.14 GB en la build 4-bit; existe build 8-bit de 59.88 GB) |

## Arquitectura y entrenamiento

El modelo base `Smaug-Qwen4-35B-A3B-Faithful` parte de `Qwen/Qwen4-35B-A3B`, un transformer con bloques de mezcla de expertos (MoE). Sobre esos pesos Abacus.AI fusiona un DIAL (Dynamic Inference-Time Activation Levels): un conjunto de niveles de activacion por capa que modula el comportamiento del modelo en tiempo de inferencia. No se trata de un adaptador LoRA ni de un fine-tune adicional; segun la model card, no requiere system prompt ni reentrenamiento. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Esta build 4-bit se obtiene cuantizando los pesos bf16 del repositorio principal con mlx-vlm 0.8.6 y MLX 0.33.0 mediante cuantizacion afin de 4 bits con group size 64. El codificador de vision se conserva en bf16 y la cabeza de prediccion multi-token (multi-token-prediction head) no esta incluida en esta build. El tokenizer procede de `tokenizer-compat` del repositorio principal, por lo que no hace falta codigo remoto. La parada de razonamiento se controla con las etiquetas think y un flag `--no-enable-thinking`; los numeros de la portada se miden con thinking desactivado.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato `conversational`.
- Comprension y descripcion de imagenes (`image-text-to-text`) mediante el codificador de vision en bf16.
- Sumarizacion fiel a un pasaje proporcionado, con la tasa de alucinacion reducida declarada por el autor.
- Generacion condicionada a contexto largo: no disponible el valor exacto de ventana.
- Soporte de tool calling: la model card menciona que se probaron peticiones con tool call en MLX; el formato concreto de herramientas no esta documentado en la informacion disponible.
- Modo razonamiento controlable: thinking activado o desactivado mediante la etiqueta think y el flag `--no-enable-thinking`.
- Servidor compatible con OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Resumen con control de fidelidad: en un pipeline de extraccion de puntos clave de contratos o informes regulatorios, se alimenta al modelo con el pasaje y se desactiva el razonamiento para obtener resumenes ajustados al texto fuente, aprovechando la reduccion declarada de alucinacion en HHEM (0.60 % frente a 4.01 % del modelo sin modificar en el mismo formato MLX).
- Atencion al cliente automatizada: el modelo admite conversacion multi-turno y puede desplegarse tras un servidor OpenAI-compatible (`mlx_vlm.server`) en una Mac de escritorio o un Mac Studio, con latencias aceptables para turnos interactivos.
- Automatizacion documental con imagen: al soportar `image-text-to-text`, puede recibir capturas, facturas o formularios escaneados y devolver campos estructurados; el codificador de vision en bf16 evita degradar el OCR con la cuantizacion 4-bit aplicada solo al backbone.
- Prototipado en portatiles Apple: los 32.14 GB de pesos en MLX-4bit permiten experimentar localmente en Macs de gama alta sin GPU de servidor, integrantes de un flujo de evaluacion previo al despliegue en produccion.
- Asistentes de analisis de imagenes: descripcion de fotografias y generacion de pie de foto mediante `mlx_vlm.generate --image`.
- Servicios internos de baja concurrencia: despliegue de un endpoint local para tareas de clasificacion o resumen con datos sensibles que no deben salir de la red, siempre que el pico de memoria (~32.66 GB en una prueba corta) encaje en el hardware.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| HHEM hallucination rate, conjunto publico de Vectara (modelo principal en bf16) | 5.49 % -> 0.60 % tras fusionar el DIAL |
| HHEM hallucination rate, build MLX-4bit | 0.60 % (6 de 1005) |
| HHEM hallucination rate, modelo sin modificar en MLX | 4.01 % (40 de 997) |
| Memoria pico en prueba corta (Linux, GPU NVIDIA, MLX) | 32.655 GB |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros en la informacion disponible. La model card indica que la build no se ha probado en Mac y que los numeros de portada se midieron sobre pesos bf16 del repositorio principal.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32.14 GB de pesos en formato MLX-4bit; la prueba declarada registro un pico de 32.655 GB, y el propio autor advierte que sera mayor con entradas largas.
- GPU recomendadas: no especificadas por el autor; por tamano de pesos, se requiere hardware con al menos 48-64 GB de memoria unificada en Mac (serie M con configuraciones altas o Mac Studio), o una GPU con VRAM suficiente en Linux con MLX.
- Cabe en consumer GPU: no con 32.14 GB de pesos en GPUs de 24 GB (RTX 4090) sin offload o estructuras adicionales; si es viable en Mac de tipo workstation con memoria unificada amplia.
- Opciones de despliegue: `mlx-vlm` (`mlx_vlm.generate`, `mlx_vlm.server` en puerto 8080, OpenAI-compatible); para llama.cpp, Ollama y LM Studio existe la variante GGUF en `Smaug-Qwen4-35B-A3B-Faithful-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Faithful-MLX-4bit | 35B totales / ~3B activos (segun nomenclatura) | no disponible | MLX safetensors 4-bit, 32.14 GB | Apache-2.0 | Build para Apple silicon; HHEM 0.60 % |
| Smaug-Qwen4-35B-A3B-Faithful-MLX-8bit | 35B totales / ~3B activos | no disponible | MLX 8-bit, 59.88 GB | Apache-2.0 | Mas memoria; cuantizacion menos agresiva |
| Smaug-Qwen4-35B-A3B-Faithful-GGUF | 35B totales / ~3B activos | no disponible | GGUF | Apache-2.0 | Para llama.cpp, Ollama y LM Studio |
| Smaug-Qwen4-35B-A3B-Faithful (bf16, principal) | 35B totales / ~3B activos | no disponible | bf16 safetensors | Apache-2.0 | Modelo de referencia con DIAL fusionado |

No hay disponibles en la informacion comparativas con otros modelos fuera de la familia Smaug-Qwen4.

## Limitaciones y advertencias

- La build no ha sido probada en un Mac por el propio autor; solo se ha ejecutado en Linux con GPU NVIDIA y MLX.
- Los numeros de portada se midieron sobre pesos bf16 del modelo principal; esta build MLX-4bit reporta 0.60 % (6/1005), pero no hay resultados publicados de otras capacidades (razonamiento, codigo, matemáticas).
- La cabeza de prediccion multi-token no esta incluida, lo que puede limitar el uso de decodificacion especulativa.
- El pico de memoria declarado (32.655 GB) corresponde a una prueba corta; entradas largas pueden superar los 48 GB y forzar errores de memoria en equipos con poca RAM unificada.
- La cuantizacion a 4 bits (group size 64) afecta solo al backbone; el codificador de vision en bf16 anade memoria extra.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinacion mas alla de la metrica HHEM proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribucion; revisar `LICENSE` y `NOTICE` del repositorio principal antes de desplegar.
- El recuento de parametros de la ficha de Hugging Face figura sin verificar; no se debe deducir tamaño de pesos ni VRAM a partir de el.

## Enlaces

- Model card: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-MLX-4bit
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful
- Build MLX-8bit: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-MLX-8bit
- Build GGUF: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-GGUF
- Blog de Abacus.AI sobre DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Repositorio base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
