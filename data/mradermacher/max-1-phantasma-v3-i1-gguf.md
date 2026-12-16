# mradermacher/Max-1-phantasma-v3-i1-GGUF

## Resumen

Max-1-phantasma-v3-i1-GGUF es la version cuantizada en formato GGUF del modelo Max-1-phantasma-v3, desarrollado por MaximusAILabs y cuantizado por mradermacher mediante el metodo i1 (imatrix). El modelo base cuenta con aproximadamente 1.728 millones de parametros (1,73B) y esta orientado a generacion de texto conversacional y escritura con estilo "human-like", segun las etiquetas de la model card. La arquitectura subyacente se asocia a la familia LFM3 (etiqueta `lfm3`), lo que sugiere un transformer de la linea Liquid Foundation Models, aunque la model card no detalla la arquitectura exacta.

Este repositorio es relevante porque ofrece mas de 25 variantes de cuantizacion GGUF con tamanos desde 0,6 GB hasta 1,5 GB, lo que permite ejecutar el modelo en hardware muy modesto, incluidas CPU y GPUs de consumo. El modelo esta publicado bajo licencia lfm1.0 y su uso principal declarado es la escritura conversacional en ingles. La cuantizacion con imatrix (i1) busca preservar mejor la calidad frente a cuantizaciones estaticas equivalentes en tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `lfm3` sugiere familia Liquid Foundation Models) |
| Parametros totales | 1.728.801.600 (aprox. 1,73B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix) |
| Idiomas soportados | ingles (`en`) |
| Licencia | lfm1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF (cuantizaciones i1); modelo base en formato transformers |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no proporciona detalles sobre la arquitectura del modelo base MaximusAILabs/Max-1-phantasma-v3. La etiqueta `lfm3` apunta a la familia LFM3 de Liquid AI, pero no se confirma en la informacion disponible si se trata de un transformer clasico, un modelo hibrido con capas SSM o una arquitectura MoE. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de este repositorio es el proceso de cuantizacion: mradermacher ha generado cuantizaciones ponderadas con imatrix (prefijo i1), que utilizan una matriz de importancia calculada a partir de datos de calibracion para minimizar la perdida de calidad en cuantizaciones de baja precision. El repositorio incluye el propio archivo imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Ademas, existe una version con cuantizaciones estaticas en el repositorio mradermacher/Max-1-phantasma-v3-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en escritura de estilo humano (`writing`, `human-like`, `conversational`).
- Generacion de texto general y continuacion de conversaciones multi-turno.
- No se documentan capacidades de razonamiento avanzado, codigo o matematicas en la informacion disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles segun los metadatos (`language: en`).
- No se documentan capacidades especiales como modo de pensamiento, vision o audio.

## Casos de uso

- Escritura creativa y generacion de ficcion en ingles: el modelo esta etiquetado como `writing` y `human-like`, por lo que es adecuado para generar prosa con estilo natural en aplicaciones de escritura asistida, con la ventaja de que las cuantizaciones Q4_K_M (1,2 GB) caben en cualquier portatil moderno.
- Chatbots conversacionales ligeros en ingles: con 1,73B de parametros y cuantizaciones de 1,2-1,4 GB, puede desplegarse en entornos con recursos limitados para atencion al cliente o asistentes personales en ingles, aunque sin garantias documentadas de calidad en tareas de razonamiento.
- Prototipado rapido de aplicaciones de IA en local: la amplia gama de cuantizaciones (desde IQ1_S de 0,6 GB hasta Q6_K de 1,5 GB) permite ajustar el equilibrio calidad/velocidad segun el hardware disponible en fases de desarrollo.
- Educacion e investigacion sobre cuantizacion: el repositorio incluye el archivo imatrix y mas de 25 variantes, lo que lo convierte en un caso de estudio practico para comparar tecnicas de cuantizacion (IQ vs Q_K vs Q_0) y medir su impacto en perplejidad.
- Despliegue en CPU o dispositivos edge: las cuantizaciones de 0,6-0,9 GB (IQ1, IQ2, Q2_K) permiten ejecutar el modelo en Raspberry Pi o CPUs sin GPU mediante llama.cpp, aunque con calidad reducida.
- Generacion de texto por lotes en ingles con presupuesto de memoria minimo: para tareas de reescritura, resumen o parafraseo en ingles donde no se requiera razonamiento complejo, las cuantizaciones Q4_K_S o Q4_K_M ofrecen el mejor equilibrio tamano/calidad segun las notas del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (IQ1_S) y 1,5 GB (Q6_K) solo para los pesos; anadir 0,5-1 GB adicionales para el contexto KV cache segun la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M; GPUs de consumo como RTX 3060, RTX 4060 o superiores ejecutan sin problemas las variantes de mayor calidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6GB, RTX 2060, RTX 3050, etc.) e incluso en iGPUs con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base (no cuantizado) es compatible con transformers y endpoints compatibles segun los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Max-1-phantasma-v3-i1-GGUF | 1,73B | no disponible | lfm1.0 | GGUF (i1) | Enfoque en escritura human-like en ingles |
| Max-1-phantasma-v3 (base) | 1,73B | no disponible | lfm1.0 | transformers | Version sin cuantizar del mismo modelo |
| Max-1-phantasma-v3-GGUF (estatico) | 1,73B | no disponible | lfm1.0 | GGUF (estatico) | Cuantizaciones sin imatrix del mismo modelo |

No se dispone de datos de benchmarks ni de especificaciones de contexto para comparar con modelos de otras familias de tamano similar (como Llama 3.2 1B o Qwen2.5 1.5B); la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado solo en ingles, puede presentar sesgos culturales anglosajones.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 1,73B orientado a escritura, es previsible que tenga menor fiabilidad en tareas factuales que modelos mayores.
- Limitaciones de contexto o idioma: solo soporta ingles (`en`); la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: licencia lfm1.0 (etiqueta `license: other`); es necesario revisar los terminos completos de lfm1.0 antes de cualquier uso comercial, ya que no se detallan en la informacion disponible.
- Caveats para produccion: las cuantizaciones por debajo de Q4 (especialmente IQ1, IQ2 y Q2_K) degradan notablemente la calidad segun las notas del autor ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior. El modelo no documenta soporte de tool calling ni agentes, por lo que no es adecuado para pipelines que requieran esas capacidades. La fecha de creacion del repositorio (2026-12-12) y la ausencia de likes y de documentacion detallada del modelo base aconsejan precaucion en su adopcion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Max-1-phantasma-v3-i1-GGUF
- Modelo base: https://huggingface.co/MaximusAILabs/Max-1-phantasma-v3
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Max-1-phantasma-v3-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Max-1-phantasma-v3-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
