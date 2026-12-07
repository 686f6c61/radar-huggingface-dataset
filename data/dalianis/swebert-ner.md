# dalianis/SweBERT-NER

## Resumen

SweBERT-NER es un modelo de reconocimiento de entidades nombradas (NER) para sueco, obtenido mediante fine-tuning del modelo base KB-BERT (`KB/bert-base-swedish-cased`), desarrollado por KBLab en la Biblioteca Nacional de Suecia. Lo publica el usuario dalianis bajo licencia Apache 2.0. Resuelve la tarea de extraccion y clasificacion de entidades en texto sueco, con un esquema de etiquetas ampliado que va mas alla del NER clasico de persona, organizacion y localizacion.

El modelo se entrena sobre el corpus Web News 2012 (Webbnyheter 2012) de Språkbanken Text, anotado manual y semiautomaticamente con mas de 14.550 entidades. El conjunto de etiquetas incluye tipos poco habituales como edad, siglo, fecha parcial, correo electronico, numero de telefono, numero personal, nacionalidad, unidad sanitaria, dia festivo, mes y sitio web, ademas de nombres propios, apellidos, organizaciones y localizaciones.

Es relevante para pipelines de extraccion de informacion en sueco que necesiten granularidad fina en entidades (por ejemplo, distinguir fechas parciales de completas o separar nombre de pila de apellido). La informacion publicada no detalla arquitectura mas alla del modelo base, ni hiperparametros de entrenamiento, ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (heredada de KB-BERT, `bert-base-swedish-cased`) |
| Parametros totales | no disponible (el modelo base es una variante base de BERT; el numero exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base es de tipo BERT base; el valor exacto no se especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (implicito por el corpus y el modelo base; no se declara lista formal de idiomas) |
| Licencia | Apache 2.0 (pesos fine-tuned); el modelo base KB-BERT no tiene licencia explicita segun la model card |
| Formato de pesos | no disponible (no se especifica en la informacion proporcionada) |

## Arquitectura y entrenamiento

El modelo parte de KB-BERT, un encoder transformer de la familia BERT entrenado por KBLab sobre texto sueco. Sobre esa base se realiza un fine-tuning para NER supervisado usando el corpus Web News 2012 de Språkbanken Text (CC BY 4.0), con mas de 14.550 entidades anotadas manual y semiautomaticamente. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la estrategia de anotacion (BIO, BILUO, etc.), los hiperparametros ni si hubo etapas de RLHF o DPO (poco habituales en tareas NER).

Las etiquetas del corpus cubren: Age (244), Century (50), Date_Part (576), Email (8), First_Name (3441), Full_Date (29), Health_Care_Unit (45), Holiday (9), Last_Name (3756), Location (3546, con una etiqueta adicional mal escrita "Locaiton" con 1 ejemplo), Month (127), Nationality (583), Organisation (2010), Personal_Number (5), Phone_Number (4) y Website (116). Destaca el desbalance extremo entre clases: algunas categorias tienen menos de diez ejemplos, lo que condiciona la calidad esperada en esas etiquetas.

## Capacidades

- Reconocimiento de entidades nombradas en texto sueco con esquema ampliado de 17 etiquetas.
- Extraccion de nombres de pila y apellidos por separado (First_Name, Last_Name).
- Deteccion de organizaciones y localizaciones.
- Deteccion de expresiones temporales: edad, siglo, fecha parcial, fecha completa, mes y dia festivo.
- Deteccion de datos de contacto y referencias: correo electronico, numero de telefono, numero personal y sitio web.
- Clasificacion de nacionalidades y unidades sanitarias.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no documentada; el modelo esta orientado a sueco.

## Casos de uso

- Extraccion de entidades en noticias suecas: procesar articulos de prensa y poblar una base de datos con personas, organizaciones, localizaciones y fechas, aprovechando el entrenamiento especifico sobre Web News 2012.
- Anonimizacion y seudonimizacion de textos: detectar First_Name, Last_Name, Email, Phone_Number y Personal_Number para enmascarar datos personales antes de almacenar o compartir documentos.
- Enriquecimiento de archivos y catalogos bibliotecarios: identificar autores, organizaciones editoras, fechas de publicacion y sitios web en registros textuales en sueco.
- Analisis de medios y monitorizacion de menciones: agregar menciones de organizaciones y localizaciones a lo largo de un corpus de noticias para estudios de cobertura o seguimiento de temas.
- Construccion de grafos de conocimiento: usar las entidades y sus tipos como nodos iniciales para enlazar personas, organizaciones y lugares en un grafo en dominio sueco.
- Preprocesado para busqueda semantica o RAG: extraer entidades de documentos suecos para indexarlas como metadatos filtrables junto a embeddings.
- Procesamiento de formularios o correspondencia: detectar numeros de telefono, correos y sitios web en textos administrativos en sueco para su validacion o extraccion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al derivar de un BERT de tipo base, la inferencia cabe holgadamente en GPUs de consumo, aunque no se aportan cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada; por la clase del modelo base, cualquier GPU con suficiente memoria para un encoder BERT base seria adecuada.
- Cabe en GPU de consumo: previsiblemente si, por la naturaleza del modelo base, aunque no se confirma con datos oficiales.
- Opciones de despliegue: no documentadas; al ser un modelo de la familia BERT, seria compatible con frameworks de inferencia estandar para transformers, pero no se especifica ninguna integracion concreta (vLLM, llama.cpp, Ollama, TGI, etc.).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones completas de alternativas, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el propio modelo declara derivar de KB-BERT, y existirian otros modelos NER suecos entrenados sobre el mismo corpus o sobre KB-BERT, pero sus parametros, contexto, licencia y resultados no se detallan aqui.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SweBERT-NER (este) | no disponible | no disponible | no disponible | Apache 2.0 (base sin licencia explicita) | Hugging Face |
| Alternativas NER en sueco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Desbalance severo de clases: etiquetas como Email (8), Phone_Number (4), Personal_Number (5), Holiday (9), Full_Date (29) y Health_Care_Unit (45) tienen muy pocos ejemplos, por lo que su fiabilidad sera baja.
- Presencia de una etiqueta mal escrita en el corpus ("Locaiton" con 1 ejemplo) que puede introducir ruido en el esquema.
- El modelo base KB-BERT no tiene licencia explicita segun la model card; el uso comercial requiere verificar los terminos del modelo base de forma independiente, aunque los pesos fine-tuned se declaren Apache 2.0.
- Orientado exclusivamente a sueco; no se documenta soporte para otros idiomas.
- Riesgo de alucinacion y de falsos positivos/negativos inherente a los modelos NER, especialmente en entidades ambiguas o en dominios distintos del corpus de noticias.
- No se publican metricas de evaluacion (precision, recall, F1), por lo que no se puede estimar su calidad objetiva frente a alternativas.
- Sin informacion sobre sesgos especificos; al entrenarse sobre noticias, puede heredar sesgos de representacion del corpus.
- No se documentan requisitos de hardware, formato de pesos ni herramientas de despliegue, lo que complica su integracion en produccion sin trabajo adicional de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dalianis/SweBERT-NER
- Modelo base KB-BERT: https://huggingface.co/KB/bert-base-swedish-cased
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0 del corpus: https://creativecommons.org/licenses/by/4.0/
- Corpus Web News 2012 (Språkbanken Text): https://doi.org/10.23695/qkns-c385
