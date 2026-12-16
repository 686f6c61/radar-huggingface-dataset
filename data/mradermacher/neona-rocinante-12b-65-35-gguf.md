# mradermacher/Neona-Rocinante-12B-65-35-GGUF

## Resumen

Neona-Rocinante-12B-65-35-GGUF es la version cuantizada en formato GGUF del modelo de fusion Neona-Rocinante-12B-65-35, publicado por el usuario wawawawawa231 y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 12.250 millones de parametros, generado mediante tecnicas de merge de modelos (mergekit) en lugar de un entrenamiento desde cero, lo que lo situa en la categoria de los modelos merge de ~12B orientados a texto en ingles.

El repositorio ofrece unicamente pesos cuantizados en GGUF (desde Q2_K hasta Q8_0) pensados para su ejecucion en llama.cpp y derivados como Ollama o LM Studio. La relevancia practica de esta publicacion es que permite desplegar un modelo de 12B en hardware de consumo con cuantizaciones de 4 a 8 bits, aunque la ausencia de model card detallada, licencia explicita y benchmarks publicados limita seriamente su evaluacion previa a produccion.

La informacion disponible no incluye detalles sobre la arquitectura interna concreta, la longitud de contexto, los datos de entrenamiento ni el proceso de fusion, por lo que esta ficha se limita a documentar lo que el repositorio y sus metadatos permiten verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida del formato GGUF y de la libreria transformers; detalles concretos no disponibles) |
| Parametros totales | 12.247.782.400 (~12,25B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de 84,7 GB con todos los ficheros cuantizados) |
| Modelo base | wawawawawa231/Neona-Rocinante-12B-65-35 |
| Cuantizador | mradermacher |
| Tipo de publicacion | Cuantizacion estatica (static quants) |

## Arquitectura y entrenamiento

El modelo base Neona-Rocinante-12B-65-35 se genero mediante mergekit, segun las etiquetas del repositorio (`mergekit`, `merge`). Esto indica que no es un modelo entrenado de forma convencional, sino el resultado de combinar pesos de otros modelos, probablemente con una mezcla de ratio 65/35 (como sugiere el nombre) entre dos o mas checkpoints. No se dispone de informacion sobre los modelos de origen, la estrategia de merge (SLERP, TIES, DARE, linear, etc.), los datos de entrenamiento ni si hubo fases de RLHF o DPO.

La cuantizacion realizada por mradermacher es de tipo estatico, con `quantize_version: 2` y `output_tensor_quantised: 1` segun los comentarios del README. Se ofrece tambien una version alternativa con cuantizaciones ponderadas/imatrix en el repositorio `mradermacher/Neona-Rocinante-12B-65-35-i1-GGUF`. No hay informacion tecnica sobre innovaciones como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y conversacion general, asumiendo las capacidades tipicas de un modelo de 12B, aunque no se documentan explicitamente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni modo de pensamiento (etiquetas think).
- Compatible con endpoints (tag `endpoints_compatible`), lo que sugiere uso via APIs compatibles con el formato de transformers.

## Casos de uso

- Inferencia local en estaciones de trabajo: el modelo puede ejecutarse con llama.cpp o Ollama en una GPU de consumo usando cuantizaciones Q4_K_M (7,6 GB) o Q5_K_M (8,8 GB), lo que permite prototipar asistentes en ingles sin depender de la nube.
- Generacion de texto en ingles para tareas de redaccion y resumen: con 12B de parametros y cuantizacion Q6_K (10,2 GB) se obtiene una calidad cercana al modelo original, adecuada para resumenes y reescritura de documentos en ingles.
- Pruebas comparativas de merges: al ser un modelo de fusion, resulta util en experimentos de evaluacion de tecnicas de merge frente a los modelos originales, siempre que se disponga de un conjunto de evaluacion propio.
- Chat de proposito general en ingles: puede integrarse en interfaces tipo Ollama para conversaciones multi-turno, aunque sin garantias documentadas de contexto largo.
- Evaluacion de cuantizaciones: el repositorio ofrece 11 variantes GGUF, lo que permite medir el impacto de la cuantizacion (Q2_K de 4,9 GB hasta Q8_0 de 13,1 GB) en perplejidad y calidad generativa sobre el mismo modelo base.
- Integracion en pipelines de transformers: al estar etiquetado como `transformers` y `endpoints_compatible`, puede cargarse en entornos que consuman modelos compatibles con Hugging Face, aunque el formato GGUF requiere llama.cpp o un runtime compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K: ~4,9 GB de pesos, ~6-7 GB de VRAM con overhead de contexto.
  - Q4_K_M: ~7,6 GB de pesos, ~9-10 GB de VRAM.
  - Q5_K_M: ~8,8 GB de pesos, ~10-11 GB de VRAM.
  - Q6_K: ~10,2 GB de pesos, ~12 GB de VRAM.
  - Q8_0: ~13,1 GB de pesos, ~15 GB de VRAM.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q6_K y Q8_0 con contexto amplio; RTX 4070 Ti/4080 (16 GB) para Q4_K_M y Q5_K_M; GPUs de 8-12 GB solo para Q3_K o Q4_K_S con contextos cortos.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q2_K a Q4_K_S; para Q5_K_M en adelante se recomienda 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y runtimes GGUF compatibles; el modelo base puede cargarse con transformers si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de contexto que permitan una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, el modelo comparte tamano (~12B) con familias como Mistral-Nemo-12B o Gemma-2-9B, pero no hay informacion verificable sobre rendimiento relativo, contexto o licencia de Neona-Rocinante-12B-65-35 que permita establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neona-Rocinante-12B-65-35-GGUF | ~12,25B | No disponible | No disponible | GGUF en HF |
| Mistral-Nemo-12B | 12B | 128K (segun documentacion publica del modelo) | Apache 2.0 | Multiples formatos |
| Gemma-2-9B | 9B | 8K | Gemma Terms | Multiples formatos |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un merge sin model card detallada, no hay informacion sobre sesgos de genero, raza o dominio.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones publicadas no puede estimarse su fiabilidad factual.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Restricciones de licencia: la licencia no esta indicada en el repositorio, por lo que no puede asumirse uso comercial sin verificar primero la licencia del modelo base original.
- Caveats para produccion: el modelo es un merge experimental sin documentacion tecnica; la ausencia de benchmarks, de ficha de arquitectura y de licencia explicita lo hace inadecuado para despliegues en produccion sin una evaluacion propia previa.
- El repositorio ocupa 84,7 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Neona-Rocinante-12B-65-35-GGUF
- Modelo base: https://huggingface.co/wawawawawa231/Neona-Rocinante-12B-65-35
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Neona-Rocinante-12B-65-35-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Neona-Rocinante-12B-65-35-GGUF
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
