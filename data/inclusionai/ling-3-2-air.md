# inclusionAI/Ling-3.2-air

## Resumen

Ling-3.2-air es un modelo de lenguaje multimodal de pesos abiertos desarrollado por inclusionAI (equipo vinculado a Ant Group), sucesor de Ling-3.0-flash-VL con el que comparte arquitectura nativa multimodal. Se distribuye bajo licencia MIT y cuenta con 124.000 millones de parámetros totales, de los cuales solo 5.500 millones se activan por token gracias a su diseño de mezcla de expertos (MoE). Su arquitectura híbrida combina capas de atención lineal KDA con capas Gated MLA en proporción 5:1, lo que reduce el coste computacional manteniendo una ventana de contexto de 256.000 tokens.

El modelo está orientado a automatización de flujos de trabajo, razonamiento sobre documentos profesionales, análisis cuantitativo de datos y tareas legales. Según la model card, mejora sustancialmente a su predecesor en benchmarks específicos: AutomationBench-AA pasa del 15,7% al 61%, GDP.pdf del 8,4% al 16% de tasa all-pass, AA-Briefcase v1.1 sube 353 puntos de Elo (de 987 a 1340) y Terminal-Bench 4.0 pasa del 0% al 27%. Obtiene una puntuación de 23 en el Artificial Analysis Intelligence Index v5.0.1.

Es relevante ahora porque ofrece capacidades multimodales (imagen y vídeo) con un coste de inferencia muy contenido (5,5B parámetros activos), soporte de decodificación especulativa MTP, tool calling nativo y parsers de razonamiento integrados en SGLang y vLLM, lo que facilita su despliegue en producción sobre hardware tipo Hopper o Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, ratio 5:1) |
| Parámetros totales | 124B (127.920.654.544 según safetensors) |
| Parámetros activos | 5,5B |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | FP8 (etiqueta del repo); no se detallan otras en la información disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, bailing_moe_v3_vl) |

Otros datos de arquitectura: 2 capas densas, 512 expertos enrutados, 1 experto compartido, 8 expertos activados por token, 32 cabezas de atención, hidden size 2560, tamaño intermedio de experto 768, tamaño intermedio denso 6144, vocabulario de 157.184 tokens.

## Arquitectura y entrenamiento

Ling-3.2-air emplea una arquitectura transformer de mezcla de expertos con atención híbrida. De sus 42 capas transformer, 35 usan KDA (atención lineal) y 7 usan Gated MLA, en una proporción 5:1 que busca equilibrar eficiencia de memoria y calidad de atención. El modelo tiene 512 expertos enrutados más un experto compartido, activando 8 expertos por token, lo que da lugar a los 5,5B parámetros activos sobre un total de 124B. La arquitectura es nativa multimodal (tag `bailing_moe_v3_vl`), con soporte de entrada de imagen y vídeo.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí se menciona el uso de decodificación especulativa MTP (NEXTN) y optimizaciones de decode para Hopper, además de parsers de razonamiento y tool calling específicos (`ling3`) integrados en el chat template. El despliegue recomendado en SGLang y vLLM incluye soporte de `enable_thinking` para activar el modo de razonamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activable mediante `enable_thinking`.
- Comprensión de imágenes y vídeo (entrada multimodal nativa vía `image_url` y `video_url`).
- Razonamiento sobre documentos profesionales y flujos de trabajo de automatización.
- Análisis cuantitativo de datos y tareas de dominio legal (evaluado en Harvey LAB-AA).
- Tool calling / function calling nativo con parser `ling3` en SGLang y vLLM.
- Capacidades de agente y ejecución de tareas en terminal (Terminal-Bench 4.0).
- Decodificación especulativa MTP para acelerar la inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de flujos de trabajo administrativos: el modelo puede orquestar secuencias de acciones con tool calling y razonamiento multi-paso, respaldado por su puntuación del 61% en AutomationBench-AA.
- Análisis de documentos profesionales en PDF: extracción y razonamiento sobre documentos largos gracias a sus 256K tokens de contexto, con una tasa all-pass del 16% en GDP.pdf.
- Asistencia legal y revisión de contratos: evaluación de criterios en tareas legales (87,7% de tasa de paso de criterios en Harvey LAB-AA v1.1), adecuado para triaje y borradores con revisión humana.
- Análisis cuantitativo de datos: interpretación de tablas, gráficos e informes financieros a partir de entradas de imagen y texto.
- Agentes de terminal y automatización de DevOps: ejecución de tareas en línea de comandos (27% de tasa de paso en Terminal-Bench 4.0), útil para asistentes de shell y pipelines.
- Asistentes multimodales con vídeo: descripción y razonamiento sobre contenido de vídeo en aplicaciones de monitorización o análisis de medios.
- Despliegue en producción con coste contenido: al activar solo 5,5B parámetros por token, es viable servir cargas concurrentes en 4-8 GPUs con SGLang o vLLM y decodificación especulativa.

## Benchmarks y rendimiento

| Benchmark | Ling-3.0-flash-VL (predecesor) | Ling-3.2-air |
|---|---|---|
| AutomationBench-AA | 15,7% | 61% |
| GDP.pdf (all-pass) | 8,4% | 16% |
| AA-Briefcase v1.1 (Elo) | 987 | 1340 |
| Terminal-Bench 4.0 (pass rate) | 0% | 27% |
| Artificial Analysis Intelligence Index v5.0.1 | no disponible | 23 |
| Harvey LAB-AA v1.1 (criterion pass rate) | no disponible | 87,7% |
| Harvey LAB-AA v1.1 (all-pass antes de chequeo de alucinación) | no disponible | 8,3% |
| Harvey LAB-AA v1.1 (all-pass tras chequeo de alucinación) | no disponible | 0,8% |

No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el repo pesa 129,3 GB en safetensors (probablemente FP8); en FP8 se necesita aproximadamente 1 GPU de 141 GB o reparto en varias. En cuantizaciones de menor precisión no se dispone de datos.
- Configuración recomendada por el autor: 4 GPUs de clase 141 GB (H20-3e / H200) o nodos Blackwell de 4 GPUs (B300 / GB300) con `--tp 4` y contexto de 262.144 tokens.
- En GPUs de 80 GB (H100 / H800) se recomienda escalar a `--tp 8`.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en precisión completa; no se documentan opciones GGUF ni llama.cpp.
- Opciones de despliegue: SGLang (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`, recomendada con decodificación especulativa NEXTN) y vLLM (con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`, `--mamba-cache-mode align` y parsers `ling3`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el propio predecesor Ling-3.0-flash-VL se usa como base de comparación en la model card (ver tabla de benchmarks). No se han facilitado comparaciones con otros modelos MoE multimodales de la misma categoría.

## Limitaciones y advertencias

- La tasa all-pass en Harvey LAB-AA cae del 8,3% al 0,8% tras aplicar el chequeo de alucinaciones de material, lo que indica un riesgo relevante de alucinación en tareas legales y de documentos profesionales.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá de lo que se observe empíricamente.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias de `custom_code` (`bailing_moe_v3_vl`) y las licencias de las herramientas de despliegue.
- Requiere `--trust-remote-code` en SGLang y vLLM, lo que implica ejecutar código del repositorio; auditar antes en entornos sensibles.
- El rendimiento óptimo depende de activar `enable_thinking` y de usar los parámetros de muestreo recomendados (temperature 1.0, top_p 0.95, top_k 20); desviarse puede degradar resultados.
- El despliegue exige hardware de gama alta (4-8 GPUs de 80-141 GB); no es viable en GPUs de consumo en la configuración documentada.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Ling-3.2-air
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-VL (referenciado en la model card; el enlace directo de Ling-3.2-air en ModelScope no está disponible)
- Organización en Hugging Face: https://huggingface.co/inclusionAI
- Predecesor Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Imagen SGLang: `lmsysorg/sglang:dev-Ling-3.0-flash-VL` (Docker Hub; URL no disponible en la información)
