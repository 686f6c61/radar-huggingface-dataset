# Duckets/Tess-4.5-Qwen4-35B-A3B-Splash

## Resumen

Tess-4.5-Qwen4-35B-A3B-Splash es un empaquetado para el runtime Splash (de Inco AI) del checkpoint Duckets/Tess-4.5-Qwen4-35B-A3B-MLX-4bit, una cuantizacion MXFP4 obtenida a partir de migtissera/Tess-4.5-Qwen4-35B-A3B, un fine-tune orientado a tareas agenticas y de programacion sobre Qwen/Qwen4-35B-A3B. El modelo es un MoE multimodal (texto e imagen) con 40 capas, 256 expertos con 8 activos por token y una tabla PLE de n-gramas de 20,5B. El autor del empaquetado es Duckets y la licencia declarada es Apache 2.0.

El paquete no modifica los pesos: anade un sidecar `splash-prep.json` con la familia, el drafter recomendado y los parametros de muestreo, ademas del README, y elimina la cabeza MTP (0 claves `mtp`). El repo ocupa 30,4 GB en 6 shards con safetensors y 333 claves del tower de vision. Su relevancia actual es que permite ejecutar con decodificacion especulativa (DFlash2) un MoE multimodal de 35B en Mac con Apple Silicon mediante MXFP4, aunque la verificacion end-to-end de este paquete concreto no se habia completado en el momento de su publicacion.

El uso de referencia del paquete es `splash serve --model Duckets/Tess-4.5-Qwen4-35B-A3B-Splash`, con soporte de familia introducido en Splash 1.7.6 y empaquetado en LM Studio 18.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe), 40 capas, 256 expertos / 8 activos por token, tower de vision con 333 claves, tabla PLE de n-gramas de 20,5B |
| Parametros totales | 35B en la denominacion del modelo; no se desglosa un conteo verificado |
| Parametros activos | 8 expertos por token de 256; no se publica la cifra de parametros activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4,346 bits por peso; routers/gates en 8-bit affine) |
| Idiomas soportados | Ingles segun el tag de la model card; no hay lista detallada disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout mlx_vlm, 6 shards, 2.449 claves: 2.116 `language_model.`, 333 de vision, 240 `switch_mlp`, 0 `mtp`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un MoE con 40 capas y 256 expertos, de los que 8 se activan por token, con capacidad multimodal (pipeline `image-text-to-text`). Sobre ese base, Migel Tissera (migtissera) construyo Tess-4.5-Qwen4-35B-A3B como fine-tune orientado a agentic coding, y Duckets lo convirtio de BF16 a MXFP4 con mlx-vlm 0.8.6, manteniendo routers y gates en 8-bit affine. El paquete Splash conserva el mismo layout de ficheros y solo anade `splash-prep.json` y el README; los pesos MTP no se transportan, de modo que la decodificacion especulativa se hace con un drafter externo.

El entrenamiento no se detalla en la informacion disponible: no hay datos sobre tokens vistos, composicion del dataset ni si hubo RLHF, DPO u otra fase de alineamiento. Si se conoce el esquema de razonamiento del prompt template, que admite `low`, `high`, `xhigh` y `off` (la card del autor recomienda `high` en tres niveles) y el muestreo de familia: temperature 1.0, top_p 0.95 y top_k 20. El drafter recomendado es incoai/Qwen4-35B-A3B-DFlash2, afinado desde un Dflash2 de RadixArk con datos de contexto largo; el drafter RadixArk/RQwen4-35B-A3B-Dflash2 tambien funciona y es el que Splash selecciona automaticamente por familia en 1.7.6.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento configurable (low, high, xhigh, off).
- Comprension de imagenes: pipeline image-text-to-text y tower de vision de 333 claves, verificado localmente con una sonda de imagen solida roja.
- Programacion y tareas agenticas: el base Tess esta afinado especificamente para coding agentico.
- Tool calling en formato Qwen: se verifico la emision de una llamada a herramienta al estilo Qwen.
- Razonamiento matematico: en la verificacion local del checkpoint MLX se probo un conjunto de matematicas con resultado 391/13 correctos; no se aclara el total de items.
- Razonamiento multi-turno de larga duracion, con un caveat importante: los loops de repeticion en sesiones agenticas largas son un comportamiento conocido de la familia.
- Decodificacion especulativa lossless mediante drafter DFlash2 (no cambia la distribucion de salida, solo la velocidad).
- No se declaran capacidades de audio ni otros idiomas fuera del ingles.

## Casos de uso

- Generacion de codigo agentica en local sobre Apple Silicon: el modelo soporta tool calling y razonamiento por pasos y cabe en 30,4 GB de pesos MXFP4, lo que permite ejecutarlo en un Mac con memoria unificada alta sin GPU dedicada.
- Asistentes de programacion en IDE con tool calling: las llamadas a herramientas en formato Qwen permiten integrar el modelo en flujos de edicion de ficheros, ejecucion de tests y comandos de build mediante un orquestador.
- Revision de imagen y texto combinados: casos como describir capturas de errores, diagramas de arquitectura o UI para generar codigo o incidencias, aprovechando el tower de vision.
- Prototipado de pipelines de IA multimodal con LM Studio: el paquete de Splash en LM Studio incluye la familia `qwen4_moe`, lo que permite probar un MoE multimodal desde una interfaz de escritorio antes de integrarlo en un servicio.
- Investigacion de decodificacion especulativa: es un banco de pruebas util para comparar drafters DFlash2 (incoai frente a RadixArk) en un MoE multimodal cuantizado, con throughput de referencia de la familia de unas 191 a 202 t/s.
- Sesiones conversacionales de contexto medio con control de pensamiento: con las cuatro intensidades de razonamiento y el presupuesto de tokens de pensamiento se puede equilibrar latencia y precision en un asistente de documentacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos de evaluacion presentes son una bateria matematica con 391 aciertos y 13 fallos sobre un total no especificado, una sonda visual correcta, una generacion de codigo de 900 tokens a temperatura 0 sin bucles y una referencia de decodificacion de la familia en Splash 1.7.6 de aproximadamente 191 a 202 tokens por segundo. No hay MMLU, HumanEval, GSM8K ni comparaciones con modelos similares.

## Requisitos de hardware

- Pesos: 30,4 GB en 6 shards safetensors (MXFP4, 4,346 bits por peso con routers y gates en 8-bit affine).
- VRAM o memoria unificada estimada: por encima de los 30,4 GB de pesos hay que sumar cache KV y buffers de vision y de drafter; no se publica una cifra oficial. La verificacion local se ejecuto en un Apple M5 Max.
- GPU compatibles: el layout `mlx_vlm` y la libreria Splash apuntan a Apple Silicon; no hay datos publicados de ejecucion en A100, H100 ni RTX 4090.
- En GPU consumer: no disponible; el formato MXFP4 de mlx-vlm no es directamente portable a llama.cpp y la card indica que el comportamiento de loop tambien se reproduce en llama.cpp con el base.
- Opciones de despliegue: Splash 1.7.6 o superior (`splash serve`), LM Studio con el Splash pack 18 o mayor, y mlx-vlm 0.8.6 para cargar el checkpoint MLX subyacente. La card advierte de que LM Studio puede enrutar la carpeta a su motor MLX en lugar de a Splash.
- Latencia y throughput: aproximadamente 191 a 202 tokens por segundo de referencia para la familia en Splash 1.7.6 standalone; el throughput concreto con DFlash2 depende del drafter y no se publica.
- Presupuesto de sesion: la card recomienda limitar `max_tokens` por turno a entre 16.000 y 20.000 tokens en sesiones agenticas para acotar el coste de un posible bucle de repeticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duckets/Tess-4.5-Qwen4-35B-A3B-Splash | 35B MoE (8/256 expertos), MXFP4 | no disponible | Solo verificacion cualitativa; sin benchmarks | Apache 2.0 | Hugging Face, repo de 30,4 GB |
| migtissera/Tess-4.5-Qwen4-35B-A3B | 35B MoE, BF16 completo | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, 40 capas, 8 expertos activos | no disponible | Loop de repeticion root-caused sobre el base (2026-12-09) | no disponible en esta ficha | Hugging Face |
| Duckets/Tess-4.5-Qwen4-35B-A3B-MLX-4bit | 35B MoE, MXFP4 | no disponible | Bateria matematica 391/13, sonda visual correcta | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Bucle de repeticion en sesiones agenticas largas: es un comportamiento del modelo base Qwen4-35B-A3B que Tess hereda. Con harnesses que reinyectan el razonamiento previo en el historial (Hermes, grok-local), el modelo puede entrar en bucle dentro del bloque de razonamiento y no emitir nunca la etiqueta think de cierre. Se reproducido en Splash 1.7.8 (issue 1050) y en llama.cpp (issue 326).
- El drafter no corrige el bucle: DFlash2 es lossless y solo afecta a velocidad y tasa de aceptacion. Los mitigantes son un presupuesto de tokens de pensamiento (`--thinking-token-budget`), presence_penalty entre 1,0 y 1,5, evitar temperatura 0 en sesiones agenticas y limitar max_tokens a 16.000-20.000 por turno. No existe LoRA anti-overthinking para Qwen4.
- No servir un drafter parcheado localmente en Splash: los parches de config (`is_causal: false`, `num_target_layers: 40`) pensados para Unsloth ralentizan cada ciclo draft/verify cerca de un 47 %.
- LM Studio puede traducir mal las peticiones de esfuerzo de razonamiento (`low` o `xhigh` llegan como `medium` con pensamiento activado, observado el 2026-12-09).
- El paquete no se ha probado end-to-end con `splash serve` en el momento de la publicacion; el soporte se basa en la tabla de familias de Splash 1.7.6 y en la verificacion del paquete base en LM Studio pack 18.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero es esperable en un fine-tune conversacional sin datos de evaluacion de factualidad.
- Idioma: los tags declaran solo ingles; no hay listado de otros idiomas.
- Licencia Apache 2.0, permisiva para uso comercial, pero el estado de licencia del modelo base Qwen4 y del fine-tune intermedio no se detalla en la informacion proporcionada.
- La cabecera de conteo de parametros de Hugging Face no esta verificada y las cifras del nombre (35B, 20,5B de PLE) no deben usarse directamente para estimar VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Tess-4.5-Qwen4-35B-A3B-Splash
- Checkpoint MLX base del linaje: https://huggingface.co/Duckets/Tess-4.5-Qwen4-35B-A3B-MLX-4bit
- Fine-tune original de Tess: https://huggingface.co/migtissera/Tess-4.5-Qwen4-35B-A3B (revision 7c17f404f91ee214f9e7a123b559789876b99333)
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter recomendado: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter alternativo (seleccion automatica de Splash): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Splash (Inco AI): https://github.com/incoai/splash
- Incidencias del bucle de repeticion: incoai/splash issue 1050 y issue 326 (referenciadas en la model card; no se proporcionan URL directas)
