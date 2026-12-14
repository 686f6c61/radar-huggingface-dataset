# nankai-bioinformatics/nankai-generank-classifier-v1

## Resumen

nankai-generank-classifier-v1 es un clasificador de tipo celular de 16 clases obtenido mediante ajuste fino completo (full fine-tuning) del modelo preentrenado Geneformer V1-10M, desarrollado por el grupo nankai-bioinformatics. Geneformer es un transformer tipo BERT especializado en datos de expresion genica de celula unica, y este derivado concreto reutiliza la arquitectura BertForSequenceClassification de la libreria transformers. El modelo resuelve una tarea muy acotada: asignar una de 16 etiquetas de tipo celular a perfiles transcriptomicos de celula unica procedentes de un unico conjunto de datos de hemangioma humano (GSE188515).

El modelo tiene 10.266.896 parametros totales y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia es limitada fuera del contexto de investigacion bioinformatica: se trata de un artefacto de clasificacion especifico de dominio, entrenado sobre 10.784 celulas y sin particion de validacion, por lo que no debe interpretarse como un modelo de proposito general ni como un sustituto de Geneformer preentrenado para otras tareas de expresion genica.

La ficha se limita a los datos publicados en la model card y en los metadatos del Hub; cualquier especificacion no documentada por el autor se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (Geneformer V1-10M) con cabeza de clasificacion de secuencias |
| Parametros totales | 10.266.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la entrada son identificadores Ensembl de genes humanos, no texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Geneformer V1-10M, un transformer tipo BERT adaptado a secuencias de expresion genica de celula unica ordenadas por ranking de expresion, con un vocabulario de identificadores Ensembl humanos. Sobre ese backbone se anade una cabeza de clasificacion (BertForSequenceClassification) con 16 clases de salida. El modelo parte de los pesos preentrenados de ctheodoris/Geneformer y se ajusta de forma completa (todos los parametros) durante 10 epocas con los valores por defecto oficiales de Geneformer.

Los datos de entrenamiento son 10.784 celulas del conjunto GSE188515 (hemangioma humano) con 16 clases, publicadas como dataset nankai-bioinformatics/nankai-generank-classifier-v1-train. Segun la model card, el ajuste se realizo sobre todas las celulas sin particion de entrenamiento/validacion (no held-out split), lo que implica que no existen metricas de generalizacion reportadas. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador supervisado de dominio. Tampoco se detallan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Clasificacion de tipo celular en 16 clases a partir de perfiles de expresion genica de celula unica tokenizados con el tokenizador de Geneformer V1 (identificadores Ensembl humanos).
- Ajuste fino completo sobre el backbone Geneformer, lo que permite reutilizar la representacion preentrenada de secuencias genicas.
- Integracion directa con la API de transformers mediante BertForSequenceClassification.from_pretrained.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo exclusivamente discriminativo de clasificacion.
- No documenta soporte de tool calling, function calling ni comportamiento agentico.
- No documenta capacidades multilingues; la entrada no es texto natural.
- No documenta modo thinking, vision ni audio.

## Casos de uso

- Anotacion de tipos celulares en experimentos de hemangioma: dado un perfil transcriptomico de celula unica procesado con el tokenizador de Geneformer V1, el modelo devuelve una de las 16 etiquetas definidas en id_class_dict.json, util para preanotar clusters antes de la revision manual.
- Triaje en pipelines de scRNA-seq: integrado como paso de clasificacion rapida tras el control de calidad y la tokenizacion, permite separar poblaciones celulares de forma automatica en estudios del mismo tejido y plataforma.
- Reproduccion de experimentos: al estar entrenado con los valores por defecto de Geneformer y sobre un dataset publico identificado (GSE188515), sirve como referencia reproducible para comparar variantes de ajuste fino.
- Prototipado de clasificadores de dominio: sirve de plantilla para equipos que quieran partir de Geneformer V1-10M y reentrenar con su propio conjunto etiquetado de tipos celulares.
- Analisis exploratorio de datos publicos: aplicable a conjuntos de celula unica de hemangioma humano para obtener una primera capa de etiquetado coherente con el corpus de entrenamiento.
- Docencia y formacion en bioinformatica: ejemplo compacto (10,3 M de parametros) de ajuste fino de un modelo genomico con la libreria transformers, adecuado para practicas sobre clasificacion supervisada en datos de expresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta exactitud, F1 ni ninguna otra metrica, y ademas el entrenamiento se realizo sin particion de validacion, por lo que no existen cifras de generalizacion que citar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (10,3 M de parametros, aproximadamente 41 MB de pesos) y del orden de decenas de MB en fp16; el cuello de botella real es la tokenizacion y el preprocesado de datos de celula unica, no el modelo.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada con suficiente memoria del sistema son suficientes para inferencia por lotes.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1660, RTX 3060 y superiores, y tambien en CPU para volumenes moderados.
- Opciones de despliegue: transformers (via BertForSequenceClassification), y en general cualquier runtime compatible con safetensors y arquitectura BERT; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, y llama.cpp/Ollama no son adecuados al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto por lote en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nankai-generank-classifier-v1 | 10.266.896 | no disponible | Clasificacion de 16 tipos celulares (hemangioma) | Apache 2.0 | Hugging Face |
| ctheodoris/Geneformer (V1-10M) | ~10 M (modelo base) | no disponible | Representaciones de expresion genica; ajuste a multiples tareas | no disponible en esta ficha | Hugging Face |
| ctheodoris/Geneformer (V2, si disponible) | no disponible | no disponible | Expresion genica a mayor escala | no disponible en esta ficha | Hugging Face |

La comparacion con alternativas de la misma categoria (otros clasificadores de tipo celular basados en Geneformer o en scGPT) no puede completarse con datos verificados en la informacion proporcionada: no se dispone de parametros, contexto ni metricas de esos modelos. Se indica, por tanto, que la comparativa cuantitativa esta no disponible.

## Limitaciones y advertencias

- Entrenado sin particion de validacion (todas las celulas usadas en entrenamiento), por lo que no hay evidencia publicada de capacidad de generalizacion y el riesgo de sobreajuste al conjunto GSE188515 es alto.
- Dominio muy restringido: 16 clases de un unico tejido (hemangioma humano); no es un clasificador general de tipos celulares.
- Requiere tokenizacion exacta con el tokenizador de Geneformer V1 (identificadores Ensembl humanos); entradas con otro vocabulario o de otras especies produciran resultados invalidos.
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento multi-paso; usarlo fuera de la tarea de clasificacion no es posible.
- Sesgos conocidos: no documentados por el autor; al derivar de un corpus limitado, puede heredar sesgos de composicion celular y de plataforma del dataset original.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de asignaciones erroneas con alta confianza en celulas fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de metricas y de validacion desaconseja su uso en produccion clinica o diagnostica sin una evaluacion independiente.
- Modelo con 3 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario muy limitados.
- No se documentan idiomas ni contexto maximo, lo que dificulta planificar su integracion en pipelines con requisitos estrictos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nankai-bioinformatics/nankai-generank-classifier-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/nankai-bioinformatics/nankai-generank-classifier-v1-train
- Modelo base Geneformer: https://huggingface.co/ctheodoris/Geneformer
- No se han encontrado en la busqueda web enlaces adicionales relevantes (papers, blogs, repos o demos) especificos de este modelo; los resultados obtenidos corresponden a entidades no relacionadas (Nankai Electric Railway, Nankai University).
