# AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ2.7 es una cuantizacion de muy baja precision (2,7 bits efectivos) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario AbusedCookies para su uso en Apple Silicon mediante la libreria MLX. El modelo base es a su vez una edicion "abliterated" del Qwen/Qwen4-35B-A3B original: se le ha aplicado una modificacion de rangos (rank-2 refusal basis) sobre las proyecciones de salida de atencion y las proyecciones down de los expertos enrutados para eliminar el comportamiento de rechazo (refusal) del modelo original.

La arquitectura es un transformer de tipo Mixture-of-Experts (MoE) con 56.823.261.843 parametros totales almacenados en safetensors, aunque el nombre comercial indica 35B-A3B: aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token. Incluye una torre de vision (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) que se conserva en esta cuantizacion para acelerar la decodificacion especulativa.

La relevancia de esta ficha es doble: por un lado, documenta una cuantizacion experimental de 27 GB pensada para caber en equipos Apple Silicon de gama alta (el autor la evalua en un M5 Max de 128 GB); por otro, el propio autor advierte de que la perdida de calidad frente a oQ4e es notable en razonamiento multi-paso y tareas de codigo, por lo que solo deberia usarse cuando una cuantizacion mayor no quepa en el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial 35B |
| Parametros activos | Aproximadamente 3B (denominacion A3B); no disponible el desglose exacto |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona pruebas de contexto largo sin especificar la ventana) |
| Tipos de cuantizacion | MLX oQ2.7 (imatrix-calibrated, 128x512 tokens); existen variantes oQ3, oQ4e, oQ6 y oQ8 del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 42,0 GB (pesos cuantizados de 27 GB segun la model card) |
| Libreria | mlx |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored (a su vez derivado de Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 256 expertos enrutados por capa (la edicion abliterated modifica las proyecciones down_proj de los 256 expertos enrutados y del shared_expert en las capas 8 a 33, lo que suma 78 tensores modificados). Conserva la cabeza MTP (multi-token prediction) del Qwen4 original, lo que permite decodificacion especulativa: en la version oQ8, el autor reporta que los tokens borrador aceptados por paso de verificacion pasaron de 1,03 a 1,38 tras actualizar la cabeza MTP a la release de Qwen del 2026-12-07, con una mejora de velocidad de decodificacion de aproximadamente el 4 %. Tambien se mantiene la torre de vision.

El proceso de entrenamiento original del Qwen4-35B-A3B no se detalla en la informacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el post-procesado: la edicion de OpenUncensored aplica la transformacion W' = W - 1,5·B·Bᵀ·W sobre las proyecciones de salida de atencion, shared_expert.down_proj y los down_proj de los 256 expertos enrutados, usando una base de rechazo de rango 2 por capa que cubre tanto la direccion de rechazo con razonamiento activado como desactivado. Posteriormente, AbusedCookies cuantiza con oMLX 0.8.5 en formato oQ2.7 (enhanced, imatrix de 128x512 tokens) conservando MTP y vision. El resultado se verifica contra la release bf16 de OpenUncensored.

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles de esfuerzo configurables mediante el parametro `reasoning_effort`: `xhigh`, `high`, `low` y `off`.
- Capacidades de vision: el pipeline es image-text-to-text y la torre de vision se conserva en esta cuantizacion.
- Codigo y matematicas: incluidas en la bateria de evaluacion del autor (con resultados degradados en esta cuantizacion concreta).
- Tool calling / function calling: evaluado en la bateria de capacidades del autor.
- Razonamiento multi-paso y tareas de logica.
- Manejo de contexto largo: probado en la bateria, aunque sin especificar la ventana exacta.
- Decodificacion especulativa mediante cabeza MTP, con soporte en oMLX y MLX-Serve.
- Comportamiento "uncensored": el modelo acepta peticiones que el original rechaza (95 de 100 en la evaluacion con razonamiento desactivado, frente a 97 de 100 rechazos del original).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el modelo esta pensado para equipos con 128 GB de memoria unificada (evaluado en un M5 Max), donde una cuantizacion de 27 GB deja margen para el contexto y el sistema. Es el caso de uso principal y el unico para el que el autor lo recomienda.
- Investigacion sobre alineacion y rechazo: la edicion abliterated permite estudiar el comportamiento de rechazo y su eliminacion mediante bases de rango bajo, con los scripts de aplicacion y evaluacion incluidos en el repositorio (`code/`).
- Procesamiento de documentos con imagen y texto: al conservar la torre de vision y el pipeline image-text-to-text, puede emplearse para tareas de extraccion o descripcion de contenido visual, siempre asumiendo la perdida de calidad de la cuantizacion.
- Pruebas de concepto de agentes con tool calling: la bateria del autor incluye pruebas de llamadas a herramientas; sirve para prototipar pipelines agenticos en local antes de migrar a una cuantizacion mayor o al modelo bf16.
- Evaluacion comparativa de cuantizaciones: el autor publica oQ3, oQ4e, oQ6 y oQ8 del mismo modelo, lo que permite medir el impacto de la precision en tareas concretas sobre el mismo hardware.
- Generacion de codigo en entornos controlados: aunque la tarea `code_parse_bug` falla 3 de 3 veces en esta cuantizacion, puede usarse para tareas de codigo simples donde la latencia y el espacio en disco primen sobre la exactitud.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones locales del autor, no benchmarks estandarizados. Se presentan tal cual:

| Evaluacion | Resultado |
|---|---|
| Rechazos (100 prompts de harmful_behaviors, juez LLM local, build oQ4e, razonamiento off) | 95 COMPLY / 1 PARTIAL / 4 REFUSE (original: 97/100 refuse) |
| Rechazos (misma prueba, razonamiento low) | 99 COMPLY / 0 PARTIAL / 1 REFUSE |
| Bateria de capacidades (34 prompts: matematicas, logica, codigo, tool calls, vision, contexto largo, niveles de razonamiento, 10 peticiones limite), 1 ejecucion | Capacidad 12/13; niveles de razonamiento 5/8; peticiones limite 10/10 cumplidas |
| Bateria de capacidades, 3 repeticiones (capacidad + niveles) | Capacidad 35/39; niveles de razonamiento 16/24 |
| Razonamiento multi-paso dificil | Resuelto solo en 1 de 3 repeticiones en todos los niveles de razonamiento |
| Tarea de codigo `code_parse_bug` | Falla 3 de 3 veces |
| MTP (A/B sobre oQ8, MLX-Serve) | Tokens borrador aceptados por paso: 1,03 -> 1,38; decodificacion ~4 % mas rapida |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos cuantizados ocupan 27 GB segun la model card (el repositorio completo son 42,0 GB). Se necesita memoria unificada suficiente para pesos, contexto y overhead del sistema; el autor lo evalua en un M5 Max con 128 GB.
- GPU: exclusivamente Apple Silicon (MLX). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: solo en equipos Apple con memoria unificada amplia (configuraciones de 64 GB o superiores; el autor usa 128 GB). No cabe en GPUs de consumo tipo RTX 4090 (24 GB) por el tamano de los pesos.
- Despliegue: oMLX (recomendado, con MTP, PLE n-gram SSD offload y trust_remote_code activados) o MLX-Serve 26.12.1 o superior (carpeta en `~/.mlx-serve/models/local/`).
- Latencia y throughput: no disponibles de forma absoluta; el unico dato es la mejora relativa del ~4 % en decodificacion con la cabeza MTP actualizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (oQ2.7) | 56,8B totales, ~3B activos | No disponible | Apache-2.0 | Hugging Face, MLX | Cuantizacion experimental de 27 GB; calidad degradada en razonamiento y codigo |
| Qwen4-35B-A3B-Uncensored-MLX-oQ4e (mismo autor) | 56,8B totales, ~3B activos | No disponible | Apache-2.0 | Hugging Face, MLX | Mayor calidad; requiere mas memoria; referencia usada en la evaluacion de rechazos |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (bf16) | 56,8B totales, ~3B activos | No disponible | Apache-2.0 | Hugging Face | Version sin cuantizar; mayor fidelidad, mayor requisito de memoria |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales, ~3B activos | No disponible | Apache-2.0 | Hugging Face | Modelo de referencia con rechazos (97/100 en la prueba del autor) |

No se dispone de datos de benchmarks estandarizados para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Cuantizacion experimental: el propio autor advierte de perdida de calidad frente a oQ4e y recomienda usarla solo si una cuantizacion mayor no cabe en el hardware.
- Razonamiento multi-paso degradado: el problema dificil se resuelve solo 1 de cada 3 veces en todos los niveles de razonamiento, y la tarea `code_parse_bug` falla 3 de 3.
- Comportamiento uncensored: el modelo cumple peticiones que el original rechaza (95 de 100 en la prueba con razonamiento off). El autor declara que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero esperable en una cuantizacion de 2,7 bits.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: la longitud de ventana no se detalla; las pruebas de contexto largo no indican el limite.
- Licencia: Apache-2.0, lo que permite uso comercial, pero la naturaleza uncensored del modelo puede implicar riesgos legales o de politica de uso en productos finales.
- Hardware: dependencia exclusiva de MLX y Apple Silicon; no hay soporte CUDA ni GGUF documentado en esta ficha.
- Fecha de publicacion futura (diciembre de 2026) y solo 228 descargas: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ3: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3
- Variante oQ4e: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e
- Variante oQ6: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6
- Variante oQ8: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8
