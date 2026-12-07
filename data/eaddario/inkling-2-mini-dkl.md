# eaddario/Inkling-2-Mini-DKL

## Resumen

Inkling-2-Mini-DKL es una cuantización experimental en formato GGUF del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines Lab, Inc. y publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Esta versión concreta la firma el usuario eaddario y aplica una técnica propia denominada "degrade-one Delta-KL", que asigna un presupuesto global de bits por peso (bpw) o de tamano de fichero midiendo la distorsión KL de cada tensor de forma individual. El modelo base tiene 26.070.385.152 parámetros (unos 26.000 millones) y acepta entradas de texto e imagen para generar texto.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una compilación de cuantizaciones optimizadas para entornos con recursos limitados (sobremesa, portátiles, dispositivos edge). El autor mide, tensor a tensor, cuánto degrada la cuantización la distribución de probabilidad de siguiente token respecto al modelo sin modificar, y usa esa señal para repartir el presupuesto de bits donde menos duele. Los GGUF resultantes son compatibles con llama.cpp estándar, aunque la generación de las métricas Delta-KL requiere un fork específico pendiente de fusión (PR #33794).

El modelo está pensado para uso conversacional, instrucciones, código, agentes con tool calling y sistemas RAG, con soporte multilingüe general aunque la model card declara principalmente inglés. Esta versión cuantizada hereda esas capacidades del modelo base, con las advertencias propias de una compilación experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal texto+imagen; detalles de transformer no especificados en la información proporcionada) |
| Parametros totales | 26.070.385.152 (~26,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con presupuesto global de bpw o tamano de fichero; probe q2_K (o q4_0 si la longitud de fila no es múltiplo de 256); cuantizaciones estándar de llama.cpp |
| Idiomas soportados | inglés (declarado); soporte multilingüe general según el modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo base), GGUF (esta versión cuantizada); F16 como precisión de referencia |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, si emplea MoE o atención lineal). Sí se sabe que es un modelo multimodal de propósito general que acepta texto e imagen y produce texto, orientado a aplicaciones agénticas, asistentes de código, chatbots y RAG. El modelo base fue publicado por Thinking Machines Lab el 20 de noviembre de 2026 con pesos abiertos.

El proceso de esta versión cuantizada sí está documentado con precisión: se convierte el safetensors original a GGUF F16, se estima la perplejidad de referencia sobre wikitext-2-raw-v1 guardando los logits, se recoge una imatrix con `llama-imatrix --dkl-probe` y se generan las sondas Delta-KL. Cada tensor cuantizable se cuantiza individualmente (q2_K, o q4_0 si la fila no es múltiplo de 256), se desconvierte a la precisión de origen y se compara la distribución de siguiente token con la del modelo sin modificar; los tensores sin tipo de sonda adecuado se omiten y quedan sin medir. Con esas medidas se reparte el presupuesto de bpw. La imatrix de calibración proviene del dataset eaddario/imatrix-calibration. Se valida cada modelo BF16 contra clipping por overflow antes de la conversión a F16, y se advierte de los riesgos de underflow en pesos subnormales.

## Capacidades

- Generación de texto conversacional multi-turno e instrucciones.
- Entrada de imagen y salida de texto (multimodal).
- Razonamiento y resolución de tareas de lenguaje natural.
- Generación de código en múltiples lenguajes de programación.
- Soporte de tool calling / function calling para sistemas agénticos.
- Integración en pipelines RAG y asistentes de código.
- Soporte multilingüe general (declarado inglés como idioma principal).
- Compatibilidad con endpoints y con llama.cpp estándar en formato GGUF.

## Casos de uso

- Asistencia conversacional en producción: el modelo base está diseñado para chatbots e instruction-following; la versión cuantizada permite desplegarlo en servidores con VRAM limitada manteniendo la distribución de tokens próxima al original gracias al reparto Delta-KL.
- Asistentes de código integrados en IDE: generación y explicación de código en varios lenguajes, con tool calling para invocar linters, compiladores o APIs dentro de flujos agénticos.
- Pipelines RAG: el modelo acepta contexto textual largo y puede combinarse con recuperadores para responder sobre documentación interna; conviene validar el contexto real disponible porque no se especifica en la información.
- Automatización agéntica multi-paso: soporte de function calling para orquestar herramientas en tareas de extracción, clasificación y transformación de datos.
- Procesamiento de documentos con imagen: al aceptar entradas visuales, puede emplearse en extracción de información de capturas, formularios o diagramas combinada con texto.
- Despliegue en hardware de consumo: los GGUF con bpw ajustado permiten ejecutar un modelo de ~26 B en equipos de sobremesa o portátiles mediante llama.cpp u Ollama, un escenario que el autor declara como objetivo principal.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el impacto de distintas asignaciones de bits sobre perplejidad, KL, ARC, GPQA-Diamond, HellaSwag, MMLU-Redux, TruthfulQA y WinoGrande.

## Benchmarks y rendimiento

El autor documenta la metodología de evaluación (perplejidad sobre wikitext-2-raw-v1, KL divergence, ARC Easy+Challenge, GPQA-Diamond, HellaSwag, MMLU-Redux, TruthfulQA y WinoGrande) para cada cuantización generada, pero en la información proporcionada no se incluyen los valores numéricos obtenidos. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del bpw elegido. Para ~26 B de parámetros, una cuantización de 4 bpw ronda los 13-14 GB de pesos; 6 bpw ronda los 19-20 GB; 8 bpw ronda los 26 GB. Estas cifras son estimaciones por tamaño y deben confirmarse con el fichero GGUF concreto descargado.
- GPU recomendadas: para bpw bajos, RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden alojar cuantizaciones de 4-6 bpw; para bpw altos o contexto largo se recomienda A100 40/80 GB o H100.
- GPU de consumo: sí cabe en GPUs de consumo con 16-24 GB usando cuantizaciones de 4-5 bpw; en 12 GB solo con bpw muy bajos y posible offload a CPU.
- Opciones de despliegue: llama.cpp (versión estándar para inferencia; el fork solo es necesario para generar las métricas Delta-KL), Ollama, y servidores compatibles con endpoints GGUF. vLLM y TGI no se mencionan para este formato en la información disponible.
- Latencia y throughput: no disponibles; dependen del hardware, del bpw y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-DKL (esta versión) | ~26,1 B | no disponible | Apache 2.0 | GGUF | Cuantización experimental con reparto Delta-KL |
| thinkingmachines/Inkling-2-Mini (base) | ~26,1 B | no disponible | Apache 2.0 | safetensors | Pesos originales en BF16/F16, sin cuantizar |
| Cuantizaciones estándar de llama.cpp del mismo base | ~26,1 B | no disponible | Apache 2.0 | GGUF | Sin optimización de presupuesto por tensor; referencia usada por el autor |
| Modelos de ~24-30 B de otros proveedores | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Versión experimental: el autor la marca explícitamente como tal; no debe tratarse como una compilación estable para producción sin validación propia.
- La generación de métricas Delta-KL requiere un fork de llama.cpp (PR #33794 pendiente de fusión); la inferencia sí funciona con llama.cpp estándar, pero la reproducibilidad del proceso de cuantización no está garantizada en la rama principal.
- La conversión BF16 a F16 puede introducir clipping por overflow en pesos que excedan ±65.504 y underflow a cero en pesos subnormales; el autor valida el overflow pero el impacto es dependiente del modelo.
- Idioma: la model card declara inglés como idioma principal; el rendimiento en castellano no está verificado y puede degradarse.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en contextos largos sin pruebas.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos: no se documentan en la información disponible; deben evaluarse antes de un despliegue en dominios sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base remite a una Model Acceptable Use Policy de Thinking Machines que conviene revisar.
- El repositorio ocupa 244,5 GB, lo que implica descargas pesadas si se quieren comparar varias cuantizaciones.
- Solo 1 like y 6.678 descargas en el momento de la consulta: comunidad pequeña, poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eaddario/Inkling-2-Mini-DKL
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33794
- Playground del modelo base: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2311.12022
