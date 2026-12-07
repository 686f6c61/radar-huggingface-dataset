# inclusionAI/Ling-3.2-flash

## Resumen

Ling-3.2-flash es un modelo de lenguaje multimodal nativo con arquitectura de mezcla de expertos (MoE) desarrollado por inclusionAI, el equipo de investigacion en IA de Ant Group. Con 560B parametros totales y 25B parametros activos por token, el modelo acepta entradas de texto, imagen y video dentro de una ventana de contexto de 1M tokens. Su arquitectura hibrida combina capas KDA (Kimi Delta Attention) con capas Gated MLA en una proporcion 7:1, lo que reduce el coste computacional del mecanismo de atencion en contextos largos.

La propuesta de valor del modelo se centra en tareas de ingenieria de software multi-paso y procesamiento de documentos profesionales extensos. En DeepSWE resuelve el 72,1% de tareas de ingenieria sobre codigo existente (frente al 59,7% de su predecesor, Ling-3.1-flash-1019), y en Terminal-Bench-Science 0.1 alcanza un 19,1% de exito en flujos cientificos de terminal. Su puntuacion en el Artificial Analysis Intelligence Index v5.0.2 sube de 30 a 33.

Es relevante ahora porque compite directamente con modelos como GLM-5.3-Flash en tareas de agentes que convierten ficheros fuente en hojas de calculo, presentaciones y memorandos (Elo de 1.534 frente a 1.448), y porque ofrece extraccion de texto, tablas y formulas con 92,1 en OmniDocBench 1.5, el mejor resultado entre los siete modelos comparados en la model card. La licencia MIT y el formato FP8 convierten el modelo en una opcion atractiva para despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (63 capas KDA + 9 Gated MLA, proporcion 7:1) |
| Parametros totales | 572.572.234.288 (~572B segun safetensors; 560B segun model card) |
| Parametros activos | 25B |
| Longitud de contexto | 1.048.576 tokens (1M, via YaRN con factor 4.0) |
| Tipos de cuantizacion | FP8 (pesos publicados en fp8) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, bailing_moe_v3_vl) |

## Arquitectura y entrenamiento

Ling-3.2-flash emplea una arquitectura MoE hibrida con 63 capas de atencion KDA (Kimi Delta Attention) y 9 capas Gated MLA en proporcion 7:1, mas 4 capas densas. Cada capa MoE dispone de 512 expertos enrutados y 1 experto compartido, de los cuales se activan 8 por token. La dimension oculta es de 4096, el tamano intermedio de experto de 1280, el intermedio denso de 10240 y el vocabulario de 157.184 tokens. La atencion usa 64 cabezas con RoPE de tipo YaRN (rope_theta 6.000.000, partial_rotary_factor 0.5) extendido desde 262.144 hasta 1.048.576 tokens, con mrope_section [8,12,12] para el tratamiento multimodal y video_rope activado.

El checkpoint incluye pesos de multi-token prediction (MTP), aunque esta desactivado por defecto en inferencia. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El tag bailing_moe_v3_vl indica la familia arquitectonica y el soporte vision-lenguaje nativo. El tag fp8 confirma que los pesos publicados estan en precision de 8 bits, lo que reduce el footprint de almacenamiento (574,7 GB de repo) y acelera la inferencia en GPUs con soporte FP8.

## Capacidades

- Generacion de texto, razonamiento multi-paso y resolucion de tareas de ingenieria de software sobre codebases existentes (72,1% en DeepSWE).
- Entrada multimodal nativa: texto, imagen y video en la misma ventana de contexto.
- Extraccion estructurada de documentos: texto, tablas y formulas (92,1 en OmniDocBench 1.5).
- Tool calling / function calling con parser dedicado (ling3) configurable en SGLang.
- Razonamiento agente multi-paso con thinking mode activado por defecto en la plantilla de chat, desactivable por peticion con enable_thinking: false.
- Capacidades de agente para transformar ficheros fuente en hojas de calculo, presentaciones y memorandos (AA-Briefcase v1.1, Elo 1.534).
- Ejecucion de flujos cientificos en terminal (Terminal-Bench-Science 0.1, 19,1% de exito).
- Procesamiento de documentos profesionales largos con requisitos multiples (GDP.pdf, 24,8% de all-pass).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Ingenieria de software asistida en repositorios existentes: el modelo resuelve tareas multi-paso sobre codebases reales (72,1% en DeepSWE) y puede integrarse en pipelines de CI/CD para corregir bugs, refactorizar modulos o generar parches con contexto de hasta 1M tokens.
- Automatizacion de agentes de terminal: con un 19,1% de exito en Terminal-Bench-Science 0.1, es adecuado para orquestar comandos, interpretar salidas y encadenar pasos en entornos cientificos o de administracion de sistemas.
- Extraccion documental a gran escala: su puntuacion de 92,1 en OmniDocBench 1.5 lo hace idoneo para digitalizar facturas, articulos cientificos y formularios, extrayendo texto, tablas y formulas en una sola pasada.
- Generacion de entregables de oficina a partir de fuentes: en AA-Briefcase v1.1 (Elo 1.534) convierte ficheros de entrada en hojas de calculo, presentaciones y memorandos, util para equipos de consultoria o analisis.
- Analisis de documentos legales o financieros extensos: la ventana de 1M tokens permite cargar contratos o informes completos y verificar requisitos multiples (GDP.pdf, 24,8% all-pass) sin fragmentacion.
- Atencion al cliente multimodal: puede procesar capturas de pantalla, imagenes de producto o video junto con texto en conversaciones multi-turno, aprovechando el contexto largo para mantener historial extenso.
- Analisis de video para monitorizacion o catalogacion: la entrada video_url permite describir, resumir o extraer informacion de clips dentro de la misma ventana de contexto.

## Benchmarks y rendimiento

| Benchmark | Ling-3.2-flash | Ling-3.1-flash-1019 | Otros |
|---|---|---|---|
| DeepSWE | 72,1% | 59,7% | no disponible |
| Terminal-Bench-Science 0.1 | 19,1% | 4,3% | no disponible |
| Artificial Analysis Intelligence Index v5.0.2 | 33 | 30 | no disponible |
| GDP.pdf (all-pass) | 24,8% | 12,6% | no disponible |
| OmniDocBench 1.5 | 92,1 | no disponible | mejor de 7 modelos comparados |
| AA-Briefcase v1.1 (Elo) | 1.534 | no disponible | GLM-5.3-Flash: 1.448 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 574,7 GB en FP8; el despliegue de referencia usa 8 GPUs de clase 141 GB (H20-3e o H200) o 4 nodos Blackwell (B300 / GB300) para contexto de 1M tokens con tensor parallelism 8.
- En GPUs de 80 GB (H100 / H800) es necesario escalar a tp=8 para servir el modelo.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB con contexto completo.
- Opciones de despliegue: SGLang (imagen oficial lmsysorg/sglang:ling-3.2-flash, receta verificada en el cookbook), vLLM (soporte indicado en la model card). No se mencionan llama.cpp ni Ollama, previsiblemente por el tamano y el formato FP8.
- Parsers de razonamiento y tool calling: ling3, autodetectados desde la plantilla de chat o configurables con --reasoning-parser ling3 --tool-call-parser ling3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DeepSWE | AA-Briefcase (Elo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.2-flash | 560B totales / 25B activos | 1M | 72,1% | 1.534 | MIT | Hugging Face, ModelScope, Computrix |
| Ling-3.1-flash-1019 | no disponible | no disponible | 59,7% | no disponible | no disponible | Hugging Face |
| GLM-5.3-Flash (max effort) | no disponible | no disponible | no disponible | 1.448 | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composicion del dataset ni procesos de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo sistematico.
- Riesgo de alucinacion inherente a modelos generativos de este tamano; no se han publicado tasas de factualidad ni evaluaciones de calibracion.
- Idiomas soportados no especificados: no hay garantia de rendimiento fuera de los idiomas cubiertos en el entrenamiento (previsiblemente chino e ingles por el origen del equipo).
- El rendimiento en tareas de agente es parcial (19,1% en Terminal-Bench-Science 0.1), por lo que requiere supervision humana en flujos de produccion criticos.
- El contexto de 1M tokens depende de configuracion YaRN explicita; sin ella, la ventana efectiva se reduce a 262.144 tokens.
- El despliegue exige infraestructura multi-GPU de gama alta (8x H20/H200 o 4 nodos Blackwell); no es viable en hardware de consumo.
- Aunque la licencia es MIT (permisiva para uso comercial), conviene verificar las licencias de los pesos base y de los datos de entrenamiento, no detalladas en la informacion disponible.
- El tag custom_code implica que la carga requiere trust_remote_code, con el riesgo de seguridad asociado a ejecutar codigo del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Organizacion en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.2-flash
- Computrix: https://computrix.ai/sg/models/modelservice-1793847516851001818
- SGLang cookbook: https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.2-flash
- Predecesor Ling-3.1-flash-1019: https://huggingface.co/inclusionAI/Ling-3.1-flash-1019
