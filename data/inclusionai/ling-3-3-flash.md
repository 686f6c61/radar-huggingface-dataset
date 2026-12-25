# inclusionAI/Ling-3.3-flash

## Resumen

Ling-3.3-flash es un modelo de lenguaje multimodal nativo con arquitectura de mezcla de expertos (MoE) híbrida desarrollado por inclusionAI. Cuenta con 564.000 millones de parámetros totales y 25.000 millones activos por token, y procesa entradas de texto, imagen y vídeo dentro de una ventana de contexto de 1 millón de tokens.

El modelo es la evolución del Ling-3.2-flash, con el que comparte escala de parámetros, y supone una mejora notable en razonamiento científico, automatización de flujos multi-paso y fiabilidad factual: sube de 30 a 41 puntos en el Artificial Analysis Intelligence Index v5.1.1 y reduce la tasa de alucinación del 34,7 % al 20,8 % en AA-Omniscience. Se publica bajo licencia MIT con pesos en formato safetensors y fp8, lo que facilita tanto la evaluación académica como el uso comercial.

Su relevancia inmediata radica en combinar una ventana de 1M de tokens con capacidades multimodales y de automatización en un modelo de código abierto, compitiendo en la liga de los modelos fronterizos de razonamiento y agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida con capas lineales y de atención (Hybrid-linear MoE, `bailing_moe_v3_vl`) |
| Parámetros totales | 564.000 millones (564B) |
| Parámetros activos | 25.000 millones (25B) por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | FP8 (pesos publicados en fp8); otras cuantizaciones: no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (con código personalizado `custom_code`) |
| Capas transformer | 72 (63 KDA + 9 CSA, proporción 7:1) |
| Capas densas | 4 |
| Expertos enrutados | 512 |
| Expertos compartidos | 1 |
| Expertos activados | 8 |
| Cabezas de atención | 64 |
| Cabezas indexadoras | 32 (ratio de compresión 4, top-k 2048) |
| Tamaño oculto | 4096 |
| Tamaño intermedio de experto | 1280 |
| Tamaño intermedio denso | 10240 |
| Vocabulario | 157.184 tokens |
| Tamaño del repositorio | 566,7 GB |

## Arquitectura y entrenamiento

Ling-3.3-flash emplea una arquitectura MoE híbrida de 72 capas transformer. La composición de capas de atención es de 63 capas KDA (atención lineal) y 9 capas CSA (atención con compresión), en una proporción 7:1, lo que reduce el coste computacional de la atención sobre contextos muy largos. La capa MoE incluye 512 expertos enrutados más un experto compartido, con 8 expertos activados por token, lo que explica el ratio 564B/25B entre parámetros totales y activos. El vocabulario de 157.184 tokens y el módulo de proyección multimodal nativo habilitan la entrada simultánea de texto, imagen y vídeo.

El número de tokens de entrenamiento, la composición del dataset y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada. Sí consta que el modelo se sirve con decodificación especulativa (DSpark) y soporte de HiCache L2/L3 en SGLang, y que su evaluación de agentes se realizó con Claude Code en varios benchmarks (ProgramBench, SWE-Marathon v1.2, FrontierSWE v2, OfficeQAPro v2).

## Capacidades

- Generación de texto y razonamiento complejo, con mejoras específicas en razonamiento científico (Terminal-Bench-Science 0.1: 39,0 %; HLE Diamond: 37,1).
- Comprensión y generación de código, incluyendo tareas de ingeniería de software de largo alcance (SWE-Marathon v1.2, FrontierSWE v2, FrontierCode-AA 2.0).
- Entrada multimodal nativa de texto, imagen y vídeo.
- Ventana de contexto de 1M de tokens con gestión de contexto y compresión (umbral de compresión de 200k en evaluación de agentes).
- Soporte de tool calling y function calling (parsers `tool-call-parser auto` y `reasoning-parser auto` integrados en SGLang).
- Automatización de flujos multi-paso y uso de herramientas (AutomationBench-AA: 78,7; Toolathlon; SkillsBench).
- Comprensión documental profesional, incluida extracción y razonamiento sobre PDFs y gráficos (GDP.pdf: 38,0 % de tareas completas; OfficeQAPro v2; Chartography_with_tools).
- Búsqueda web agéntica (BrowseComp evaluado con un agente y Perplexity Search API).
- Fiabilidad factual mejorada: tasa de alucinación del 20,8 % con precisión del 34,0 % en AA-Omniscience.
- Idioma y cobertura multilingüe: no disponible.

## Casos de uso

- Ingeniería de software autónoma: el modelo puede resolver tareas de repositorio completo (SWE-Marathon v1.2, FrontierSWE v2) e integrarse en pipelines de CI/CD como agente que propone parches y los valida contra la suite de tests.
- Atención al cliente con documentos extensos: su ventana de 1M de tokens y su soporte multimodal permiten cargar manuales, contratos o conversaciones históricas completas y responder consultas multi-turno con trazabilidad.
- Automatización de flujos de trabajo en empresas: con su puntuación de 78,7 en AutomationBench-AA y soporte de tool calling, encaja en orquestadores de agentes que encadenan APIs, consultas a bases de datos y acciones sobre sistemas internos.
- Análisis de documentos profesionales: extracción y razonamiento sobre PDFs, informes financieros y gráficos (GDP.pdf, OfficeQAPro v2) para tareas de auditoría o cumplimiento normativo.
- Investigación científica asistida: su mejora en Terminal-Bench-Science 0.1 y HLE Diamond lo hace adecuado para asistentes de laboratorio que ejecutan scripts, intérpretes y análisis de resultados.
- Búsqueda e investigación web agéntica: con gestión de contexto y acceso a buscadores externos (configuración de BrowseComp), sirve para informes de mercado o revisión bibliográfica con citas.
- Análisis de vídeo e imagen en producción: clasificación, descripción y extracción de información de vídeo o imagen sin modelos adicionales, al ser multimodal nativo.
- Asistente de programación dentro del IDE: integrado mediante servidor SGLang con parsers de tool calling y razonamiento, para completado, refactorización y explicación de código.

## Benchmarks y rendimiento

| Benchmark | Ling-3.3-flash | Ling-3.2-flash |
|---|---|---|
| Artificial Analysis Intelligence Index v5.1.1 | 41 | 30 |
| Terminal-Bench-Science 0.1 | 39,0 % | 19,1 % |
| HLE Diamond | 37,1 | 18,5 |
| AutomationBench-AA | 78,7 | 64,4 |
| GDP.pdf (tareas completas) | 38,0 % | 24,8 % |
| AA-Omniscience (tasa de alucinación) | 20,8 % | 34,7 % |
| AA-Omniscience (precisión) | 34,0 % | 31,8 % |

Nota: la model card menciona además resultados en FrontierCode-AA 2.0, ProgramBench, SWE-Marathon v1.2, FrontierSWE v2, SkillsBench, Toolathlon, BrowseComp, OfficeQAPro v2 y Chartography_with_tools, pero sus valores numéricos no figuran en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 564B parámetros en FP8 el peso ocupa del orden de 560 GB, por lo que no es viable en una sola GPU de consumo.
- Configuraciones verificadas por el autor: 8× H200 o 8× B200 (141 GB por GPU) con TP8 para contexto nativo de 1M, y 4× GB300 (SM103) con TP4 en la matriz de lanzamiento de SGLang.
- GPU de consumo: no cabe en RTX 4090 ni en tarjetas de menos de 80 GB sin paralelismo o cuantización adicional no documentada.
- Opciones de despliegue: SGLang (imagen oficial `lmsysorg/sglang:ling-3.3-flash` con `--trust-remote-code`, `--reasoning-parser auto`, `--tool-call-parser auto`), con soporte de decodificación especulativa DSpark, HiCache L2/L3 y desagregación prefill/decode (PD). vLLM, llama.cpp, Ollama o TGI: no disponible en la documentación consultada.
- Latencia y throughput: no disponibles.
- Como opción remota, puede consumirse vía API de proveedores de inferencia sin hardware propio (no se especifica cuál).

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.3-flash | 564B / 25B | 1M tokens | MIT | Hugging Face, ModelScope |
| Ling-3.2-flash | Misma escala (564B clase) | no disponible | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con su predecesor Ling-3.2-flash, del que mejora entre 11 puntos en el índice Artificial Analysis y reducciones de alucinación del 40 % en AA-Omniscience. Otros modelos de la misma categoría (MoE multimodal de gran escala) son evaluados en las figuras de la model card, pero sus resultados no están disponibles en texto en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: aunque se reduce al 20,8 % en AA-Omniscience, sigue siendo significativo; conviene validación en producción.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Limitaciones de idioma: la cobertura de idiomas no está especificada; el comportamiento en castellano u otros idiomas distintos del inglés no está validado.
- Coste de despliegue: el modelo exige 8 GPUs de 141 GB o 4 GB300; no es viable en hardware de consumo y el tamaño del repositorio (566,7 GB) complica las descargas.
- Código personalizado: requiere `--trust-remote-code` en SGLang, es decir, ejecutar código del autor no integrado en la biblioteca estándar; debe revisarse en entornos con requisitos de seguridad.
- Licencia MIT: permite uso comercial con atribución; no hay restricciones documentadas.
- Evaluación de benchmarks: varios resultados proceden de harnesses propios (Claude Code, ajustes en SkillsBench y Toolathlon) con condiciones específicas; los números no son directamente comparables con evaluaciones estándar sin leer la metodología.
- Ajustes de benchmark: el autor modificó 32 de 87 tareas de SkillsBench y 28 de 108 de Toolathlon, lo que debe tenerse en cuenta al interpretar esas puntuaciones.
- Ventana de 1M: las configuraciones de servicio por defecto pueden limitar la longitud efectiva; se requiere la receta de SGLang documentada para aprovecharla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Modelo en ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Predecesor Ling-3.2-flash: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Cookbook de SGLang para Ling-3.3-flash: https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash
