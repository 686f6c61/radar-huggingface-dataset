# mradermacher/Glistening-Citrus-31B-i1-GGUF

## Resumen

Glistening-Citrus-31B-i1-GGUF es una cuantizacion en formato GGUF del modelo Vortex5/Glistening-Citrus-31B, un modelo de lenguaje de aproximadamente 30.700 millones de parametros orientado a roleplay, narrativa y conversacion. La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema de Hugging Face por publicar versiones GGUF de modelos open source, en este caso empleando cuantizacion con matriz de importancia (imatrix) para preservar la calidad en tamanos reducidos.

El modelo base esta etiquetado como vision y dispone de 30.697.345.596 parametros segun los metadatos del Hub. Su proposito principal es la generacion de texto conversacional y creativo, con enfasis en roleplay y storytelling, incluyendo contenido NSFW (marcado como not-for-all-audiences). La licencia declarada es Apache 2.0 y el idioma soportado es unicamente ingles.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31B en hardware de consumo mediante cuantizacion GGUF, aunque la informacion disponible sobre arquitectura, contexto y entrenamiento es muy limitada: la model card original no detalla estos aspectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun el ecosistema, sin detalle en la model card) |
| Parametros totales | 30.697.345.596 (aproximadamente 31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_M (listados en la model card); el autor menciona que existen mas cuantizaciones en el repositorio estatico |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix adicional para crear cuantizaciones propias) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la model card proporcionada. Los metadatos del Hub indican que el modelo base es Vortex5/Glistening-Citrus-31B, con 30.697.345.596 parametros, y que la libreria asociada es transformers. La model card menciona que se trata de un modelo de vision, lo que sugiere la presencia de un componente multimodal, aunque no se especifican detalles del encoder visual ni de los ficheros mmproj.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La cuantizacion realizada por mradermacher emplea imatrix (matriz de importancia) para mejorar la calidad de las cuantizaciones de baja precision, y el autor indica que los ficheros mmproj, si existen, se encuentran en el repositorio estatico de cuantizaciones (Glistening-Citrus-31B-GGUF).

## Capacidades

- Generacion de texto conversacional y creativo en ingles.
- Roleplay y storytelling, segun las etiquetas de la model card.
- Contenido NSFW (marcado como not-for-all-audiences).
- Capacidad multimodal de vision segun la model card ("This is a vision model"), aunque no se detallan las tareas concretas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Roleplay interactivo: el modelo esta etiquetado especificamente para roleplay, por lo que puede utilizarse en aplicaciones de personajes conversacionales o juegos de texto donde se mantenga una personalidad coherente a lo largo de la conversacion.
- Escritura creativa y narrativa: adecuado para generar relatos, dialogos y ficcion interactiva en ingles, aprovechando su orientacion a storytelling.
- Generacion de contenido NSFW controlado: para plataformas que permitan contenido para adultos, el modelo puede generar narrativa y dialogos de ese tipo, siempre que se respeten las politicas de la plataforma.
- Experimentacion con cuantizacion GGUF: util para desarrolladores que quieran evaluar el impacto de distintas cuantizaciones (i1-Q2_K, i1-IQ3_M) en la calidad de un modelo de 31B en hardware limitado.
- Despliegue local en estaciones de trabajo: al estar en formato GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo, lo que permite prototipar aplicaciones conversacionales sin depender de la nube.
- Analisis de imagenes (si se dispone del fichero mmproj del repositorio estatico): el modelo se declara como vision, por lo que podria usarse para tareas de descripcion o dialogo sobre imagenes, aunque no se especifican detalles.
- Benchmarking de cuantizaciones: el fichero imatrix permite generar cuantizaciones propias y comparar perplejidad y calidad frente a las publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para las cuantizaciones listadas, i1-Q2_K ocupa 12,0 GB e i1-IQ3_M ocupa 14,5 GB en disco; la VRAM necesaria sera similar mas el overhead de contexto.
- GPU recomendadas: no disponible de forma especifica; por tamano, una RTX 4090 (24 GB) o una A100/H100 permitirian ejecutar las cuantizaciones listadas con margen.
- Cabe en GPU de consumo: si, en GPUs con al menos 16-24 GB de VRAM para las cuantizaciones i1-Q2_K e i1-IQ3_M; cuantizaciones mayores requeririan mas memoria o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama u otros runners compatibles con GGUF; el repositorio es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre el modelo base ni sobre alternativas comparables en la documentacion proporcionada. Como referencia generica de categoria (modelos de ~30B en GGUF para roleplay), podrian considerarse otros modelos de la misma familia de cuantizaciones de mradermacher, pero no se aportan datos concretos de parametros, contexto, rendimiento ni licencia para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Glistening-Citrus-31B-i1-GGUF | ~30,7B | no disponible | apache-2.0 | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles, lo que limita su uso en aplicaciones en castellano u otros idiomas.
- Contenido NSFW y etiqueta not-for-all-audiences: requiere controles de moderacion si se despliega en productos publicos.
- La model card no documenta arquitectura, contexto, datos de entrenamiento ni evaluaciones, lo que dificulta validar su calidad de forma objetiva.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de evaluacion que lo cuantifiquen.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card del modelo base Vortex5/Glistening-Citrus-31B.
- Las cuantizaciones de baja precision (Q2_K, IQ3_M) pueden degradar la calidad respecto al modelo original en fp16/bf16.
- El modelo se declara de vision, pero los ficheros mmproj no estan en este repositorio, sino en el repositorio estatico; sin ellos no funcionara la parte multimodal.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de alineacion.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/mradermacher/Glistening-Citrus-31B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Glistening-Citrus-31B-GGUF
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Pagina de descripcion del modelo (mradermacher): https://hf.tst.eu/model#Glistening-Citrus-31B-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
