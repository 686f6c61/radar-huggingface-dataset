# cbert33/Ling-3.2-Air-EXL3-5bpw-Single-DGX

## Resumen

Ling-3.2-air es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por inclusionAI (equipo vinculado a Ant Group). Este repositorio concreto, publicado por el usuario cbert33, no contiene los pesos originales en precisión completa, sino una cuantización EXL3 (trellis de ExLlamaV3) a 5.0 bits por peso, dimensionada específicamente para ejecutarse en un único DGX Spark (GB10) con 128 GB de memoria unificada. El modelo base es inclusionAI/Ling-3.2-air, de arquitectura híbrida linear-MoE con 124.000 millones de parámetros totales y 5.500 millones activos por token.

La propuesta de valor de esta cuantización es clara: permite servir un modelo multimodal de gran tamaño en hardware de escritorio de gama alta (un solo nodo GB10) reduciendo el peso en disco a 81 GB, frente a los aproximadamente 250 GB que ocuparían los pesos en BF16. El modelo base está orientado a automatización de flujos de trabajo, razonamiento sobre documentos profesionales, análisis cuantitativo y tareas legales, con soporte nativo de imagen, vídeo y texto.

Es relevante ahora porque combina tres tendencias: arquitecturas MoE eficientes con atención híbrida (KDA + MLA), soporte multimodal nativo y formatos de cuantización de nueva generación (EXL3) que hacen viable el despliegue local de modelos de escala 100B+. La licencia MIT del modelo base facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (bailing_moe_v3_vl): 35 capas KDA + 7 capas Gated MLA (proporción 5:1), 2 capas densas |
| Parametros totales | 124B (modelo base); 40.500.638.816 tensores contados en safetensors de esta cuantización |
| Parametros activos | 5.5B por token |
| Longitud de contexto | 1M tokens (config modificada en esta cuantización); receta recomendada de 256K en SGLang |
| Tipos de cuantizacion | EXL3 trellis 5.0 bpw para el LM, 6 bits para lm_head, 6 bits para el vision tower (162 tensores cuantizados + 329 sin cuantizar), codebook mul1 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 / exllamav3), 11 shards, 81.0 GB en disco |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas de atención lineal KDA (Kimi Delta Attention, 35 capas) con capas de atención Gated MLA (Multi-head Latent Attention, 7 capas) en proporción 5:1, más dos capas densas. El componente MoE cuenta con 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token. La dimensión oculta es 2560, con tamaño intermedio de experto de 768 y tamaño intermedio denso de 6144, 32 cabezas de atención y un vocabulario de 157.184 tokens. Esta configuración permite un ratio de activación de apenas el 4,4% de los parámetros totales, lo que reduce drásticamente el coste de inferencia por token.

El modelo base comparte arquitectura multimodal nativa con Ling-3.0-flash-VL e incorpora un vision tower que procesa imágenes y vídeo. La model card original menciona soporte de decodificación especulativa MTP (NEXTN) en SGLang, parsers automáticos de razonamiento y tool calling (parser `ling3`), y un modo de pensamiento activable mediante `enable_thinking`. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantización EXL3 fue realizada por cbert33 con los parámetros por defecto del conversor, sin calibración personalizada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activable mediante etiquetas think y el parámetro `enable_thinking`.
- Comprensión de imágenes y vídeo de forma nativa (pipeline image-text-to-text), con entrada vía `image_url` y `video_url`.
- Razonamiento sobre documentos profesionales: análisis de PDFs, informes financieros y documentación legal.
- Automatización de flujos de trabajo (workflow automation), con mejora notable respecto a la versión anterior según la model card.
- Análisis cuantitativo de datos y tareas de tipo terminal (Terminal-Bench).
- Soporte de tool calling / function calling con parser dedicado (`ling3`).
- Capacidades de agente y razonamiento multi-paso.
- Multilingüismo: no disponible en detalle.

## Casos de uso

- Automatización de flujos documentales: extracción y razonamiento sobre PDFs profesionales (informes, contratos, estados financieros) aprovechando el contexto extendido de hasta 1M tokens para procesar documentos completos sin fragmentación.
- Análisis legal asistido: revisión de contratos y verificación de criterios legales, dado el rendimiento reportado en Harvey LAB-AA (87,7% de criterios superados) y el filtro de alucinación de material.
- Análisis cuantitativo de datos: interpretación de tablas, series temporales y resultados financieros en pipelines de business intelligence.
- Agente de automatización de terminal: ejecución de tareas de línea de comandos y scripting dentro de entornos controlados, apoyándose en el 27% de pass rate en Terminal-Bench 4.0.
- Asistente multimodal de atención al cliente: conversaciones multi-turno con entrada de imágenes (capturas, fotos de producto) y contexto largo para historial de cliente.
- Despliegue local en un único DGX Spark: prototipado e investigación con un modelo de 124B en hardware de escritorio, sin necesidad de clúster multi-GPU.
- Generación de código y automatización de CI/CD: integración mediante tool calling en pipelines con parsers compatibles con SGLang y vLLM.

## Benchmarks y rendimiento

Resultados reportados en la model card del modelo base (inclusionAI/Ling-3.2-air), no de esta cuantización concreta:

| Benchmark | Ling-3.0-flash-VL (predecesor) | Ling-3.2-air |
|---|---|---|
| AutomationBench-AA | 15.7% | 61% |
| GDP.pdf (all-pass) | 8.4% | 16% |
| AA-Briefcase v1.1 (Elo) | 987 | 1340 |
| Terminal-Bench 4.0 (pass rate) | 0% | 27% |
| Artificial Analysis Intelligence Index v5.0.1 | no disponible | 23 |
| Harvey LAB-AA v1.1 (criterios) | no disponible | 87.7% |
| Harvey LAB-AA v1.1 (all-pass, pre-check) | no disponible | 8.3% |
| Harvey LAB-AA v1.1 (all-pass, post-check) | no disponible | 0.8% |

No se han publicado resultados de benchmarks específicos para la versión cuantizada EXL3 5.0 bpw en la información disponible.

## Requisitos de hardware

- VRAM estimada: 81 GB de pesos en disco; aproximadamente 103 GB de memoria utilizable en un GB10, por lo que encaja con margen ajustado para contexto corto y algo de KV cache.
- GPU recomendadas: DGX Spark (GB10, 128 GB unificados) como objetivo principal. Para el modelo base sin cuantizar, la receta oficial recomienda 4× H20-3e/H200 (141 GB) o nodos Blackwell B300/GB300, o 8× H100/H800 en configuraciones de 80 GB.
- Cabe en consumer GPU: no en GPU de consumo convencionales (RTX 4090 de 24 GB). Solo en sistemas con memoria unificada grande como el GB10 o en configuraciones multi-GPU.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3), SGLang (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`), vLLM (fork `inclusionAI/vllm-ling-v3`). llama.cpp y Ollama no soportan EXL3 de forma nativa.
- Latencia y throughput: no disponibles para esta cuantización. El modelo base se beneficia de decodificación especulativa MTP (NEXTN) en SGLang, que reduce la latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air (EXL3 5.0 bpw, este repo) | 124B / 5.5B | 1M (config modificada) | MIT | safetensors EXL3 | Cuantización para DGX Spark |
| Ling-3.2-air (original) | 124B / 5.5B | hasta 256K en receta SGLang | MIT | safetensors BF16 | Pesos completos, requiere multi-GPU |
| Ling-3.0-flash-VL | no disponible | no disponible | no disponible | no disponible | Predecesor arquitectónico |
| Alternativas MoE multimodales de escala similar | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la información proporcionada |

No se dispone de datos suficientes para comparar con modelos de terceros de forma rigurosa en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 5.0 bpw introduce pérdida de precisión respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa degradación.
- El ajuste de contexto a 1M tokens es una modificación de configuración por parte del cuantizador, no una capacidad validada oficialmente; el modelo base recomienda 256K en SGLang.
- Riesgo de alucinación documentado: el propio modelo base reporta una caída del all-pass en Harvey LAB-AA del 8,3% al 0,8% tras aplicar el filtro de alucinación de material, lo que indica una tasa elevada de fabricación de contenido en tareas legales.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado fuera de los idiomas de entrenamiento.
- El despliegue en GB10 deja poco margen de memoria (81 GB de pesos sobre ~103 GB utilizables), lo que limita el tamaño de KV cache y el contexto efectivo en producción.
- Requiere `trust_remote_code=True` y código personalizado (`bailing_moe_v3_vl`), con los riesgos de seguridad asociados.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar las condiciones del vision tower y de los datos de entrenamiento originales.
- El soporte en vLLM requiere un fork específico (`vllm-ling-v3`), lo que puede retrasar actualizaciones de seguridad y compatibilidad.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/cbert33/Ling-3.2-Air-EXL3-5bpw-Single-DGX
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Organización en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Predecesor arquitectónico: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Fork de vLLM para Ling: https://github.com/inclusionAI/vllm-ling-v3
- Imagen SGLang: `lmsysorg/sglang:dev-Ling-3.0-flash-VL` (Docker Hub)
