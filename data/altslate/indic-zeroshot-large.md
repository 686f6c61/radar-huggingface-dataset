# altslate/indic-zeroshot-large

## Resumen

indic-zeroshot-large es un clasificador de texto zero-shot especializado en lenguas de la India, Hinglish e ingles, desarrollado por altslate. Se construye a partir de bge-m3-zeroshot-v2.0 (568M parametros, licencia MIT) mediante un ajuste fino con pares NLI adicionales orientados a datos indios. La propuesta central es practica: el usuario proporciona un texto y etiquetas candidatas escritas en ingles, sin necesidad de reentrenar el modelo para cada nuevo conjunto de categorias.

El modelo esta pensado para tareas de atencion al cliente y clasificacion de topics multilingues en el contexto indio, donde los modelos NLI genericos rinden de forma irregular. Segun la model card, obtiene un 0.863 de precision media (MAIN) frente al 0.807 de su modelo base, con mejoras notables en intencion de llamada (0.953 frente a 0.926), emocion del interlocutor (0.901 frente a 0.729) y tipo de llamada (0.936 frente a 0.870). Tambien mejora en Hinglish (0.908 frente a 0.793).

La relevancia actual reside en cubrir 12 lenguas indias mas ingles con un unico checkpoint de 568M parametros, licencia MIT y compatibilidad directa con el pipeline `zero-shot-classification` de Hugging Face. El modelo se publico en diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large, segun tags), cabeza de clasificacion NLI conservada del modelo base |
| Parametros totales | 567.756.802 (568M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | hi, bn, ta, te, kn, ml, mr, gu, pa, or, as, ur, en (mas Hinglish en script romano) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 1.2 GB |
| Modelo base | MoritzLaurer/bge-m3-zeroshot-v2.0 |
| Pipeline | zero-shot-classification |
| Libreria | transformers (>=4.48) |

## Arquitectura y entrenamiento

El modelo parte de bge-m3-zeroshot-v2.0, un clasificador NLI zero-shot de 568M parametros con licencia MIT, y conserva su cabeza de clasificacion. La arquitectura subyacente corresponde a un encoder tipo XLM-RoBERTa large (etiquetado como `xlm-roberta` en los tags del Hub), con dos etiquetas de salida: `entailment` en el indice 0 y `not_entailment` en el indice 1, igual que el modelo base.

El ajuste fino anade 386.000 pares NLI, los mismos que emplea indic-zeroshot-base. Para generarlos, el modelo Ornith-1.5-35B-A3B (MIT) invento tres tareas de clasificacion para cada uno de 25.009 textos: una plantilla en ingles, entre 4 y 8 etiquetas (incluidas etiquetas erroneas plausibles) y la etiqueta correcta. Los datos adicionales provienen de texto web abierto (ODC-By) y mensajes sinteticos etiquetados por un modelo con licencia MIT. No se utilizaron datos de test ni para el entrenamiento ni para la seleccion del checkpoint; esta se hizo sobre splits de desarrollo separados. No se detalla en la informacion disponible si hubo RLHF, DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Clasificacion de texto zero-shot con etiquetas candidatas arbitrarias definidas en ingles, sin reentrenamiento.
- Clasificacion multilingue en 12 lenguas indias (hindi, bengali, tamil, telugu, kannada, malayo, marathi, gujarati, punyabi, oriya, assames, urdu) mas ingles.
- Procesamiento de Hinglish en script romano, un caso frecuente en la India que los modelos NLI genericos suelen manejar mal.
- Deteccion de intencion en llamadas de atencion al cliente (6 etiquetas por dominio de servicio).
- Clasificacion de emocion del interlocutor (enfadado, preocupado, contento y agradecido, confundido, calmado).
- Clasificacion de tipo de llamada (queja, pregunta, solicitud de servicio, cancelacion, elogio o agradecimiento).
- Clasificacion de topics sobre textos tipo FLORES-200 (7 topics de SIB-200).
- Analisis de sentimiento (positivo/negativo) en 12 lenguas, aunque con rendimiento inferior al modelo base.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni vision: es exclusivamente un clasificador.

## Casos de uso

- Enrutado de llamadas en atencion al cliente: dado el texto de una linea de llamada, el modelo puntua etiquetas como "refund delay", "new connection" o "password reset" con la plantilla "The caller is calling about {}." y enruta al agente o flujo adecuado. Los 0.953 de precision en intencion sobre las 9 lenguas indias lo hacen apto para produccion en este escenario.
- Deteccion de emocion en tiempo real: con la plantilla "The caller sounds {}.", el modelo identifica clientes enfadados o preocupados (0.901 de precision media) para priorizar escalado humano o disparar protocolos de retencion.
- Clasificacion de tickets y correos multilingues: aplicable a bandejas de soporte con contenido en hindi, tamil, marathi o Hinglish, usando etiquetas como "complaint", "question" o "cancellation" sin reentrenar por idioma.
- Moderacion y triaje de contenido en lenguas indias: el modelo permite definir categorias ad hoc ("spam", "abuse", "off-topic") y puntuarlas sobre texto nuevo, util en foros y marketplaces con audiencia india.
- Analisis de encuestas y feedback abierto: clasificacion de respuestas de clientes en 12 lenguas con etiquetas de sentimiento o tema, aprovechando que el modelo funciona con texto corto y plantillas genericas.
- Clasificacion de topics en corpus periodicos o documentos: con la plantilla "This text is about {}.", el modelo etiqueta fragmentos tipo FLORES-200 (0.796 de precision media en 12 lenguas indias), util para indexacion y busqueda facetada.
- Filtrado previo en pipelines de datos: como clasificador barato de 568M, puede descartar o etiquetar grandes volumenes de texto antes de pasarlos a un LLM generativo, reduciendo coste y latencia.

## Benchmarks y rendimiento

Resultados de precision de etiqueta unica sobre splits de test, segun la model card. MAIN es la media de SIB-200 Indic y calls Indic.

| Modelo | Tamano | SIB-200 Indic (12) | SIB-200 en | calls Indic (9) | calls Hinglish | calls en | sentiment (12) | MAIN |
|---|---|---|---|---|---|---|---|---|
| indic-zeroshot-large | 568M | 0.796 | 0.838 | 0.930 | 0.908 | 0.954 | 0.905 | 0.863 |
| bge-m3-zeroshot-v2.0 | 568M | 0.770 | 0.819 | 0.844 | 0.793 | 0.939 | 0.943 | 0.807 |
| xlm-roberta-large-xnli | 560M | 0.513 | 0.593 | 0.702 | 0.701 | 0.723 | 0.849 | 0.607 |
| indic-zeroshot-base | 308M | 0.623 | 0.824 | 0.840 | 0.900 | 0.892 | 0.841 | 0.732 |
| mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 | 279M | 0.590 | 0.686 | 0.630 | 0.627 | 0.723 | 0.881 | 0.610 |

Llamadas por tarea (media sobre las 9 lenguas indias):

| Modelo | intent | emotion | call type |
|---|---|---|---|
| indic-zeroshot-large | 0.953 | 0.901 | 0.936 |
| bge-m3-zeroshot-v2.0 | 0.926 | 0.729 | 0.870 |
| xlm-roberta-large-xnli | 0.901 | 0.620 | 0.587 |
| indic-zeroshot-base | 0.776 | 0.879 | 0.868 |

Llamadas por lengua (indic-zeroshot-large / bge-m3-zeroshot): hindi 0.939 / 0.867; Hinglish 0.908 / 0.793; bengali 0.936 / 0.851; marathi 0.946 / 0.837; tamil 0.883 / 0.792; telugu 0.941 / 0.871; kannada 0.953 / 0.859; malayo 0.925 / 0.821; gujarati 0.935 / 0.903; ingles 0.954 / 0.939.

SIB-200 por lengua (indic-zeroshot-large / bge-m3-zeroshot): hindi 0.824 / 0.794; kannada 0.838 / 0.809; gujarati 0.824 / 0.784; marathi 0.819 / 0.794; tamil 0.819 / 0.789; telugu 0.809 / 0.809; malayo 0.794 / 0.760; assames 0.779 / 0.662; punyabi 0.770 / 0.735; bengali 0.760 / 0.765; oriya 0.760 / 0.765; urdu 0.755 / 0.774; ingles 0.838 / 0.819.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 2,3 GB solo para pesos (568M x 4 bytes), mas overhead de activaciones y tokenizador; en fp16/bf16 baja a unos 1,1-1,2 GB, y en int8 a unos 0,6 GB.
- Cabe en cualquier GPU consumer moderna: RTX 3060 (12 GB), RTX 4060/4070, RTX 4090, e incluso en GPUs con 4 GB o menos si se cuantiza.
- GPU de centro de datos recomendadas para alto throughput: A100, H100, L4 o T4; el modelo es lo bastante pequeno como para ejecutarse en CPU con latencias aceptables para lotes pequenos.
- Despliegue: pipeline `zero-shot-classification` de transformers (>=4.48), con dependencias `torch` y `sentencepiece`. Tambien es compatible con Text Generation Inference (TGI) para clasificacion, con ONNX Runtime y con contenedores de inferencia de Hugging Face (`endpoints_compatible` figura en los tags).
- No se han publicado datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAIN (segun model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-zeroshot-large | 568M | No disponible | 0.863 | MIT | Hugging Face |
| bge-m3-zeroshot-v2.0 | 568M | No disponible | 0.807 | MIT | Hugging Face |
| xlm-roberta-large-xnli | 560M | No disponible | 0.607 | MIT | Hugging Face |
| indic-zeroshot-base | 308M | No disponible | 0.732 | MIT | Hugging Face |
| mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 | 279M | No disponible | 0.610 | MIT | Hugging Face |

La comparativa se limita a clasificadores NLI zero-shot de tamano similar, ya que el modelo no compite con LLMs generativos. Frente a su modelo base, indic-zeroshot-large mejora en todas las tareas de llamada y en topics indios, pero pierde en sentimiento (0.905 frente a 0.943). Frente a indic-zeroshot-base (308M), el modelo large gana en MAIN (0.863 frente a 0.732), aunque base rinde mejor en emocion de llamada (0.879 frente a 0.901) y en Hinglish de llamadas (0.900 frente a 0.908, practicamente empatados).

## Limitaciones y advertencias

- El sentimiento es su punto debil: 0.905 frente a 0.943 del modelo base en 12 lenguas, por lo que no es la mejor opcion si la tarea principal es analisis de sentimiento.
- En SIB-200 topics queda ligeramente por debajo del modelo base en bengali (0.760 frente a 0.765), oriya (0.760 frente a 0.765) y urdu (0.755 frente a 0.774), y empatado en telugu (0.809).
- Las etiquetas y plantillas deben escribirse en ingles, incluso para texto indico; escribir etiquetas en lenguas indias puede degradar el rendimiento, ya que el modelo no se entreno ni evaluo asi.
- La eleccion de plantilla afecta al resultado: la model card recomienda plantillas ajustadas a la tarea ("This text is about {}.", "The caller sounds {}.", "This call is {}.").
- Es un clasificador, no un generador: no produce texto libre, no soporta tool calling ni razonamiento multi-paso, y no debe usarse como sustituto de un LLM en tareas generativas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con etiquetas ambiguas o fuera de dominio; conviene calibrar umbrales con datos propios.
- Los resultados de llamadas se obtuvieron sobre lineas sinteticas generadas por Qwen3.8-27B y filtradas por una pasada ciega; el rendimiento en llamadas reales puede diferir.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero los datos de entrenamiento incluyen texto web abierto (ODC-By) y datos sinteticos, por lo que conviene revisar las obligaciones de atribucion de ODC-By si se redistribuye el modelo.
- No se especifica la longitud maxima de contexto; para textos largos conviene truncar o dividir en fragmentos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, por lo que carece de validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-zeroshot-large
- Modelo base: https://huggingface.co/MoritzLaurer/bge-m3-zeroshot-v2.0
- Version base (308M): https://huggingface.co/altslate/indic-zeroshot-base
- Modelo generador de datos sinteticos: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Dataset SIB-200 (referencia): https://huggingface.co/datasets/Davlan/sib200
- Dataset FLORES-200 (referencia): https://huggingface.co/datasets/facebook/flores
- Paper de XLM-RoBERTa (arquitectura subyacente): https://arxiv.org/abs/1911.02116
