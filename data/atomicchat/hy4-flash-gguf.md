# AtomicChat/Hy4-flash-GGUF

## Resumen

Hy4-flash es un modelo de mezcla de expertos (MoE) desarrollado por Tencent, con 218.938.353.741 parámetros totales según los metadatos del Hub: 155,5B en la red neuronal y 63,5B en Engram, una tabla de embeddings de bigramas y trigramas aprendidos que se consulta por hash. Procesa texto e imágenes y declara una ventana de contexto de 1M de tokens, lo que lo sitúa en la categoría de modelos multimodales de contexto largo para tareas de razonamiento y agentes.

La ficha que nos ocupa, AtomicChat/Hy4-flash-GGUF, es una cuantización GGUF de terceros publicada por AtomicChat (responsable de la aplicación Atomic Chat) para máquinas de 64 GB de memoria. Los expertos enrutados se guardan a IQ2_S/IQ2_XXS y el resto de pesos a Q8_0, con un fichero aparte para la tabla Engram a Q4_0 que puede permanecer en disco. El resultado son 49,1 GB de pesos en memoria y 84,7 GB en disco en total, frente a los 71,6–105 GB en memoria de las builds oficiales de Tencent (AngelSlim/Hy4-flash-GGUF).

Es relevante ahora porque demuestra que un modelo de 220B con 11,3B de parámetros activos puede ejecutarse en un equipo de 64 GB, a cambio de una pérdida de calidad medible y no trivial: el KLD medio frente a BF16 es de 0,725 y la coincidencia del siguiente token cae al 76,4%. Además, requiere una PR abierta de llama.cpp (ggml-org/llama.cpp#32517), por lo que llama.cpp estándar, LM Studio y Ollama todavía no cargan estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con tabla Engram de n-gramas; proyector de visión para entrada de imagen |
| Parametros totales | 218.938.353.741 (155,5B en la red + 63,5B en Engram) |
| Parametros activos | 11,3B (512 expertos enrutados, 16 activos por token) |
| Longitud de contexto | 1M de tokens declarados; 51,4 GB de memoria GPU con el proyector de visión y 32K de contexto |
| Tipos de cuantizacion | IQ2_S e IQ2_XXS en expertos enrutados (down: IQ2_S; gate/up: IQ2_XXS), Q8_0 en el resto (2,52 bits por peso de media), Q4_0 en la tabla Engram, F16 en el proyector de visión |
| Idiomas soportados | no disponible (la model card cita pruebas manuales en inglés y chino) |
| Licencia | tencent-hy-license (licencia "other" de Tencent) |
| Formato de pesos | GGUF en dos partes (00001-of-00002 y 00002-of-00002) más mmproj-Hy4-flash-F16.gguf |

## Arquitectura y entrenamiento

Hy4-flash es un modelo de mezcla de expertos con 512 expertos enrutados y 16 activos por cada token, lo que da 11,3B de parámetros activos sobre un total de 155,5B en la red. A esto se suma Engram, una tabla de 660 millones de filas de 96 valores que contiene embeddings de bigramas y trigramas aprendidos y se consulta por hash; ocupa 63,5B de parámetros y se lee fila a fila (unos pocos kilobytes por token), lo que permite dejarla en SSD en despliegues con poca memoria. El modelo acepta texto e imagen mediante un proyector de visión separado (mmproj en F16, 0,97 GB) y declara 1M de tokens de contexto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO: no disponible. La model card de la cuantización sí señala un detalle relevante: las builds GGUF de Tencent incorporan un bloque de predicción multi-token procedente de su export interno que el checkpoint público no tiene. La cuantización de AtomicChat no lo incluye. Tampoco hay documentación sobre innovaciones técnicas adicionales más allá de la propia arquitectura Engram y del enrutado de expertos.

## Capacidades

- Generación de texto conversacional con modo de razonamiento activado por defecto (etiquetas think).
- Entrada de imágenes: descripción de formas, colores, posiciones y texto presente en la imagen.
- Generación de código, incluidas funciones concretas en Python verificadas manualmente por el cuantizador.
- Aritmética y respuestas factuales breves en inglés.
- Multilingüismo limitado en las pruebas publicadas: inglés y chino; no hay lista oficial de idiomas.
- Llamada a herramientas (tool calling) gestionada por `llama-server --jinja`.
- Contexto largo de hasta 1M de tokens según las especificaciones del modelo base.
- Capa Engram de recuperación de n-gramas por hash, separable en un fichero que puede residir en disco.

## Casos de uso

- Asistente local en equipos de 64 GB: ejecutar un modelo de 220B con 11,3B activos en una estación de trabajo con 64 GB de VRAM o memoria unificada, usando la cuantización IQ2_S/IQ2_XXS y dejando la tabla Engram de 35,64 GB en SSD.
- Atención al cliente multilingüe de turnos largos: aprovechar la ventana de contexto declarada de 1M de tokens para mantener historiales extensos, aunque conviene validar el comportamiento en castellano, no confirmado en la model card.
- Análisis de documentos con imágenes: usar el proyector de visión (mmproj-Hy4-flash-F16.gguf) para extraer texto y describir figuras en capturas, informes escaneados o diapositivas.
- Generación de código asistida en entornos sin conexión: el modelo produce funciones Python correctas en pruebas manuales y puede invocarse mediante `llama-server` con plantilla Jinja para tool calling en flujos de CI/CD.
- Evaluación de cuantizaciones extremas en investigación: este repo sirve como caso de estudio de cómo el enrutado de 16 expertos sobre 512 amplifica el error de redondeo (KLD medio de 0,725 frente a BF16, coincidencia del siguiente token del 76,4%).
- Prototipado de agentes con razonamiento en una sola máquina: el modo de razonamiento viene activado por defecto y la model card indica que se resolvió correctamente un acertijo de razonamiento en la prueba manual.
- Demostración offline multimodal: la aplicación Atomic Chat ejecuta modelos abiertos localmente, y este GGUF está pensado para ese escenario sin conexión a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para este fichero. La model card sí aporta métricas de fidelidad frente a una conversión BF16 de los pesos originales, medidas con `llama-perplexity` sobre un corpus neutral de 30 idiomas (104 fragmentos de 4096 tokens), con llama.cpp PR #32517 en el commit `0a054d0b` y 8x A100 80 GB:

| Fichero | En memoria (GB) | En disco (GB) | KLD medio | KLD p99 | Mismo top token |
|---|---:|---:|---:|---:|---:|
| Q8_0 (de AtomicChat, no publicado) | 165,5 | 232,8 | 0,136 | 2,92 | 91,8% |
| Tencent Q4_K_M | 105,0 | 168,4 | 0,198 | 4,18 | 89,3% |
| Tencent IQ2-AH | 71,6 | 135,0 | 0,651 | 8,73 | 77,9% |
| **AD-IQ2_S-IQ2_XXS (este repo)** | **49,1** | **84,7** | **0,725** | **9,08** | **76,4%** |

"En memoria" excluye la tabla Engram. Este fichero usa 22,5 GB menos de memoria que el más pequeño de Tencent y pierde 1,4 puntos de coincidencia del siguiente token. El modelo pierde más calidad por cuantización que la mayoría: incluso Q8_0 discrepa del top token de BF16 en el 8,2% de los tokens, cuando lo habitual es superar el 98% de coincidencia. La pérdida está concentrada: la mediana de KLD de Q4_K_M de Tencent es 0,008, lo que sugiere que pequeños errores de redondeo cambian la selección de los 16 expertos activos. Tencent sitúa su IQ2-AH entre 2 y 6,5 puntos por debajo de BF16 en sus propios benchmarks de agentes y código.

## Requisitos de hardware

- VRAM estimada: 49,1 GB de pesos en memoria más la tabla Engram en SSD; con proyector de visión y 32K de contexto, `llama-server` mantuvo 51,4 GB de memoria GPU en una máquina CUDA de AtomicChat. No se ha medido en Mac.
- GPU recomendadas: 8x A100 80 GB para las mediciones de perplexidad; para una sola GPU se necesita un equipo con 64 GB de memoria (por ejemplo, tarjetas de 64 GB o superiores). Las builds de Tencent apuntan a máquinas de 96 GB y 128 GB.
- GPU de consumo: no cabe en tarjetas consumer actuales (RTX 4090 con 24 GB); en uno o varios GPU con 64 GB en total sí sería posible cargar los 49,1 GB, con la tabla Engram en disco.
- Despliegue: requiere llama.cpp con la PR ggml-org/llama.cpp#32517 en el commit `0a054d0b`; llama.cpp estándar, LM Studio y Ollama no cargan estos ficheros todavía. El fichero 00001-of-00002 apunta a la primera parte y llama.cpp carga la segunda automáticamente.
- Latencia y throughput: no disponibles. El modelo tiene 11,3B de parámetros activos, lo que reduce el coste por token frente a un denso de 220B, pero no se han publicado medidas.

## Comparativa con modelos similares

| Aspecto | Hy4-flash AD-IQ2_S-IQ2_XXS (este repo) | Tencent IQ2-AH (AngelSlim/Hy4-flash-GGUF) | Tencent Q4_K_M (AngelSlim/Hy4-flash-GGUF) |
|---|---|---|---|
| Parámetros totales | 218,9B (155,5B red + 63,5B Engram) | 218,9B | 218,9B |
| Parámetros activos | 11,3B | 11,3B | 11,3B |
| Contexto | 1M tokens declarados | 1M tokens declarados | 1M tokens declarados |
| Memoria en RAM/VRAM | 49,1 GB (+35,64 GB de Engram en disco) | 71,6 GB | 105,0 GB |
| KLD medio vs BF16 | 0,725 | 0,651 | 0,198 |
| Mismo top token | 76,4% | 77,9% | 89,3% |
| Licencia | tencent-hy-license | tencent-hy-license | tencent-hy-license |
| Herramientas de carga | llama.cpp PR #32517 | GGUF oficial de Tencent | GGUF oficial de Tencent |
| Bloque de predicción multi-token | No incluido | Incluido (export interno) | Incluido (export interno) |

Alternativas de otros fabricantes con el mismo tamaño y tarea: no disponible en la información proporcionada. El cuantizador no publica comparativas con otros modelos de 220B.

## Limitaciones y advertencias

- Cuantización experimental: la propia model card recomienda tratarla como build experimental. La pérdida frente a BF16 es superior a la habitual en modelos de esta arquitectura (76,4% de coincidencia del top token).
- Sensibilidad del enrutado: pequeños errores de redondeo alteran cuál de los 512 expertos se elige, lo que concentra los errores en una minoría de tokens.
- No es compatible con llama.cpp estándar, LM Studio ni Ollama: requiere explícitamente la PR #32517 en el commit `0a054d0b`.
- La tabla Engram no cabe en memoria y se lee desde SSD: conviene verificar la latencia del almacenamiento, no medida en la model card.
- Sin mediciones en Mac: todos los datos de memoria son de una máquina CUDA.
- Idiomas no listados oficialmente: solo se verificaron manualmente inglés y chino; el soporte real de castellano no está confirmado.
- Riesgo de alucinación propio de modelos generativos: la model card no documenta sesgos conocidos; el modo de razonamiento (etiquetas think) está activado por defecto, lo que aumenta tokens generados.
- Licencia tencent-hy-license: restricciones de uso comercial no detalladas en la información disponible; hay que revisar el fichero LICENSE del repositorio antes de usarlo en producción.
- Calidad de visión evaluada solo con una imagen de prueba descrita correctamente (formas, colores, posiciones y texto); no hay benchmarks de visión publicados.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/AtomicChat/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantizaciones oficiales de Tencent: https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- PR de llama.cpp con soporte para Hy4-flash: https://github.com/ggml-org/llama.cpp/pull/32517
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Perfil en X de AtomicChat: https://x.com/atomic_chat_hq
- API de Tencent Hy4-flash en AIML API: https://aimlapi.com/models/tencent-hy4-flash
