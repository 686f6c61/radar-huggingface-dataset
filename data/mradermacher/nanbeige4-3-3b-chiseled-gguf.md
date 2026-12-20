# mradermacher/Nanbeige4.3-3B-Chiseled-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4.3-3B-Chiseled, publicada por el usuario mradermacher a partir del modelo base de WarCollarIndustries. Se trata de un modelo de lenguaje de tipo transformer con aproximadamente 4.169.800.704 parametros totales segun los metadatos del Hub, orientado a tareas de razonamiento, eficiencia, uso agentico, programacion y matematicas, con soporte declarado para ingles y chino.

El modelo base pertenece a la familia Nanbeige, una serie de modelos chinos de codigo abierto, y esta version "Chiseled" anade etiquetas de razonamiento y eficiencia. La relevancia de esta publicacion radica en que ofrece una bateria completa de cuantizaciones GGUF (desde Q2_K hasta f16) que permiten ejecutar el modelo en hardware de consumo, algo especialmente util para desarrolladores que quieren desplegar un modelo de 3-4B en local sin depender de GPUs de datacenter.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el repo incluye tanto cuantizaciones estaticas como una variante separada con cuantizacion ponderada/imatrix (i1-GGUF). El repositorio ocupa 37.8 GB en total y acumula 1.812 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Nanbeige); detalles especificos no disponibles |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estaticas); version i1-GGUF con cuantizacion ponderada/imatrix |
| Idiomas soportados | en, zh (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de pertenecer a la familia Nanbeige y estar etiquetado como transformer. No se especifican el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o lineal), ni si emplea tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO u otros metodos de alineamiento.

La model card de esta publicacion corresponde a la cuantizacion realizada por mradermacher sobre el modelo base WarCollarIndustries/Nanbeige4.3-3B-Chiseled, e incluye las etiquetas "reasoning", "efficiency", "agentic", "coding" y "math", lo que sugiere que el modelo base fue afinado o disenado para tareas de razonamiento multi-paso, generacion de codigo y resolucion de problemas matematicos, asi como para flujos agenticos. No se aportan datos cuantitativos sobre el proceso de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think mencionadas en las etiquetas del modelo).
- Generacion de codigo y asistencia a la programacion (etiqueta "coding").
- Resolucion de problemas matematicos (etiqueta "math").
- Uso agentico y flujos multi-paso (etiqueta "agentic").
- Eficiencia computacional como objetivo declarado (etiqueta "efficiency").
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: limitadas a en y zh segun la model card.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y revisar codigo en ingles y chino, y al estar disponible en GGUF con cuantizaciones Q4_K_M (2.7 GB) o Q5_K_M (3.1 GB) se puede ejecutar en un portatil con GPU consumer para autocompletado y explicacion de fragmentos de codigo.
- Razonamiento matematico asistido: las etiquetas "math" y "reasoning" indican que el modelo esta orientado a resolver problemas paso a paso; se usaria como tutor o verificador de calculos en entornos educativos o de analisis tecnico.
- Agentes autonomos ligeros: la etiqueta "agentic" sugiere capacidad para encadenar pasos; con cuantizacion Q8_0 (4.5 GB) se puede desplegar en una RTX 4090 o similar para tareas de automatizacion de bajo coste.
- Chat multi-turno en ingles y chino: util para atencion al cliente o soporte interno en organizaciones que operen en ambos idiomas, aprovechando el formato conversacional declarado en los tags.
- Prototipado rapido de aplicaciones LLM: gracias a la variedad de cuantizaciones (desde Q2_K de 1.9 GB hasta f16 de 8.4 GB) el desarrollador puede ajustar el equilibrio calidad/recursos segun el entorno de pruebas.
- Despliegue en edge o entornos sin GPU: las cuantizaciones Q2_K y Q3_K_S (1.9-2.1 GB) permiten inferencia en CPU con llama.cpp u Ollama para tareas de generacion de texto y razonamiento basico.
- Evaluacion comparativa de cuantizaciones: el repo incluye 12 cuantizaciones distintas mas la variante i1-GGUF, lo que lo hace util para estudios de degradacion de calidad por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1.9 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~2.1-2.4 GB
  - IQ4_XS: ~2.5 GB
  - Q4_K_S / Q4_K_M: ~2.6-2.7 GB (recomendadas por el autor como "fast, recommended")
  - Q5_K_S / Q5_K_M: ~3.0-3.1 GB
  - Q6_K: ~3.5 GB
  - Q8_0: ~4.5 GB
  - f16: ~8.4 GB
- GPU recomendadas: no se especifican en la informacion. Por tamano, el modelo cabe holgadamente en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090 o superiores con cualquier cuantizacion; en GPUs de 8 GB caben todas las cuantizaciones hasta Q8_0 con margen para contexto.
- Cabe en consumer GPU: si, practicamente en cualquier GPU con 6 GB o mas usando cuantizaciones Q4 o inferiores; incluso en CPU con llama.cpp para las cuantizaciones mas pequenas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, LM Studio, koboldcpp). La libreria declarada es transformers, aunque el formato GGUF esta pensado para runtimes de inferencia cuantizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-GGUF (este) | ~4.17B | no disponible | Apache 2.0 | GGUF | Cuantizaciones Q2_K a f16, en/zh, etiquetas reasoning/agentic/coding/math |
| Nanbeige4.3-3B-Chiseled (base) | ~4.17B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar de WarCollarIndustries |
| Nanbeige4.3-3B-Chiseled-i1-GGUF | ~4.17B | no disponible | Apache 2.0 | GGUF (i1) | Variante con cuantizacion ponderada/imatrix del mismo autor |
| Otros modelos de ~3-4B (p. ej. Qwen, Llama) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (modelos de 3-4B orientados a razonamiento y codigo) no esta disponible en la informacion proporcionada; solo se puede comparar con las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad ni tasas de alucinacion.
- Limitaciones de contexto o idioma: el soporte multilingue se limita a ingles y chino segun la model card; no se indica la longitud de contexto, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base original (WarCollarIndustries/Nanbeige4.3-3B-Chiseled) por si impone condiciones adicionales.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q8_0 como mejor calidad. La cuantizacion Q3_K_M aparece marcada como "lower quality". No se han publicado benchmarks que cuantifiquen la perdida de rendimiento por cuantizacion.
- El modelo no incluye modulos de vision ni audio; no se declara soporte explicito de tool calling.
- El repositorio ocupa 37.8 GB en total; descargar todas las cuantizaciones simultaneamente puede ser costoso en almacenamiento.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Nanbeige4.3-3B-Chiseled-GGUF
- Modelo base: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Variante i1-GGUF (cuantizacion ponderada/imatrix): https://huggingface.co/mradermacher/Nanbeige4.3-3B-Chiseled-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Nanbeige4.3-3B-Chiseled-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
