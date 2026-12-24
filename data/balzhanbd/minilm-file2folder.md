# balzhanbd/minilm-file2folder

## Resumen

`balzhanbd/minilm-file2folder` es un modelo de embeddings de frases tipo Sentence Transformer obtenido por ajuste fino de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`. Lo desarrolla el usuario de Hugging Face balzhanbd y su proposito es mapear entradas de texto a un espacio vectorial denso de 384 dimensiones para tareas de similitud semantica y busqueda. Segun el nombre del repositorio y los ejemplos de la model card, el ajuste esta orientado a relacionar nombres o descripciones de ficheros y directorios de proyectos de software.

El modelo deriva de una arquitectura BERT (MiniLM-L12) con pooling por media sobre la ultima capa oculta y 117.653.760 parametros de pesos completos registrados en el Hub. La longitud maxima de secuencia es de solo 64 tokens, lo que lo limita a fragmentos cortos. Se entreno con 3.608 pares ancla-positivo usando la funcion de perdida `MultipleNegativesRankingLoss` con escala 20,0 y similitud coseno.

Es relevante porque ofrece una alternativa ligera y autoalojable para clasificacion de ficheros y busqueda semantica de codigo o rutas, aunque con un alcance muy acotado: dataset pequeno, ventana de 64 tokens, sin licencia ni idiomas declarados y sin descargas ni likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertModel) dentro de Sentence Transformers; pooling por media, salida densa de 384 dimensiones |
| Parametros totales | 117.653.760 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | No disponible (el repo distribuye pesos safetensors en precision de libreria; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (herencia del modelo base multilingue, sin declaracion explicita) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria `sentence-transformers`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de dos modulos de Sentence Transformers: un `BertModel` para extraccion de caracteristicas (`last_hidden_state`) y un modulo de pooling por media que incluye el prompt y produce vectores de 384 dimensiones. La similitud entre embeddings se calcula con coseno. La implementacion hereda la configuracion del MiniLM-L12 multilingue, de ahi los aproximadamente 117,6 millones de parametros.

El ajuste fino se realizo sobre 3.608 pares con columnas `anchor` y `positive`, integrados en el objeto de dataset, sin dataset publico identificado. Los ejemplos muestran anclas de 3 a 17 tokens (media 5,12) y positivos de 3 a 18 tokens (media 10,4), con contenido propio de rutas y modulos de software (por ejemplo, "integration tests" hacia "flutter dev devicelab lib tasks" o "widgets" hacia "flutter packages flutter lib"). La perdida empleada es `MultipleNegativesRankingLoss` con `scale` 20,0, similitud coseno, direccion `query_to_doc` y modo de particion `joint`. Los hiperparametros no por defecto documentados son `per_device_train_batch_size` 32 y `learning_rate` 2e-05. No se documentan RLHF, DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de embeddings de texto denso de 384 dimensiones para similitud semantica.
- Busqueda semantica y recuperacion por similitud coseno.
- Clustering y mineria de parafrasis sobre cadenas cortas.
- Clasificacion por similitud de etiquetas o prototipos.
- Compatibilidad con `text-embeddings-inference` y con endpoints (tag `endpoints_compatible`).
- Extraccion de caracteristicas (`feature-extraction`) y pipeline `sentence-similarity`.
- No es un modelo generativo: no produce texto, codigo ni razonamiento multi-paso.
- No hay soporte documentado de tool calling, agentes, vision, audio ni modo de pensamiento.
- Capacidad multilingue presumible por herencia del modelo base, pero no declarada ni evaluada.

## Casos de uso

- Clasificacion automatica de ficheros en carpetas: el modelo compara el nombre o la ruta de un fichero con descripciones de directorios y asigna la carpeta mas cercana; encaja con el proposito inferido del nombre `file2folder` y con los pares del dataset.
- Organizacion de repositorios: dado un listado de rutas, se generan embeddings y se agrupan por similitud coseno para proponer o renombrar directorios, siempre que las rutas quepan en 64 tokens.
- Busqueda semantica de codigo por nombre de simbolo o modulo: util en un catalogo interno de proyectos, ya que las consultas cortas estan dentro de la ventana y el modelo es ligero en CPU o GPU pequena.
- Deduplicacion de nombres de ficheros o vistas: detectar entradas equivalentes o casi equivalentes mediante umbral de similitud coseno.
- Etiquetado y enrutado de tareas o incidencias con descripciones breves: se comparan las etiquetas contra un conjunto de categorias predefinidas y se elige la mas proxima.
- Clusterizacion de inventarios de proyectos o componentes: agrupar modulos con vocabulario similar para informes de arquitectura o migraciones.
- Filtrado previo en pipelines de recuperacion: actuar como etapa rapida de primera recuperacion antes de un reordenador mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye un ejemplo cualitativo de similitud coseno entre tres cadenas ("qsort", "ads lab", "flutter"), sin metricas de evaluacion ni comparaciones.

## Requisitos de hardware

- VRAM/Tamano: con 117,6 millones de parametros, los pesos en FP32 ocupan aproximadamente 470 MB y en FP16 unos 235 MB; el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria libre, incluidas GTX 1650, RTX 3050, RTX 4090, A10, L4, A100 y H100; la GPU no es necesaria.
- Ejecucion en consumer GPU: si, el modelo cabe comodamente en cualquier GPU de consumo y tambien en CPU para lotes pequenos.
- Despliegue: `sentence-transformers` en Python, `text-embeddings-inference` (etiqueta `endpoints_compatible`), Hugging Face Endpoints; llama.cpp/Ollama no estan documentados para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y ventana de 64 tokens se espera coste de inferencia bajo, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Estado |
|---|---|---|---|---|---|
| balzhanbd/minilm-file2folder | 117.653.760 | 64 tokens | 384 | No disponible | Ajuste fino privado con 0 descargas |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | Arquitectura MiniLM-L12 multilingue (modelo base) | Ventana de su configuracion original, no indicada en la ficha | 384 | No especificada en la informacion disponible | Modelo base oficial y ampliamente distribuido |
| Otros modelos MiniLM de embeddings de 384 dimensiones | Rango similar en la familia MiniLM | No disponible | 384 | No disponible | No se dispone de datos comparativos en esta busqueda |

La unica comparacion documentada es con el modelo base del que deriva; no hay benchmarks propios que permitan afirmar mejora o deterioro frente a el.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no declarados: aunque el modelo base es multilingue, el ajuste con ejemplos en ingles (y alguna cadena como "alua") puede degradar el rendimiento en otros idiomas.
- Ventana maxima de 64 tokens: no sirve para parrafos, documentacion extensa ni rutas largas; truncara la entrada.
- Dataset de entrenamiento pequeno (3.608 pares) y con vocabulario muy especifico de proyectos (Flutter, laboratorios, simulacion): riesgo de sobreajuste y de mal rendimiento fuera de ese dominio.
- Riesgo de alucinacion semantica: al ser un modelo de similitud, puede producir puntuaciones altas entre cadenas no relacionadas; conviene calibrar umbrales con datos propios.
- No es un modelo generativo ni un LLM; no se le deben pedir respuestas, razonamiento ni generacion de codigo.
- Sesgos conocidos: no documentados; el modelo base multilingue puede arrastrar sesgos de su corpus de entrenamiento.
- Sin descargas ni validaciones de la comunidad en el momento de redactar la ficha, lo que reduce las garantias de calidad en produccion.
- Solo modalidad texto; no hay soporte de imagen, audio ni entrada multimodal.
- La arquitectura combina el modulo Transformer y el pooling; quien la integre fuera de `sentence-transformers` debe reproducir el pooling por media para obtener los resultados esperados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balzhanbd/minilm-file2folder
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Documentacion de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Modelos con la libreria sentence-transformers: https://huggingface.co/models?library=sentence-transformers
- Documentacion de `MultipleNegativesRankingLoss`: https://sbert.net/docs/package_reference/sentence_transformer/losses.html#multiplenegativesrankingloss
- Referencias citadas en los tags: arXiv 1908.10084 y arXiv 1807.03748
