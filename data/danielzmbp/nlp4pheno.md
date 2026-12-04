# danielzmbp/NLP4Pheno

## Resumen

NLP4Pheno es un paquete de ocho modelos de reconocimiento de entidades nombradas (NER) especializados en texto cientifico en ingles sobre microbiologia. Cada uno de los ocho cabezales es un fine-tuning independiente de BioLinkBERT-large, un transformer encoder de tipo BERT adaptado al dominio biomedico, y reconoce un unico tipo de entidad: compuesto, enfermedad, fuente de aislamiento, medio de cultivo, organismo, fenotipo, especie y cepa. Lo desarrolla Daniel Gomez-Perez en el contexto del proyecto NLP4Pheno, publicado en NAR Genomics and Bioinformatics en 2025, y esta pensado para alimentar pipelines de extraccion de informacion sobre fenotipos bacterianos a partir de literatura cientifica.

El modelo no es un generador de texto ni un LLM conversacional: es un clasificador de tokens (token-classification) que etiqueta menciones con esquema BIO (begin, inside, outside). Su relevancia practica esta en la anotacion automatica de corpus de PubMed Central para construir bases de datos de fenotipos y rasgos microbianos, una tarea en la que los modelos generalistas rinden peor por la densidad de terminologia especializada. El paquete se distribuye como un unico repositorio con subcarpetas por cabezal y una revision etiquetada (`network-v2-ner`) para garantizar reproducibilidad.

La arquitectura subyacente es BioLinkBERT-large, un BERT-large (24 capas, 1024 dimensiones ocultas) preentrenado con enlaces de documentos y conocimiento externo. El paquete ocupa 10,6 GB en el repositorio, coherente con ocho copias de los pesos de un modelo large en safetensors. La licencia es Apache-2.0 para los pesos y MIT para el codigo del pipeline, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT-large (BioLinkBERT-large), con cabezal de clasificacion de tokens por entidad |
| Parametros totales | Aproximadamente 340 M por cabezal (BioLinkBERT-large); ocho cabezales independientes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de BERT; no confirmado explicitamente en la informacion disponible) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (pesos); MIT (codigo del pipeline) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Cada cabezal es un BioLinkBERT-large fine-tuneado para token classification con etiquetas BIO. BioLinkBERT es una variante de BERT que incorpora en el preentrenamiento enlaces entre documentos (document links) y conocimiento externo, lo que mejora el modelado de relaciones entre entidades biomedicas. El fine-tuning se realizo con el pipeline NLP4Pheno sobre particiones de entrenamiento, desarrollo y test derivadas de 4.224 tareas de anotacion revisadas.

El paquete contiene unicamente ficheros de inferencia, metricas agregadas y documentacion; no incluye los artefactos de entrenamiento. El fichero `manifest.json` identifica el commit de entrenamiento, los digests de las fuentes y las sumas de verificacion de los ocho cabezales. Los modelos pasaron una comprobacion offline de carga y forward pass con Transformers 4.55.0. No se documentan en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO (no aplicable a un encoder de clasificacion).

## Capacidades

- Reconocimiento de menciones de ocho tipos de entidad en texto cientifico en ingles: compuesto, enfermedad, fuente de aislamiento, medio de cultivo, organismo, fenotipo, especie y cepa.
- Etiquetado a nivel de token con esquema BIO, con un cabezal independiente por tipo de entidad.
- Extraccion de informacion sobre fenotipos microbianos a partir de literatura (PubMed Central).
- Integracion en pipelines de anotacion automatica y construccion de corpus etiquetados.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Anotacion automatica de corpus microbiologicos: procesar articulos de PubMed Central y extraer menciones de cepas, especies y medios de cultivo para construir bases de datos estructuradas; el cabezal de cepa alcanza F1 de 0,848 en el conjunto de test, lo que lo hace adecuado para esta tarea.
- Curacion de bases de datos de fenotipos bacterianos: usar el cabezal de fenotipo (F1 0,471) como primer filtro de candidatos que luego revisa un experto, reduciendo el volumen de lectura manual.
- Extraccion de condiciones experimentales: identificar medios de cultivo y fuentes de aislamiento en secciones de metodos para poblar metadatos de experimentos reproducibles.
- Enriquecimiento de ontologias y grafos de conocimiento: enlazar menciones de organismos y enfermedades con vocabularios controlados mediante el ensamblado de spans del pipeline de inferencia.
- Preanotacion para anotadores humanos: generar etiquetas iniciales en herramientas de anotacion colaborativa, con el cabezal de cepa como el mas fiable y el de fenotipo como el que mas revision requiere.
- Monitorizacion de literatura: ejecutar los ocho cabezales sobre nuevas publicaciones para detectar articulos relevantes sobre fenotipos de interes en un dominio concreto.
- Investigacion en NLP biomedico: usar el paquete como baseline reproducible (revision etiquetada `network-v2-ner`) para comparar tecnicas de NER en dominio cientifico.

## Benchmarks y rendimiento

Resultados de F1 en los conjuntos de test especificos de cada cabezal (test congelados del proyecto, no muestras aleatorias de PubMed Central):

| Cabezal | Entidad | F1 en test |
|---|---|---:|
| `ner/strain` | Cepa | 0,848 |
| `ner/compound` | Compuesto | 0,765 |
| `ner/disease` | Enfermedad | 0,750 |
| `ner/species` | Especie | 0,704 |
| `ner/organism` | Organismo | 0,636 |
| `ner/medium` | Medio de cultivo | 0,577 |
| `ner/isolate` | Fuente de aislamiento | 0,532 |
| `ner/phenotype` | Fenotipo | 0,471 |

La model card indica que la precision, el recall y el F1 exactos estan en `metrics/aggregated_eval.tsv` del repositorio. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,4 GB por cabezal en FP32 (340 M parametros), alrededor de 0,7 GB en FP16. Cargar los ocho cabezales simultaneamente requiere del orden de 5,5-11 GB segun precision.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM por cabezal; una RTX 3060 o superior es suficiente. Para procesar lotes grandes o los ocho cabezales en paralelo, una RTX 4090, A100 o H100 ofrecen margen amplio.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para volumentes moderados.
- Opciones de despliegue: transformers con PyTorch (documentado y verificado con Transformers 4.55.0); el pipeline de inferencia del proyecto usa Snakemake (`ner_pred.smk`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLP4Pheno (este) | Aprox. 340 M por cabezal | 512 tokens | NER de 8 entidades microbiologicas | Apache-2.0 | Hugging Face, revision `network-v2-ner` |
| BioLinkBERT-large (base) | Aprox. 340 M | 512 tokens | Modelo base biomedico, sin cabezal NER | No disponible en la informacion | Hugging Face (`michiyasunaga/BioLinkBERT-large`) |
| BioBERT / PubMedBERT | Aprox. 110-340 M | 512 tokens | Modelo base biomedico | No disponible en la informacion | Hugging Face |

La comparacion con alternativas especificas de NER microbiologico no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo marca menciones, no propiedades biologicas verificadas; una etiqueta no implica que la afirmacion del texto sea correcta.
- Una etiqueta de un cabezal no resuelve solapamientos con otros cabezales; el ensamblado de spans y la desambiguacion requieren logica adicional.
- Rendimiento desigual entre cabezales: el de fenotipo (F1 0,471) y el de fuente de aislamiento (0,532) son notablemente mas debiles que el de cepa (0,848); no son adecuados para uso sin revision en produccion.
- Solo ingles; no soporta otros idiomas.
- Ventana de contexto limitada a 512 tokens, lo que obliga a fragmentar articulos largos.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos y negativos en la deteccion de menciones.
- Sesgos conocidos: no documentados en la informacion disponible; el entrenamiento se limita a literatura revisada y anotaciones del proyecto, lo que puede sesgar hacia vocabulario y estilos de PMC.
- Licencia Apache-2.0 para los pesos y MIT para el codigo, lo que permite uso comercial; verificar el fichero `LICENSE` del repositorio.
- El paquete contiene solo ficheros de inferencia; no es posible reproducir el entrenamiento a partir del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danielzmbp/NLP4Pheno
- Modelo base BioLinkBERT-large: https://huggingface.co/michiyasunaga/BioLinkBERT-large
- Repositorio del pipeline NLP4Pheno: https://github.com/danielzmbp/NLP4Pheno
- Pipeline de inferencia (`ner_pred.smk`): https://github.com/danielzmbp/NLP4Pheno/blob/48a51fa906d1314d46e38ada9e21f4a2ecf7ba4f/ner_pred.smk
- Release network v2: https://github.com/danielzmbp/NLP4Pheno/releases/tag/network-v2
- Explorador de la red: https://danielzmbp.github.io/nlp4pheno-network/?version=v2
- Articulo NLP4Pheno: https://doi.org/10.1093/nargab/lqaf174
- BibTeX de cita: https://danielzmbp.github.io/assets/data/nlp4pheno/citation.bib
- Paper de LinkBERT: https://arxiv.org/abs/2203.15827
