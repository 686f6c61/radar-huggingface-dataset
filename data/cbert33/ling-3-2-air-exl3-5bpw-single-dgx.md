# cbert33/Ling-3.2-Air-EXL3-5bpw-Single-DGX

## Resumen

Ling-3.2-air es un modelo multimodal nativo de pesos abiertos desarrollado por inclusionAI (equipo vinculado a Ant Group), publicado bajo licencia MIT. Se trata de un modelo de arquitectura híbrida linear-MoE con 124.000 millones de parámetros totales y 5.500 millones activos por token, diseñado para automatización de flujos de trabajo, razonamiento sobre documentos profesionales y tareas de análisis cuantitativo y legal. Comparte la arquitectura multimodal nativa de Ling-3.0-flash-VL, su predecesor.

La ficha que nos ocupa no documenta el modelo original, sino una cuantización EXL3 (trellis de ExLlamaV3) a 5.0 bits por peso realizada por el usuario cbert33, dimensionada específicamente para ejecutarse en un único DGX Spark (GB10, 128 GB de memoria unificada). El repositorio ocupa 81,0 GB en disco repartidos en 11 shards, con el `lm_head` y la torre de visión almacenados a 6 bits. Esta cuantización reduce el peso del modelo lo suficiente como para caber en un sistema de memoria unificada de gama workstation, algo imposible con los pesos en BF16 originales.

El interés actual de esta variante radica en que demuestra la viabilidad de desplegar un MoE multimodal de 124B en hardware de escritorio de memoria unificada, manteniendo la torre de visión completa (977 tensores verificados) y el pipeline image-text-to-text operativo. Es relevante para desarrolladores que quieran evaluar el modelo original sin acceso a clústeres multi-GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, ratio 5:1), con torre de visión |
| Parámetros totales | 124B (modelo original); 40.500.638.816 parámetros en el checkpoint cuantizado |
| Parámetros activos | 5,5B |
| Longitud de contexto | 262.144 tokens (256K, según la receta de SGLang) |
| Tipos de cuantización | EXL3 5,0 bpw para el LM; 6 bits para `lm_head`; 6 bits para la torre de visión (162 tensores cuantizados + 329 sin cuantizar); codebook `mul1` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 / exllamav3, `custom_code`, requiere `trust_remote_code`) |

Otros datos técnicos del modelo original: 2 capas densas, 512 expertos enrutados, 1 experto compartido, 8 expertos activados, 32 cabezas de atención, hidden size 2560, tamaño intermedio de experto 768, tamaño intermedio denso 6144, vocabulario de 157.184 tokens.

## Arquitectura y entrenamiento

El modelo original emplea una arquitectura híbrida que combina capas de atención lineal KDA (Kimi Delta Attention) con capas de atención Gated MLA en proporción 5:1 (35 capas KDA frente a 7 capas Gated MLA), más 2 capas densas. El componente MoE cuenta con 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token, lo que resulta en 5,5B parámetros activos sobre un total de 124B. La torre de visión forma parte de la arquitectura nativa multimodal, no es un adaptador añadido, y el pipeline declarado es image-text-to-text con soporte de vídeo mediante el tipo de mensaje `video_url`.

El modelo soporta decodificación especulativa MTP (NEXTN), integrada en la imagen de SGLang recomendada, y dispone de parsers automáticos de razonamiento y de tool calling (`ling3`) resueltos desde la plantilla de chat. La cuantización EXL3 utiliza los parámetros de calibración por defecto del conversor y el codebook `mul1`; el autor verificó 254.443 tensores en el índice de shards, 61.938 entradas de módulo en `quantization_config.json` y la presencia de los 977 tensores de visión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen, vídeo y texto en el mismo pipeline (`image-text-to-text`).
- Modo de razonamiento explícito (`enable_thinking`), activable mediante `chat_template_kwargs`, con parser de razonamiento dedicado.
- Tool calling / function calling con parser automático `ling3` y compatibilidad con el formato de la API de chat completions.
- Automatización de flujos de trabajo y tareas de terminal (evaluado en Terminal-Bench 4.0 y AutomationBench-AA).
- Razonamiento sobre documentos profesionales: análisis cuantitativo de datos y trabajo legal (evaluado en Harvey LAB-AA y GDP.pdf).
- Capacidades multilingües: no disponible (no se especifican idiomas en la información).
- Soporte de decodificación especulativa MTP (NEXTN) para acelerar la inferencia en SGLang.
- Integración con SGLang y con una build específica de vLLM (`vllm-ling-v3`).

## Casos de uso

- Automatización de flujos de trabajo administrativos: el modelo está optimizado para workflow automation (61% en AutomationBench-AA), por lo que encaja en pipelines que encadenan lectura de documentos, extracción de datos y ejecución de acciones con tool calling.
- Análisis de documentos profesionales con imágenes: gracias a la torre de visión nativa y a la ventana de 256K tokens, puede procesar contratos, informes escaneados o tablas complejas en una sola pasada sin trocear el documento.
- Asistencia legal y revisión de contratos: el 87,7% de criterios superados en Harvey LAB-AA v1.1 lo hace apto para tareas de revisión asistida, siempre con verificación humana dado el bajo all-pass tras el chequeo de alucinaciones (0,8%).
- Análisis cuantitativo de datos: puede interpretar gráficos, tablas y capturas de hojas de cálculo junto con el texto de contexto para generar resúmenes o validaciones.
- Agentes de terminal y operaciones: con un 27% de pass rate en Terminal-Bench 4.0, sirve para agentes que ejecutan comandos y validan resultados en entornos controlados, con supervisión.
- Despliegue en workstation de memoria unificada: esta cuantización concreta permite ejecutar el modelo en un DGX Spark (GB10) para prototipado, demos internas o evaluación comparativa antes de escalar a clúster.
- Procesamiento de vídeo para descripción o extracción de eventos: el soporte de `video_url` permite resumir grabaciones o extraer información estructurada de secuencias.

## Benchmarks y rendimiento

Resultados publicados por inclusionAI para el modelo original (no para esta cuantización):

| Benchmark | Ling-3.2-air | Predecesor (Ling-3.0-flash-VL) |
|---|---|---|
| Artificial Analysis Intelligence Index v5.0.1 | 23 | no disponible |
| AutomationBench-AA | 61% | 15,7% |
| GDP.pdf (all-pass) | 16% | 8,4% |
| AA-Briefcase v1.1 (Elo) | 1340 | 987 |
| Terminal-Bench 4.0 (pass rate) | 27% | 0% |
| Harvey LAB-AA v1.1 (criterion pass) | 87,7% | no disponible |
| Harvey LAB-AA v1.1 (all-pass, antes de chequeo de alucinación) | 8,3% | no disponible |
| Harvey LAB-AA v1.1 (all-pass, tras chequeo de alucinación) | 0,8% | no disponible |

No se han publicado resultados de benchmarks específicos para la cuantización EXL3 5,0 bpw; los datos anteriores corresponden al modelo base en su precisión original.

## Requisitos de hardware

- VRAM/memoria estimada: 81,0 GB de pesos en disco; el autor confirma que cabe en un DGX Spark GB10 con unos 103 GB de memoria unificada utilizables.
- GPU recomendadas para el modelo original: 4× H20-3e o H200 (141 GB por GPU) con `--tp 4` para 256K de contexto; 4× B300/GB300 (Blackwell); en tarjetas de 80 GB (H100/H800) se requiere `--tp 8`.
- Consumer GPU: esta cuantización no cabe en GPUs de consumo convencionales (24 GB o menos); está pensada para memoria unificada de 128 GB. El modelo original en BF16 tampoco cabe en una sola GPU de consumo.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3), SGLang (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`, recomendada para el modelo original), vLLM mediante la build `inclusionAI/vllm-ling-v3`. Para esta cuantización concreta, el formato EXL3 implica ExLlamaV3 como vía principal.
- Latencia y throughput: no disponible. El modelo original admite decodificación especulativa NEXTN en SGLang, que reduce la latencia de decodificación, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air (original) | 124B | 5,5B | 256K | MIT | Multimodal nativo, MoE híbrido KDA/MLA |
| Ling-3.0-flash-VL | no disponible | no disponible | no disponible | no disponible | Predecesor directo, misma arquitectura multimodal |
| Ling-3.2-air EXL3 5bpw (esta ficha) | 40,5B en checkpoint cuantizado | 5,5B | 256K | MIT | Cuantización para DGX Spark, torre de visión a 6 bits |

No se dispone en la información proporcionada de comparaciones con modelos de otros fabricantes de la misma categoría (tamaño o tarea).

## Limitaciones y advertencias

- Riesgo de alucinación material: el all-pass de Harvey LAB-AA cae del 8,3% al 0,8% tras aplicar el chequeo de alucinaciones, lo que indica que el modelo produce con frecuencia contenido plausible pero incorrecto en tareas legales; requiere verificación humana obligatoria.
- La cuantización a 5,0 bpw introduce pérdida de precisión respecto al modelo original; no se han publicado evaluaciones que cuantifiquen esa degradación.
- La torre de visión se almacena a 6 bits con 329 tensores sin cuantizar, lo que puede afectar tareas de percepción fina (OCR de baja resolución, detalles pequeños).
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del inglés o el chino sin evaluación previa.
- El checkpoint requiere `trust_remote_code` y código personalizado (`bailing_moe_v3_vl`), lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en producción.
- El soporte de esta cuantización en motores de inferencia distintos de ExLlamaV3 no está documentado.
- Aunque la licencia del modelo base es MIT, el uso comercial de esta cuantización concreta debe verificarse contra los términos del modelo original y las licencias de las herramientas utilizadas en la conversión.
- El número de descargas (35) y likes (2) es muy bajo, lo que sugiere poca validación comunitaria de esta cuantización específica.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/cbert33/Ling-3.2-Air-EXL3-5bpw-Single-DGX
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Modelo en ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Organización en Hugging Face: https://huggingface.co/inclusionAI
- Predecesor: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Build de vLLM para Ling: https://github.com/inclusionAI/vllm-ling-v3
- Imagen de SGLang recomendada: `lmsysorg/sglang:dev-Ling-3.0-flash-VL` (Docker Hub)
