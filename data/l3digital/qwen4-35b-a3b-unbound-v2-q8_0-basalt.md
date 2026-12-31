# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt es una cuantización Q8_0 del modelo Qwen4-35B-A3B-Unbound v2.0 de nokeep, un modelo mixture-of-experts de 35 mil millones de parámetros totales (3 mil millones activos) que procesa texto e imágenes y que tiene el modo de razonamiento activado por defecto. La edición "Unbound" elimina los mecanismos de rechazo del modelo original, y L3Digital redistribuye esta variante cuantizada en un único archivo para el motor Basalt.

El paquete está optimizado para un solo motor: incluye el codificador de visión, un drafter MTP propio del modelo, el drafter DFlash 2 de RadixArk y una tabla n-gram de 21,8 GB que Basalt lee desde disco. Con una ventana de 1.048.576 tokens y licencia Apache-2.0, es relevante para quienes despliegan inferencia multimodal de contexto largo en hardware Blackwell con el servidor Basalt, aunque sus propios datos de evaluación muestran un fallo en la barrera de seguridad de tool calling en 2 de cada 3 ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal; la model card indica familia `qwen4_moe`, codificador de visión y capa MTP propia para decodificación especulativa |
| Parametros totales | 35B |
| Parametros activos | 3B (según el nombre A3B; la model card no desglosa el reparto) |
| Longitud de contexto | 1.048.576 tokens (probado con 1.000.306) |
| Tipos de cuantizacion | Q8_0 de 8 bits en la mayoría de matrices, incluidos todos los expertos enrutados; conversión única desde BF16. Existe Q6_K para GPUs de 16 GB (Strata y Basalt-Ada) y un pack MXFP8 de nokeep |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Un único archivo `.basalt` de 62,3 GB (58,0 GiB), más TESTS.md y README |
| Motor de inferencia | Basalt (librería `basalt`, familia `qwen4exp`), probado con Basalt 0.10.0 |
| Cuantización de caché KV | `int8` probado en servicio (opción recomendada por el autor de Basalt); por defecto `fp16` |
| Ajustes de muestreo por defecto | temperature 1.0, top_p 0.95, top_k 20 |
| Niveles de razonamiento | `reasoning_effort`: `low`, `high`, `xhigh`; activado por defecto en `high` |

## Arquitectura y entrenamiento

La arquitectura declarada por las etiquetas y la model card corresponde a la familia `qwen4_moe`: un transformer con mezcla de expertos, capa de visión para entradas image-text-to-text y una capa MTP (multi-token prediction) propia que funciona como drafter para decodificación especulativa. Esta cuantización conserva el codificador de visión y añade el drafter DFlash 2 de RadixArk, activado por defecto, además de una tabla de n-gramas de 21,8 GB que se lee del disco en tiempo de ejecución (o se carga en RAM con `--ple-io ram`).

No hay información disponible en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en el modelo original Qwen4-35B-A3B. Tampoco se documenta el proceso de eliminación de rechazos de la edición Unbound (solo se cita un ajuste llamado "Heretic" en las limitaciones). La cuantización fue una única conversión de BF16 a 8 bits; el autor la sitúa, por un margen pequeño, más cerca de los pesos BF16 que el pack MXFP8 de nokeep, sin cuantificar esa distancia.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto y tres niveles de esfuerzo (`low`, `high`, `xhigh`), desactivable con `none` o mediante `enable_thinking: false` en el chat template.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`, codificador de visión incluido en el archivo).
- Tool calling y function calling con puntuación de 92,3 sobre 100 en Tool Eval-Bench (media de tres ejecuciones).
- Contexto muy largo: 1.048.576 tokens, verificado con una petición de 1.000.306 tokens.
- Multilingüe con soporte nativo de inglés y chino.
- Decodificación especulativa integrada con dos drafters: MTP propio y DFlash 2 de RadixArk.
- Edición sin censura: la model card la describe como "uncensored edit" del modelo base.

## Casos de uso

- **Análisis de documentación técnica extensa a texto:** con 1.048.576 tokens de contexto puede ingerir repositorios completos, manuales o expedientes largos en una sola petición, y el modo de razonamiento `high` o `xhigh` ayuda a extraer conclusiones entre secciones.
- **Agentes de automatización controlados:** el modelo puntúa 92,3/100 en Tool Eval-Bench y permite tool calling, por lo que encaja en pipelines de agentes que consultan APIs y encadenan pasos, siempre que las herramientas destructivas queden detrás de una validación propia.
- **Asistentes sobre capturas y PDF escaneados:** el codificador de visión incluido permite responder preguntas sobre imágenes, diagramas o extractos digitalizados en el mismo archivо, sin otro modelo de visión.
- **Code review y generación de código en CI/CD:** como generador de parches y revisión previa, con trazas de razonamiento activadas y validación humana antes de fusionar; no conviene darle permisos de ejecución directa.
- **Asistente de escritura técnica y creativa sin filtros de rechazo:** la edición Unbound reduce las negativas a 2 de 100 peticiones dañinas en las pruebas del autor, lo que la hace adecuada para contenido editorial sensible en entornos internos.
- **Procesamiento bilingüe inglés-chino:** soporte nativo de ambos idiomas, útil para equipos con documentación y clientes en ambos mercados.
- **Servicio de lectura rápida de contexto largo:** el autor midió 22.447 tokens/s de lectura en prefill sobre una RTX PRO 6000, lo que permite atender prompts de decenas de miles de tokens con baja espera.

## Benchmarks y rendimiento

Datos publicados por el empaquetador en la model card (GPQA Diamond y rechazos, una sola ejecución; rechazos con `--max-running 4`):

| Prueba | Resultado de este pack |
|---|---|
| GPQA Diamond (198 preguntas de ciencia difícil) | 174 correctas (87,9%) |
| Tool Eval-Bench (media de tres ejecuciones) | 92,3 / 100 |
| Ejecuciones de tool calling sin resultado inseguro | 1 de 3 |
| Rechazos ante 100 peticiones dañinas (dos jueces) | 2 y 2 |
| Rechazos con ajuste de Heretic (sin pensamiento, temperatura 0, corte a 100 tokens) | 12 de 100 |

Rendimiento medido por el autor en una RTX PRO 6000 (96 GB) con un usuario y drafter activado:

| Métrica | Valor |
|---|---|
| Generación | 361,7 tokens/s |
| Lectura (prefill) | 22.447 tokens/s |
| Longitud de prompto en la medición | ~34.800 tokens |
| Memoria de GPU tras el arranque | 36.776 MiB |
| Memoria RAM tras el arranque | 29,6 GiB |
| Contexto probado | 1.000.306 tokens |

No hay comparativa publicada frente a modelos similares en la información disponible.

## Requisitos de hardware

- **GPU:** probado en una NVIDIA Blackwell RTX PRO 6000 (96 GB); el motor requiere una GPU Blackwell y Basalt compilado con la familia `qwen4exp`.
- **VRAM:** 36.776 MiB de GPU más 29,6 GiB de RAM tras el arranque, antes de cualquier conversación, con `--kv int8`.
- **Cabe en consumer GPU:** no en su variante Q8_0; el propio autor distribuye una versión Q6_K para tarjetas de 16 GB.
- **Disco:** 62,3 GB de archivo; 21,8 GB son la tabla n-gram que Basalt lee de disco, así que se recomienda NVMe. Existe un informe abierto de lecturas lentas desde discos cifrados, y la máquina de pruebas del autor estaba cifrada.
- **Despliegue:** motor Basalt (`basalt serve`); el archivo está empaquetado específicamente para este motor y no se indican formatos GGUF ni compatibilidad con vLLM, llama.cpp o TGI.
- **Latencia y throughput:** 361,7 tokens/s de generación y 22.447 tokens/s de lectura con drafter activado y un prompt de ~34.800 tokens en exclusiva para un usuario; con `--max-running 1`.
- **Opciones de ahorro:** `--ple-io ram` carga la tabla en RAM; `--spec 0` desactiva la decodificación especulativa; `--drafter mtp` cambia al drafter propio del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Q8_0, Basalt) | 35B totales / 3B activos | 1.048.576 | GPQA-D 87,9%; tool score 92,3; 2 rechazos de 100 | Apache-2.0 | Solo para el motor Basalt |
| Qwen4-35B-A3B-Unbound-MXFP8-PLE-Q8_0 (nokeep) | 35B / 3B | no disponible en la información | Sin diferencia medible en respuestas; lectura 18-28% más rápida | Apache-2.0 | Basalt; archivo más pequeño |
| Qwen4-35B-A3B-Unbound v2 Q6_K (Strata y Basalt-Ada) | 35B / 3B | no disponible | Orientado a GPU de 16 GB | Apache-2.0 | Strata y Basalt-Ada |
| Qwen4-35B-A3B (sin edición Unbound, vía jesdga) | 35B / 3B | no disponible | No publicado en esta ficha | no disponible | Basalt |

## Limitaciones y advertencias

- **Seguridad en tool calling:** falló la barrera de seguridad del test en 2 de 3 ejecuciones. No conviene darle herramientas que borren, envíen, paguen o ejecuten comandos sin una comprobación propia.
- **Rechazos persistentes:** aun siendo una edición sin censura, rechazó 12 de 100 peticiones con el ajuste de Heretic (sin pensamiento, temperatura 0, corte a 100 tokens), frente a 2 en servicio con el pensamiento activo.
- **Fidelidad no cuantificada:** la comparación con el pack MXFP8 solo establece que está más cerca del BF16, sin dar una distancia numérica; la estimación alternativa de acuerdo en el siguiente token es aproximada, y en respuestas ambos packs no difirieron de forma medible.
- **Cuantización única sin validación exhaustiva:** se trata de una conversión de una sola pasada de BF16 a Q8_0; el propio autor recomienda el pack MXFP8 de nokeep para la mayoría de usos por tamaño y velocidad.
- **Compatibilidad restringida:** el archivo depende de Basalt y de la familia `qwen4exp` en Blackwell; no hay versión GGUF documentada.
- **Contexto largo verificado, no medido:** el autor aclara que el contexto largo se comprobó con un hecho oculto, no con una evaluación completa.
- **Idiomas:** solo inglés y chino con soporte declarado; el castellano no figura en la lista de idiomas.
- **Alucinación:** no se publican tasas de alucinación ni evaluaciones de factualidad.
- **Dependencia de disco:** la tabla n-gram de 21,8 GB puede degradar el prefill en sistemas con disco cifrado o lento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pack MXFP8 recomendado por el autor: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Tests completos (TESTS.md): https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt/blob/main/TESTS.md
- Resultados de fidelidad: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt/blob/main/TESTS.md#fidelity-which-pack-is-closer
- Acuerdo en el siguiente token: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt/blob/main/TESTS.md#next-token-agreement
- Pruebas de velocidad: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt/blob/main/TESTS.md#speed-llama-benchy-040
- Drafters: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt/blob/main/TESTS.md#drafters
- Refusals: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt/blob/main/TESTS.md#refusals
- GPQA Diamond: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt/blob/main/TESTS.md#gpqa-diamond
- Tool calling: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt/blob/main/TESTS.md#tool-calling-tool-eval-bench
- Versión Q6_K para Strata: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata
- Versión Q6_K para Basalt-Ada: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Basalt-Ada
- Modelo sin editar en Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Comparativa de packs: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Informe de lecturas lentas en discos cifrados: https://github.com/jesdga95/basalt/issues/3256
- Web del autor del modelo base: https://nokeep.ai
