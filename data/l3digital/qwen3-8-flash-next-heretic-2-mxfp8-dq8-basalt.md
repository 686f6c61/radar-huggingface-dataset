# L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt

## Resumen

Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt es un pack de pesos cuantizado del modelo Qwen3.8-Flash-Next-heretic-2, una edición "decensored" (abliterated) del MoE multimodal Qwen3.8-Flash-Next del equipo Qwen. Lo publica L3Digital en Hugging Face como conversión independiente para el motor de inferencia Basalt, con los expertos enrutados en MXFP8 y el resto de matrices grandes en Q8_0. El modelo base tiene 125.000 millones de parámetros totales con 6.000 millones activos, 48 capas con 512 expertos cada una, y una tabla n-gram de 51.000 millones de parámetros.

El pack pesa 176,9 GiB (189,9 GB) en un único archivo e incluye el codificador de visión y dos drafters (DFlash 2 de Inco AI y el MTP propio del modelo). Está pensado para GPUs NVIDIA Blackwell: no cabe en una tarjeta de 96 GB, por lo que parte de los expertos reside en RAM del sistema. La longitud de contexto nativa es de 262.144 tokens y el pipeline declarado es image-text-to-text, con soporte de texto, modo de pensamiento, herramientas e imágenes.

Su relevancia radica en que permite ejecutar un MoE multimodal de 125B en hardware de estación de trabajo con cuantización agresiva en expertos, manteniendo una fidelidad alta frente a los pesos BF16 (divergencia KL media de 0,0257; mismo token más probable en el 94,6 % de las posiciones). La edición heretic elimina gran parte de los rechazos del modelo original, aunque el propio autor advierte de que todavía rechaza numerosas peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 48 capas con 512 expertos por capa, más tabla n-gram de 51B; multimodal (texto e imagen) |
| Parametros totales | 125B (más 51B de la tabla n-gram) |
| Parametros activos | 6B |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MXFP8 en expertos enrutados; Q8_0 en el resto de matrices grandes; caché KV en FP16 (según configuración medida) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | Pack Basalt (archivo único, librería `basalt`); repo de 189,9 GB |

## Arquitectura y entrenamiento

Se trata de un transformer con mezcla de expertos (MoE) de 125.000 millones de parámetros, con 6.000 millones activos por token, 48 capas y 512 expertos por capa. Incluye además una tabla n-gram de 51.000 millones de parámetros y un codificador de visión para entrada image-text-to-text. El modelo procede del checkpoint BF16 de trohrbaugh/Qwen3.8-Flash-Next-heretic-2, una edición "heretic" (abliterated) del Qwen3.8-Flash-Next original. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La innovación técnica de este pack es la cuantización diferencial: los expertos enrutados se convierten a MXFP8 y el resto de matrices grandes a Q8_0, con dos drafters para decodificación especulativa (DFlash 2 de Inco AI y el predictor MTP del propio modelo). La conversión se validó por muestreo frente al checkpoint original, con una divergencia KL media de 0,0257 (intervalo del 95 %: 0,0238 a 0,0277) y coincidencia del token más probable en el 94,6 % de las posiciones.

## Capacidades

- Generación de texto con modo de pensamiento activable y desactivable ("thinking on and off").
- Entrada multimodal de imágenes y texto (pipeline image-text-to-text).
- Razonamiento de varios pasos y uso de herramientas (tool calling / function calling): 91,0 de 100 de media en tres ejecuciones en ToolEval Bench.
- Agentes: los 22 checks de texto, thinking, herramientas e imágenes pasaron en Basalt 0.12.0 y 0.10.0.
- Razonamiento matemático y de dominio científico: GSM8K (primeras 200) con 194 aciertos de 200 y GPQA Diamond con 180 de 198 en este pack.
- Generación de código: HumanEval con 161 aciertos de 164 en este pack.
- Capacidades multilingües (en, zh y multilingüe declarado).
- Decodificación especulativa con DFlash 2 o MTP en Basalt 0.12.0; solo MTP en versiones anteriores.
- Edición "uncensored/abliterated": reduce rechazos, aunque no los elimina (ver Limitaciones).

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con hasta 262.144 tokens de contexto, validado con la recuperación de tres hechos ocultos en prompts de hasta 257.474 tokens.
- Análisis de documentos largos con imágenes: informes, manuales y capturas combinan texto e imagen en un único modelo con ventana de 262k tokens.
- Generación de código y asistencia a programadores: HumanEval de 161/164 y soporte de tool calling permiten integrarlo en asistentes IDE o pipelines de revisión.
- Razonamiento científico de alto nivel: GPQA Diamond de 180/198 lo hace adecuado para evaluación de preguntas de posgrado en ciencias.
- Agentes autónomos con herramientas: la puntuación de 91,0/100 en ToolEval Bench respalda flujos de llamadas a funciones, aunque el número de rechazos obliga a añadir capas de validación.
- Razonamiento matemático de dominio escolar y avanzado: GSM8K de 194/200 permite construir tutores o verificadores de problemas.
- Investigación sobre modelos abliterated: útil para estudiar el efecto de la edición "heretic" sobre la fidelidad y las tasas de rechazo, con métricas publicadas comparables (KL 0,0257).
- Despliegue de bajo coste en estación de trabajo Blackwell: pese a los 176,9 GiB del pack, la cuantización MXFP8 permite ejecutarlo con 96 GB de VRAM y RAM del sistema para los expertos restantes.

## Benchmarks y rendimiento

Todos los resultados son del pack MXFP8 (Basalt 0.12.0 o 0.10.0 según el caso), salvo indicación:

| Benchmark | MXFP8 (este pack) | Referencia Q8_0 del mismo autor |
|---|---|---|
| GPQA Diamond (198 preguntas) | 180 correctas (0.10.0) | 181 correctas |
| GSM8K, primeras 200 | 194 correctas | 194 correctas |
| HumanEval (164) | 161 correctas | 159 correctas |
| Tool calling (media de 3 ejecuciones, /100) | 91,0 | 92,0 |
| Rechazos /100 (juez 1 y juez 2) | 58 y 61 | 58 y 59 |
| Divergencia KL media frente a BF16 | 0,0257 | 0,0202 |
| Coincidencia del token más probable | 94,6 % | 95,4 % |
| Velocidad de escritura (Basalt 0.12.0, DFlash 2, a 0 y 131.072 tokens) | 271 y 208 tok/s | 254 y 239 tok/s |
| Velocidad con MTP (mismas condiciones) | 256 y 209 tok/s | 259 y 218 tok/s |

La prueba de acuerdo de siguiente token quedó pendiente en la fecha de publicación del pack. Con MTP se observó un 8–9 % de mejora en 24 prompts cortos; en llama-benchy no hubo diferencia apreciable.

## Requisitos de hardware

- VRAM: con RTX PRO 6000 Blackwell (96 GB), 125 GiB de RAM, Basalt 0.12.0, configuración de 262.144 tokens y una petición a la vez, el pico fue de 96.500 MiB de VRAM y 58,1 GiB de pesos en RAM, con 53.875 MiB de RAM libres tras la carga. Basalt llena la tarjeta disponible, así que este valor no es un mínimo.
- GPU recomendadas: NVIDIA Blackwell con soporte MXFP8; la referencia medida es RTX PRO 6000 Blackwell. Tarjetas más pequeñas y menos RAM no fueron probadas.
- Consumer GPU: no cabe en GPUs de consumo actuales (ni siquiera en 96 GB); requiere RAM del sistema adicional para los expertos.
- Motor de despliegue: Basalt 0.12.0 o superior (0.10.0 con `--drafter mtp`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 271 tok/s a 0 tokens y 208 tok/s a 131.072 tokens con DFlash 2 en Basalt 0.12.0; 256 y 209 tok/s con MTP.
- Requisito de software: en versiones anteriores a 0.12.0 con DFlash 2 por defecto se produce el error `dflash2: meta.dflash2 lacks a setting` salvo que se use `--drafter mtp` o `--spec 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (L3Digital, MXFP8 experts) | 125B totales (6B activos) + 51B n-gram | 262.144 | KL 0,0257; GPQA 180/198; GSM8K 194/200; HumanEval 161/164; tool calling 91,0 | qwen-community-1.0 | Pack Basalt 176,9 GiB, publicado 2026-12-22 |
| Pack Q8_0 de L3Digital (mismo modelo) | Igual | 262.144 | KL 0,0202; GPQA 181/198; tool calling 92,0; 58 rechazos | qwen-community-1.0 | Pack Basalt 180,4 GiB |
| jesdga/Qwen3.8-Flash-Next-Basalt (sin editar) | Igual | 262.144 | No disponible en esta información | No disponible | Packs Basalt desde 65,6 GiB |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 (BF16, base) | Igual | 262.144 | Referencia de fidelidad de los packs | No disponible | Pesos BF16 |

## Limitaciones y advertencias

- Sesgos: no se detallan sesgos específicos en la información proporcionada; al ser una edición abliterated, el comportamiento refinado puede diferir del modelo original en temas sensibles.
- Alucinación: el modelo mantiene tasas de error medidas (197/200 en GSM8K, 164/164 en HumanEval incompleto, 18/198 fallos en GPQA); no hay medida específica de alucinación.
- Rechazos: pese a la edición heretic, el modelo sigue rechazando numerosas peticiones: 58 de 100 en la evaluación con thinking activado, y 61 según un segundo juez. No debe asumirse comportamiento "sin censura" real.
- Prueba pendiente: la verificación de acuerdo de siguiente token frente al checkpoint original no se había ejecutado en la publicación.
- Hardware: requiere NVIDIA Blackwell y RAM del sistema; no hay pruebas en tarjetas más pequeñas ni en menos RAM. En versiones anteriores a Basalt 0.12.0, la selección por defecto de DFlash 2 provoca un error.
- Vídeo: no probado, aunque la pipeline declara image-text-to-text.
- Licencia: qwen-community-1.0 (etiquetada como "other"); conviene revisar sus términos antes de uso comercial.
- Integridad: la conversión es independiente y no está respaldada por el equipo Qwen, trohrbaugh, Inco AI ni el autor de Basalt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Pack Q8_0 del mismo autor: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt
- Colección de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Pack sin editar del autor de Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Release Basalt 0.12.0: https://github.com/jesdga95/basalt/releases/tag/v0.12.0
