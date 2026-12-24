# mradermacher/Unnamed-Exp-QWQ-32b-v0.3-GGUF

## Resumen
`mradermacher/Unnamed-Exp-QWQ-32b-v0.3-GGUF` es la coleccion de cuantizaciones GGUF publicadas por mradermacher a partir del modelo `TheSkullery/Unnamed-Exp-QWQ-32b-v0.3`. Se trata de un modelo conversacional de 32.759.831.552 parametros (unos 32,76 mil millones), derivado de la familia QWQ-32B, distribuido en 11 variantes de cuantizacion estatica que van de 12,4 GB (Q2_K) a 34,9 GB (Q8_0).

El valor practico de esta ficha esta en el empaquetado: el modelo original, en formato transformers, es dificil de servir en hardware convencional, mientras que estas versiones GGUF permiten ejecutarlo en llama.cpp, Ollama y otros motores compatibles en GPU de consumo y estaciones de trabajo con 24-48 GB de VRAM. El repositorio ocupa 224 GB en total, lo que refleja la suma de todas las variantes de cuantizacion publicadas.

La relevancia actual es acotada pero concreta: el modelo base esta etiquetado en ingles, con 49 descargas y ninguna valoracion en el momento de la consulta, y tanto la licencia como los datos de entrenamiento del modelo original no se detallan en la informacion disponible. Es un candidato a evaluar por parte de desarrolladores que quieran modelos de razonamiento de ~32B en local, no un modelo con madurez de produccion documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia QWQ-32B; detalles de entrenamiento no disponibles) |
| Parametros totales | 32.759.831.552 (~32,76B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticas: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (tambien hay quants imatrix en un repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (los originales del modelo base estan en formato transformers/safetensors) |

Tabla de variantes GGUF publicadas:

| Variante | Tamano | Nota del autor |
|---|---|---|
| Q2_K | 12,4 GB | |
| Q3_K_S | 14,5 GB | |
| Q3_K_M | 16,0 GB | calidad inferior |
| Q3_K_L | 17,3 GB | |
| IQ4_XS | 18,0 GB | |
| Q4_K_S | 18,9 GB | rapida, recomendada |
| Q4_K_M | 19,9 GB | rapida, recomendada |
| Q5_K_S | 22,7 GB | |
| Q5_K_M | 23,4 GB | |
| Q6_K | 27,0 GB | muy buena calidad |
| Q8_0 | 34,9 GB | rapida, mejor calidad |

## Arquitectura y entrenamiento
No hay informacion publicada en los materiales disponibles sobre la arquitectura interna del modelo base `TheSkullery/Unnamed-Exp-QWQ-32b-v0.3`: no se detallan capas, dimensiones de atencion, tipo de normalizacion, numero de cabezas ni si emplea alguna variante de atencion lineal o ventana deslizante. Por el nombre y la cifra de parametros (32.759.831.552), el modelo se enmarca en la estirpe QWQ-32B, orientada a razonamiento con cadenas de pensamiento, pero esa condicion es inferida del nombre, no confirmada en la model card.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del corpus, ni fases de RLHF o DPO. La model card de esta publicacion es la plantilla estandar de mradermacher para cuantizaciones: describe el proceso de conversion y los archivos generados, no las caracteristicas del modelo. No consta informacion sobre decodificacion especulativa, uso de etiquetas think u otras innovaciones tecnicas del autor original.

## Capacidades
- Generacion de texto conversacional en ingles (etiqueta `conversational` en el Hub).
- Razonamiento y matematicas: presumible del linaje QWQ, aunque no hay evaluaciones publicadas en la informacion disponible que lo acrediten.
- Codigo: presumible del linaje, sin datos de benchmarks disponibles.
- Soporte de tool calling / function calling: no disponible (sin documentar).
- Soporte de agentes y razonamiento multi-paso: no disponible (sin documentar).
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (vision, audio, modos de pensamiento): no disponibles en la informacion proporcionada.

## Casos de uso
- Inferencia local de razonamiento en una estacion de trabajo: con la variante Q4_K_M (19,9 GB) el modelo cabe en una GPU de 24 GB y permite resolver tareas de analisis y matematicas sin enviar datos a la nube.
- Prototipado de asistentes conversacionales en ingles: la etiqueta `conversational` indica uso de chat; cargando el Q4_K_S o Q4_K_M en llama.cpp u Ollama se obtiene un asistente local para pruebas internas.
- Evaluacion comparativa de cuantizaciones: las 11 variantes permiten medir el impacto de Q2_K frente a Q8_0 en tareas de razonamiento, sin tocar el modelo original en transformers.
- Servicio en entornos aislados o air-gapped: al ser GGUF autocontenido, se despliega en redes sin acceso a internet, con la variante Q2_K (12,4 GB) como opcion minima en hardware modesto.
- Generacion de codigo asistida en IDE local: integrable mediante clientes que hablan con motores GGUF (llama.cpp server, Ollama), siempre que se acepte que la calidad en codigo no esta medida en los materiales disponibles.
- Docencia e investigacion en IA open source: util para estudiar el efecto de la cuantizacion y las curvas perplexity-tamano, con la grafica de ikawrakow enlazada en la model card como referencia.
- Despliegue con vLLM/TGI: no aplicable directamente, porque estos motores consumen pesos safetensors del modelo base, no GGUF.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una grafica comparativa de perplexity entre tipos de cuantizacion (enlace a nethype.de) y una guia de Artefact2 sobre el impacto de la cuantizacion; no hay MMLU, HumanEval, GSM8K ni cifras equivalentes ni para el modelo base ni para las cuantizaciones.

## Requisitos de hardware
- VRAM estimada para inferencia (con overhead de contexto y KV cache): entre 14 GB y 38 GB segun variante, de Q2_K a Q8_0.
- GPU recomendadas: NVIDIA H100 80 GB o A100 80 GB para Q6_K y Q8_0; RTX A6000 48 GB o dos RTX 4090 24 GB en paralelo para Q5_K_M y Q6_K.
- GPU de consumo: una RTX 4090 o RTX 3090 de 24 GB ejecuta Q4_K_S (18,9 GB) y Q4_K_M (19,9 GB) con contexto moderado; Q2_K (12,4 GB) y Q3_K_S (14,5 GB) caben tambien en tarjetas de 16 GB como la RTX 4080.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y bindings GGUF de Python; los formatos safetensors del modelo base admiten vLLM y TGI si se tiene el repo original completo.
- Quants de mayor calidad: repositorio separado de cuantizaciones ponderadas/imatrix (`mradermacher/Unnamed-Exp-QWQ-32b-v0.3-i1-GGUF`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Unnamed-Exp-QWQ-32b-v0.3-GGUF | ~32,76B | no disponible | GGUF (11 variantes) | no disponible | Hub, 49 descargas |
| TheSkullery/Unnamed-Exp-QWQ-32b-v0.3 | ~32,76B | no disponible | transformers | no disponible | Hub (modelo base) |
| mradermacher/Unnamed-Exp-QWQ-32b-v0.3-i1-GGUF | ~32,76B | no disponible | GGUF imatrix | no disponible | Hub (quants ponderados) |
| Otros modelos QWQ-32B cuantizados en GGUF | ~32,76B | no disponible | GGUF | no disponible | Hub |

No se dispone de resultados de benchmarks que permitan comparar rendimiento entre estas opciones; la eleccion entre variantes de este repositorio depende del tamano de VRAM disponible y de la tolerancia a perdida de calidad en Q2_K y Q3_K.

## Limitaciones y advertencias
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base `TheSkullery/Unnamed-Exp-QWQ-32b-v0.3` y, en su caso, la de la familia QWQ-32B.
- Modelo solo en ingles (etiqueta `language: en`): el rendimiento en castellano u otros idiomas no esta documentado ni verificado.
- Riesgo de alucinacion: propio de modelos generativos de este tamano; no hay evaluaciones publicadas en estos materiales.
- Sin documentacion de arquitectura, entrenamiento ni datos: no es posible verificar sesgos, procedencia del corpus ni regimen de alineacion.
- Sin soporte documentado de tool calling ni de agentes: cualquier integracion en pipelines de herramientas requiere validacion previa.
- Senal de trazabilidad baja en el Hub: 49 descargas y 0 likes; el modelo es experimental (nombre "Unnamed-Exp"), sin indicios de validacion por la comunidad.
- Longitud de contexto no disponible: los archivos GGUF no se acompanan de una ficha que especifique la ventana efectiva; hay que consultar el modelo base antes de planificar cargas de contexto largas.
- Las cuantizaciones Q2_K y Q3_K_M conllevan perdidas de calidad apreciables; el propio autor desaconseja Q3_K_M ("lower quality") y recomienda Q4_K_S/Q4_K_M.
- Etiquetas think: al derivar presumiblemente de QWQ, es probable que el modelo emita bloques de razonamiento con etiquetas think, pero su comportamiento y el formato esperado no estan documentados en esta publicacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Unnamed-Exp-QWQ-32b-v0.3-GGUF
- Modelo base: https://huggingface.co/TheSkullery/Unnamed-Exp-QWQ-32b-v0.3
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Unnamed-Exp-QWQ-32b-v0.3-i1-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Unnamed-Exp-QWQ-32b-v0.3-GGUF
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplexity por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador (nethype GmbH): https://www.nethype.de/
