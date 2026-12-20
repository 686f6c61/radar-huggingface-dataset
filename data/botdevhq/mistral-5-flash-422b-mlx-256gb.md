# botdevhq/Mistral-5-Flash-422B-MLX-256GB

## Resumen

Mistral-5-Flash-422B-MLX-256GB es una cuantización comunitaria en formato MLX del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo multimodal de tipo mezcla de expertos (MoE) entrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. El repositorio lo publica el usuario botdevhq y no es una release oficial de Mistral AI ni de NVIDIA. Su objetivo es hacer viable la inferencia del modelo base (240,5 GiB en disco) en un Mac Studio de 256 GB de memoria unificada, reduciendo los pesos a 167,30 GiB en disco (164,12 GiB cargados para texto) mediante cuantización selectiva a 3,5 bits por peso en los expertos enrutados y eliminación de unidades ocultas con pesos de salida exactamente cero.

La relevancia de esta versión radica en que permite ejecutar localmente un modelo de 422B parámetros totales y 24B activos con ventana de contexto de 256K en hardware Apple Silicon de gama alta, manteniendo una divergencia KL de 0,0218 frente a la conversión sin pérdida del modelo base. Incluye además una torre de visión Pixtral de 3,16 GiB que se carga solo al recibir imágenes, y conserva la cabeza MTP (multi-token prediction) de 3 pasos del modelo original. El pipeline declarado es image-text-to-text y el modelo soporta más de 40 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 36 capas MoE, 512 expertos enrutados por capa y cabeza MTP de 3 pasos; torre de visión Pixtral |
| Parametros totales | 422B (según el nombre del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | 24B (según el nombre del modelo) |
| Longitud de contexto | 256K (verificado con un prompt de 261.632 tokens) |
| Tipos de cuantizacion | 3,5 bits por peso en expertos enrutados; columna vertebral de 8 bits; formato MLX |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (MLX), 179,6 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 36 capas MoE, 512 expertos enrutados por capa y 422B parámetros totales con 24B activos. Fue preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition. Incluye una cabeza nativa de predicción multi-token (MTP) de 3 pasos que acelera la decodificación, y una torre de visión Pixtral de 3,16 GiB para entrada de imágenes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización de botdevhq introduce dos innovaciones técnicas: primero, la identificación de 22.145.703 unidades ocultas de expertos (16,76% del total) cuyos pesos de salida son exactamente cero en el modelo publicado, que se eliminan sin alterar la salida; segundo, la reasignación de los bytes liberados para subir los expertos enrutados de 3,0 a 3,5 bits por peso. El resultado es una divergencia KL de 0,0218 frente a la conversión sin pérdida (frente a 0,0363 en la versión v2), con 0 de 595 cambios de token confiables y mejora en 15 de 16 dominios de prueba.

## Capacidades

- Generación de texto y razonamiento en más de 40 idiomas, incluidos español, inglés, francés, alemán, chino, árabe, hindi y coreano.
- Comprensión de imágenes mediante la torre Pixtral, que se carga al recibir la primera imagen y se descarga tras 60 segundos de inactividad.
- Soporte de tool calling y function calling, verificado con la API de Claude Code Messages.
- Soporte de agentes y razonamiento multi-paso, con modos de esfuerzo "low" y "high" verificados en 12 tareas de programación, razonamiento y herramientas.
- Decodificación especulativa mediante la cabeza MTP de 3 pasos, que eleva el rendimiento de 33,4 a 54 tok/s.
- Modo de pensamiento configurable (etiquetas think) con opción de desactivarlo.
- Procesamiento de contexto largo de hasta 256K tokens.

## Casos de uso

- Asistente de programación local con Claude Code: el modelo implementa los endpoints /v1/messages y /v1/messages/count_tokens, con soporte de tool use e imágenes, lo que permite usarlo como backend local de agentes de código sin enviar datos a la nube.
- Análisis de documentos extensos: la ventana de 256K tokens permite procesar contratos, informes o bases de código completas en una sola pasada; se verificó un prompt de 261.632 tokens con un hecho plantado a 184,58 GiB de pico.
- Atención al cliente multilingüe: el soporte de más de 40 idiomas y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso en español y otros idiomas europeos y asiáticos.
- Procesamiento de imágenes en local: la torre Pixtral permite extraer información de capturas, diagramas o documentos escaneados sin salir del equipo, con 49 de 49 comprobaciones de imagen superadas.
- Servidor de inferencia multi-chat: con 90-92 tok/s en 4 chats y 119 tok/s en 8 chats bajo un presupuesto de 192 GiB, es adecuado para dar servicio a un pequeño equipo de desarrollo en una sola máquina.
- Investigación y evaluación de modelos MoE: la disponibilidad de pesos cuantizados con métricas de divergencia KL documentadas permite estudiar el impacto de la cuantización en modelos de gran escala.
- Automatización de tareas con herramientas: el soporte de function calling y razonamiento multi-paso lo hace apto para pipelines de agentes que consultan APIs o ejecutan comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos en un Mac Studio de 256 GB con Apple M5 Ultra son los siguientes:

| Metrica | Valor |
|---|---|
| Decodificacion simple | 33,4 tok/s |
| Decodificacion con MTP | 54 tok/s |
| Decodificacion con 4 chats | 90-92 tok/s |
| Decodificacion con 8 chats | 119 tok/s |
| Prefill de 4K sin cache | 1.850 tok/s |
| Memoria cargada (texto) | 164,12 GiB |
| Memoria en disco | 167,30 GiB |
| Pico de memoria con contexto 256K | 184,58 GiB |
| Pico de memoria con imagenes | 182,01 GiB |
| Tareas de codigo/razonamiento/herramientas | 11/12 en esfuerzo low y 11/12 en high |

| Build (vs Lossless) | Texto cargado | KL (limite inferior) | Top-1 match | Cambios confiables |
|---|---:|---:|---:|---:|
| v3 (este repo) | 164,12 GiB | 0,0218 | 91,06% | 0/595 |
| v3 modo kernel legacy | 164,12 GiB | 0,0219 | 91,42% | 0/596 |
| v2 (expertos 3,0 bits) | 166,99 GiB | 0,0363 | 91,26% | 1/594 |

## Requisitos de hardware

- Memoria unificada: 164,12 GiB cargados para texto y 167,30 GiB en disco; se recomienda un Mac con 256 GB de memoria unificada.
- GPU recomendada: Apple Silicon de gama alta, verificado en un Apple M5 Ultra Mac Studio de 256 GB.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB, etc.) ni en GPUs de datacenter de 80 GB sin cuantización adicional.
- Opciones de despliegue: runtime MLX botdevhq/mlx-serve v26.12.4-botdev.11, o el cliente botdev-local 0.2.2 o superior; requiere macOS 26.2 o posterior.
- Presupuesto de memoria: funciona con el límite por defecto de 192 GiB (--gpu-ceiling-gib 192) y sin flags bajo el límite cableado de 224 GiB (iogpu.wired_limit_mb=229376).
- Latencia y throughput: 33,4 tok/s simple, 54 tok/s con MTP, 1.850 tok/s de prefill sin caché, 0 swapouts en las pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Flash-422B-MLX-256GB (este) | 422B totales / 24B activos | 256K | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | 256K | no disponible en la informacion | Hugging Face, modelo base sin cuantizar (240,5 GiB) |
| Versión v2 de botdevhq (expertos 3,0 bits) | 422B totales / 24B activos | 256K | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX (166,99 GiB cargados) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es una release oficial de Mistral AI ni de NVIDIA; es una cuantización comunitaria sin afiliación ni respaldo de los autores del modelo base.
- La cuantización a 3,5 bits en expertos introduce una divergencia KL de 0,0218 frente al modelo sin pérdida; aunque no se detectaron cambios confiables, puede haber degradación en tareas no cubiertas por las 16 dominios de prueba.
- El rendimiento con MTP y multi-chat es entre un 7% y un 12% más lento que la versión v2.
- Requiere hardware Apple Silicon con 256 GB de memoria unificada; no es desplegable en GPUs convencionales.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse antes de uso comercial; no se detallan sus términos en la información disponible.
- El recuento de parámetros (422B totales, 24B activos) no está verificado según la propia ficha de Hugging Face.
- Riesgo de alucinación y sesgos inherentes al modelo base; no se documentan evaluaciones específicas de sesgo en la información disponible.
- La torre de visión se descarga tras 60 segundos de inactividad, lo que añade latencia a la primera imagen de cada sesión.
- La verificación se realizó en un solo equipo (Apple M5 Ultra Mac Studio de 256 GB); el comportamiento en otras configuraciones no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Flash-422B-MLX-256GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Runtime mlx-serve: https://github.com/botdevhq/mlx-serve
- Guía de instalación y configuración: https://bot.dev/local
- Configuración de clientes (pi, Claude Code, Cursor, Cline, Open WebUI): https://bot.dev/local#connect
