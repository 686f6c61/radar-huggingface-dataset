# lxxyyds/Arch_NLS_type

## Resumen

Arch es un conjunto de checkpoints y datos publicados por el autor lxxyyds para la deteccion computacional de segmentos proteicos de tipo senal de localizacion nuclear (NLS) en arqueas. El repositorio no contiene un modelo de lenguaje generativo, sino dos redes neuronales preentrenadas (un checkpoint de Deep Attention Network denominado NLS_loc_modeltes y una red de recomendacion de segmentos candidatos denominada RENOZDM10) junto con una mascara de seleccion Basic Attention Unit (BAU). Estas redes se apoyan en embeddings de residuos extraidos con ESM-1b y forman parte del pipeline bioinformatico del proyecto Arch.

La relevancia del trabajo reside en que NLSExplorer, el sistema del que derivan estos checkpoints, fue entrenado exclusivamente con datos eucariotas, y aqui se aplica sin reentrenamiento ni ajuste fino a proteinas de arqueas de los grupos Ocean y Asgard. El objetivo es generar candidatos de segmentos NLS-type y puntuarlos mediante probabilidades de recomendacion (P) y tasas de consenso de atencion (ACR), que despues deben validarse experimentalmente.

El repositorio ocupa 3,4 GB e incluye tanto los pesos como los conjuntos de datos de proteinas y las tablas de candidatos. La licencia es restrictiva: solo permite investigacion academica no comercial, docencia y evaluacion academica por instituciones elegibles, y exige una licencia escrita separada para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deep Attention Network (DAN) para perfilado de atencion y red de recomendacion de segmentos candidatos; embeddings de entrada ESM-1b |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de proteinas, no de lenguaje natural) |
| Licencia | arch-model-weights-academic-research-only (solo investigacion academica no comercial) |
| Formato de pesos | checkpoints propietarios: `checkpoint/NLS_loc_modeltes`, `checkpoint/RENOZDM10`, `checkpoint/per80_select_li.pkl` |

## Arquitectura y entrenamiento

El pipeline combina un extractor de embeddings de proteinas (ESM-1b) con una Deep Attention Network que genera perfiles de atencion sobre los residuos, seguida de una etapa de generacion de segmentos clave (Key Segment Generation, KSG) y una red de recomendacion de segmentos candidatos. La mascara BAU (Basic Attention Unit) se utiliza para la generacion de candidatos basada en atencion. El repositorio incluye el checkpoint DAN preentrenado, el checkpoint de la red de recomendacion y la mascara de seleccion.

Los modelos se aplicaron a proteinas arqueales sin reentrenamiento ni ajuste fino sobre secuencias de arqueas; es decir, se usan los pesos preentrenados con datos eucariotas tal cual. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento original ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de este tipo. El pipeline completo incluye extraccion de embeddings, perfilado de atencion, KSG, recomendacion de candidatos, calculo de ACR y cribado de doble via, seguido de visualizacion y analisis funcional.

## Capacidades

- Prediccion de segmentos proteicos candidatos de tipo NLS en secuencias de arqueas.
- Perfilado de atencion sobre residuos mediante la red DAN.
- Generacion de segmentos clave (KSG) y recomendacion de segmentos candidatos con probabilidad P.
- Calculo de tasas de consenso de atencion (ACR) para el cribado de candidatos.
- Cribado de doble via sobre proteinas de los grupos Ocean y Asgard.
- Procesamiento por lotes de grandes conjuntos de proteinas: 158.704 proteinas de fondo Ocean y 243.415 de fondo Asgard.
- Generacion de 18.507 candidatos NLS en Ocean y 48.415 en Asgard.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo especializado en bioinformatica.

## Casos de uso

- Anotacion funcional de proteomas arqueales: aplicar el pipeline a un FASTA de proteinas de arqueas para obtener segmentos candidatos NLS-type con coordenadas y puntuaciones, como base para estudios de trafico nuclear.
- Priorizacion experimental: usar las probabilidades P y las ACR para seleccionar un subconjunto reducido de candidatos antes de ensayos de localizacion nuclear o de union a importinas, reduciendo el coste experimental.
- Estudios evolutivos comparados: comparar los candidatos detectados en proteinas Ocean y Asgard para explorar posibles origenes evolutivos de senales NLS en arqueas.
- Cribado de proteinas de interes biotecnologico: analizar proteinas recombinantes de arqueas para identificar posibles senales de localizacion antes de disenar experimentos de expresion heterologa.
- Reproduccion de analisis publicados: ejecutar el pipeline con los checkpoints y datos del repositorio para replicar los resultados del estudio Arch y servir de linea base en trabajos posteriores.
- Analisis de fondo a gran escala: procesar los conjuntos de fondo Ocean y Asgard para estimar la prevalencia de segmentos NLS-type y construir distribuciones de referencia de P y ACR.
- Docencia en bioinformatica estructural y de proteinas: usar los checkpoints y datos como material practico para ilustrar pipelines de atencion sobre secuencias, siempre dentro del marco de la licencia academica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, AUC ni comparaciones cuantitativas con otros metodos de prediccion de NLS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,4 GB, pero no se detalla el reparto entre pesos y datos ni el consumo de memoria del pipeline.
- GPU recomendadas: no disponible. El pipeline depende de ESM-1b y de dos redes de atencion, por lo que se recomienda una GPU con memoria suficiente para el extractor de embeddings, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible. No se indica si el pipeline cabe en tarjetas como RTX 4090 o RTX 3090.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza mediante el codigo del repositorio GitHub de Arch, con configuracion de rutas a los checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arch (NLSExplorer) | DAN + red de recomendacion para NLS-type en arqueas | no disponible | no disponible | Solo investigacion academica | Hugging Face y GitHub |
| NLSExplorer original | Predictor de NLS en eucariotas | no disponible | no disponible | no disponible | no disponible en la informacion |
| ESM-1b | Modelo de embeddings de proteinas | 650 M (referencia publica) | no aplica | no disponible en la informacion | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especificas de prediccion de NLS en arqueas no esta disponible en la informacion proporcionada. ESM-1b se incluye solo como componente del pipeline, no como modelo equivalente.

## Limitaciones y advertencias

- NLSExplorer fue entrenado con datos eucariotas; las puntuaciones no son probabilidades calibradas experimentalmente de funcion NLS en proteinas arqueales.
- Todo segmento predicho debe tratarse como candidato y requiere validacion experimental; la localizacion nuclear o la union a importinas en un ensayo eucariota no demuestra la funcion nativa en arqueas ni su ascendencia evolutiva.
- La licencia de los pesos y de la mascara BAU solo permite inferencia, evaluacion, modificacion, ajuste fino y redistribucion para investigacion academica no comercial, docencia y evaluacion academica por instituciones elegibles; el uso comercial exige una licencia escrita separada.
- La licencia del modelo no cubre los datasets, las secuencias de proteinas, el codigo fuente ni materiales de terceros; estos se rigen por los terminos de sus fuentes originales.
- No se concede una licencia separada para los resultados de prediccion originales.
- No hay informacion sobre sesgos, tasas de alucinacion ni limitaciones de contexto o idioma, ya que no es un modelo de lenguaje.
- El repositorio no incluye documentacion sobre cuantizacion, latencia ni requisitos de hardware, lo que dificulta planificar su despliegue en produccion.
- El modelo no ha sido reentrenado ni ajustado con secuencias arqueales, por lo que su rendimiento en ese dominio no esta caracterizado en la informacion disponible.
- Las coordenadas de segmento son 0-based e inclusivas: `[start, end]` corresponde a `sequence[start:end+1]` en Python, un detalle critico para evitar errores de interpretacion.

## Enlaces

- Hugging Face: https://huggingface.co/lxxyyds/Arch_NLS_type
- Repositorio GitHub de Arch: https://github.com/lxxhahah/Arch
- Instrucciones de ejecucion: https://github.com/lxxhahah/Arch
- Licencia del codigo fuente: https://github.com/lxxhahah/Arch/blob/main/LICENSE.txt
- Issue tracker para consultas tecnicas y de licencia: https://github.com/lxxhahah/Arch/issues
- Licencia de pesos (archivo LICENSE del repositorio de Hugging Face): https://huggingface.co/lxxyyds/Arch_NLS_type/blob/main/LICENSE
