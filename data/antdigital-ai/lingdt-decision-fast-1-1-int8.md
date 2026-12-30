# antdigital-ai/LingDT-Decision-Fast-1.1-INT8

## Resumen
LingDT-Decision-Fast-1.1-INT8 es la version cuantizada en INT8 de LingDT-Decision-Fast-1.1, un modelo de decision no autorregresivo desarrollado por Ant Digital sobre el backbone Ling-3.0-Tiny. A diferencia de los LLM generativos, no produce texto token a token: dispone de cabezas especializadas que predicen directamente salidas estructuradas en tareas de seleccion multiple (multi-choice), extraccion de informacion, eleccion unica, juicios Noul y puntuaciones Score. La arquitectura combina atencion hibrida (bailing_hybrid) con un diseno de mezcla de expertos (MoE).

El modelo esta pensado para enrutamiento de agentes, clasificacion multi-etiqueta, extraccion de informacion y prediccion estructurada, con una ventana de contexto de 64K y aproximadamente 7.9B parametros totales de los que unos 1.3B estan activos. Su relevancia practica radica en la eficiencia: segun la model card, frente a la inferencia por opcion (Noul) con los mismos pesos, el modo Multi-choice nativo mejora el Micro SetEM en 9,47 puntos porcentuales y multiplica por 6,60 el throughput, con una reduccion del 82,75% en la latencia P95.

Esta ficha cubre la variante INT8, publicada como modelo cuantizado del base LingDT-Decision-Fast-1.1 con licencia Apache 2.0. El repositorio ocupa 17,3 GB y se distribuye en formato safetensors con codigo personalizado (custom_code).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion bailing_hybrid y mezcla de expertos (MoE); modelo de decision no autorregresivo con cabezas especializadas |
| Parametros totales | 7,9B (segun la model card del modelo base) |
| Parametros activos | Aproximadamente 1,3B (MoE) |
| Longitud de contexto | 64K |
| Tipos de cuantizacion | INT8 (esta variante); el modelo base se publica sin cuantizar |
| Idiomas soportados | Ingles y chino (segun la model card); el campo de idiomas de Hugging Face no esta disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento
LingDT-Decision-Fast-1.1 se construye sobre el backbone Ling-3.0-Tiny (inclusionAI). Combina atencion hibrida del tipo bailing_hybrid con una estructura MoE de 7,9B parametros totales y aproximadamente 1,3B activos, y anade cabezas especializadas que predicen salidas estructuradas de forma directa, evitando la decodificacion token a token propia de los modelos autorregresivos. Esta variante concreta es una cuantizacion INT8 del modelo base, con relacion `quantized` respecto a `antdigital-ai/LingDT-Decision-Fast-1.1`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La informacion disponible se centra en el diseno de inferencia (prediccion directa por cabezas, multi-choice nativo) y en la evaluacion sobre el conjunto ZeroToN y otros 13 benchmarks de seleccion multiple, 10 de extraccion y 15 de eleccion unica. Existe un informe tecnico asociado en arXiv (2612.26357).

## Capacidades
- Seleccion multiple nativa (multi-choice): selecciona el conjunto completo de opciones correctas sin conocer de antemano cuantas son correctas (N entre 0 y 28 en ZeroToN, con M de 2 a 147 candidatos).
- Extraccion de informacion estructurada (modo Extract): prediccion directa de campos o spans sobre texto de entrada.
- Eleccion unica (single-choice) con prediccion directa y baja latencia.
- Juicios Noul y puntuaciones Score como modos adicionales de decision.
- Clasificacion multi-etiqueta y prediccion estructurada.
- Enrutamiento de agentes (agent routing) y extraccion de informacion.
- Inferencia no autorregresiva: sin decodificacion token a token, lo que reduce latencia y coste por peticion.
- Soporte multilingue limitado a ingles y chino segun la model card.
- No se documentan capacidades de generacion de texto libre, vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso
- Enrutamiento de agentes: el modelo puede decidir a que herramienta o subagente derivar una peticion usando el modo single-choice o multi-choice, con latencia mediana de 1,99 s en el benchmark System One, lo que lo hace apto para routers en linea.
- Extraccion de informacion en documentos: en modo Extract, predice directamente campos estructurados (entidades, atributos, relaciones) sin generar texto intermedio, util en pipelines de procesamiento de facturas, contratos o formularios.
- Clasificacion multi-etiqueta en produccion: para etiquetado de tickets, correos o contenidos con un numero variable de etiquetas correctas, donde el modo Multi-choice nativo evita iterar opcion por opcion y multiplica el throughput por 6,60 frente a Noul.
- Evaluacion automatica de respuestas: el modo Score permite puntuar salidas de otros modelos o respuestas de candidatos en procesos de evaluacion o ranking, con menor coste que un LLM generativo.
- Moderacion y deteccion de intencion: los benchmarks de deteccion de intencion y reconocimiento de emociones incluidos en la evaluacion de 13 tareas de seleccion multiple sugieren su uso en clasificacion de intenciones de usuario y analisis de sentimiento.
- Clasificacion legal y lectura comprensiva: la evaluacion incluye tareas de clasificacion legal y comprension lectora, por lo que puede emplearse en triaje documental juridico o respuesta a preguntas de opcion multiple sobre textos largos (contexto de 64K).
- Seleccion de candidatos en pipelines de recuperacion: dado un conjunto de documentos o respuestas candidatas, el modo multi-choice puede seleccionar el subconjunto relevante sin fijar de antemano el numero de aciertos.

## Benchmarks y rendimiento
Los datos siguientes corresponden al modelo base LingDT-Decision-Fast-1.1 segun la model card; no se publican resultados especificos de la variante INT8.

| Benchmark / metrica | Resultado | Posicion |
|---|---|---|
| ZeroToN Micro SetEM | 79,66% | 1.º de 14 configuraciones |
| ZeroToN Micro F1 | 92,39% | 1.º de 14 configuraciones |
| ZeroToN MN Macro SetEM | 61,94% | 4.º de 14 configuraciones |
| Multi-choice (13 benchmarks, macro SetEM) | 71,39% | 1.º de 24 modelos (+25,77 pp sobre Fastino/GLiDE) |
| Extract (10 benchmarks, media) | 65,95% | Lidera 7 de 10; +0,88 pp sobre baseline generativo Qwen-27B |
| Single-choice (15 benchmarks, macro accuracy) | 85,37% | 6.º de 16; +1,61 pp sobre start-lux-4b |
| Throughput ZeroToN (H20, batch 256) | 125,92 preguntas/s (vs. 19,07 con Noul) | — |
| Latencia P95 ZeroToN | 2,24 s (vs. 12,97 s con Noul; -82,75%) | — |
| Latencia mediana System One | 1,99 s (P99 = mediana + 90,45 ms) | Menor entre 17 configuraciones |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repositorio INT8 ocupa 17,3 GB, lo que da una referencia del peso en disco; la VRAM real dependera de la implementacion y del batch.
- GPU recomendadas: la model card reporta mediciones sobre NVIDIA H20 con batch 256 para ZeroToN. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; el tamano del repositorio (17,3 GB) sugiere que no cabe en tarjetas con menos de 24 GB en la configuracion completa.
- Opciones de despliegue: no se detallan en la informacion disponible; el modelo requiere custom_code y dispone de una guia de inferencia (USAGE.md) en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 125,92 preguntas/s y P95 de 2,24 s en H20 con batch 256; 1,99 s de latencia mediana en System One (baselines historicos de ejecuciones separadas, por lo que el hardware y la configuracion de servicio pueden diferir).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Resultado en benchmarks citados |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.1-INT8 | 7,9B totales / ~1,3B activos | 64K | Decision no autorregresiva, MoE, INT8 | Apache 2.0 | No disponible para la variante INT8 |
| LingDT-Decision-Fast-1.1 (base) | 7,9B totales / ~1,3B activos | 64K | Decision no autorregresiva, MoE | Apache 2.0 | Multi-choice 71,39% macro SetEM; Extract 65,95%; Single-choice 85,37% |
| Fastino/GLiDE | No disponible | No disponible | No disponible | No disponible | 25,77 pp por debajo en multi-choice (13 benchmarks) |
| Qwen-27B (baseline generativo) | 27B | No disponible | LLM generativo | No disponible | 0,88 pp por debajo en Extract (10 benchmarks) |
| start-lux-4b | 4B | No disponible | No disponible | No disponible | 1,61 pp por debajo en single-choice (15 benchmarks) |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre datos en ingles y chino, es esperable un rendimiento inferior en otros idiomas.
- Riesgo de alucinacion: al ser un modelo de decision con prediccion directa de conjuntos de opciones, el riesgo se traslada a seleccionar opciones incorrectas o extraer campos inexistentes; conviene validar las salidas en produccion.
- Limitaciones de contexto o idioma: contexto de 64K y soporte declarado solo de ingles y chino. El campo de idiomas de Hugging Face figura como no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar las obligaciones de la licencia en despliegues derivados.
- Caveats para produccion: el modelo requiere custom_code, por lo que no funciona con cargadores estandar sin confiar en codigo remoto. Los benchmarks comparan baselines historicos de ejecuciones separadas, con hardware y configuracion de servicio potencialmente distintos. No se han publicado metricas de la variante INT8, por lo que la perdida de precision respecto al base no esta cuantificada. El numero de descargas (19) y likes (0) indica adopcion muy temprana.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1-INT8
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Backbone Ling-3.0-Tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.26357
- Repositorio ZeroToN: https://github.com/antdigital-ai/ZeroToN
- Coleccion en ModelScope: https://www.modelscope.cn/collections/antdigital/LingDT-Decision-Fast-11
- OpenRouter (endpoints de Ant Digital): https://openrouter.ai/antdigital
- Documentacion de la Decisions API de OpenRouter: https://openrouter.ai/docs/guides/features/decisions#5-multi_choice-multi-label-selection
- DTMaaS (servicio gestionado): https://maas.antdigital.com/models/modelservice-1795057387430001240
