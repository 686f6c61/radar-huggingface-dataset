# llmfan46/MiniMax-M3-uncensored-heretic-aggressive-high-precision-pack-GGUF

## Resumen

MiniMax-M3-uncensored-heretic-aggressive-high-precision-pack-GGUF es una cuantizacion en formato GGUF del modelo MiniMax-M3-uncensored-heretic-aggressive, publicado por el usuario independiente llmfan46. Se trata de una version "decensored" (abliterated) del modelo multimodal MiniMax-M3 desarrollado por MiniMaxAI, obtenida aplicando la herramienta Heretic v1.2.0 con el metodo Arbitrary-Rank Ablation (ARA). El objetivo declarado es reducir drásticamente los rechazos del modelo (de 98/100 a 8/100 en la metrica del autor) manteniendo la calidad original con una divergencia KL de 0,0258.

El modelo base es un transformer multimodal de tipo Mixture of Experts (MoE) con capacidades de agente, generacion de codigo y procesamiento de video e imagen, orientado a tareas de razonamiento multi-paso y tool calling. Con 426.174.572.928 parametros totales (unos 426 mil millones), se distribuye aqui como cuantizaciones GGUF de alta precision (BF16, Q8_0 y Q6_K) junto con un proyector de vision separado imprescindible para las capacidades multimodales.

La relevancia de esta ficha radica en que combina un modelo de gran escala con un proceso de abliteration agresivo, lo que lo hace interesante para investigadores que estudian alineamiento, censura y comportamiento de rechazo, asi como para desarrolladores que necesitan un modelo sin filtros para entornos controlados. El repositorio ocupa 1.658,7 GB y acumula 405 descargas y 9 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (Mixture of Experts) |
| Parametros totales | 426.174.572.928 (426 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K (GGUF); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | minimax-community (license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base MiniMax-M3 emplea una arquitectura transformer con mezcla de expertos (MoE) y capacidades multimodales de entrada imagen-texto, incluyendo procesamiento de video. Los detalles concretos sobre el numero de expertos, la proporcion de parametros activos por token, la longitud de contexto nativa y la composicion del dataset de entrenamiento no estan disponibles en la informacion proporcionada.

La innovacion principal de esta version es el proceso de abliteration aplicado con Heretic v1.2.0 mediante el metodo Arbitrary-Rank Ablation (ARA). Segun los parametros publicados, la ablacion se ejecuto sobre las capas 14 a 51 (start_layer_index 14, end_layer_index 51), afectando especificamente al componente attn.o_proj, con un neighbor_count de 15 y pesos de preservacion de comportamiento correcto de 0,0847, de redireccion de comportamiento indeseado de 0,0002 y de sobrecorreccion relativa de 1,1741. No se documenta en la informacion disponible si el modelo base recibio RLHF, DPO u otras tecnicas de alineamiento, ni el volumen de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento multi-paso y comportamiento de agente (tag "agent").
- Generacion de codigo (tag "coding").
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Procesamiento de video (tag "video").
- Capacidades de tool calling / function calling, inferidas del tag "agent" y del ecosistema MiniMax.
- Comportamiento "uncensored" o "abliterated": reduccion drastica de rechazos y respuestas de evasion segun la metrica del autor.
- Capacidades multilingues: no disponible en detalle.
- Modo de razonamiento explicito (thinking mode): no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y censura: el modelo permite estudiar como varia el comportamiento de rechazo tras una abliteration selectiva, comparando directamente con el MiniMax-M3 original mediante la divergencia KL reportada.
- Generacion de codigo en entornos internos: gracias a su orientacion a coding y agent, puede integrarse en asistentes de desarrollo o pipelines automatizados donde no se requieren filtros de contenido.
- Procesamiento de documentos con imagen y texto: el proyector de vision BF16 permite tareas de image-text-to-text como extraccion de informacion de capturas, diagramas o documentos escaneados.
- Analisis de video: el tag "video" sugiere capacidad para describir o resumir contenido audiovisual, util en catalogacion de archivos multimedia o moderacion interna.
- Agentes autonomos multi-paso: su naturaleza MoE y su orientacion a agent lo hacen adecuado para orquestar tareas con tool calling en entornos de laboratorio o prototipado.
- Despliegue local con llama.cpp, LM Studio u Ollama: las cuantizaciones Q6_K y Q8_0 permiten ejecutar el modelo en infraestructura propia compatible con GGUF, aunque el tamano exige hardware de gama alta.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido editorial en contextos donde el filtrado del modelo base resulta limitante.

## Benchmarks y rendimiento

| Metrica | Este modelo | MiniMax-M3 original |
|---|---|---|
| Divergencia KL | 0,0258 | 0 (por definicion) |
| Rechazos | 8/100 | 98/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de abliteration del autor (divergencia KL y tasa de rechazos).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 426 mil millones de parametros, la cuantizacion BF16 requiere del orden de 850 GB o mas, Q8_0 alrededor de 450 GB y Q6_K en torno a 350 GB, ademas del proyector de vision BF16.
- No cabe en GPUs de consumo (RTX 4090, 3090, etc.) en ninguna de las cuantizaciones publicadas.
- GPU recomendadas: multiples A100 80 GB, H100 80 GB o H200 en configuracion multi-nodo; se requiere despliegue distribuido.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y otras herramientas compatibles con GGUF, segun el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniMax-M3-uncensored-heretic-aggressive (este) | 426 mil millones (MoE) | no disponible | minimax-community | Abliterated con ARA, 8/100 rechazos |
| MiniMax-M3 (original) | 426 mil millones (MoE) | no disponible | minimax-community | Modelo base alineado, 98/100 rechazos |
| Otros modelos abliterated de gran escala | no disponible | no disponible | variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria en terminos de benchmarks, contexto o rendimiento.

## Limitaciones y advertencias

- La abliteration elimina filtros de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico. No debe desplegarse en produccion orientada al publico sin moderacion externa.
- Riesgo elevado de alucinacion inherente a los modelos de gran escala; no se han publicado evaluaciones de fidelidad factual.
- La divergencia KL de 0,0258 indica que el comportamiento se ha alterado respecto al original; pueden aparecer degradaciones en tareas sensibles al alineamiento.
- La licencia "minimax-community" (license: other) impone condiciones que deben revisarse antes de cualquier uso comercial; no se detallan en la informacion disponible.
- El modelo base pertenece a MiniMaxAI; esta version es una modificacion no oficial de un tercero y no cuenta con el respaldo del desarrollador original.
- El repositorio excede los limites de almacenamiento gratuito de Hugging Face segun el autor, lo que puede afectar a la disponibilidad o a futuras actualizaciones.
- La longitud de contexto, los idiomas soportados y los parametros activos no estan documentados, lo que dificulta el dimensionamiento en produccion.
- El proyector de vision debe descargarse por separado; sin el, las capacidades multimodales no funcionan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/llmfan46/MiniMax-M3-uncensored-heretic-aggressive-high-precision-pack-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/llmfan46/MiniMax-M3-uncensored-heretic-aggressive
- Modelo original: https://huggingface.co/MiniMaxAI/MiniMax-M3
- Heretic: https://github.com/p-e-w/heretic
- Pull request de ARA: https://github.com/p-e-w/heretic/pull/211
- Paper arXiv: https://arxiv.org/abs/2606.13392
- GitHub de MiniMax-M3: https://github.com/MiniMax-AI/MiniMax-M3
- MiniMax Agent: https://agent.minimax.io/
- Documentacion de API: https://platform.minimax.io/docs/guides/text-generation
- Web de MiniMax: https://www.minimax.io
- ModelScope: https://modelscope.cn/organization/minimax
- Discord: https://discord.com/invite/DPC4AHFCBw
- Ko-fi del autor: https://ko-fi.com/llmfan46
