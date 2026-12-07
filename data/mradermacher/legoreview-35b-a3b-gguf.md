# mradermacher/LegoReview-35B-A3B-GGUF

## Resumen

LegoReview-35B-A3B es un modelo de lenguaje especializado en revision de codigo (code review) y tareas agenticas de ingenieria de software, desarrollado por Lego-X. Se trata de un ajuste fino supervisado (SFT) sobre una arquitectura Mixture of Experts (MoE) de la familia Qwen3.5, con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El modelo esta disenado para integrarse en flujos de trabajo de revision automatica de pull requests y barridos de repositorios (swe-sweep), un nicho donde los modelos generalistas suelen quedarse cortos en precision y adherencia a convenciones.

La version aqui descrita es la cuantizacion GGUF publicada por mradermacher, que facilita el despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El repositorio incluye un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta Q8_0, ademas de IQ4_XS) y suplementos multimodales (mmproj), lo que sugiere capacidades de vision en el modelo base.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y esta entrenado principalmente en ingles. Su relevancia actual radica en la creciente demanda de agentes autonomos capaces de revisar, comentar y proponer mejoras sobre codigo en repositorios reales, una tarea que combina razonamiento de contexto largo, comprension de diffs y generacion de retroalimentacion estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen3.5 (tag qwen3_5_moe) |
| Parametros totales | 34.660.610.688 (~34,7 mil millones) |
| Parametros activos | ~3 mil millones (sufijo A3B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (segun model card); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Lego-X/LegoReview-35B-A3B emplea una arquitectura Mixture of Experts derivada de Qwen3.5, con 34,7 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que permite un throughput elevado a coste computacional reducido en comparacion con un modelo denso del mismo tamano. El ajuste fino se realizo mediante supervised fine-tuning (SFT) sobre el dataset Lego-X/LegoReview-Traj, un corpus de trayectorias orientadas a revision de codigo y tareas agenticas de barrido de repositorios (swe-sweep). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

Entre las innovaciones tecnicas destacables figura la integracion de un modulo multimodal (mmproj en las cuantizaciones), lo que indica que el modelo base conserva capacidades de vision, potencialmente utiles para revisar capturas de pantalla, diagramas o documentacion visual asociada a cambios de codigo. El tag agentic sugiere que el entrenamiento incluyo trayectorias multi-paso con uso de herramientas, aunque no se detalla el mecanismo exacto de decodificacion especulativa ni optimizaciones de atencion.

## Capacidades

- Generacion de texto y razonamiento especializado en revision de codigo: identificacion de bugs, malas practicas, problemas de estilo y sugerencias de mejora sobre diffs y pull requests.
- Tareas agenticas multi-paso (agentic): planificacion y ejecucion de barridos de repositorio (swe-sweep) con multiples iteraciones de analisis.
- Soporte de tool calling / function calling: inferido del tag agentic y del formato endpoints_compatible, aunque no se detalla el esquema exacto.
- Capacidades multimodales: presencia de mmproj en las cuantizaciones indica soporte de vision en el modelo base.
- Capacidades multilingues: limitadas al ingles segun la model card; otros idiomas no confirmados.
- Razonamiento sobre contexto largo: no se especifica la ventana exacta, pero el caso de uso (revision de repositorios) implica manejo de contextos extensos.
- Formato conversacional: pipeline conversational, adecuado para dialogos multi-turno de revision.

## Casos de uso

- Revision automatica de pull requests: el modelo puede analizar diffs y generar comentarios estructurados sobre bugs, estilo y seguridad, integrandose como bot de CI/CD que comenta en GitHub o GitLab antes de la fusion.
- Barrido de repositorios (swe-sweep): ejecucion de agentes que recorren un repositorio completo buscando patrones problematicos, dependencias obsoletas o vulnerabilidades, aprovechando su entrenamiento especifico en esta tarea.
- Asistente de code review en IDE: integracion via API compatible con endpoints para ofrecer sugerencias en tiempo real mientras el desarrollador escribe, con cuantizaciones Q4_K_M que caben en GPU de consumo.
- Auditoria de codigo heredado: analisis de bases de codigo antiguas para identificar deuda tecnica y proponer refactorizaciones, con contexto suficiente para archivos individuales o modulos.
- Generacion de informes de calidad: produccion de resumenes ejecutivos de hallazgos tras un barrido, utiles para equipos de ingenieria que necesitan priorizar correcciones.
- Formacion y onboarding: uso como tutor que explica por que un fragmento de codigo es problematico, con retroalimentacion multi-turno adaptada al nivel del desarrollador.
- Revision de documentacion tecnica asociada a codigo: gracias al modulo multimodal, puede analizar diagramas o capturas incluidas en la documentacion de un cambio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~13 GB, Q3_K_M ~17 GB, Q4_K_M ~21 GB, Q5_K_M ~25 GB, Q6_K ~29 GB, Q8_0 ~37 GB (tamanos de archivo; la VRAM real requiere margen adicional para el contexto KV).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_S; RTX 3090 (24 GB) similar; A100 40 GB o H100 para Q8_0 y contextos largos; multiples GPU consumer para cuantizaciones altas.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en safetensors), TGI (modelo base), endpoints compatibles con la API de OpenAI segun el tag endpoints_compatible.
- Latencia y throughput estimados: no disponibles; al ser MoE con ~3B activos, se espera throughput notablemente superior a un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LegoReview-35B-A3B | 34,7B totales / ~3B activos | no disponible | Apache 2.0 | Revision de codigo agentica |
| Qwen2.5-Coder-32B | 32,5B densos | 128K (tipico) | Apache 2.0 | Codigo generalista |
| DeepSeek-Coder-V2-Lite | 15,7B totales / 2,4B activos | 128K (tipico) | DeepSeek License | Codigo generalista MoE |
| CodeLlama-34B | 34B densos | 16K (tipico) | Llama 2 License | Codigo generalista |

La comparativa con modelos de revision de codigo especializados es limitada porque no se dispone de benchmarks publicados para LegoReview-35B-A3B; los datos de los competidores son orientativos y no provienen de la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado principalmente en ingles: el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar APIs, lineas de codigo o referencias inexistentes al revisar; requiere validacion humana en produccion.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Qwen3.5 y del dataset de trayectorias.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener terminos adicionales no detallados.
- Longitud de contexto no especificada: limita la planificacion de casos de uso con repositorios grandes.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; para revision de codigo se recomienda Q4_K_M o superior.
- El repositorio GGUF no incluye benchmarks propios; el rendimiento real depende de la cuantizacion elegida y del backend.
- Modelo de nicho: puede tener menor cobertura en tareas generales fuera de revision de codigo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/LegoReview-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Lego-X/LegoReview-35B-A3B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/LegoReview-35B-A3B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#LegoReview-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Lego-X/LegoReview-Traj
- Paper referenciado (arXiv:2612.00862): https://arxiv.org/abs/2612.00862
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
