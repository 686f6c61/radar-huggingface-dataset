# DarkOcean7/Spiced-Musings-30B-EXL3-4.0bpw

## Resumen

Spiced-Musings-30B-EXL3-4.0bpw es una cuantizacion EXL3 a 4,0 bits por peso (BPW) del modelo Spiced-Musings-30B, un fine-tune de Cyclone-Labs orientado a rol y escritura creativa para adultos. La cuantizacion la ha realizado el usuario DarkOcean7 (el texto de la model card original menciona a Vortex5 como autor del proceso de cuantizacion) con ExLlamaV3 1.7.4, y se publica bajo licencia Apache 2.0.

El modelo original deriva de una base denominada Muse Glimmer 1.5 de 30.000 millones de parametros, segun la propia model card, y se ha afinado con QLoRA en 4 bits mediante Unsloth Studio atacando unicamente las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`). El resultado es un modelo conversacional con soporte declarado de entrada imagen-texto (`image-text-to-text`), pensado para dialogos de personaje, ficcion interactiva y prosa descriptiva.

La relevancia de esta publicacion concreta es practica: reduce un modelo de 30B a un repositorio de 17,8 GB repartido en ficheros de pesos de 16,53 GiB, con 29,78B de parametros almacenados, lo que permite ejecutarlo en GPU de consumo con cuantizacion de 4 bits. A fecha de consulta el modelo acumula 70 descargas y 0 likes, por lo que se trata de una publicacion muy reciente y de validacion comunitaria escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse Glimmer 1.5); detalles internos no disponibles |
| Parametros totales | 29,78B almacenados; 8.873.597.312 segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3, 4,0 BPW decodificador (4,768 BPW efectivo); LM head en 6 bits; embeddings en BF16; pesos de vision en 6 bits |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Spiced-Musings-30B es un fine-tune de Cyclone-Labs sobre una base Muse Glimmer 1.5 de 30B, con una variante de referencia en el ecosistema denominada OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. El ajuste se realizo con QLoRA en 4 bits dentro de Unsloth Studio, limitando los adaptadores a las tres proyecciones MLP (`gate_proj`, `up_proj` y `down_proj`). La model card no documenta numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO; tampoco detalla si la arquitectura emplea mecanismos de atencion especiales.

La version publicada aqui es una cuantizacion posterior con ExLlamaV3 1.7.4. Se mantienen los embeddings en BF16, mientras que la cabeza de lenguaje y los pesos de vision se cuantizan a 6 bits. El efectivo de bits por peso es 4,768 frente a los 4,0 BPW nominales del decodificador. Segun la model card, el fine-tune busca prosa mas explicita, menos eufemismos y dialogos con lenguaje mas libre cuando encaja con la voz del personaje, orientado a escenarios para adultos.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a rol y ficcion interactiva.
- Escritura creativa: prosa descriptiva, narrativa intima y ficcion atmosferica.
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, con pesos de vision cuantizados a 6 bits.
- Construccion de personajes con voz y registro propios, incluyendo lenguaje coloquial o soez segun el personaje.
- Narrativa ramificada y colaborativa con evolucion de relaciones entre personajes.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas aparece vacio en el Hub).
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Escritura de ficcion para adultos: el modelo ha sido afinado especificamente para prosa descriptiva y escenas intimas con menos eufemismos, lo que lo hace adecuado para novelas o relatos de genero romantico y erotico.
- Rol conversacional de personaje: mantiene voces consistentes y permite dialogos expresivos, util para plataformas de chat con personajes y demos interactivas.
- Ficcion interactiva y aventuras ramificadas: la model card lo orienta a narracion colaborativa con relaciones que evolucionan, lo que encaja en motores de juego textual.
- Generacion de guiones de roleplay para comunidades: util para producir plantillas de escenarios, fichas de personaje y aperturas de partida a partir de unas pocas indicaciones.
- Asistencia a escritores con bloqueos creativos: dado su enfasis en descripcion sensorial y atmosferica, sirve para expandir borradores o generar variantes de una escena.
- Prototipado de aplicaciones multimodales ligeras: al declarar entrada imagen-texto y poder ejecutarse en 4 bits, permite experimentar con descripcion de imagenes y narracion a partir de ellas en hardware de consumo.
- Evaluacion comparativa de cuantizaciones: con 4,0 BPW del decodificador frente a 4,768 BPW efectivos, es un caso practico para medir perdida de calidad de EXL3 en modelos de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni metricas de calidad de cuantizacion (perplejidad, KL-divergence) frente al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 16,53 GiB en disco, por lo que la inferencia requiere aproximadamente 17-18 GB de VRAM solo para pesos, mas cache KV y overhead de contexto (variable y no documentada).
- GPU de datacenter recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB, con margen amplio para contextos largos.
- GPU de consumo: el limite de 4,0 BPW permite teoricamente ejecucion en placas de 24 GB (RTX 3090, RTX 4090) con margen reducido para contexto corto; en GPUs de 16 GB no es posible cargar los pesos completos en una sola placa.
- Opciones de despliegue: al tratarse de EXL3, el backend natural es ExLlamaV3 (tabbyAPI o exllamav2) sobre GPU NVIDIA. No se puede usar llama.cpp GGUF ni Ollama con estos pesos sin una conversion previa, que la publicacion no documenta. vLLM y TGI no soportan EXL3 nativamente salvo con soporte experimental no verificado aqui.
- Latencia y throughput: no disponible; la cuantizacion de 4 bits suele mejorar el rendimiento respecto a BF16, pero no hay cifras publicadas para este modelo concreto.
- Requiere CUDA y una GPU NVIDIA con soporte de ExLlamaV3; no es ejecutable en CPU de forma practica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spiced-Musings-30B-EXL3-4.0bpw | 29,78B (4,0 BPW) | No disponible | safetensors EXL3 | Apache 2.0 | Cuantizacion de 4 bits para ExLlamaV3, multimodal imagen-texto |
| Cyclone-Labs/Spiced-Musings-30B | 30B (BF16) | No disponible | safetensors | No disponible en la informacion | Modelo base sin cuantizar; mayor consumo de VRAM (~60 GB en BF16) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | safetensors | No disponible en la informacion | Base del fine-tune, sin el ajuste de rol de Cyclone-Labs |
| Alternativas GGUF de 30B para rol | 30B | No disponible | GGUF Q4_K_M | Variable | Ejecutables en llama.cpp y Ollama; no comparables directamente en rendimiento por falta de datos |

La comparativa cuantitativa de rendimiento no es posible con la informacion disponible: no hay benchmarks publicados para ninguno de estos tres artefactos en la fuente consultada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta afinado deliberadamente para escenas intimas y lenguaje explicito; no es adecuado para productos orientados a menores ni para usos corporativos genericos sin filtrado previo.
- Riesgo de alucinacion: al ser un fine-tune creativo de 30B, la fidelidad factual no esta verificada ni medida; no debe usarse como fuente de datos.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto, por lo que el rendimiento multilingue y con contextos largos es una incognita.
- Licencia: aunque el repositorio declara Apache 2.0, la model card no aclara la licencia del modelo original ni de la base Muse Glimmer 1.5; conviene verificar la cadena de licencias antes de uso comercial.
- Validacion escasa: 70 descargas, 0 likes y publicacion del 26 de diciembre de 2026; no hay evaluaciones independientes ni informes de calidad de la cuantizacion.
- Compatibilidad restringida: los pesos EXL3 solo funcionan con ExLlamaV3, lo que limita las opciones de despliegue en produccion y bloquea su uso con llama.cpp, Ollama o GGUF sin conversion adicional.
- Metadatos inconsistentes: el Hub reporta 8.873.597.312 parametros mientras la model card declara 29,78B almacenados; conviene verificar el conteo real antes de planificar infraestructura.
- El proceso de cuantizacion se atribuye en el texto a Vortex5, mientras el repositorio lo publica DarkOcean7; no hay documentacion de la metodologia de evaluacion de la perdida de calidad.
- No se especifica soporte de tool calling ni de razonamiento multi-paso; no asumir capacidades de agente sin pruebas previas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DarkOcean7/Spiced-Musings-30B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Cyclone-Labs/Spiced-Musings-30B
- Base del fine-tune citada en la model card: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Framework de entrenamiento: https://unsloth.ai/docs/new/studio
- Paper, blog, demo o repositorio adicional: no disponible
