# Efe2626/uki-2-mini

## Resumen

Uki-2-mini es un modelo de lenguaje de tipo base derivado de SicariusSicariiStuff/Qwen3.5-0.8B_Abliterated, publicado en el Hub de Hugging Face por el usuario Efe2626. Con 752.393.024 parametros almacenados en pesos y un repositorio de 0,5 GB, es una variante de muy pequeno tamano orientada a la inferencia ligera en entornos con recursos limitados. El problema que aborda es el de disponer de una alternativa conversacional con licencia Apache 2.0 y pesos cuantizados en formato GGUF, que puede ejecutarse en equipos de consumo y en despliegues locales sin infraestructura GPU dedicada.

Es relevante ahora porque combina tres caracteristicas poco frecuentes en modelos de sub-1000 millones de parametros: herencia de un modelo base de la familia Qwen3.5 de 0,8B, compatibilidad con `endpoints_compatible` y del pipeline conversational, y una licencia permisiva (Apache 2.0) que permite uso comercial sin restricciones adicionales. El autor indica que la cuantizacion corre a cargo de SicariusSicariiStuff. El modelo es una publicacion reciente (creada y actualizada el 31 de diciembre de 2026) sin descargas ni likes registrados, lo que lo convierte en un artefacto experimental mas que en una solucion consolidada en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen3.5-0.8B (detalles arquitectonicos no disponibles en la informacion proporcionada) |
| Parametros totales | 752.393.024 |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizacion realizada por SicariusSicariiStuff); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | transformers y GGUF |
| Modelo base | SicariusSicariiStuff/Qwen3.5-0.8B_Abliterated |
| Tamano del repositorio | 0,5 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de su base, Qwen3.5-0.8B_Abliterated, una variante "abliterated" (aplicacion de tecnicas de ablacion de direcciones de rechazo) de un modelo de 0,8B de la familia Qwen3.5. No se han proporcionado detalles sobre el numero de capas, dimensiones ocultas, cabezas de atencion, tipo de posicional (RoPE u otro) ni si emplea atencion lineal o decodificacion especulativa.

Tampoco hay informacion disponible sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, ni sobre si se aplico RLHF, DPO or un ajuste conversacional especifico. La referencia a `--quantized_by: SicariusSicariiStuff` en la model card indica que el autor realizo unicamente un proceso de cuantizacion a partir del modelo base, por lo que las innovaciones tecnicas del modelo (aprendizaje, alineamiento, etc.) son las propias de la cadena de derivacion Qwen3.5-0.8B -> Qwen3.5-0.8B_Abliterated -> uki-2-mini.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiquetas `conversational` y `endpoints_compatible`).
- Razonamiento y generacion de codigo y matematicas, heredado de la familia Qwen3.5 (no hay benchmarks que lo confirmen para esta variante concreta).
- Soporte de formatos de chat compatibles con transformers/endpoints.
- Capacidad de ejecucion en formato GGUF mediante llama.cpp y derivados.
- Multilingue: solo ingles acreditado; no se declara soporte de espanol.
- Modo thinking: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible (no se declara soporte explicito).
- Agentes y razonamiento multi-paso: no disponible como capacidad declarada.

## Casos de uso

- Prototipado rapido de chatbots locales: con 752 millones de parametros y 0,5 GB de repositorio, el modelo puede cargarse en una CPU modesta o una GPU de 4-8 GB para iterar sobre prompts y recopilar datos de conversacion antes de pasar a un modelo mayor.
- Extraccion de informacion y resumen en ingles: adecuado para tareas de resumen y clasificacion de documentos cortos donde la ventana de contexto no sea critica (la longitud real es no disponible y debe validarse).
- Generacion de codigo asistido en entornos con restricciones de memoria: al ser compatible con GGUF, puede ejecutarse dentro de un plugin de editor o IDE mediante llama.cpp para autocompletado.
- Despliegue en dispositivos perifericos y edge: su tamano permite ejecutar inferencia en Raspberry Pi, portatiles sin GPU o contenedores con poca RAM, siempre que el contexto no sea extenso.
- Aprendizaje y experimentacion con tecnicas de ablacion: al derivar de una variante abliterated, sirve como banco de pruebas para estudiar como la ablacion afecta a la seguridad y a la calidad de las respuestas en modelos muy pequenos.
- Fine-tuning local: con 752M de parametros, el modelo es asequible para LoRA/QLoRA en una unica GPU de consumo, por ejemplo para adaptarlo a dominios especificos en ingles.
- Generacion de contenido sintetico en pipelines de bajo coste: util para producir datos de entrenamiento o evaluacion a gran volumen donde la calidad maxima no sea un requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible detalladamente; para un modelo de ~752M de parametros, las cifras habituales por cuantizacion son aproximadamente 3-4 GB en FP16, 1-1,5 GB en Q8_0 y 0,5-0,8 GB en Q4_K_M (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16, o 2 GB para cuantizaciones Q4; las alternativas son A100/H100 para batches grandes, RTX 4090/L4/A10G para inferencia en produccion, y GPUs de consumo como RTX 3060/4060 para ejecucion local.
- Consumer GPU: cabe en practicamente cualquier GPU consumer actual (RTX 3060, RTX 4060, GTX 1650), e incluso en iGPU o CPU con cuantizacion Q4.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) gracias al formato GGUF; transformers para FP16; vLLM y TGI no estan confirmados como soportados por esta variante concreta.
- Latencia y throughput: no disponibles. En modelos de este tamano se esperan velocidades de decenas de tokens por segundo en GPU consumer con cuantizacion Q4, pero no hay mediciones publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Efe2626/uki-2-mini | 752M | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5-0.8B (original) | ~0,8B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 (Qwen) | Amplia en el Hub |
| SicariusSicariiStuff/Qwen3.5-0.8B_Abliterated | ~0,8B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24B | 128K | Benchmark publicados por Meta | Llama 3.2 Community License | Muy extendida |
| Gemma 3 1B | ~1B | 32K | Benchmark publicados por Google | Gemma License | Muy extendida |

La comparativa se limita a alternativas de la misma categoria (sub-2B). Los datos de contexto y rendimiento de los modelos de la familia Qwen3.5 no estaban disponibles en la informacion proporcionada y deben consultarse en sus model cards originales. Destaca que uki-2-mini tiene una huella publica minima (0 descargas), por lo que no hay evidencia de comunidad ni de reproduccion de resultados.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos para esta variante; al derivar de una ablacion de rechazo, puede presentar mayor propension a generar contenido que modelos alineados rechazarian, lo cual debe tenerse en cuenta en aplicaciones sensibles.
- Riesgo de alucinacion: no hay evaluaciones publicadas; en modelos de ~0,8B la tasa de alucinacion suele ser alta y deberia medirse antes de uso en produccion.
- Limitaciones de idioma: solo se acredita ingles; no hay evidencia de soporte en espanol ni en otros idiomas.
- Limitaciones de contexto: longitud de contexto no disponible; no asumir ventanas grandes sin validacion empirica.
- Licencia: Apache 2.0 permite uso comercial y modificacion; sin embargo, el modelo hereda la licencia del base y debe verificarse la atribucion de la cadena de derivacion (Qwen -> Abliterated -> uki-2-mini).
- Caveats de produccion: el modelo es una publicacion sin descargas ni likes, sin datos de benchmarks ni de contexto, y sin detalle de cuantizaciones; se recomienda tratarlo como experimental y validarlo con evaluaciones propias antes de desplegarlo.
- La model card es practicamente vacia (solo metadatos basicos), lo que limita la reproducibilidad del proceso de cuantizacion y de evaluacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Efe2626/uki-2-mini
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Qwen3.5-0.8B_Abliterated
- No se encontraron papers, blogs, repositorios adicionales ni demos en la busqueda web proporcionada.
