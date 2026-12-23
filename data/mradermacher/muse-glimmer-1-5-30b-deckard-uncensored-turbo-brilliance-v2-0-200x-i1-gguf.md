# mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo base DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x. Se trata de un finetune denso de tipo "uncensored" y "abliterated", orientado a casos de uso sin restricciones de contenido, con soporte declarado para herramientas, agentes y modos de razonamiento.

El modelo base cuenta con 27.854.794.240 parametros segun los metadatos del Hub, lo que lo situa en la categoria de 30B. La model card menciona etiquetas de "Mixture of Experts" y "MOE", aunque tambien incluye la etiqueta "dense"; esta contradiccion no se resuelve en la informacion disponible. El repositorio ocupa 23,5 GB e incluye cuantizaciones ponderadas con imatrix.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de ~30B en hardware de consumo mediante cuantizacion GGUF, con licencia Apache 2.0 y soporte para despliegue en herramientas como llama.cpp u Ollama. No obstante, la ausencia de benchmarks publicados y de documentacion tecnica detallada limita la evaluacion rigurosa de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta "dense"); la model card tambien menciona "Mixture of Experts" y "MOE" sin aclarar la contradiccion |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-Q2_K (10,8 GB) e imatrix; el repositorio estatico asociado lista Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion de un modelo base en bfloat16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del Hub: se indica "dense" junto a "Mixture of Experts" y "MOE", lo que genera ambiguedad sobre si el modelo base emplea atencion densa o un esquema MoE. Tampoco se especifican el numero de capas, dimensiones de atencion ni la longitud de contexto nativa.

Respecto al entrenamiento, la model card unicamente indica que el modelo base es un finetune de DavidAU con las etiquetas "unsloth", "finetune", "uncensored" y "abliterated", lo que sugiere un proceso de ajuste fino sobre un modelo previo y una eliminacion parcial de mecanismos de rechazo. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona "Turbo-Brilliance V 2.0" y multiples modos de razonamiento (54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh), ademas de "AI Constructs", pero sin explicar su implementacion tecnica.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modos de razonamiento con etiquetas think, segun las etiquetas "thinking" y "reasoning" del Hub.
- Soporte declarado de tool calling y function calling (etiquetas "tools" y "agents").
- Soporte de agentes y razonamiento multi-paso (etiqueta "agents", "harness").
- Escritura creativa, ficcion y roleplaying (etiquetas "creative writing", "story", "roleplaying").
- Generacion de codigo (etiqueta "coder").
- Capacidad de vision: la model card indica que es un modelo de vision y que los archivos mmproj, si existen, estan en el repositorio estatico.
- Contenido sin censura (etiqueta "uncensored", "abliterated").

## Casos de uso

- Generacion de codigo en local: el modelo puede integrarse en entornos de desarrollo con llama.cpp u Ollama para autocompletado y generacion de funciones, aprovechando su soporte de tool calling en pipelines de CI/CD.
- Agentes autonomos en local: gracias a las etiquetas de agentes y harness, puede emplearse en flujos multi-paso que invocan herramientas, aunque la ausencia de benchmarks obliga a validar su fiabilidad antes de produccion.
- Escritura creativa y ficcion: el modelo esta explicitamente orientado a generacion creativa sin filtros, adecuado para proyectos de narrativa, guiones y roleplaying.
- Asistente conversacional sin restricciones: para aplicaciones donde se requiere evitar rechazos de contenido, como investigacion creativa o prototipado.
- Analisis de imagenes en local: si se dispone de los archivos mmproj del repositorio estatico, puede procesar imagenes junto con texto en entornos sin conexion.
- Experimentacion con modos de razonamiento: los multiples modos declarados permiten comparar respuestas con distinto nivel de razonamiento en tareas de matematicas o logica, aunque sin datos de rendimiento publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para la cuantizacion i1-Q2_K (10,8 GB de archivo); las cuantizaciones superiores del repositorio estatico (hasta Q6_K) requieren mas memoria, proporcional al tamano del archivo.
- GPU recomendadas: no disponible de forma especifica; por tamano, una RTX 4090 (24 GB) o una A100/H100 permiten cargar cuantizaciones de mayor calidad.
- Compatibilidad con GPU de consumo: si, la cuantizacion i1-Q2_K cabe en GPUs de 12 GB o superiores; cuantizaciones Q4/Q5 requieren aproximadamente 16-20 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-i1-GGUF | ~27,9B | No disponible | Apache 2.0 | GGUF | Finetune uncensored/abliterated, solo ingles |
| Modelo base DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x | ~27,9B | No disponible | Apache 2.0 | bfloat16 (transformers) | Version sin cuantizar del mismo modelo |
| Versiones GGUF estaticas de mradermacher | ~27,9B | No disponible | Apache 2.0 | GGUF | Mismo modelo con cuantizaciones sin imatrix |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo "uncensored" y "abliterated", es probable que genere contenido que otros modelos rechazan, lo que exige supervision en produccion.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks publicados.
- Limitaciones de idioma: solo soporta ingles segun los metadatos del Hub.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es un finetune de terceros y conviene revisar la licencia y condiciones del modelo original.
- Caveats para produccion: la model card no documenta la longitud de contexto, la arquitectura real (dense frente a MoE) ni datos de entrenamiento; las etiquetas de "54 modos" y "AI Constructs" no tienen explicacion tecnica verificable. La cuantizacion i1-Q2_K es de baja calidad; para uso serio se recomienda una cuantizacion superior del repositorio estatico.

## Enlaces

- Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x
- Pagina de resumen de mradermacher: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Preguntas frecuentes de mradermacher: https://huggingface.co/mradermacher/model_requests
