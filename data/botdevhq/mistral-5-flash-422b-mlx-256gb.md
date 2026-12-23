# botdevhq/Mistral-5-Flash-422B-MLX-256GB

## Resumen

Mistral-5-Flash-422B-MLX-256GB es una cuantización en formato MLX del modelo mixto de mezcla de expertos (MoE) `mistralai/NemoChonk-Flash-422B-A24B-Preview`, desarrollado por el usuario `botdevhq` para ejecutarse en Macs con Apple Silicon y 256 GB de memoria unificada. El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition, con 422B parámetros totales y 24B activos por token. Esta versión comprime el original de 240,5 GiB a 167,30 GiB en disco (164,12 GiB cargados solo para texto), manteniendo los 512 expertos enrutados por capa y la cabeza MTP nativa de 3 pasos.

La propuesta es relevante porque permite ejecutar un modelo de 422B con contexto de hasta 256K y capacidad de visión (torre Pixtral) en hardware de consumo profesional (Mac Studio con M5 Ultra y 256 GB), algo impensable con el modelo original sin cuantización agresiva. La cuantización utiliza 3,5 bits por peso en los expertos enrutados de las 36 capas MoE, tras eliminar 22.145.703 unidades ocultas de experto cuyo peso de salida es exactamente cero. No es una publicación oficial de Mistral AI ni de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con 36 capas MoE, 512 expertos enrutados por capa, cabeza MTP de 3 pasos, torre de visión Pixtral |
| Parámetros totales | 422B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | 24B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 256K (261.632 tokens verificados en pruebas) |
| Tipos de cuantización | MLX cuantizado, 3,5 bits por peso en expertos enrutados; KV cache cuantizada a 4 bits (`--kv-quant tq4`) |
| Idiomas soportados | 47 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (formato MLX) |
| Tamaño en disco | 167,30 GiB (incluye 3,16 GiB de torre de visión) |
| Tamaño cargado en memoria (texto) | 164,12 GiB |
| Librería | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base `NemoChonk-Flash-422B-A24B-Preview` es un transformer MoE preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. La arquitectura consta de 36 capas MoE con 512 expertos enrutados por capa y una cabeza MTP (Multi-Token Prediction) nativa de 3 pasos para decodificación especulativa. Incorpora además una torre de visión Pixtral que se carga bajo demanda al enviar una imagen y se descarga tras 60 segundos de inactividad.

Esta versión cuantizada de `botdevhq` aplica una técnica de compresión en dos fases: primero identifica y elimina 22.145.703 unidades ocultas de experto (16,76% del total) cuyo peso de salida es exactamente cero en el modelo publicado, sin alterar la salida ni siquiera por redondeo; después reinvierte los bytes liberados en aumentar la precisión de 3,0 a 3,5 bits por peso en todos los expertos enrutados de las 36 capas MoE. El resultado reduce la divergencia KL frente a la conversión sin pérdida de 0,0363 a 0,0218 (una bajada del 40,1% con intervalo de confianza del 95% que excluye el cero), con 0 de 595 cambios de token confiables y mejora en 15 de 16 dominios de prueba. Los pesos de texto pasan de 166,99 a 164,12 GiB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modos de esfuerzo `low` y `high` (según las pruebas del autor, 11 de 12 tareas de código, razonamiento y herramientas pasadas en ambos modos).
- Generación de código, incluyendo tareas multi-archivo con tests ocultos (4 de 8 PRs reales pasadas en pruebas del autor).
- Comprensión de imágenes mediante torre Pixtral (49 de 49 comprobaciones de imagen pasadas en pruebas del autor).
- Soporte de tool calling y function calling (4 de 4 comprobaciones de herramientas con contexto largo de 32K pasadas).
- Capacidades de agente y razonamiento multi-paso con contexto de hasta 256K tokens.
- Extracción estructurada de datos (19 de 20 comprobaciones pasadas en pruebas del autor).
- Capacidades multilingües en 47 idiomas.
- Decodificación especulativa mediante cabeza MTP nativa de 3 pasos.
- Compatibilidad con las APIs `/v1` de OpenAI y `/v1/messages` de Anthropic a través de `botdev-local` y `mlx-serve`.

## Casos de uso

- Atención al cliente automatizada en varios idiomas: el modelo gestiona conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales largos de cliente y documentación de producto en una sola ventana. Los 47 idiomas soportados cubren la mayoría de mercados internacionales.
- Generación de código en producción: el soporte de tool calling y su rendimiento en tareas de código multi-archivo (4 de 8 PRs reales pasadas) permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests y corrección de errores, con la ventaja de ejecutarse localmente sin enviar código propietario a la nube.
- Extracción estructurada de documentos: con 19 de 20 comprobaciones de extracción estructurada pasadas, el modelo es adecuado para convertir facturas, contratos o informes en JSON estructurado, combinando texto e imágenes (torre Pixtral) en un mismo flujo.
- Análisis de documentos con imágenes: la torre Pixtral permite procesar capturas de pantalla, diagramas o documentos escaneados junto con texto, útil para auditoría documental o extracción de datos de formularios.
- Asistentes de programación locales (estilo Claude Code, Cursor, Cline): el modelo se integra con las APIs de OpenAI y Anthropic, por lo que puede servir como backend local para herramientas de asistencia de código sin depender de servicios en la nube.
- Procesamiento de contexto largo: con 256K tokens verificados (261.632 tokens con un hecho plantado), es adecuado para analizar repositorios completos, libros técnicos o expedientes legales extensos en una sola pasada.
- Investigación y prototipado en IA: al ejecutarse en hardware local con licencia de pesos abiertos, permite experimentar con un MoE de 422B sin costes de API, útil para investigación sobre enrutamiento de expertos o cuantización.

## Benchmarks y rendimiento

Los datos disponibles provienen de las pruebas del autor en un Mac Studio con Apple M5 Ultra. No son benchmarks académicos estándar (MMLU, HumanEval, GSM8K), sino pruebas internas del autor.

| Prueba | Resultado | Condiciones |
|---|---|---|
| Comprobaciones de herramientas con contexto de 32K | 4 / 4 | M5 Ultra 512 GB, `botdev-metal`, `--ctx-size 131072 --kv-quant tq4` |
| Extracción estructurada | 19 / 20 | Mismas condiciones |
| PRs de código multi-archivo con tests ocultos | 4 / 8 | Mismas condiciones, 40-52 tok/s en decodificación |
| Comprobaciones de imagen | 49 / 49 | Pico de 182,01 GiB wired bajo límite de 192 GiB |
| Hecho plantado en contexto de 256K | Pasado | 261.632 tokens, 184,58 GiB pico wired, 0 swapouts |
| Tareas de código, razonamiento y herramientas | 11 / 12 | Modo sin flags a 224 GiB, modos `low` y `high` |
| Decodificación simple | 33,4 tok/s | `mlx-serve`, límite de 192 GiB |
| Decodificación con MTP | 54 tok/s | `mlx-serve`, límite de 192 GiB |
| Decodificación con 4 chats | 90-92 tok/s | `mlx-serve`, límite de 192 GiB |
| Decodificación con 8 chats | 119 tok/s | `mlx-serve`, límite de 192 GiB |
| Prefill 4K sin caché | 1.850 tok/s | `mlx-serve`, límite de 192 GiB |
| KL frente a conversión sin pérdida | 0,0218 (v2: 0,0363) | Bajada del 40,1% |
| Cambios de token confiables | 0 / 595 (v2: 1 / 594) | — |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 164,12 GiB cargados solo para texto; 167,30 GiB en disco con torre de visión; pico de 184,58 GiB wired en contexto de 256K; pico de 182,01 GiB con imagen.
- GPU recomendadas: Apple M5 Ultra con 256 GB o 512 GB de memoria unificada (verificado en Mac Studio físico de 256 GB). En Macs M3/M4 se usa el motor `mlx-serve` en lugar de `botdev-metal`.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamaño de 164 GiB; requiere Apple Silicon con memoria unificada de al menos 256 GB.
- Opciones de despliegue: `botdev-local` 0.2.7 o superior (descarga automática del runtime `botdev-metal` en M5 o `mlx-serve` en M3/M4), `botdevhq/mlx-serve` v26.12.4-botdev.12, y compilación desde código fuente de `mlx-serve`. Expone APIs compatibles con OpenAI (`/v1`) y Anthropic (`/v1/messages`) en `http://127.0.0.1:8080/v1`.
- Latencia y throughput: arranque en caliente de 0,08 s; 33,4 tok/s en decodificación simple; 54 tok/s con MTP; 90-92 tok/s con 4 chats; 119 tok/s con 8 chats; 1.850 tok/s en prefill 4K sin caché. En un M5 Ultra físico de 256 GB con pesos v2: 45-67 tok/s y 172,9 GiB de asignación GPU.
- Requisito de sistema: macOS 26.2 o superior en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-5-Flash-422B-MLX-256GB (este) | 422B totales / 24B activos | Hasta 256K | mistral-5-ecosystem-open-weight-license | Hugging Face (botdevhq) | Cuantización MLX para Mac 256 GB, visión Pixtral, 167,30 GiB en disco |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | No disponible | No disponible | Hugging Face (mistralai) | Modelo original sin cuantizar, 240,5 GiB |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de información sobre alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- No es una publicación oficial de Mistral AI ni de NVIDIA; el autor `botdevhq` no está afiliado ni respaldado por ninguna de las dos compañías.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; deben revisarse los términos exactos en `LICENSE.md` antes de cualquier uso comercial.
- El recuento de parámetros (422B totales / 24B activos) no está verificado y procede del nombre del modelo; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización a 3,5 bits por peso introduce una divergencia KL de 0,0218 frente a la conversión sin pérdida; aunque el autor reporta 0 cambios de token confiables, existe un riesgo residual de degradación en dominios no cubiertos por sus 16 dominios de prueba.
- Los benchmarks disponibles son pruebas internas del autor, no evaluaciones académicas estandarizadas; no hay datos de MMLU, HumanEval ni GSM8K.
- El modelo requiere hardware muy específico (Apple Silicon con 256 GB o más de memoria unificada y macOS 26.2+); no es desplegable en GPUs convencionales.
- El rendimiento en MTP y multi-chat es entre un 5% y un 12% más lento que la versión v2 de la cuantización, según el propio autor.
- La torre de visión se descarga tras 60 segundos de inactividad, lo que introduce latencia en el primer uso tras un periodo sin imágenes.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de lenguaje, puede generar contenido incorrecto con apariencia plausible.
- El modelo base fue preentrenado por Mistral AI y NVIDIA; los sesgos conocidos del modelo base no se detallan en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Flash-422B-MLX-256GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guía de instalación y selección para otros tamaños de Mac: https://bot.dev/local
- Configuración de clientes (pi, Claude Code, Cursor, Cline, Open WebUI): https://bot.dev/local#connect
- Repositorio `mlx-serve`: https://github.com/botdevhq/mlx-serve
- Script de instalación: https://bot.dev/local/install.sh
