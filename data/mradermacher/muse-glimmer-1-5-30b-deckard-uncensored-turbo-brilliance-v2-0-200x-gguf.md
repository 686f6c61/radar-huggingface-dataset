# mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF es una cuantizacion en formato GGUF realizada por mradermacher sobre el modelo DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x. El modelo original es un finetune "uncensored" y "abliterated" de aproximadamente 27.850 millones de parametros, con arquitectura declarada como Mixture of Experts (MoE) en los metadatos, aunque el propio autor tambien etiqueta el modelo como "dense", lo que supone una contradiccion no resuelta en la informacion disponible.

El modelo esta orientado a casos de uso generalistas: generacion de texto, razonamiento, programacion, escritura creativa y roleplaying, con etiquetas que mencionan multiples "modos" de instruccion y razonamiento (54 instruct modes, 54 low/high/Xhigh reasoning modes) y "AI Constructs" predefinidos (Agent, Coder, Brainstorm, Universal Teacher, entre otros). La licencia declarada es Apache 2.0 y el unico idioma soportado explicitamente es el ingles.

La relevancia de esta ficha radica en que permite desplegar el modelo en hardware de consumo mediante cuantizacion GGUF (Q2_K hasta Q8_0 e IQ4_XS), algo imposible con los pesos completos en bfloat16. No obstante, la ausencia de benchmarks publicados, la falta de datos sobre contexto y entrenamiento, y la naturaleza experimental del finetune exigen cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) segun tags; tambien etiquetado como "dense" (contradiccion no resuelta) |
| Parametros totales | 27.854.794.240 (aprox. 27,85 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS (mas mmproj Q8_0 y f16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion de safetensors/bfloat16 del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio, que mencionan simultaneamente "Mixture of Experts" / "MOE" y "dense". El modelo base se distribuye en bfloat16 y esta etiquetado como finetune de tipo "uncensored" y "abliterated", lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo a peticiones sensibles.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o similar. Tampoco se documentan innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La cuantizacion GGUF la realiza mradermacher a partir del modelo base, con cuantizaciones estaticas; el autor indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto generalista en ingles.
- Razonamiento y modos de "thinking" segun las etiquetas del modelo (instruct, low/high/Xhigh reasoning).
- Generacion de codigo (etiqueta "coder").
- Escritura creativa, ficcion, narrativa y roleplaying.
- Soporte de tool calling / function calling (etiquetas "tools", "agents", "harness").
- Soporte de agentes y razonamiento multi-paso (etiqueta "Agent AI Construct").
- Multiples "AI Constructs" predefinidos: Brainstorm AI, Brainstorm Business AI, Universal Teacher AI, Agent AI, Coder AI, entre otros.
- Capacidad multimodal declarada en los ficheros mmproj (multi-modal supplement), aunque no se detalla que modalidades cubre.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Generacion de codigo asistida en local: el modelo puede ejecutarse con llama.cpp u Ollama en GPU de consumo gracias a las cuantizaciones Q4_K_M y Q5_K_M, integrarse en editores o pipelines de CI/CD mediante tool calling y usarse para autocompletado y refactorizacion.
- Escritura creativa y narrativa: los modos de escritura creativa y roleplaying permiten generar ficcion, dialogos y guiones con control de estilo mediante prompts de sistema.
- Roleplaying y simulacion de personajes: la naturaleza "uncensored" reduce las negativas a contenido sensible, util en videojuegos narrativos o prototipos de chatbots de personaje.
- Agentes autonomos en local: las etiquetas de agentes, harness y tool calling permiten montar flujos multi-paso con llamadas a herramientas en entornos de investigacion sin depender de APIs externas.
- Asistente de razonamiento con modos configurables: los distintos niveles de razonamiento (low/high/Xhigh) permiten ajustar el coste computacional segun la tarea, desde respuestas rapidas hasta cadenas de razonamiento largas.
- Prototipado de asistentes verticales: los "AI Constructs" (Brainstorm Business, Universal Teacher, Coder) sirven como plantillas de system prompt para experimentar con dominios concretos antes de desarrollar un finetune propio.
- Educacion y tutoria en ingles: el construct "Universal Teacher AI" puede usarse para generar explicaciones y ejercicios en entornos de aprendizaje, siempre con revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aprox., segun cuantizacion y overhead de contexto):
  - Q2_K: ~10-12 GB.
  - Q3_K_M: ~13-15 GB.
  - Q4_K_M: ~17-19 GB.
  - Q5_K_M: ~20-22 GB.
  - Q6_K: ~23-25 GB.
  - Q8_0: ~30-32 GB.
  - f16: ~56 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para cuantizaciones Q4_K_M o inferiores; RTX 3090 24 GB equivalente.
- Cabe en GPU de consumo: si, en RTX 3090/4090 24 GB con Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con Q3_K_M o Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x (este) | ~27,85 B | no disponible | Apache 2.0 | GGUF | Finetune uncensored/abliterated, solo ingles |
| DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x (base) | ~27,85 B | no disponible | Apache 2.0 | bfloat16/safetensors | Modelo original sin cuantizar |
| Modelos abliterated de ~30 B en GGUF (familia Qwen/Llama) | ~30 B | no disponible | variable | GGUF | Categoria comparable; datos concretos no disponibles en la informacion |

No se dispone de datos de benchmarks que permitan una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": reduce deliberadamente las negativas de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Solo ingles: el campo `language` declara unicamente "en"; el rendimiento en castellano no esta garantizado.
- Contradiccion arquitectonica: las etiquetas indican simultaneamente MoE y dense, sin aclaracion; los parametros activos no se conocen.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificacion empirica.
- Licencia Apache 2.0 declarada, pero el modelo base es un finetune de terceros; conviene revisar la procedencia y los terminos del modelo original antes de uso comercial.
- Cuantizaciones estaticas sin imatrix: la calidad en cuantizaciones bajas (Q2_K, Q3_K_S) puede degradarse de forma notable.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema minimo, sin validacion comunitaria.
- Ficheros mmproj incluidos pero sin documentacion sobre las capacidades multimodales reales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x
- Listado de cuantizaciones y descargas: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
