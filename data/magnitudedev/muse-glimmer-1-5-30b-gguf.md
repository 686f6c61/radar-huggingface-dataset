# magnitudedev/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la publicacion en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por Magnitude a partir de los pesos base de meta-models. Se trata de un transformer causal denso de 29,6B parametros (27.854.794.240 pesos en los metadatos del Hub) con 52 capas, atencion con ventana deslizante y global en proporcion 3:1, GQA 16:1, contexto de hasta 1M de tokens y vision nativa.

La relevancia de esta ficha concreta reside en la cuantizacion: Magnitude ofrece dos niveles QAD (Quantization-Aware Distillation) de baja precision, IQ3_XXS (11,29 GB) e IQ2_XXS (8,63 GB), obtenidos con Block-GPTQ de 256 columnas y destilacion con profesor BF16. Segun la model card, IQ3_XXS es un 28 % mas pequeno que el Q4_K QAT de Meta (15,69 GB) con menor KL hacia BF16 y mayor acuerdo top-1. Esto permite ejecutar un modelo de 30B con vision y contexto largo en hardware de consumo, algo impracticable con pesos BF16.

El modelo esta pensado para el ecosistema Magnitude (app de escritorio y CLI), con API compatible con OpenAI y Anthropic en el puerto 10100, y conserva compatibilidad con el drafter especulativo DFlash-2 y el proyector de vision ViT-G/14 de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, 52 capas, atencion gated con ventana deslizante/global 3:1, GQA 16:1, vision nativa |
| Parametros totales | 29,6B (27.854.794.240 pesos segun metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 1M tokens |
| Tipos de cuantizacion | IQ3_XXS (11,29 GB), IQ2_XXS (8,63 GB); K/V de atencion en Q8_0, embeddings y LM head en Q4_K, norms en F32 |
| Idiomas soportados | no disponible (la calibracion incluye texto multilingue, pero no se listan idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 21,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 29,6B parametros con 52 capas. Combina atencion gated con ventana deslizante y global en proporcion 3:1, group-query attention con ratio 16:1 y un contexto declarado de 1M+ tokens, ademas de vision nativa mediante un proyector ViT-G/14. La arquitectura se mantiene intacta en la version GGUF, lo que permite emparejarla con el drafter especulativo DFlash-2 oficial de Meta.

El proceso de cuantizacion parte de los pesos BF16 completos de Meta y aplica Block-GPTQ de 256 columnas de forma secuencial en las 52 capas. La variante de 3 bits usa IQ3_XXS en todas las proyecciones; la de 2 bits mezcla IQ2_XXS con IQ3_XXS en las proyecciones de atencion y FFN-down mas sensibles. Ambas se refinan con QAD de solo escalas frente al profesor BF16, optimizando escalas por bloque con las rejillas de cuantizacion fijas. La calibracion y destilacion cubren codigo, razonamiento matematico, tool calling, texto multilingue, chat multi-turno y prosa web/STEM. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 1M tokens.
- Razonamiento con niveles configurables de esfuerzo (`reasoning_effort`: low, medium, high, xhigh; por defecto xhigh).
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante vision nativa.
- Generacion y razonamiento de codigo, con recomendacion explicita de usar high o xhigh en tareas de codigo y agenticas.
- Tool calling y function calling, presentes en el conjunto de calibracion.
- Razonamiento matematico, tambien incluido en la calibracion.
- Soporte de agentes y razonamiento multi-paso, con integraciones declaradas para Pi, OpenCode, Hermes, OpenClaw, Codex, Claude Code, Oh My Pi y Cline.
- Decodificacion especulativa mediante el drafter DFlash-2 oficial de Meta.
- Texto multilingue (sin listado de idiomas en la informacion disponible).
- API local compatible con OpenAI y Anthropic.

## Casos de uso

- Asistentes de codigo en local: con `reasoning_effort` en high o xhigh y tool calling, el modelo puede integrarse en flujos tipo Codex o Claude Code para autocompletar, refactorizar y ejecutar tareas sobre repositorios, sin salir del equipo gracias a la cuantizacion de 8,63-11,29 GB.
- Analisis de documentos largos con imagenes: la ventana de 1M tokens y la vision nativa permiten procesar informes extensos con graficos, capturas o diagramas en una sola pasada, por ejemplo para extraccion de datos de PDFs escaneados.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y contexto de producto, servidas mediante la API compatible con OpenAI en el puerto 10100.
- Agentes autonomos multi-paso: tareas que encadenan busqueda, lectura de imagenes y llamadas a herramientas, con el drafter DFlash-2 para reducir latencia en generaciones largas.
- Razonamiento matematico y STEM: resolucion de problemas paso a paso con el modo de esfuerzo xhigh, util en tutoria o verificacion de calculos.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al caber en 8,63-11,29 GB, es viable en equipos con 12-16 GB de VRAM o incluso en CPU con llama.cpp para prototipos.
- Integracion en pipelines de CI/CD: mediante el CLI `magnitude` o Docker, el modelo puede ejecutarse como servicio local para revision de codigo o generacion de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta comparativas de cuantizacion: IQ3_XXS (11,29 GB) es un 28 % menor que el Q4_K QAT de Meta (15,69 GB), con menor KL forward y mayor acuerdo top-1 frente a BF16, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,3 GB para IQ3_XXS y 8,6 GB para IQ2_XXS, mas overhead de contexto KV (las proyecciones K/V se mantienen en Q8_0, por lo que el contexto de 1M exige memoria adicional considerable).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, encaja en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) y en GPUs de datacenter (A100, H100) para contextos muy largos.
- Cabe en GPU consumer: si, con la variante IQ2_XXS en tarjetas de 12 GB y con IQ3_XXS en 16 GB o mas, segun el contexto usado.
- Opciones de despliegue: Magnitude Desktop y CLI (`magnitude models pull magnitudedev/Muse-Glimmer-1.5-30B-GGUF`), `magnitude serve` con API OpenAI/Anthropic en el puerto 10100, Docker; al ser GGUF, es compatible con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles; la app de escritorio muestra una estimacion de tok/s por hardware antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (Magnitude) | 29,6B denso | 1M+ | Si | apache-2.0 | GGUF, IQ3_XXS 11,29 GB / IQ2_XXS 8,63 GB |
| Muse-Glimmer-1.5-30B-GGUF (Meta) | 29,6B denso | 1M+ | Si | no disponible en la informacion | GGUF QAT Q4_K, 15,69 GB |
| Muse-Glimmer-1.5-30B (BF16) | 29,6B denso | 1M+ | Si | no disponible en la informacion | Pesos BF16 completos |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 y 3 bits introduce perdida de precision; IQ2_XXS es mas agresiva y puede degradar tareas sensibles pese a la QAD.
- El contexto de 1M tokens con K/V en Q8_0 implica un consumo de memoria elevado; en GPUs consumer habra que limitar la ventana efectiva.
- No se listan los idiomas soportados oficialmente; el rendimiento fuera de los idiomas de calibracion es incierto.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan tasas ni evaluaciones de fiabilidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia apache-2.0 en esta ficha, pero la licencia del modelo base de Meta no se detalla; conviene verificarla antes de uso comercial.
- La integracion con DFlash-2 y el proyector ViT-G/14 depende de los artefactos oficiales de Meta; sin ellos se pierden la decodificacion especulativa y la vision.
- El flujo principal esta orientado a la app Magnitude; el uso con otros runners GGUF no esta documentado en la model card.

## Enlaces

- https://huggingface.co/magnitudedev/Muse-Glimmer-1.5-30B-GGUF
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- https://magnitude.dev
- https://magnitude.dev/download
- https://docs.magnitude.dev
- https://docs.magnitude.dev/installation/cli-only
- https://docs.magnitude.dev/installation/docker
- https://github.com/magnitudedev/magnitude
- https://discord.gg/EHt48pPWdC
- https://x.com/usemagnitude
