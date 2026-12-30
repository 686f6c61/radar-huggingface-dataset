# inclusionAI/LLaDA3.0-Air-Preview

## Resumen

LLaDA3.0-Air-Preview es un modelo multimodal de vision y lenguaje desarrollado por inclusionAI (Inclusion AI), presentado como preview del modelo LLaDA3.0-Air. Se construye sobre Ling-3.2-Air, un modelo Mixture-of-Experts de 124 000 millones de parametros totales y 5 500 millones activos con atencion hibrida (KDA + Gated MLA), al que se ha sometido a un entrenamiento adicional conjunto de prediccion del siguiente token (AR) y reconstruccion enmascarada por bloques (BD).

La innovacion principal es su decodificacion autoespeculativa (Self-Spec): utiliza difusion por bloques para redactar varios tokens en paralelo y una unica pasada autorregresiva para verificarlos, sin necesidad de un modelo borrador separado. El autor reporta aceleraciones de extremo a extremo de 3,27x en tareas generales, 2,44x en tareas de agentes y 2,58x en tareas de vision-lenguaje frente a la decodificacion AR sobre el mismo modelo en BF16.

Es relevante ahora porque combina razonamiento fuerte (93,33 en AIME 2026 y 86,11 en GPQA Diamond), uso de herramientas y agentes (73,03 en Terminal-Bench 2.1) y comprension documental visual (90,82 en OmniDocBench 1.5), con una arquitectura de decodificacion poco habitual que reduce la latencia manteniendo la calidad del modelo verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (KDA + Gated MLA), vision-lenguaje, tipo `llada3_moe_vl`; entrenamiento conjunto AR + difusion por bloques (BiKDA) |
| Parametros totales | 124 868 107 953 (~124,9 B) |
| Parametros activos | 5,5 B (A5.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la guia de despliegue asume BF16; no se documentan formatos cuantizados) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de ~249,8 GB; snapshot completo ~233 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Ling-3.2-Air, un MoE de 124 B con 5,5 B activos organizado con atencion hibrida KDA + Gated MLA. Sobre esa base se continua el entrenamiento optimizando de forma conjunta next-token prediction y reconstruccion enmascarada por bloques. Tres componentes destacan: BiKDA, que permite que los tokens usen contexto bidireccional dentro de un bloque manteniendo el orden causal entre bloques; SOLDIFF, que aprende durante el entrenamiento que tokens enmascarados revelar primero; y una cabeza de correccion TVCE, que reutiliza los tokens redactados anteriormente para re-puntuar candidatos posteriores sin una nueva pasada por el backbone.

El proceso de decodificacion combina un borrador paralelo por difusion de bloques, una correccion opcional mediante TVCE y una verificacion autorregresiva causal. El diagrama del autor muestra verificacion top-1, mientras que el preset de muestreo emplea rejection sampling. No se dispone de los detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, que no figuran en la informacion proporcionada.

## Capacidades

- Generacion de texto en chino e ingles con razonamiento avanzado (matematicas, preguntas de dominio) y seguimiento de instrucciones.
- Vision-lenguaje: interpretacion de imagenes, documentos y graficos, con pipeline `image-text-to-text`.
- Codigo y resolucion de problemas de ingenieria con soporte de uso de herramientas.
- Uso de herramientas y function calling, con resultados reportados en BFCL v4 (71,81) y TAU3-Banking (47,84).
- Capacidades agenticas y razonamiento multi-paso: Terminal-Bench 2.1 (73,03), SWE-bench Pro (51,98), BrowseComp (82,57), AutomationBench v1.0.6 (68,76).
- Busqueda y uso de informacion visual: MMSearch (79,33) y CharXiv-RQ (83,60).
- Document parsing y OCR de alta fidelidad: OmniDocBench 1.5 (90,82).
- Decodificacion acelerada integrada: Self-Spec con borrador por difusion de bloques, correccion TVCE y verificacion AR.
- Despliegue previsto en SGLang (rama `asahi/llada3_moe`).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con razonamiento y uso de herramientas para consultar sistemas internos (se evaluo en TAU3-Banking con 47,84). La decodificacion Self-Spec reduce el tiempo de respuesta en un 2,44x en tareas de agente.
- Asistentes de codigo en produccion: con 79,52 en LiveCodeBench v6 y 51,98 en SWE-bench Pro, puede integrarse en pipelines de CI/CD para revision de parches, generacion de pruebas y resolucion de issues, usando el harness estilo Claude Code con el que se evaluo.
- Automatizacion agente con navegador y terminal: 73,03 en Terminal-Bench 2.1 y 82,57 en BrowseComp lo hacen adecuado para flujos de investigacion web, ejecucion de comandos y tareas de automatizacion (AutomationBench 68,76).
- Extraccion y analisis de documentos: 90,82 en OmniDocBench 1.5 permite digitalizar facturas, informes y tablas; los graficos cientificos se cubren con CharXiv-RQ (83,60).
- Tutoria y resolucion de problemas matematicos: 93,33 en AIME 2026 y 87,41 en OlympiadBench sirven para sistemas de apoyo educativo y generacion de explicaciones paso a paso.
- Busqueda multimodal y verificacion de afirmaciones: con MMSearch (79,33) puede razonar sobre contenido visual y respuestas en conversaciones con apoyo de herramientas de busqueda.
- Analisis cientifico y de ingenieria con codigo: SciCode (50,35) y GPQA Diamond (86,11) permiten prototipar calculos y experimentos asistidos.
- Extraccion estructurada con function calling en aplicaciones internas: BFCL v4 (71,81) y Multi-IF (81,32) respaldan la integracion con APIs y el seguimiento de multiples restricciones.

## Benchmarks y rendimiento

Resultados publicados por el autor (19 benchmarks):

| Categoria | Benchmark | Puntuacion |
|---|---|---:|
| General | LiveCodeBench v6 | 79,52 |
| General | GPQA Diamond | 86,11 |
| General | AIME 2026 | 93,33 |
| General | OlympiadBench | 87,41 |
| General | Multi-IF | 81,32 |
| General | HLE (solo texto) | 27,34 |
| General | AA-LCR 1.1 | 78,40 |
| General | SciCode | 50,35 |
| Agentic | Terminal-Bench 2.1 | 73,03 |
| Agentic | SWE-bench Pro | 51,98 |
| Agentic | TAU3-Banking | 47,84 |
| Agentic | AutomationBench v1.0.6 | 68,76 |
| Agentic | BrowseComp | 82,57 |
| Agentic | BFCL v4 | 71,81 |
| Vision-language | MMMU-Pro Vision | 75,66 |
| Vision-language | MMSearch | 79,33 |
| Vision-language | CharXiv-RQ | 83,60 |
| Vision-language | OmniDocBench 1.5 | 90,82 |
| Vision-language | GDPval-AA v2.1 | 1496,90 |

Notas metodologicas del autor: puntuacion a nivel de paso para SciCode, harness de Claude Code para SWE-bench Pro y puntuacion parcial AA para AutomationBench v1.0.6. GDPval-AA v2.1 usa una escala propia. Las condiciones de evaluacion varian entre modelos; el autor no detalla los cuatro modelos de comparacion en el texto disponible.

Una de las cifras principales reportadas es la aceleracion de Self-Spec frente a AR sobre el mismo modelo BF16 (1x):

| Workload | Benchmarks | Decoding | Extremo a extremo |
|---|---:|---:|---:|
| General | 6 | 3,38x | 3,27x |
| Agentic | 6 | 3,35x | 2,44x |
| Vision-language | 4 | 2,65x | 2,58x |

En una prueba de una sola peticion sobre seis benchmarks de matematicas y codigo, la aceleracion extremo a extremo oscilo entre 2,29x (LiveCodeBench v6) y 4,05x (MATH-500).

## Requisitos de hardware

- VRAM: al tratarse de un modelo de ~124,9 B parametros servido en BF16, los pesos ocupan aproximadamente 233 GiB (tamano del snapshot indicado por el autor), por lo que se requiere un nodo con al menos cuatro GPU de alta capacidad.
- El despliegue recomendado en SGLang exige Linux, cuatro GPU con soporte de BF16 y FlashAttention-3.
- GPU compatibles: no se detalla lista explicita, pero por memoria y BF16/FA3 encaja en H100/H200/A100 de 80 GB en configuracion multi-GPU. No cabe en una unica GPU de consumo del tipo RTX 4090 de 24 GB en BF16.
- Cuantizaciones: no se documentan cuantizaciones oficiales (p. ej. FP8, AWQ o GGUF), por lo que no se puede confirmar viabilidad en GPU de consumo.
- Opciones de despliegue: SGLang con la rama `asahi/llada3_moe`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no hay datos absolutos de latencia o tokens por segundo; solo las aceleraciones relativas frente a AR.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA3.0-Air-Preview | 124,9 B totales / 5,5 B activos | no disponible | AIME 2026 93,33; GPQA Diamond 86,11; OmniDocBench 1.5 90,82 | MIT | Hugging Face |
| LLaDA3.0-Live | no disponible | no disponible | no disponible | no disponible | Hugging Face (coleccion LLaDA3.0) |
| Ling-3.2-Air (modelo base) | 124 B / 5,5 B activos | no disponible | no disponible | no disponible | Hugging Face |

El autor incluye en su figura de benchmarks cuatro modelos de comparacion, pero no se identifican en la informacion disponible. No se dispone de cifras verificables de estos comparadores ni de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es un preview: el nombre indica una version preliminar; es esperable que la calidad, la API y el rendimiento cambien en versiones posteriores.
- Solo se declaran idiomas chino e ingles; el comportamiento en castellano no esta documentado.
- La longitud de contexto no se especifica, lo que impide dimensionar aplicaciones con entradas largas o documentos extensos sin pruebas propias.
- Las puntuaciones estan publicadas por el autor y, segun sus propias notas, las configuraciones varian entre modelos; conviene tratarlas con cautela.
- No hay cuantizaciones oficiales documentadas: el despliegue exige BF16 en cuatro GPU, lo que supone un coste alto de infraestructura.
- El despliegue depende de una rama no oficial de SGLang (`asahi/llada3_moe`), con riesgo de mantenimiento y de cambios incompatibles.
- El codigo personalizado (`custom_code`) implica ejecucion de codigo remoto al cargar el modelo; auditar antes de usar en produccion.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; los resultados de HLE (27,34) muestran margen de mejora en razonamiento de alta dificultad.
- Licencia MIT: permite uso comercial, pero debe revisarse el cumplimiento de dependencias y del codigo de despliegue.
- En tareas agenticas, la latencia de las herramientas afecta al tiempo total; las aceleraciones reportadas de 2,44x corresponden a pasos de modelo y son una cota optimista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Coleccion LLaDA3.0: https://huggingface.co/collections/inclusionAI/llada30
- LLaDA3.0-Live: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Blog tecnico: https://www.inclusion-ai.org/LLaDA3.0/
- Rama de SGLang para el modelo: https://github.com/AsaHIXx/sglang/tree/asahi/llada3_moe
- Guia de descarga de snapshot: https://huggingface.co/docs/huggingface_hub/guides/download#download-from-the-cli
