# gpillon/Qwen3.8-27B-trellis-2.8bpw-abliterated-ignis

## Resumen

Qwen3.8-27B-trellis-2.8bpw-abliterated-ignis es un artefacto de inferencia publicado por el desarrollador independiente gpillon para su motor propio, ignis. No es un modelo entrenado desde cero, sino una reempaquetación en 2,8 bits del modelo base huihui-ai/Huihui-Qwen3.8-27B-abliterated, una versión sin mecanismos de rechazo (abliterated) de un Qwen de 27.000 millones de parámetros. El objetivo es hacer que un modelo de ese tamaño quepa y funcione en tarjetas gráficas de 12 GB de VRAM, una clase que abarca desde la RTX 3060 12 GB hasta la RTX 5070.

El formato de pesos es un contenedor propietario `.ninfer` v2 que solo el motor ignis puede leer; no es un checkpoint de Transformers, ni safetensors, ni GGUF, ni EXL3. La cuantización utiliza el esquema trellis de ignis a 2,8 bits por peso, con un cuerpo de 11,88 GiB. La innovación principal es el reemplazo selectivo: de los 1.222 objetos del archivo, 70 matrices (capas 17 a 51, proyección down del MLP y proyección de salida de Gated DeltaNet o atención) se recuantizaron a partir de los pesos abliterated, mientras que los 1.152 restantes se copiaron byte a byte del artefacto de 12 GB original.

Es relevante porque demuestra una ruta para ejecutar modelos de 27B en hardware de consumo con contexto largo (hasta 131.072 tokens) y decodificación especulativa integrada mediante MTP y DFlash2. Ahora bien, el autor advierte explícitamente de que todas las cifras se midieron en una RTX 5090 limitada a 12 GiB de VRAM y que ninguna tarjeta real de 12 GB ha ejecutado todavía este archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet y atención; incluye torre de visión, capa MTP y drafter DFlash2 |
| Parametros totales | 27.000 millones (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (perfil rtx-12gb) |
| Tipos de cuantizacion | Trellis 2,8 bits por peso; matrices individuales con K=2, K=3 y K=4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` v2 (solo ignis); no safetensors, GGUF ni EXL3 |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.8 de 27.000 millones de parámetros con una arquitectura híbrida que combina capas Gated DeltaNet con capas de atención clásica, e incorpora una torre de visión para entrada de imágenes. Sobre ese cuerpo, huihui-ai aplicó una abliteración que elimina la dirección de rechazo en 70 matrices situadas en las capas 17 a 51, concretamente la proyección down del MLP y la proyección de salida de Gated DeltaNet o de atención. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo original.

La contribución de gpillon no es entrenamiento sino conversión y empaquetado. Cada una de las 70 matrices abliterated se recuantizó al ancho de bits que le asigna el artefacto de 12 GB, replicando la conversión propia de ExLlamaV3: K=3 en 64 matrices, K=4 en 5 y K=2 en 1. El resto de objetos (cuerpo, cabeza de salida, embeddings de tokens, capa MTP, drafter DFlash2, torre de visión, tokenizer y plantilla de chat) se copiaron sin cambios. El archivo incluye un registro de conversión en JSON con los hashes SHA-256 de origen, la receta, el valor K y el error de reconstrucción de cada matriz.

La decodificación especulativa es parte del diseño: el perfil de 12 GB usa el drafter MTP con ventana de 7 tokens, mientras que DFlash2 ofrece entre 1,31x y 1,47x más velocidad que MTP a cambio de unos 0,7 GB adicionales de memoria, lo que en una tarjeta de 12 GB reduce el contexto disponible a 49.152 tokens (o ninguno junto a un escritorio activo).

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incluida.
- Razonamiento y respuesta a instrucciones heredados del modelo Qwen3.8-27B subyacente.
- Procesamiento de imágenes mediante la torre de visión, con la torre cargada en RAM del host en el perfil de 12 GB.
- Contexto largo de hasta 131.072 tokens con el perfil rtx-12gb y drafter MTP.
- Decodificación especulativa configurable: MTP (por defecto en 12 GB) o DFlash2 en tarjetas con más memoria.
- Modo sin rechazo: el modelo no declina instrucciones dañinas por diseño (abliterated).
- Servicio mediante API compatible con OpenAI en `/v1` y Playground web en `/ui/`.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar el comportamiento de un modelo abliterated frente a su versión original, comparando respuestas ante prompts sensibles en un entorno controlado y aislado.
- Evaluación de cuantización extrema: permite medir la degradación de calidad de un 27B a 2,8 bits en tareas de razonamiento y generación, comparando contra el artefacto de 12 GB sin abliterar y contra el modelo en precisión completa.
- Despliegue local en estaciones de trabajo con GPU de 12 GB: desarrolladores que quieran un asistente conversacional de 27B en una RTX 3060 12 GB o RTX 4070, con contexto largo, usando el servidor ignis y su API compatible con OpenAI.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer y razonar sobre contenido de capturas o páginas escaneadas, con la torre en RAM del host para no consumir VRAM.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material que requiera temáticas que los modelos alineados suelen rechazar, siempre con revisión humana posterior.
- Pruebas de pipelines de decodificación especulativa: comparar MTP frente a DFlash2 en términos de throughput y consumo de contexto sobre el mismo cuerpo de pesos, útil para ajustar perfiles de despliegue.
- Base para experimentos de cuantización selectiva: el registro de conversión permite reproducir y auditar el reemplazo de las 70 matrices, sirviendo como referencia metodológica para otros artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de velocidad de decodificación especulativa: DFlash2 decodifica entre 1,31x y 1,47x más rápido que MTP, con un coste aproximado de 0,7 GB adicionales de memoria. También se indica que el pool KV con MTP alcanza 214.144 tokens frente a los 150.720 de DFlash2 bajo un presupuesto de 12 GiB en una tarjeta mayor.

## Requisitos de hardware

- VRAM: el archivo pesa 11,88 GiB; el perfil rtx-12gb está pensado para tarjetas con menos de 14 GiB de memoria.
- GPU objetivo: RTX 5070, familia RTX 4070 de 12 GB, RTX 3060 12 GB y RTX 3080 Ti (arquitecturas Ampere, Ada y Blackwell).
- Cabe en GPU de consumo de 12 GB, aunque el autor advierte de que ninguna tarjeta real de 12 GB lo ha ejecutado todavía; las cifras se simularon en una RTX 5090 limitada a 12 GiB.
- Con DFlash2 en una tarjeta de 12 GB, el contexto se reduce a 49.152 tokens sin otras aplicaciones y a ninguno junto a un escritorio activo; por eso el perfil de 12 GB usa MTP.
- Despliegue exclusivamente mediante ignis desde la versión 0.11.0, con entrada de catálogo `qwen3.8-27b-abliterated-12g` y perfil `rtx-12gb`. Hay releases para Windows (.zip), Linux (.tar.gz) y contenedor `linux/amd64`.
- Comandos de arranque: `ignis-server model download qwen3.8-27b-abliterated` y `ignis-server --model-id qwen3.8-27b-abliterated`; para forzar el perfil en una tarjeta mayor, `--profile rtx-12gb --vram-budget-bytes 12884901888`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` solo lo lee ignis.
- Latencia y throughput: no disponibles más allá del factor 1,31x-1,47x de DFlash2 frente a MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpillon/Qwen3.8-27B-trellis-2.8bpw-abliterated-ignis | 27B | 131.072 | `.ninfer` (ignis) | Apache 2.0 | Hugging Face, 0 descargas |
| gpillon/Qwen3.8-27B-trellis-2.8bpw-ignis | 27B | 131.072 | `.ninfer` (ignis) | Apache 2.0 | Hugging Face (artefacto de 12 GB sin abliterar) |
| gpillon/Qwen3.8-27B-trellis-3bpw-abliterated-ignis | 27B | no disponible | `.ninfer` (ignis) | Apache 2.0 | Hugging Face (build para 16 GB) |
| gpillon/Qwen3.8-27B-nvfp4full-dflash2-abliterated-NInfer | 27B | no disponible | `.ninfer` (ignis) | Apache 2.0 | Hugging Face (build para 32 GB Blackwell) |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | safetensors (Transformers) | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El modelo no rechaza instrucciones dañinas: la abliteración elimina la dirección de rechazo. Es imprescindible colocar barreras de seguridad en la capa de aplicación o de herramientas y no exponerlo directamente a usuarios no confiables.
- Riesgo elevado de contenido dañino, ofensivo o ilegal si se usa sin supervisión; no apto para producción orientada al público sin moderación externa.
- Todas las métricas de memoria y contexto son simuladas en una RTX 5090 con presupuesto de 12 GiB; ninguna tarjeta real de 12 GB ha ejecutado el archivo (incidencia gpillon/ignis#639).
- El contexto real en una tarjeta de 12 GB puede ser muy inferior al nominal de 131.072 tokens, especialmente con DFlash2 o con otras aplicaciones consumiendo VRAM.
- Formato propietario: solo funciona con ignis 0.11.0 o superior; no hay interoperabilidad con el ecosistema estándar de inferencia.
- La cuantización a 2,8 bits y la recuantización selectiva de 70 matrices pueden degradar la calidad respecto al modelo abliterated en precisión completa; no se han publicado evaluaciones de calidad.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0 declarada, pero el modelo base y la abliteración upstream pueden arrastrar condiciones adicionales no detalladas en la información disponible.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpillon/Qwen3.8-27B-trellis-2.8bpw-abliterated-ignis
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Artefacto de 12 GB sin abliterar: https://huggingface.co/gpillon/Qwen3.8-27B-trellis-2.8bpw-ignis
- Build para tarjetas de 16 GB: https://huggingface.co/gpillon/Qwen3.8-27B-trellis-3bpw-abliterated-ignis
- Build para 32 GB Blackwell: https://huggingface.co/gpillon/Qwen3.8-27B-nvfp4full-dflash2-abliterated-NInfer
- Repositorio del motor ignis: https://github.com/gpillon/ignis
- Última release de ignis: https://github.com/gpillon/ignis/releases/latest
- Guía para agentes de IA: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Documentación completa en Markdown: https://gpillon.github.io/ignis/llms.txt
- Página sobre la variante sin censura: https://gpillon.github.io/ignis/guides/uncensored/
- Incidencia sobre pruebas en tarjetas de 12 GB: https://github.com/gpillon/ignis/issues/639
