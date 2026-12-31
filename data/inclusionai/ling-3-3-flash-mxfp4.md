# inclusionAI/Ling-3.3-flash-mxfp4

## Resumen

Ling-3.3-flash es un modelo de lenguaje multimodal nativo de tipo mixture-of-experts (MoE) desarrollado por inclusionAI (equipo vinculado a Ant Group/Alipay). El modelo combina una arquitectura hibrida con atencion lineal y mecanismos de atencion dispersa, con 560B parametros totales y 25B activos por token, y soporta entradas de texto, imagen y video en una ventana de contexto de 1M tokens.

La version publicada en el repositorio `inclusionAI/Ling-3.3-flash-mxfp4` es una distribucion cuantizada en MXFP4 (8-bit/fp8 en los metadatos del Hub) pensada para despliegue en produccion sobre hardware de alta gama. El modelo se presenta como una mejora de Ling-3.2-flash, con avances notables en razonamiento cientifico, automatizacion de flujos multi-paso, comprension de documentos profesionales y reduccion de alucinaciones (del 34,7% al 20,8% segun AA-Omniscience).

Es relevante ahora porque representa una de las apuestas mas recientes por modelos MoE multimodales de contexto extremadamente largo con licencia MIT, lo que facilita su adopcion comercial y su despliegue en infraestructuras propias mediante SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (bailing_moe_v3_vl), 72 capas transformer |
| Parametros totales | 560B (metadatos del Hub: 290.661.118.768 pesos) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (8-bit/fp8 segun metadatos del Hub) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code) |
| Tamano del repo | 309,9 GB |
| Pipeline | image-text-to-text |
| Capas de atencion | 63 KDA + 9 CSA (proporcion 7:1) |
| Capas densas | 4 |
| Expertos enrutados | 512 |
| Expertos compartidos | 1 |
| Expertos activados | 8 |
| Cabezas de indexer | 32 |
| Ratio de compresion del indexer | 4 |
| Top-k del indexer | 2048 |
| Cabezas de atencion | 64 |
| Hidden size | 4096 |
| Tamano intermedio de experto | 1280 |
| Tamano intermedio denso | 10240 |
| Tamano de vocabulario | 157184 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE hibrida con atencion lineal (KDA, probablemente kernelized/linear attention) combinada con atencion dispersa (CSA, compressed sparse attention) en proporcion 7:1 sobre 72 capas transformer. Cuenta con 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token, con un tamano intermedio de experto de 1280 y 4 capas densas de 10240. El mecanismo de indexer con 32 cabezas, ratio de compresion 4 y top-k 2048 sugiere un esquema de recuperacion dispersa para gestionar eficientemente el contexto de 1M tokens.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones como decodificacion especulativa nativa, aunque la documentacion de SGLang menciona soporte para DSpark speculative decoding en el despliegue. El modelo es multimodal nativo (texto, imagen y video) y se distribuye con codigo personalizado (`custom_code`) que requiere `--trust-remote-code` en SGLang.

## Capacidades

- Generacion de texto y razonamiento complejo, con mejoras sustanciales en tareas cientificas (Terminal-Bench-Science 0.1: 19,1% a 39,0%) y razonamiento de alto nivel (HLE Diamond: 18,5 a 37,1).
- Comprension multimodal nativa: entradas de texto, imagen y video en el mismo modelo.
- Contexto de 1M tokens, adecuado para documentos extensos, repositorios de codigo y conversaciones multi-turno largas.
- Automatizacion de flujos multi-paso y agentes (AutomationBench-AA: 64,4 a 78,7).
- Soporte de tool calling / function calling, con parser dedicado en SGLang (`--tool-call-parser`).
- Modo de razonamiento con parser configurable (`--reasoning-parser auto`), que implica etiquetas think en la salida.
- Comprension de documentos profesionales y extraccion de informacion fiable (GDP.pdf: 38,0% de tareas completadas correctamente, frente a 24,8% de la version anterior).
- Capacidades multilingues limitadas a ingles y chino.
- Reduccion significativa de alucinaciones (AA-Omniscience: tasa del 34,7% al 20,8%, con precision del 31,8% al 34,0%).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo de interacciones y documentos adjuntos (imagenes de facturas, capturas) sin truncar informacion.
- Analisis de documentos extensos: procesamiento de informes PDF, contratos o expedientes completos renderizados como imagenes o texto, con capacidad de razonamiento sobre el corpus completo (evaluado en OfficeQAPro v2 y GDP.pdf).
- Agentes de automatizacion de flujos: orquestacion de tareas multi-paso con tool calling y razonamiento iterativo, adecuado para pipelines internos donde el modelo decide que herramientas invocar y en que orden.
- Generacion y revision de codigo en produccion: soporte de function calling y evaluacion en benchmarks como FrontierCode-AA 2.0, ProgramBench y SWE-Marathon v1.2, integrable en pipelines de CI/CD para revision de PRs y resolucion de incidencias.
- Investigacion cientifica asistida: razonamiento sobre literatura tecnica, datos experimentales y problemas de dominio cientifico, con mejoras notables en Terminal-Bench-Science y HLE Diamond.
- Analisis de video y contenido visual: al ser un modelo image-text-to-text nativo, puede describir, resumir y responder preguntas sobre videos e imagenes en aplicaciones de vigilancia, accesibilidad o moderacion de contenido.
- Busqueda aumentada y navegacion web: evaluado en BrowseComp con gestion de contexto (umbral de compresion de 200k tokens), adecuado para agentes de investigacion que navegan y sintetizan informacion de multiples fuentes.
- Analisis de graficos y visualizacion de datos: evaluado en Chartography_with_tools, util para extraer y razonar sobre graficos en informes financieros o cientificos.

## Benchmarks y rendimiento

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---|---|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1% | 39,0% |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (tareas completadas) | 24,8% | 38,0% |
| AA-Omniscience (tasa de alucinacion) | 34,7% | 20,8% |
| AA-Omniscience (precision) | 31,8% | 34,0% |

La model card menciona tambien evaluaciones en FrontierCode-AA 2.0, ProgramBench (v1.2.5, 200 tareas), SWE-Marathon v1.2, FrontierSWE v2, SkillsBench (87 tareas, 32 mejoradas), Toolathlon (108 tareas, 28 mejoradas), BrowseComp (agente unico, umbral de compresion 200k, pass@1) y OfficeQAPro v2 (Claude Code v2.1.152), pero no se proporcionan los valores numericos concretos de estos benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 309,9 GB en MXFP4 (8-bit/fp8), por lo que se requiere al menos ~310 GB de VRAM agregada solo para los pesos, mas overhead de KV cache y activaciones.
- Configuraciones verificadas en la documentacion de SGLang:
  - 4x H200 o H20-3e con TP4 para contexto nativo de 1M tokens.
  - 2x B300 o GB300 con TP2.
  - 4x B200 con TP4.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de gama alta; requiere un nodo multi-GPU de clase enterprise.
- Opciones de despliegue: SGLang (imagen oficial `lmsysorg/sglang:ling-3.3-flash`), con soporte para DSpark speculative decoding, HiCache L2/L3 y PD disaggregation. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.3-flash | 560B totales / 25B activos | 1M tokens | MIT | Multimodal nativo (texto, imagen, video), AA Intelligence Index 41 |
| Ling-3.2-flash | Escala similar (no detallada) | No disponible | No disponible | Version anterior, AA Intelligence Index 30 |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No se proporcionan datos de modelos comparables en la informacion |

No se dispone de informacion suficiente para comparar con modelos de otros desarrolladores de la misma categoria (MoE multimodal de gran escala). La unica comparacion disponible es con la version anterior Ling-3.2-flash, que muestra mejoras de 11 puntos en el indice de inteligencia y reducciones notables en alucinacion.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado principalmente en ingles y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: aunque se reduce del 34,7% al 20,8% en AA-Omniscience, sigue siendo un riesgo relevante en produccion; se recomienda validacion humana en dominios criticos.
- Limitaciones de contexto: aunque soporta 1M tokens, el rendimiento efectivo a longitudes extremas puede degradarse; la evaluacion de BrowseComp usa un umbral de compresion de 200k tokens, lo que sugiere que el contexto practico optimo es menor que el maximo nominal.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo requiere `--trust-remote-code`, lo que implica ejecutar codigo personalizado del autor; conviene auditar dicho codigo antes de desplegar en entornos sensibles.
- Caveats para produccion: el tamano del repositorio (309,9 GB) y los requisitos de hardware (minimo 2-4 GPUs de clase H200/B200/B300) limitan su despliegue a infraestructuras enterprise; no hay soporte documentado para cuantizaciones mas agresivas (4-bit) ni para motores de inferencia distintos de SGLang.
- Idiomas: solo ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Evaluaciones: varios benchmarks mencionados (FrontierCode-AA 2.0, ProgramBench, SWE-Marathon, FrontierSWE, SkillsBench, Toolathlon, BrowseComp, OfficeQAPro v2) no incluyen valores numericos en la informacion disponible, lo que impide verificar el rendimiento absoluto en esas tareas.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Ling-3.3-flash-mxfp4
- Organizacion en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Modelo anterior (Ling-3.2-flash): https://huggingface.co/inclusionAI/Ling-3.2-flash
- Cookbook de SGLang para Ling-3.3-flash: https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash
- Imagen Docker de SGLang: `lmsysorg/sglang:ling-3.3-flash`
