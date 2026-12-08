# minitour/text-to-owl-codellama-7b-mixed

## Resumen

text-to-owl-codellama-7b-mixed es un adaptador LoRA de tipo PEFT publicado por el usuario minitour que convierte una descripcion breve en ingles de una clase ontologica en un fragmento OWL serializado en Turtle. El modelo base es CodeLlama-7b-Instruct-hf, un transformer decoder-only de 7.000 millones de parametros desarrollado por Meta, y el adaptador se ha entrenado sobre un conjunto de 53.527 pares texto-OWL generados verbalizando tres ontologias (DOID, ENVO y SWEET) y parafraseando el ingles controlado resultante con GPT-4 y LLaVA 1.5.

El modelo resuelve un problema muy concreto dentro de la ingenieria de ontologias: la redaccion manual de axiomas OWL en sintaxis Turtle es lenta y propensa a errores, y este adaptador automatiza la generacion del esqueleto de una clase a partir de su descripcion en lenguaje natural. Es relevante para equipos que trabajan en web semantica, integracion de datos biomedicos o medioambientales, y buscan acelerar la construccion de ontologias sin renunciar a la revision humana posterior.

Se distribuye exclusivamente como pesos de adaptador (unos 0,1 GB en el repositorio), no como modelo completo, y esta etiquetado unicamente para ingles. La licencia heredada es llama2, lo que condiciona su uso comercial. No hay pipeline declarado ni resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (CodeLlama-7b-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7.000 millones en el modelo base; el adaptador LoRA anade un numero de parametros no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base CodeLlama-7b-Instruct, no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | llama2 |
| Formato de pesos | safetensors via PEFT (adaptador LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre CodeLlama-7b-Instruct-hf, un transformer decoder-only con atencion causal estandar y 7.000 millones de parametros. La tecnica de ajuste es LoRA (Low-Rank Adaptation) a traves de la libreria PEFT: se congelan los pesos del modelo base y se entrenan matrices de bajo rango que se pueden fusionar con `merge_and_unload()` para obtener un modelo denso equivalente. El repositorio solo contiene el adaptador, por lo que la inferencia exige descargar el modelo base completo.

El dataset de entrenamiento son 53.527 pares texto-OWL construidos en dos fases: primero se verbalizaron tres ontologias (DOID, enfermedad; ENVO, entorno; SWEET, ciencias de la Tierra) con la herramienta ontology-verbalizer, produciendo ingles controlado; despues se parafraseo ese texto con LLM (GPT-4 y LLaVA 1.5) para aumentar la variedad linguistica. El resultado es un corpus mixto de descripciones cortas emparejadas con fragmentos Turtle. No se especifican en la informacion disponible el numero de tokens de entrenamiento, hiperparametros de LoRA (rango, alpha, dropout) ni si hubo una fase de RLHF o DPO adicional.

## Capacidades

- Generacion de fragmentos OWL en sintaxis Turtle a partir de una descripcion corta en ingles de una clase ontologica.
- Traduccion de lenguaje natural a codigo formal dentro del dominio de las ontologias DOID, ENVO y SWEET.
- Generacion de texto tecnico en ingles heredada del modelo base CodeLlama-7b-Instruct.
- Capacidad de codigo generica del modelo base (CodeLlama esta especializado en codigo, lo que encaja con la sintaxis Turtle).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades multimodales en el adaptador.
- Capacidades multilingues limitadas: el adaptador solo declara ingles.

## Casos de uso

- Generacion de esqueletos de clases OWL: dado un parrafo que describe un concepto (por ejemplo, una enfermedad en DOID), el modelo emite el bloque Turtle con la declaracion de clase, subclase y propiedades basicas, que el ontologo revisa y completa a mano.
- Aceleracion de la curación de ontologias biomedicas: equipos que mantienen DOID o extensiones pueden usar el adaptador para pre-rellenar axiomas de nuevas entidades antes de la validacion formal con un razonador OWL.
- Integracion en pipelines de web semantica: el adaptador se puede invocar desde scripts de Python (transformers + peft) para transformar descripciones de un catalogo de datos en fragmentos Turtle que luego se validan con rdflib o Apache Jena.
- Prototipado rapido de vocabularios controlados: para proyectos de datos medioambientales (ENVO) o geocientificos (SWEET), el modelo reduce el tiempo de redaccion inicial de terminos y relaciones.
- Asistente interno para documentacion de ontologias: integrado en una herramienta de edicion, sugiere el fragmento Turtle mientras el usuario escribe la definicion en ingles, con revision humana obligatoria.
- Generacion de datos de entrenamiento o pruebas: el adaptador puede producir pares texto-Turtle sinteticos para aumentar datasets de tareas de extraccion de ontologias, siempre con validacion sintactica posterior.
- Educacion y formacion en ingenieria ontologica: sirve como ejemplo practico de traduccion de lenguaje natural a OWL para cursos y talleres, mostrando las limitaciones del enfoque en dominios fuera de los tres usados en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 0,1 GB, pero la inferencia requiere cargar el modelo base CodeLlama-7b-Instruct completo.
- VRAM estimada para el modelo base en fp16: aproximadamente 13-14 GB, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: alrededor de 7-8 GB de VRAM; en 4 bits: alrededor de 4-5 GB. Estas cifras son estimaciones para un modelo de 7.000 millones de parametros y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: A100 40 GB o H100 para produccion con lotes grandes; RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 16 GB o mas en cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM o TGI tras fusionar el adaptador con `merge_and_unload()`, y llama.cpp u Ollama si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| text-to-owl-codellama-7b-mixed | 7.000 M (base) + LoRA | no disponible | Texto a OWL/Turtle | llama2 | Hugging Face (adaptador PEFT) |
| CodeLlama-7b-Instruct | 7.000 M | no disponible en esta ficha | Codigo general, instrucciones | llama2 | Hugging Face |
| Alternativas especializadas en texto a OWL | no disponible | no disponible | Texto a OWL | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores publicos equivalentes de texto a OWL con los que establecer una comparacion cuantitativa. La comparacion con CodeLlama-7b-Instruct es relevante porque el adaptador hereda sus capacidades generales y solo modifica el comportamiento en la tarea de generacion de Turtle.

## Limitaciones y advertencias

- El propio autor advierte que el modelo se entreno y evaluo con texto derivado de DOID, ENVO y SWEET; en otros tipos de texto, como guias clinicas, pierde la mayoria de conceptos y relaciones.
- La salida usa un namespace por defecto, por lo que es necesario anadir la linea de prefijo antes de parsear el Turtle; sin ese paso, el parser fallara.
- Solo soporta ingles; las descripciones en castellano u otros idiomas no estan cubiertas.
- Riesgo de alucinacion en la generacion de axiomas OWL: puede inventar propiedades, clases o restricciones inexistentes, por lo que toda salida debe validarse con un razonador o un parser RDF antes de su uso.
- Licencia llama2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de Meta antes de desplegarlo en produccion.
- El repositorio no incluye el modelo base; hay que descargarlo por separado, lo que anade requisitos de almacenamiento y VRAM.
- No hay datos publicados de benchmarks, latencia ni throughput, lo que dificulta estimar su calidad frente a alternativas.
- Sesgos conocidos: no documentados en la informacion disponible, pero al entrenarse sobre tres ontologias cientificas concretas hereda su sesgo de cobertura y terminologia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minitour/text-to-owl-codellama-7b-mixed
- Modelo base: https://huggingface.co/codellama/CodeLlama-7b-Instruct-hf
- Repositorio de codigo, preparacion de datos y evaluacion: https://github.com/Minitour/text-to-owl
- Herramienta ontology-verbalizer: https://github.com/Minitour/ontology-verbalizer
