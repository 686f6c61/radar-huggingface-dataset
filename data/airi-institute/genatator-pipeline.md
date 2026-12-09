# AIRI-Institute/genatator-pipeline

## Resumen

GENATATOR-PIPELINE es un pipeline de Hugging Face desarrollado por AIRI-Institute (Artificial Intelligence Research Institute) para la anotacion ab initio de genes a partir de ADN genomico. A diferencia de un modelo individual, se trata de un pipeline compuesto que orquesta varias etapas: descubrimiento de intervalos candidatos de transcrito, clasificacion del tipo de transcrito, prediccion de estructura de exones y CDS, filtrado y generacion final de un fichero GFF3. Todo ello se expone a traves de una unica llamada a `transformers.pipeline`, lo que simplifica enormemente su integracion en flujos bioinformaticos existentes.

El pipeline combina modelos de lenguaje de ADN especializados (con nombres como `moderngena-base-multispecies` y `caduceus-ps-multispecies`), cada uno entrenado para una etapa concreta de la anotacion. La inferencia esta disenada exclusivamente para GPU CUDA en precision float32, con soporte para multiples GPUs en un nodo e incluso multiples nodos mediante Slurm. El procesamiento previo, la reconstruccion, el filtrado y la generacion del GFF se ejecutan en CPU.

Su relevancia actual radica en que automatiza una tarea tradicionalmente costosa y manual en genomica: la anotacion de genes sin evidencia previa (ab initio). Al empaquetar todo el flujo en un pipeline reutilizable con reanudacion de checkpoints, limites de RAM configurables y escalado multi-GPU, reduce la barrera de entrada para laboratorios que trabajan con genomas completos de especies no modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de multiples modelos de lenguaje de ADN (ModernaGena, Caduceus) orquestados por etapas |
| Parametros totales | no disponible (depende de cada modelo de etapa) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | edge: 1024; region: 8192; transcript_type: 250000; segmentation: 250000 |
| Tipos de cuantizacion | solo float32 (no soporta menor precision) |
| Idiomas soportados | no disponible (dominio biologico, no linguístico) |
| Licencia | no disponible |
| Formato de pesos | no disponible (carga via transformers con `trust_remote_code`) |

## Arquitectura y entrenamiento

GENATATOR-PIPELINE no es un unico modelo sino un pipeline que encadena cuatro modelos de etapa, cada uno con su propio contexto y funcion. El modelo de bordes (edge) opera con contexto de 1024 tokens y detecta limites de intervalos candidatos; el modelo de regiones usa 8192 tokens para refinar dichos intervalos. Los modelos de tipo de transcrito y de segmentacion emplean contextos de hasta 250.000 tokens, lo que permite procesar regiones genomicas extensas en una sola pasada. Los modelos subyacentes pertenecen a las familias ModernaGena (para deteccion de bordes y regiones) y Caduceus (para clasificacion y segmentacion), ambas arquitecturas de lenguaje de ADN.

El pipeline incluye mecanismos de procesamiento por etapas con workers GPU que procesan asignaciones cromosoma-etapa, mientras los propietarios de CPU gestionan el flujo de anotacion por cromosoma. Dispone de reanudacion por defecto (`resume=True`) con checkpoints, limites de RAM y disco configurables, y soporte de complemento inverso para el descubrimiento de genes, clasificacion y segmentacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la orquestacion de modelos de contexto largo con un pipeline de `transformers` que produce directamente un GFF3.

## Capacidades

- Anotacion ab initio de genes a partir de ficheros FASTA genomicos, sin necesidad de evidencia experimental previa.
- Descubrimiento de intervalos candidatos de transcrito.
- Clasificacion del tipo de transcrito.
- Prediccion de estructura de exones y CDS.
- Filtrado de empalmes (splice filter), deduplicacion y filtrado intronico.
- Generacion de fichero GFF3 como salida final.
- Ejecucion multi-GPU en un nodo y multi-nodo via Slurm.
- Reanudacion de trabajos interrumpidos mediante checkpoints.
- Uso de complemento inverso en las etapas de descubrimiento, clasificacion y segmentacion.
- No soporta tool calling ni capacidades de agente; es un pipeline de dominio especifico.

## Casos de uso

- Anotacion de genomas de especies no modelo: el pipeline procesa un FASTA completo y genera un GFF3 con transcritos, exones y CDS, adecuado para genomas recien secuenciados sin anotacion previa.
- Genomica comparativa a gran escala: al soportar multiples nodos Slurm, permite anotar lotes de genomas en paralelo, facilitando estudios evolutivos entre especies.
- Curacion de anotaciones existentes: el filtrado de empalmes y la deduplicacion permiten contrastar o complementar anotaciones previas con predicciones ab initio.
- Investigacion en biologia computacional: los checkpoints reanudables y los limites de RAM configurables lo hacen viable en clusters compartidos con recursos acotados.
- Formacion y docencia en bioinformatica: la API de una sola llamada a `transformers.pipeline` simplifica la demostracion de flujos de anotacion genomica.
- Integracion en pipelines de produccion bioinformatica: la salida GFF3 estandar se puede encadenar con herramientas de analisis diferencial, visualizacion genomica o bases de datos de anotacion.
- Procesamiento de genomas grandes con contexto largo: los modelos de 250.000 tokens permiten manejar regiones extensas sin fragmentacion excesiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU CUDA obligatoria; no se soporta ejecucion en CPU de los modelos de etapa.
- Precision float32 exclusivamente; no se soportan modos de menor precision.
- VRAM estimada: no disponible (depende de los modelos de etapa y de los contextos usados).
- GPU recomendadas: no disponible; se requiere al menos una GPU CUDA con memoria suficiente para float32 y contextos de hasta 250.000 tokens.
- Cabida en GPU de consumo: no disponible; el uso de float32 y contextos largos sugiere requisitos elevados.
- Despliegue: `transformers.pipeline` con `trust_remote_code=True`; soporte multi-GPU en un nodo y multi-nodo via Slurm.
- RAM de CPU: configurable mediante `cpu_ram_limit_gib_per_node` (por ejemplo, 100 GiB en el ejemplo de la model card); deteccion automatica si se omite.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GENATATOR-PIPELINE | Pipeline de anotacion genomica | hasta 250.000 tokens por etapa | no disponible | Hugging Face |
| Modelos de lenguaje de ADN genericos (p. ej. DNABERT, Nucleotide Transformer) | Modelos de representacion | variable | variable | Hugging Face |
| Herramientas de anotacion ab initio clasicas (p. ej. Augustus, GeneMark) | Algoritmos HMM | no aplica | variable | Ampliamente disponibles |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta GPU CUDA; no hay ejecucion en CPU de los modelos de etapa.
- Solo precision float32; no se admite cuantizacion ni menor precision, lo que incrementa los requisitos de memoria.
- Licencia no disponible: es imprescindible verificar las condiciones antes de un uso comercial.
- Idiomas no aplicables; el dominio es exclusivamente genomico.
- No se dispone de informacion sobre sesgos, tasas de alucinacion o limitaciones de contexto mas alla de las longitudes indicadas.
- La calidad de la anotacion depende de los modelos de etapa y de la especie; no se han publicado metricas de evaluacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor.
- El pipeline crea procesos hijos (spawn) para los workers GPU; es necesario usar el guard `if __name__ == "__main__":` en scripts.

## Enlaces

- Hugging Face: https://huggingface.co/AIRI-Institute/genatator-pipeline
- Modelo de etapa edge: https://huggingface.co/AIRI-Institute/genatator-moderngena-base-multispecies-edge-model
- Modelo de etapa region: https://huggingface.co/AIRI-Institute/genatator-moderngena-base-multispecies-region-model
- Modelo de etapa transcript type: https://huggingface.co/AIRI-Institute/genatator-caduceus-ps-multispecies-transcript-type
- Modelo de etapa segmentation: https://huggingface.co/AIRI-Institute/genatator-caduceus-ps-multispecies-segmentation
