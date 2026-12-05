# flintglass/PrismEmbed-0.6B-v2-GGUF

## Resumen

PrismEmbed-0.6B-v2-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings densos flintglass/PrismEmbed-0.6B-v2, publicado por el usuario flintglass bajo licencia Apache 2.0. Se trata de un modelo de extracción de características (feature extraction) orientado a la generación de vectores de embedding para tareas de recuperación de información, búsqueda semántica y RAG, con un tamaño total de 595.776.512 parámetros (aproximadamente 0,6B) y un contexto declarado de 32K tokens por el autor.

Su propuesta de valor es la combinación de tres factores poco habituales en modelos de embeddings de este tamaño: soporte de Matryoshka (embeddings truncables de dimensión variable), una ventana de contexto de 32K tokens y una política de entrenamiento declarada como "Zero MS MARCO", es decir, sin usar el corpus MS MARCO en el entrenamiento, lo que el autor presenta como una ventaja para uso comercial sin riesgo de contaminación de datos. El autor reporta un rendimiento del 99,12% de Top-1 (793/800) en su benchmark propio PrismRetrieve-Hard, un 51,71% en BEIR-5 y un 61,60% de NDCG@10 en All-7.

La relevancia de esta ficha concreta reside en el formato: al estar disponible en GGUF con cuantizaciones Q8_0 (~610 MB), Q4_K_M (~379 MB) y F16 (~1,2 GB), el modelo puede ejecutarse en CPU y en hardware de gama baja mediante llama.cpp u Ollama, lo que lo sitúa en el segmento de embeddings para edge computing, navegador y portátil. El repositorio ocupa 2,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings densos (familia no detallada en la model card); pooling "last" verificado con llama-embedding |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (declarado por el autor); ejemplo de despliegue con --ctx-size 8192 |
| Tipos de cuantizacion | Q8_0 (~610 MB), Q4_K_M (~379 MB), F16 (~1,2 GB) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio derivado); el modelo base se distribuye en safetensors |
| Dimension de embedding | no disponible (soporta truncado Matryoshka, dimensiones no especificadas) |
| Modelo base | flintglass/PrismEmbed-0.6B-v2 |
| Tamano del repositorio | 2,2 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de identificarlo como un modelo de embeddings con soporte Matryoshka y pooling de tipo "last". El dato verificable es el recuento de parametros (595.776.512) y la existencia de un modelo base del que esta version es una cuantizacion GGUF "verificada", es decir, validada por el autor con la herramienta llama-embedding usando pooling last. No se especifican el numero de capas, la dimension oculta ni la dimension nativa del vector de embedding.

En cuanto al entrenamiento, el autor declara una caracteristica diferencial: el modelo se ha entrenado sin el corpus MS MARCO ("Zero MS MARCO"), lo que presenta como una garantia de seguridad comercial. No se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o contrastive learning estandar para embeddings. Tampoco se detalla la innovacion tecnica mas alla del soporte Matryoshka (permitir truncar el vector de embedding a dimensiones menores con perdida controlada) y la ventana de contexto de 32K.

## Capacidades

- Generacion de embeddings densos para texto, orientados a recuperacion (retrieval) y similitud semantica.
- Soporte Matryoshka: permite truncar la dimension del embedding para reducir coste de almacenamiento y latencia en busqueda vectorial.
- Contexto largo de 32K tokens, adecuado para documentos extensos o pasajes multiples en una sola pasada.
- Multilingue segun la model card, aunque el unico idioma explicitamente listado es el ingles; el resto de idiomas no se detalla.
- Integracion con llama.cpp y Ollama mediante el formato GGUF, incluyendo servidor de embeddings (`llama-server --embeddings`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito; es un modelo puramente de extraccion de caracteristicas.

## Casos de uso

- RAG en portatil o navegador: con la cuantizacion Q4_K_M (~379 MB), el modelo puede indexar y consultar documentos locales sin GPU dedicada, usando llama.cpp u Ollama como backend de embeddings.
- Busqueda semantica en aplicaciones edge: desplegado con `llama-server --embeddings --pooling last`, sirve como microservicio de embeddings en dispositivos con poca memoria, manteniendo el contexto de 32K para pasajes largos.
- Indexacion de documentacion tecnica multilingue: el soporte multilingue declarado permite construir un indice unico para corpus en varios idiomas, con truncado Matryoshka para ajustar el coste de almacenamiento del indice vectorial.
- Deduplicacion y clustering de textos: los embeddings permiten agrupar documentos similares o detectar duplicados en pipelines de limpieza de datos, con la ventaja de que el modelo cabe en memoria de un portatil.
- Filtrado previo en sistemas de recomendacion de contenido: generar embeddings de articulos o productos y calcular similitud coseno para recuperar candidatos antes de un re-ranking mas costoso.
- Prototipado rapido de sistemas de recuperacion: al ser Apache 2.0 y ejecutable en CPU, permite validar pipelines de RAG o busqueda semantica sin infraestructura GPU, antes de migrar a un modelo mayor si es necesario.
- Cumplimiento de restricciones de datos: el entrenamiento declarado sin MS MARCO y la licencia Apache 2.0 facilitan su adopcion en entornos corporativos que exigen trazabilidad del origen de los datos de entrenamiento.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | PrismEmbed-0.6B-v2 | Comparativa declarada |
|---|---|---|
| PrismRetrieve-Hard (OOD) Top-1 | 99,12% (793/800) | +21,87 pts sobre v1; +29,12 pts sobre Base |
| BEIR-5 | 51,71% | +0,66 pts sobre v1 |
| All-7 NDCG@10 | 61,60% | no disponible frente a v1 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que ademas no aplican a un modelo de embeddings. Tampoco se aportan cifras de MTEB completos ni comparaciones con modelos de embeddings de referencia del sector.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 610 MB con Q8_0, 379 MB con Q4_K_M y 1,2 GB con F16, mas el espacio de trabajo del contexto (a 8K tokens el consumo adicional es moderado; a 32K puede crecer de forma significativa).
- GPU recomendadas: no se especifican; al ser un modelo de 0,6B, cualquier GPU consumer moderna (RTX 3060 en adelante) es sobrada, y muchas configuraciones funcionan en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 2 GB o mas de VRAM, e incluso en CPU y dispositivos moviles con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-embedding`), Ollama, y cualquier runtime compatible con GGUF; el autor verifica con `llama-embedding --pooling last`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (embeddings de ~0,6B en GGUF). La model card solo compara con versiones anteriores del propio modelo (v1 y Base), sin cifras de parametros ni contexto de esas versiones.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| PrismEmbed-0.6B-v2-GGUF | 595.776.512 | 32K (declarado) | Apache 2.0 | GGUF | 99,12% PrismRetrieve-Hard Top-1; 51,71% BEIR-5 |
| PrismEmbed-0.6B-v2 (base) | no disponible | no disponible | Apache 2.0 | safetensors | referencia de la comparativa del autor |
| Alternativas de embeddings ~0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks reportados (PrismRetrieve-Hard, BEIR-5, All-7) proceden del propio autor y no han sido verificados de forma independiente; PrismRetrieve-Hard es un benchmark propietario, lo que limita la comparabilidad.
- El unico idioma explicitamente listado es el ingles; el soporte multilingue se declara pero sin detalle de idiomas ni evaluacion, por lo que su rendimiento fuera del ingles es incierto.
- Al ser un modelo de embeddings, no genera texto ni razona: no debe usarse para tareas generativas, tool calling o agentes.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de recuperaciones irrelevantes si el dominio de uso esta alejado de los datos de entrenamiento, cuyo contenido no se detalla.
- No se especifican sesgos conocidos ni evaluaciones de sesgo; el corpus de entrenamiento no esta documentado mas alla de la exclusion de MS MARCO.
- La ventana de 32K es una declaracion del autor; el ejemplo de despliegue usa 8K, y no se aportan curvas de degradacion del rendimiento con la longitud del contexto.
- La dimension nativa del embedding y el comportamiento del truncado Matryoshka no estan documentados, lo que impide planificar el coste del indice vectorial con precision.
- El repositorio no registra descargas ni likes, y la fecha de creacion indicada (2026-12-05) es posterior a la fecha habitual de consulta, lo que conviene tener en cuenta al evaluar su madurez y adopcion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la model card del modelo base por si hubiera condiciones adicionales no reflejadas en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismEmbed-0.6B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismEmbed-0.6B-v2
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
