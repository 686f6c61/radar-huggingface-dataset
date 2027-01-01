# AllvsOne/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.5-9B-Uncensored-HauhauCS-Aggressive es una variante sin mecanismos de rechazo ("uncensored") del modelo Qwen3.5-9B de Alibaba (Qwen). La publica el usuario AllvsOne en Hugging Face bajo el nombre de trabajo de HauhauCS, y se distribuye exclusivamente en formato GGUF con cuantizaciones desde BF16 hasta Q4_K_M, más un codificador visual separado (`mmproj`) para entradas de imagen y vídeo.

El modelo mantiene la arquitectura híbrida del Qwen3.5-9B original: 9B parámetros densos, 32 capas, atención lineal Gated DeltaNet combinada con atención softmax completa en proporción 3:1, contexto nativo de 262K tokens extensible a 1M con YaRN y soporte nativo multimodal. El autor afirma haber eliminado los rechazos (0/465 en su evaluación) sin modificar datasets ni capacidades del modelo base, lo que lo hace relevante para desarrolladores que necesitan inferencia local multimodal sin filtros de contenido.

Al ser una cuantización en GGUF de un modelo recién publicado (arquitectura de marzo de 2026), la compatibilidad con runtimes depende de versiones recientes de llama.cpp, LM Studio, Jan o koboldcpp; para producción de alto rendimiento se recomienda vLLM, SGLang o KTransformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + atención softmax completa, ratio 3:1 |
| Parametros totales | 8.953.803.264 (~8,95B, denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K tokens nativo, extensible a 1M con YaRN |
| Tipos de cuantizacion | BF16 (17 GB), Q8_0 (8,9 GB), Q6_K (6,9 GB), Q4_K_M (5,3 GB) |
| Idiomas soportados | Inglés, chino y multilingüe (el modelo base declara 201 idiomas, vocabulario de 248K) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); codificador visual en GGUF `mmproj` BF16 (880 MB) |

## Arquitectura y entrenamiento

El modelo parte del Qwen/Qwen3.5-9B de Alibaba, un transformer denso de 9B parámetros y 32 capas que sustituye parte de la atención softmax por Gated DeltaNet, un mecanismo de atención lineal, en una proporción 3:1. Esta combinación reduce el coste computacional en contextos largos (262K nativos, hasta 1M con YaRN) manteniendo capacidad de recuperación de información. Incluye soporte de multi-token prediction (MTP) y es nativamente multimodal: texto, imagen y vídeo, con el codificador visual distribuido como archivo `mmproj` independiente.

El autor de la variante uncensored declara que no ha modificado datasets ni capacidades, y que el ajuste se limita a eliminar los patrones de rechazo del modelo base; reporta 0/465 rechazos en su evaluación. No hay información disponible sobre volumen de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO en el modelo original. El modelo base dispone de un modo de razonamiento explícito (etiquetas think), configurable mediante parámetros de muestreo distintos según se active o no.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino, con soporte multilingüe del vocabulario base (201 idiomas declarados).
- Razonamiento con modo thinking y modo no-thinking, controlado por ajustes de muestreo.
- Entrada multimodal nativa: texto, imagen y vídeo, siempre que se cargue el archivo `mmproj` junto al GGUF principal.
- Contexto largo de 262K tokens (hasta 1M con YaRN), apto para documentos extensos y conversaciones mantenidas.
- Escritura de código y matemáticas heredada del modelo base Qwen3.5-9B.
- Multi-token prediction (MTP), soportado por la arquitectura base.
- Sin mecanismos de rechazo: el modelo no declina peticiones, aunque puede añadir disclaimers breves heredados del entrenamiento del modelo base.

## Casos de uso

- **Inferencia local multimodal sin filtros:** cargar el GGUF Q4_K_M (5,3 GB) junto al `mmproj` en llama.cpp o LM Studio para análisis de imágenes y vídeo en entornos donde no se desea censura de contenido; cabe en una GPU consumer de 12-16 GB.
- **Análisis de documentos extensos:** aprovechar la ventana de 262K tokens para resumir, extraer información estructurada o responder preguntas sobre informes largos sin técnicas de chunking agresivas.
- **Asistentes conversacionales privados:** despliegue en local para conversaciones multi-turno que, por su temática (legales, médicas, seguridad, red teaming), suelen ser rechazadas por modelos alineados.
- **Evaluación de red teaming y seguridad:** generar respuestas sin rechazo para estudiar comportamientos de modelos, construir datasets adversarios o probar defensas en entornos controlados.
- **Procesamiento de imagen y vídeo en pipelines offline:** con el `mmproj` cargado, describir escenas, extraer texto de capturas o resumir clips en una estación de trabajo sin dependencia de API.
- **Investigación lingüística en chino e inglés:** el vocabulario de 248K y soporte de chino permiten tareas de traducción, generación multilingüe y análisis comparativo de calidad entre idiomas.
- **Prototipado de agentes y tool calling:** el modelo base Qwen3.5 soporta function calling; útil para desarrollar esqueletos de agente en local antes de pasar a despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta 0/465 rechazos en su evaluación interna de desinhibición; no hay cifras de MMLU, HumanEval, GSM8K ni de tareas multimodales para esta variante.

## Requisitos de hardware

- **VRAM estimada (solo pesos):** Q4_K_M ~6 GB, Q6_K ~7,5 GB, Q8_0 ~10 GB, BF16 ~18 GB. Con contexto de 262K y caché KV, hay que añadir varios GB adicionales según el runtime y el batch.
- **Codificador visual:** el `mmproj` BF16 añade ~880 MB al cargar multimodalidad.
- **GPU recomendadas:** A100 40/80 GB o H100 para BF16 y contextos largos en producción; RTX 4090 (24 GB) o A6000 (48 GB) para Q8_0/Q6_K con contexto medio-largo.
- **Consumer GPU:** Q4_K_M cabe en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) para contextos moderados; para los 262K completos se recomienda al menos 24 GB.
- **Despliegue:** llama.cpp (build reciente por la nueva arquitectura), LM Studio, Jan, koboldcpp. Para producción/throughput alto, vLLM, SGLang o KTransformers según el autor.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9B denso | 262K (1M YaRN) | Apache 2.0 | Sí (texto, imagen, vídeo) | Sin rechazos, GGUF |
| Qwen/Qwen3.5-9B (base) | 9B denso | 262K (1M YaRN) | Apache 2.0 | Sí | Modelo original alineado |
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4B denso | No disponible | Apache 2.0 (según repo) | No disponible | Variante menor de la misma familia |
| Otros modelos uncensored 8-9B basados en Qwen | 8-9B | Variable | Variable (frecuentemente Apache 2.0) | Habitualmente solo texto | Sin arquitectura híbrida ni multimodal nativa |

La comparativa de rendimiento con benchmarks cuantitativos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Ausencia de rechazos:** el modelo no declina peticiones peligrosas o ilegales; cualquier despliegue debe incorporar filtros externos y cumplimiento normativo propio.
- **Disclaimers residuales:** puede añadir avisos breves al final de algunas respuestas (por ejemplo, sobre no constituir asesoramiento legal); no son rechazos, pero aparecerán en la salida.
- **Riesgo de alucinación:** igual que el modelo base; sin evaluaciones específicas publicadas para esta variante.
- **Contexto y calidad con longitudes extremas:** aunque la ventana es de 262K, la calidad efectiva de recuperación en contextos al límite no está documentada.
- **Nueva arquitectura:** Qwen3.5 se publicó el 2026-03-02 y el soporte en llama.cpp es reciente; versiones antiguas de los runtimes pueden no cargar el modelo correctamente.
- **Idiomas:** el modelo está optimizado para inglés y chino; en castellano la calidad puede degradarse respecto a esos dos idiomas.
- **Licencia:** Apache 2.0 permite uso comercial, pero la ausencia de filtros traslada la responsabilidad legal del contenido generado íntegramente al operador.
- **Sesgos:** no hay análisis publicado de sesgos para esta variante; eliminar los rechazos puede aumentar la exposición a contenido sesgado o dañino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AllvsOne/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Repositorio de la familia HauhauCS: https://huggingface.co/HauhauCS
- Discord del autor: https://discord.gg/SZ5vacTXYf
