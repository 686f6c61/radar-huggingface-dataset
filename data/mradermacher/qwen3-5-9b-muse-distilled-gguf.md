# mradermacher/Qwen3.5-9B-Muse-Distilled-GGUF

## Resumen

Qwen3.5-9B-Muse-Distilled-GGUF es la version cuantizada en formato GGUF del modelo Qwen3.5-9B-Muse-Distilled, un modelo de lenguaje de 8.953.803.264 parametros (~9B) derivado de la familia Qwen3.5 y sometido a un proceso de destilacion orientado a razonamiento, generacion de codigo, uso de agentes y tool calling. La cuantizacion la ha realizado mradermacher, manteniendo la licencia Apache 2.0 del modelo base.

El modelo original fue destilado por nphearum a partir del dataset `nphearum/muse-coding-agent-traces`, lo que orienta sus capacidades hacia tareas de ingenieria de software asistida por IA y flujos agente-herramienta. Esta version GGUF facilita el despliegue en entornos locales y en hardware de consumo mediante llama.cpp, Ollama y otros runtimes compatibles.

Su relevancia actual radica en que ofrece un modelo de ~9B con licencia permisiva (Apache 2.0), pesos en multitud de niveles de cuantizacion (desde Q2_K de 4,0 GB hasta f16 de 18,0 GB) y soporte multimodal mediante ficheros mmproj, lo que permite ejecutarlo desde portatiles con GPU consumer hasta servidores con GPUs profesionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5; detalles de arquitectura no especificados en la informacion disponible) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (static quants); el modelo base esta en formato transformers/HF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada; el modelo base pertenece a la familia Qwen3.5 y cuenta con 8.953.803.264 parametros. El modelo ha sido sometido a un proceso de destilacion (tag `distillation`) a partir del dataset `nphearum/muse-coding-agent-traces`, lo que sugiere un entrenamiento orientado a trazas de agentes de codigo y uso de herramientas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion concreta es la cuantizacion estatica realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, que produce 12 niveles de cuantizacion GGUF mas dos ficheros mmproj para el componente multimodal. Existe tambien una variante con cuantizaciones ponderadas/imatrix en el repositorio `mradermacher/Qwen3.5-9B-Muse-Distilled-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento (tag `reasoning`), presumiblemente con soporte de modo de pensamiento, aunque la model card no detalla el formato de las etiquetas think.
- Generacion de codigo (tag `code`).
- Uso de agentes (tag `agent`) y razonamiento multi-paso.
- Tool calling / function calling (tag `tool-use`).
- Capacidades multimodales: el repositorio incluye ficheros `mmproj-Q8_0` y `mmproj-f16` como suplemento multimodal, lo que indica soporte de entrada visual en el modelo base.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingues limitadas al ingles (`en`) segun los metadatos.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en editores (VS Code, Neovim) mediante llama.cpp u Ollama para autocompletado, refactorizacion y explicacion de codigo, aprovechando su entrenamiento sobre trazas de agentes de codigo.
- Agentes autonomos de desarrollo: gracias a sus capacidades de tool calling y razonamiento multi-paso, puede orquestar llamadas a herramientas (shell, navegador, APIs) en pipelines de tareas de ingenieria.
- Automatizacion de CI/CD con revision de codigo: el modelo puede analizar diffs y sugerir correcciones como paso de un pipeline, ejecutandose en una GPU consumer con cuantizacion Q4_K_M (5,8 GB).
- Documentacion tecnica y generacion de tests: a partir de fragmentos de codigo, el modelo puede producir tests unitarios y documentacion, aprovechando el modo razonamiento para tareas de varios pasos.
- Prototipado de asistentes conversacionales en ingles: para demos y entornos de desarrollo donde se requiere un modelo de ~9B con licencia Apache 2.0 y despliegue en local.
- Analisis multimodal basico: con los ficheros mmproj cargados en un runtime compatible (p. ej. llama.cpp con soporte multimodal), el modelo puede procesar imagenes junto a texto para tareas de descripcion o extraccion de informacion.
- Evaluacion de destilaciones y trazas de agentes: investigadores que quieran reproducir o comparar el efecto de la destilacion sobre Qwen3.5-9B pueden usar este GGUF como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead del runtime):
  - Q2_K (~4,0 GB): aproximadamente 4,5-5,5 GB con overhead.
  - Q4_K_M (~5,8 GB): aproximadamente 6,5-7,5 GB, recomendado para GPUs de 8 GB.
  - Q6_K (~7,5 GB): aproximadamente 8,5-9,5 GB, recomendado para GPUs de 10-12 GB.
  - Q8_0 (~9,6 GB): aproximadamente 10,5-11,5 GB, recomendado para GPUs de 12-16 GB.
  - f16 (~18,0 GB): aproximadamente 19-21 GB con overhead.
  - mmproj (0,7-1,0 GB adicionales si se usa el componente multimodal).
- GPUs recomendadas: RTX 4090 (24 GB) permite Q8_0 y f16 con holgura para contexto moderado; RTX 4080/4070 Ti (12-16 GB) para Q6_K y Q8_0; RTX 4060 Ti/3070 (8 GB) para Q4_K_M; A100/H100 para despliegue de alta concurrencia con f16 y contextos largos.
- Cabe en GPU consumer: si, en GPUs de 8 GB o superiores con cuantizaciones Q4_K_M o inferiores; en GPUs de 24 GB es viable Q8_0 y f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base se distribuye para transformers; se menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Muse-Distilled-GGUF (este) | ~9B (8.953.803.264) | no disponible | Apache 2.0 | GGUF (12 cuants + mmproj) | Destilado para codigo, agentes y tool use; idioma en |
| nphearum/Qwen3.5-9B-Muse-Distilled (base) | ~9B | no disponible | Apache 2.0 | transformers/HF | Modelo original sin cuantizar del que deriva esta publicacion |
| mradermacher/Qwen3.5-9B-Muse-Distilled-i1-GGUF | ~9B | no disponible | Apache 2.0 | GGUF imatrix | Variante con cuantizaciones ponderadas/imatrix del mismo modelo |
| Otros modelos Qwen de ~9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al estar entrenado principalmente en ingles (`en`), puede mostrar sesgos propios de corpus anglosajones y un rendimiento degradado en otros idiomas.
- Riesgo de alucinacion: no se ha publicado una evaluacion especifica; como todo LLM, puede inventar APIs, rutas de fichero o resultados de comandos al usarse en flujos agente, por lo que se recomienda validar sus salidas en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no se indica en la informacion disponible; el unico idioma declarado es el ingles, por lo que el uso en castellano puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero debe conservarse el aviso de licencia y atribucion; verificar si el modelo base impone condiciones adicionales en su model card original.
- Caveats para produccion: es una cuantizacion estatica; las variantes Q2_K y Q3_K_M tienen calidad reducida segun la propia model card. El componente multimodal requiere cargar los ficheros mmproj y un runtime compatible, y no se garantiza el soporte en todos los back-ends. La publicacion tiene muy pocos likes (1) y 2.880 descargas en el momento de redactar, por lo que carece de validacion comunitaria amplia.
- El repositorio ocupa 83,5 GB porque incluye todas las cuantizaciones; la descarga selectiva de un fichero concreto es imprescindible para no consumir espacio innecesario.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/mradermacher/Qwen3.5-9B-Muse-Distilled-GGUF
- Modelo base: https://huggingface.co/nphearum/Qwen3.5-9B-Muse-Distilled
- Variante imatrix: https://huggingface.co/mradermacher/Qwen3.5-9B-Muse-Distilled-i1-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/nphearum/muse-coding-agent-traces
- Pagina de conveniencia de cuantizaciones: https://hf.tst.eu/model#Qwen3.5-9B-Muse-Distilled-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidades de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
