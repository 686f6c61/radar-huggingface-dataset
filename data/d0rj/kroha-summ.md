# d0rj/Kroha-summ

## Resumen

Kroha-summ es un modelo de generacion de texto especializado en resumen (summarization) y resumen de dialogos (dialogue-summarization), desarrollado por el usuario d0rj y publicado en Hugging Face. Se distribuye con la libreria transformers e incorpora codigo personalizado (custom_code), lo que implica que su arquitectura concreta depende de la implementacion incluida en el repositorio y no de una clase estandar de transformers. El modelo esta etiquetado como mixture-of-experts y su tag interno kroha_routed_norm sugiere una variante de normalizacion enrutada propia del autor.

Con 71.685.904 parametros totales (aproximadamente 71,7 millones) y un tamano de repositorio de 0,3 GB, se situa en la categoria de modelos compactos, comparable en orden de magnitud a un encoder-decoder pequeno o a un modelo tipo T5-base. Esta disenado para trabajar en ingles y ruso, con un formato conversacional basado en turnos de usuario y asistente mediante etiquetas im_start e im_end, y acepta instrucciones en lenguaje natural para resumir textos o conversaciones.

Su relevancia actual radica en que aborda el resumen multilingue EN/RU con un modelo de muy bajo coste computacional, entrenado sobre una mezcla amplia de corpus de resumen (XSum, CNN/DailyMail, WikiLingua, Gazeta, MLSUM, SAMSum, DialogSum, BillSum, SciTLDR, XLSum, entre otros) y evaluado con ROUGE sobre conjuntos de prueba locales en ruso e ingles. La licencia no esta declarada en la informacion disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (mixture-of-experts) y normalizacion enrutada propia (kroha_routed_norm); requiere custom_code |
| Parametros totales | 71.685.904 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como mixture-of-experts y como text-generation, con el tag kroha_routed_norm, que apunta a un mecanismo de normalizacion enrutada disenado por el autor. Al tratarse de un modelo con custom_code, la definicion exacta de las capas, el numero de expertos, el criterio de enrutamiento y el mecanismo de atencion no se detallan en la informacion disponible. El pipeline declarado es text-generation, aunque la tarea objetivo es el resumen, por lo que el modelo genera la respuesta a partir de un prompt conversacional con formato de turnos.

El entrenamiento se apoya en una mezcla extensa de conjuntos de datos de resumen en ingles y ruso: XSum, BillSum, CNN/DailyMail, SciTLDR, WikiLingua, XLSum, Gazeta, MLSUM, SAMSum, DialogSum, QMSum, RuDialogSum v2, reviews_russian, matreshka, ademas de corpus propios del autor (curation-corpus, curation-corpus-ru, samsum-ru) y datos de instrucciones (databricks-dolly-15k y su version en ruso). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de resumen abstractivo de documentos y articulos en ingles y ruso.
- Resumen de dialogos y conversaciones multi-turno, con ejemplos oficiales en ambos idiomas.
- Seguimiento de instrucciones en formato conversacional con etiquetas im_start e im_end.
- Procesamiento de entradas con estructura de hablantes (por ejemplo, "Sam: ...", "Kim: ...") y produccion de un resumen condensado.
- Cobertura de dominios variados segun los corpus de entrenamiento: noticias, dialogos, articulos cientificos, resenas, actas de reunion y textos legislativos.
- Capacidad multilingue limitada a ingles y ruso.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Resumen de hilos de atencion al cliente: el modelo puede condensar conversaciones multi-turno entre agentes y clientes en una frase o parrafo breve, gracias a su entrenamiento especifico en DialogSum, SAMSum y RuDialogSum v2.
- Sintesis de actas de reunion: a partir de transcripciones con hablantes identificados, genera un resumen de acuerdos y temas tratados, apoyandose en QMSum y RuDialogSum v2.
- Resumen de noticias para boletines: con resultados ROUGE-1 de 23,24 en Gazeta y 28,99 en XSum, es adecuado para generar resumenes cortos de articulos periodisticos en ruso e ingles.
- Condensacion de documentacion legislativa o administrativa: el entrenamiento sobre BillSum permite resumir textos normativos largos en ingles para revisiones internas.
- Resumen de resenas de producto: el corpus reviews_russian habilita la generacion de sintesis de opiniones de usuarios para paneles de analitica.
- Preprocesado en pipelines de datos: al ser un modelo de 71,7 millones de parametros y 0,3 GB, puede ejecutarse en CPU o en GPU de gama baja para resumir grandes volumenes de texto antes de indexarlos o almacenarlos.
- Resumen de articulos cientificos: el entrenamiento sobre SciTLDR permite generar resumenes breves de abstracts y articulos tecnicos en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, split test-compare-ru y test-compare-en):

| Dataset | Idioma | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|---|
| WikiLingua | RU | 11,30 | 2,79 | 10,30 |
| Gazeta | RU | 23,24 | 7,76 | 17,02 |
| Mixed Summarization | RU | 18,83 | 7,07 | 14,75 |
| XL-Sum | RU | 17,39 | 4,89 | 14,40 |
| Curation Corpus RU | RU | 26,17 | 11,10 | 19,83 |
| SAMSum RU | RU | 30,25 | 9,88 | 25,31 |
| RuDialogSum v2 | RU | 30,93 | 10,60 | 26,56 |
| MLSUM | RU | 8,06 | 1,22 | 7,36 |
| HumArticles | RU | 21,50 | 14,78 | 19,52 |
| Reviews Russian | RU | 10,29 | 1,55 | 8,51 |
| XSum | EN | 28,99 | 8,45 | 22,62 |
| BillSum | EN | parcial (ROUGE-1 truncado en la informacion) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos, ni metricas de MMLU, HumanEval o GSM8K, que no aplican a la tarea de resumen.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,29 GB solo para pesos (71,7 millones de parametros); el consumo real depende de la implementacion de custom_code y de la longitud de contexto.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4060 o superiores, y tambien en CPU.
- GPU recomendadas para produccion: cualquier GPU con al menos 2-4 GB de VRAM; para alto throughput, A10G, L4 o A100 no son necesarias pero permiten mayor paralelismo.
- Opciones de despliegue: transformers con trust_remote_code=True es la via documentada; al no haber pesos GGUF oficiales, llama.cpp y Ollama requeririan conversion manual. vLLM y TGI no estan confirmados para esta arquitectura con custom_code.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kroha-summ | 71,7 M | no disponible | en, ru | no disponible | MoE con custom_code, especializado en resumen |
| mT5-small | 300 M | 512 tokens | multilingue | Apache 2.0 | Estandar de transformers, sin custom_code |
| ruT5-base | 222 M | 512 tokens | ru | no disponible | Especifico para ruso, resumen y generacion |
| T5-small | 60 M | 512 tokens | en | Apache 2.0 | Referencia compacta para resumen en ingles |

La comparacion cuantitativa de rendimiento con estas alternativas no esta disponible en la informacion proporcionada; los resultados ROUGE del modelo solo se ofrecen sobre sus propios conjuntos de prueba locales.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que el uso comercial no puede asumirse permitido sin consultar al autor.
- Los resultados ROUGE son declarados por el autor, no verificados de forma independiente, y se calculan sobre splits locales (test-compare-ru, test-compare-en) que pueden no ser comparables con evaluaciones estandar.
- El modelo solo cubre ingles y ruso; no se documenta soporte para castellano ni otros idiomas.
- Al ser un modelo de 71,7 millones de parametros, su capacidad de razonamiento y de manejo de contextos largos es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion y de omitir informacion relevante en resumenes de textos largos o con estructura compleja.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegarlo en produccion.
- No se documentan sesgos especificos, pero los corpus de noticias y dialogos empleados pueden introducir sesgos de dominio y de estilo.
- No hay garantias de soporte a largo plazo ni de mantenimiento del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d0rj/Kroha-summ
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
