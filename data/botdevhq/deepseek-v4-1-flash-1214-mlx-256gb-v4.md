# botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB-v4

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-256GB-v4 es una cuantización para Apple Silicon publicada por el usuario botdevhq sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. El repositorio empaqueta los pesos en formato MLX/safetensors para ejecutarse en Macs con 256 GB de memoria unificada, concretamente optimizado para un Apple M5 Ultra con límite de memoria cableada configurado en el arranque. El autor mantiene los 384 expertos enrutados por capa, la cabeza nativa de decodificación especulativa en tres etapas, la torre de visión en BF16 y la tabla de búsqueda `engram/` de 189,13 GiB residente en SSD, con una carga total de pesos en GPU de 215,15 GiB.

El problema que resuelve es ejecutar localmente un modelo de escala muy grande en hardware de consumo profesional (Mac Studio) sin recurrir a clústeres GPU, sacrificando la mínima calidad posible frente a la referencia "512 GB Lossless". Según la model card, la versión v4 reduce la divergencia KL un 14,2 % respecto a v3 (0,0238 frente a 0,0277) sobre una sonda de 64 documentos, con 0/640 cambios confiables de token y un 92,94 % de coincidencia top-1.

Es relevante porque demuestra que es viable servir un modelo multimodal con contexto de 131K tokens y decodificación especulativa a 85-150 tok/s en un único Mac, con 0 swapouts y 0 pageouts, y con soporte de APIs compatibles con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según referencias a "expertos enrutados" y decodificación especulativa nativa de 3 etapas; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la model card indica 384/384 expertos enrutados por capa, sin número de parámetros) |
| Longitud de contexto | 131.072 tokens (131K), según configuración `--ctx-size 131072` y pruebas de recuperación a 129K |
| Tipos de cuantizacion | Cuantización MLX (formato `mlx`, safetensors); niveles concretos (bits, grupo) no disponibles |
| Idiomas soportados | no disponible (la model card menciona evaluación en CJK, inglés y lenguas europeas, pero no lista oficial) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `mlx`); tamaño del repo 434,1 GB |

## Arquitectura y entrenamiento

La model card describe un modelo base con arquitectura de mezcla de expertos (384 expertos enrutados por capa, todos preservados en esta cuantización), una cabeza nativa de decodificación especulativa en tres etapas, una torre de visión en BF16 cargada de forma perezosa y una tabla de búsqueda `engram/` de 189,13 GiB residente en SSD. La carga total de pesos residente en GPU es de 215,15 GiB, con 218,5 GiB cableados en un Mac Studio M5 Ultra de 256 GB con `iogpu.wired_limit_mb=229376`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La información disponible se centra en la cuantización y en la evaluación de fidelidad frente a la referencia "Original 512 GB Lossless", medida mediante divergencia KL sobre prefijos de token-ID congelados en 64 documentos de 16 dominios y 1.473 posiciones válidas comunes. La versión v4 reduce la KL un 14,2 % respecto a v3, con mejoras en todos los grupos: CJK -33 %, inglés y europeo -14 %, código y herramientas -12 %. El autor indica que la cuantización se ejecuta tanto en su motor directo-Metal (`botdev-metal`) como en `botdevhq/mlx-serve` (v26.12.4-botdev.12 o superior).

## Capacidades

- Generación de texto conversacional y de código, con soporte de razonamiento y matemáticas (la model card cita pruebas de "coding/reasoning/tool checks").
- Capacidades de visión: torre de visión en BF16 con carga perezosa, 49/49 comprobaciones de visión superadas en ambos motores, con 0 GiB de sobrecoste en RAM de texto y descarga tras 60 s de inactividad en `botdev-metal`.
- Soporte de tool calling y function calling: 4/4 comprobaciones de llamada a herramientas y JSON estricto en contexto de 32K.
- Razonamiento multi-paso y agentes: pruebas de PRs multi-archivo reales (7/8 superadas) y extracción estructurada (20/20).
- Contexto largo: recuperación de hechos plantados a 129K tokens superada en `mlx-serve`.
- Decodificación especulativa nativa de tres etapas activada en `botdev-metal`.
- Multilingüe: la evaluación cubre CJK, inglés y lenguas europeas, aunque no hay lista oficial de idiomas.
- Servido mediante APIs compatibles con OpenAI y Anthropic (`/v1/messages`) a través de `botdev-local`.

## Casos de uso

- Asistencia de programación local en Mac: el modelo puede integrarse en clientes como Cursor, Cline, Claude Code o Open WebUI mediante la API local en `http://127.0.0.1:8080/v1`, con decodificación especulativa y 131K de contexto para trabajar sobre repositorios multi-archivo. La model card reporta 7/8 PRs reales superados con tests ocultos.
- Extracción estructurada de datos: con 20/20 casos superados y 2,72 s de mediana de tiempo total (2,13 s de TTFT), es adecuado para pipelines que convierten documentos en JSON estricto.
- Agentes con tool calling en contexto largo: las 4/4 comprobaciones de llamada a herramientas y JSON estricto a 32K lo hacen apto para flujos agénticos con múltiples pasos y herramientas.
- Procesamiento multimodal: la torre de visión permite tareas de comprensión de imagen (49/49 comprobaciones), con carga perezosa que no penaliza el rendimiento en modo texto.
- Recuperación de información en documentos extensos: la prueba de recuperación de hechos a 129K tokens lo respalda para resúmenes y preguntas sobre documentos largos.
- Servicio local con múltiples clientes: `botdev-metal serve --ctx-size 131072 --max-concurrent 64` permite atender hasta 64 peticiones concurrentes en un único Mac Studio.
- Evaluación e investigación de cuantizaciones: el repositorio documenta métricas de fidelidad (KL, top-1, top-5, cambios confiables) frente a la referencia sin cuantizar, útil para estudiar el impacto de la cuantización en modelos MoE grandes.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí métricas de fidelidad de la cuantización y de tareas reales:

| Metrica (vs Original 512 GB Lossless) | v4 (este repo) | v3 | v2 | v1 |
|---|---:|---:|---:|---:|
| Divergencia KL (cota inferior) | 0,0238 | 0,0277 | 0,0293 | 0,1022 |
| Coincidencia top-1 | 92,94 % | 92,53 % | 92,11 % | 86,26 % |
| Coincidencia top-5 | 99,46 % | 99,52 % | 99,32 % | 98,30 % |
| Cambios confiables (n=640) | 0/640 (0,00 %) | 0/640 (0,00 %) | 0/633 (0,00 %) | 4/633 (0,63 %) |
| KL en código y herramientas | 0,0248 | 0,0281 | n/a | n/a |
| KL en inglés y europeo | 0,0236 | 0,0274 | n/a | n/a |
| KL en CJK | 0,0175 | 0,0262 | n/a | n/a |

| Prueba real (M5 Ultra 256 GB, `botdev-metal`) | Resultado |
|---|---|
| PRs multi-archivo reales (tests ocultos, esfuerzo alto) | 7/8 superadas (313 s de media; PRs Go/Python más rápidos en 28,1 s, 35,4 s y 106,2 s) |
| Extracción estructurada (20 casos) | 20/20 (100 %), mediana 2,72 s (TTFT 2,13 s) |
| Herramientas y JSON estricto en 32K | 4/4 superadas |
| Velocidad de decodificación en código | 85 a 150 tok/s |
| Comprobaciones de visión | 49/49 en ambos motores |
| Comprobaciones de código/razonamiento/herramientas | 12/12 |
| Recuperación de hechos a 129K (`mlx-serve`) | superada, 0 swapouts y 0 pageouts |

## Requisitos de hardware

- Memoria: el repositorio está diseñado para Macs con 256 GB de memoria unificada; la carga total de pesos en GPU es de 215,15 GiB y se recomienda `iogpu.wired_limit_mb=229376` en el arranque (218,5 GiB cableados).
- GPU recomendada: Apple M5 Ultra (Mac Studio) con 256 GB; el autor no documenta otros chips Apple Silicon.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamaño de pesos (215,15 GiB residentes en GPU más 189,13 GiB de tabla `engram/` en SSD).
- Almacenamiento: el repo ocupa 434,1 GB, por lo que se necesita espacio en disco para los pesos y la tabla `engram/`.
- Despliegue: `botdev-local` 0.2.7 o superior (descarga el runtime directo-Metal y los pesos, verifica SHA-256 y sirve en `http://127.0.0.1:8080/v1` con APIs OpenAI y Anthropic); también `botdevhq/mlx-serve` v26.12.4-botdev.12 o superior con `--engine mlx`; opción `--no-vision` para servir solo texto.
- Sistema: macOS 26.2 o superior, sin necesidad de `brew`, Xcode ni Python.
- Latencia y throughput: 85-150 tok/s en decodificación de código en vivo; TTFT mediana de 2,13 s en extracción estructurada; 313 s de media por PR multi-archivo.
- Concurrencia: hasta 64 peticiones concurrentes con `--ctx-size 131072 --max-concurrent 64 --idle-release-sec 300`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLX-256GB-v4 (este repo) | no disponible (384/384 expertos por capa) | 131K | MLX/safetensors, Apple Silicon 256 GB | MIT | Cuantización v4 con KL 0,0238 frente a referencia 512 GB |
| DeepSeek-V4.1-Flash-1214-MLX-256GB-v3 | no disponible | 131K | MLX/safetensors, Apple Silicon 256 GB | MIT | Versión anterior, KL 0,0277 |
| DeepSeek-V4.1-Flash-1214 (Original 512 GB Lossless) | no disponible | no disponible | safetensors, referencia sin cuantizar | MIT (según modelo base) | Referencia de calidad para las métricas KL |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | safetensors | MIT | Modelo base del que deriva esta cuantización |

No se dispone de datos de benchmarks estándar ni de especificaciones de parámetros de los modelos comparados en la información proporcionada, por lo que la comparación se limita a las métricas de fidelidad y a las características de despliegue documentadas.

## Limitaciones y advertencias

- El modelo está diseñado específicamente para Macs Apple Silicon con 256 GB; no es desplegable en GPUs convencionales ni en configuraciones con menos memoria.
- Requiere macOS 26.2 o superior y un límite de memoria cableada configurado en el arranque (`iogpu.wired_limit_mb=229376`); sin esta configuración el rendimiento y la estabilidad no están garantizados.
- La cuantización introduce divergencia respecto a la referencia sin cuantizar (KL 0,0238, coincidencia top-1 del 92,94 %); aunque no se observaron cambios confiables de token, existe una pérdida de fidelidad medible.
- La tabla `engram/` de 189,13 GiB reside en SSD, por lo que el rendimiento depende de la velocidad del almacenamiento.
- No hay lista oficial de idiomas soportados ni datos de sesgos; la evaluación multilingüe se limita a CJK, inglés y lenguas europeas.
- Riesgo de alucinación no cuantificado en la información disponible; las pruebas de recuperación a 129K y de extracción estructurada son indicios positivos, pero no sustituyen una evaluación de alucinación.
- La licencia MIT permite uso comercial, pero el modelo base y las dependencias de runtime (`botdev-local`, `mlx-serve`) deben verificarse por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el recuento de parámetros no está verificado; se recomienda validar los pesos y el runtime antes de usarlo en producción.
- El autor indica que la información de benchmarks proviene de su propia infraestructura (Mac Studio M5 Ultra); no hay evaluación independiente disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-256GB-v4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Guía de configuración y selección por memoria de Mac: https://bot.dev/local
- Configuración de clientes (pi, Claude Code, Cursor, Cline, Open WebUI): https://bot.dev/local#connect
- Script de instalación: https://bot.dev/local/install.sh
- Runtime MLX: https://github.com/botdevhq/mlx-serve
