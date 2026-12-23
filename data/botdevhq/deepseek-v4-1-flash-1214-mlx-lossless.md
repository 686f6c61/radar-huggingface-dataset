# botdevhq/DeepSeek-V4.1-Flash-1214-MLX-Lossless

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-Lossless es un repack en formato MLX del modelo DeepSeek-V4.1-Flash-1214, preparado por botdevhq para su ejecución en Apple Silicon de 512 GB (Mac Studio con M5 Ultra). El repack es bit-exacto: ningún tensor se recuantiza, de modo que los pesos conservan exactamente los bits publicados por DeepSeek. El modelo original es de tipo Mixture-of-Experts (MoE) con expertos enrutados en MXFP4, columna vertebral en MXFP8, decodificación especulativa nativa en tres etapas, torre de visión en BF16 y tablas Engram en int8row.

La relevancia de esta ficha radica en que el repositorio no es un modelo nuevo, sino una distribución de pesos optimizada para hardware Apple con un motor de inferencia propio (`botdev-metal`) que evita la necesidad de ajustar `sudo sysctl iogpu.wired_limit_mb`. El autor reporta 7/8 tareas reales de programación multiarchivo superadas, 85-136 tok/s en decodificación de código con hasta 126K de contexto y 49/49 comprobaciones de visión en modo lazy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados (40 capas x 384 expertos, top-6), decodificacion especulativa nativa de 3 etapas y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-6 expertos por token segun la model card) |
| Longitud de contexto | Hasta 131K en las pruebas del autor; 262K configurado en `mlx-serve`; 126K medido en decodificacion de codigo |
| Tipos de cuantizacion | MXFP4 (expertos enrutados y etapas especulativas), MXFP8 (spine), BF16 (embeddings, normas, routers, torre de vision), F32 (algunos pesos), int8row (tablas Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (layout MLX apilado) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de DeepSeek con 40 capas y 384 expertos enrutados por capa, activando los 6 expertos más relevantes por token. La columna vertebral (atención, expertos compartidos, `wq_a`, `wkv`, indexador y capas densas) se distribuye en MXFP8, mientras que los expertos enrutados y las tres etapas de decodificación especulativa nativa permanecen en MXFP4. El repack en MLX reorganiza los expertos en bancos apilados (un tensor por capa y proyección) sin modificar un solo byte, y reencoda el spine de FP8 a MXFP8 con una diferencia máxima de deconvolución de 0.000000e+00.

El repositorio incluye además una torre de visión en BF16 que se carga de forma lazy (0 GiB de memoria en modo texto hasta que se envía una imagen) y tablas Engram en int8row que se transmiten desde disco mediante la caché de páginas del sistema operativo. El autor no proporciona detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documenta en la información disponible el mecanismo exacto de las tablas Engram ni la innovación que representan.

## Capacidades

- Generación de texto y razonamiento conversacional en modo multi-turno.
- Programación y edición de código en tareas multiarchivo (el autor reporta 7/8 PRs reales superados con tests ocultos).
- Extracción estructurada de información (19/20 casos, 95%, con mediana de 2,64 s).
- Tool calling y function calling con salida JSON estricta verificada en contexto de 32K (4/4).
- Razonamiento multi-paso y soporte de agentes, con modo de esfuerzo `high` documentado.
- Capacidades de visión (49/49 comprobaciones de imagen superadas), con carga lazy para no consumir memoria en modo texto.
- Decodificación especulativa nativa en tres etapas, activada por defecto.
- Compatibilidad con APIs OpenAI y Anthropic `/v1/messages`, lo que permite integrarlo con clientes como `pi`, Claude Code, Cursor, Cline y Open WebUI.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en Mac Studio: el modelo puede resolver PRs multiarchivo reales con tests ocultos (7/8 superados, 302 s de media) y mantener conversaciones de código con hasta 126K de contexto, lo que lo hace adecuado para refactorizaciones amplias sin salir del equipo.
- Extracción estructurada de datos en pipelines internos: con 95% de acierto en 20 casos y 2,64 s de mediana, puede usarse para parsear documentos y devolver JSON estricto en flujos de ETL o back-office.
- Agentes autónomos con tool calling: el soporte de APIs OpenAI y Anthropic y la verificación de 4/4 en tool calls con JSON estricto a 32K permiten integrarlo en frameworks de agentes que ya hablan esos protocolos.
- Atención al cliente automatizada: el autor reporta 79,2% de precisión factual y 59,7% de respuestas listas para cliente en una evaluación de 72 casos reales de soporte, lo que lo sitúa como candidato para asistentes de primera línea con revisión humana.
- Análisis de imágenes en local: la torre de visión en BF16 con carga lazy (0 GiB hasta recibir imagen) permite procesar capturas, diagramas o documentos escaneados sin penalizar el rendimiento en modo texto.
- Despliegue de un servidor de inferencia privado: con `--ctx-size 131072 --max-concurrent 64` y 0 swapouts bajo límites estándar de macOS, puede servir a varios usuarios concurrentes sin necesidad de ajustar parámetros del kernel.
- Evaluación de modelos DeepSeek en Apple Silicon: al ser un repack bit-exacto, sirve como referencia para validar que una implementación MLX reproduce fielmente los pesos originales (9/9 comprobaciones de paridad superadas).

## Benchmarks y rendimiento

Datos reportados por el autor en Mac Studio M5 Ultra de 512 GB:

| Prueba | Resultado |
|---|---|
| 8 PRs reales multiarchivo (tests ocultos, esfuerzo `high`) | 7/8 PASS, 302,2 s de media (vs 6/8 a 1.068,6 s en `mlx-serve`) |
| Extraccion estructurada (20 casos) | 19/20 (95%), mediana 2,64 s (TTFT 2,33 s) |
| Tool calling y JSON estricto en contexto de 32K | 4/4 PASS |
| Velocidad de decodificacion de codigo (hasta 126K ctx) | 85 a 136 tok/s |
| Comprobaciones de vision (lazy) | 49/49 PASS (13/13 con `--no-vision`) |
| Arranque en caliente / swapouts | 0,2 s / 0 swapouts |
| Evaluacion de soporte (72 casos) | 79,2% factual (57/72), 59,7% listo para cliente (43/72) |
| Paridad bit-exacta contra el upstream | 9/9 comprobaciones PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/GPU estimada: 287,92 GiB de pesos en GPU más 189,13 GiB de tablas Engram transmitidas desde disco (477,05 GiB en total). En `botdev-metal` el uso estable es de 293,9 GiB y el pico de 298,9 GiB.
- GPU recomendadas: Apple M5 Ultra con 512 GB de memoria unificada (Mac Studio). No hay datos para otras GPU.
- Cabe en GPU de consumo: no. El modelo requiere 512 GB de memoria unificada y no cabe en ninguna GPU consumer actual.
- Opciones de despliegue: `botdev-metal` (motor directo sobre Metal del autor), `botdevhq/mlx-serve` v26.12.4-botdev.12 y `mlx-serve` upstream v26.12.4. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 85 a 136 tok/s en código con contexto de hasta 126K; extracción estructurada con mediana de 2,64 s y TTFT de 2,33 s; arranque en caliente de 0,2 s; 0 swapouts bajo límites estándar de macOS sin `sudo sysctl iogpu.wired_limit_mb`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLX-Lossless (este) | no disponible | 131K-262K | 7/8 PRs, 95% extraccion, 49/49 vision | MIT | Hugging Face, MLX |
| DeepSeek-V4.1-Flash-1214 (upstream) | no disponible | no disponible | Mismos pesos, sin repack MLX | MIT | Hugging Face |
| `mlx-serve` (mismo modelo, motor distinto) | no disponible | 262K | 6/8 PRs a 1.068,6 s, hasta 54 tok/s en decode corto | MIT | GitHub |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un repack de pesos, no un modelo entrenado: no añade capacidades nuevas respecto a DeepSeek-V4.1-Flash-1214.
- Los benchmarks reportados son del autor y no han sido verificados de forma independiente; las pruebas de código se ejecutaron contra los pesos upstream sin modificar, no contra el layout MLX apilado.
- El modelo requiere 512 GB de memoria unificada, lo que lo restringe a Mac Studio M5 Ultra; no es desplegable en hardware convencional.
- La licencia MIT permite uso comercial, pero el modelo base debe cumplir también su propia licencia (MIT según los metadatos).
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; el 79,2% de precisión factual en la evaluación de soporte sugiere margen de error relevante en dominios factuales.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar calidad multilingüe.
- El uso de `mlx-serve` requiere ajustar `iogpu.wired_limit_mb` (466944 o 491520) para evitar swapouts; solo `botdev-metal` evita esa configuración.
- Las tablas Engram se transmiten desde disco, por lo que el rendimiento puede degradarse si la caché de páginas del sistema no las mantiene residentes.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-Lossless
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor `botdevhq/mlx-serve`: https://github.com/botdevhq/mlx-serve
- `mlx-serve` upstream: https://github.com/ddalcu/mlx-serve
- Guía de configuración: https://bot.dev/local
- Conexión de clientes: https://bot.dev/local#connect
- Sitio del autor: https://bot.dev
