# enescobann/bert-base-turkish-guardrail-tr

## Resumen

`bert-base-turkish-guardrail-tr` es un clasificador de texto en turco disenado para detectar lenguaje ofensivo y discurso de odio, pensado como capa de guardrail en aplicaciones basadas en LLM. Lo desarrolla el usuario de Hugging Face enescobann y se construye mediante fine-tuning de BERTurk (`dbmdz/bert-base-turkish-cased`), un transformer encoder de aproximadamente 110 millones de parametros. Su proposito es filtrar tanto los mensajes del usuario como las respuestas del modelo en entornos de produccion donde el turco es el idioma principal.

La particularidad tecnica del modelo es que emplea dos cabezas sigmoideas independientes en lugar de una clasificacion softmax de clase unica: una predice `offensive` (insultos y lenguaje soez) y otra predice `hate` (discurso de odio dirigido a colectivos). Esto permite que un mismo texto active ambas etiquetas a la vez, algo relevante porque el discurso de odio suele ir acompanado de lenguaje ofensivo. El modelo se entrena con tres corpus turcos anotados (OffensEval-2020 TR, TurkishHateMap y el dataset de nanelimon) y esta optimizado para inferencia rapida en CPU, con latencias declaradas de unos 22 ms por texto corto en un portatil de 12 nucleos.

Es relevante ahora porque la mayoria de guardrails multilingues disponibles son modelos generativos grandes y costosos, o clasificadores entrenados en un unico dataset. Este modelo apuesta por un encoder pequeno, licencia Apache 2.0 y umbrales calibrados, lo que facilita su integracion en pipelines de moderacion con requisitos de baja latencia y sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), dos cabezas sigmoideas independientes |
| Parametros totales | 110.618.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (limitacion estandar de BERTurk, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de BERTurk en su variante cased, un encoder BERT base de 110M de parametros preentrenado en turco. Sobre esa base se anaden dos cabezas de clasificacion con activacion sigmoidea, de modo que cada salida se evalua de forma binaria e independiente. El entrenamiento combina tres fuentes: OffensEval-2020 TR (etiquetas offensive, con un 10 por ciento reservado para validacion), TurkishHateMap (etiquetas offensive y hate, con las particiones oficiales) y el dataset de nanelimon (hate para sexismo y racismo, offensive para provocacion, con division 60/10/30). Cuando una fuente no proporciona una de las dos etiquetas, esta se marca como desconocida y la perdida de esa cabeza se enmascara, evitando asumir ausencias como negativos.

El ajuste fino emplea un esquema multi-etiqueta con perdida enmascarada por salida. Los umbrales de decision se calibraron sobre el conjunto de validacion maximizando F1: 0.33 para `offensive` y 0.40 para `hate`. El autor documenta un tratamiento especifico del subconjunto de refugiados de TurkishHateMap, donde 1176 de las 1264 muestras de hate pertenecen a ese grupo (69,7 por ciento del total de la clase), lo que supone un riesgo de sesgo hacia ese colectivo que el propio autor reconoce. No se menciona uso de RLHF ni de datos sinteticos.

## Capacidades

- Clasificacion multi-etiqueta de texto turco en dos dimensiones: lenguaje ofensivo (`offensive`) y discurso de odio (`hate`).
- Deteccion robusta ante ofuscacion simple: el autor evalua una variante del test con caracteres ASCII, leetspeak (`s1kt1r`), puntos intercalados (`a.m.k`) y repeticion de letras, con una caida contenida de F1 (80,19 a 78,07 en OffensEval).
- Inferencia rapida en CPU: mediana de 22 ms por texto corto con 12 nucleos y 57 ms con un solo nucleo; 43 y 104 ms respectivamente para entradas largas tipo foro.
- Funciona como capa de guardrail sobre mensajes de usuario y sobre respuestas de un LLM, con umbrales ajustables.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un clasificador puro.
- Capacidad multilingue limitada al turco; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Moderacion de comentarios en plataformas turcas: el clasificador procesa cada mensaje entrante en decenas de milisegundos en CPU y activa las etiquetas `offensive` y `hate` de forma independiente, lo que permite aplicar politicas distintas (ocultar insultos, escalar discurso de odio a revision humana).
- Guardrail de entrada en chatbots con LLM: antes de enviar el prompt al modelo generativo, se filtra el mensaje del usuario y se bloquea o reformula si supera los umbrales calibrados (0.33 para offensive, 0.40 para hate).
- Guardrail de salida: se comprueba la respuesta generada por el LLM antes de mostrarla, evitando que el modelo reproduzca insultos o contenido discriminatorio en turco.
- Moderacion de foros y comunidades tipo Ekşi Sozluk: el modelo fue evaluado sobre entradas de foro y mantiene latencias de 43 ms en CPU para textos largos, adecuado para moderacion casi en tiempo real sin GPU.
- Deteccion de evasion de filtros: gracias a su robustez ante leetspeak y ofuscacion, sirve para sistemas donde los usuarios intentan sortear filtros basados en listas de palabras prohibidas.
- Analisis de toxicidad a escala en investigacion social: clasificacion por lotes de grandes volumenes de tuits o comentarios turcos en infraestructura CPU, sin coste de GPU.
- Filtrado previo en pipelines de anotacion: preetiquetar corpus turcos para reducir el trabajo manual de revisores humanos en tareas de moderacion.

## Benchmarks y rendimiento

Resultados declarados por el autor. La metrica es macro-F1 sobre la decision binaria "danino o no" (offensive o hate). Los umbrales del modelo son 0.33 y 0.40; los competidores usan argmax.

| Modelo | OffensEval-2020 | OffensEval ofuscado | HateMap | nanelimon | nanelimon hate F1 | Lista de insultos (1 palabra) |
|---|---|---|---|---|---|---|
| **bert-base-turkish-guardrail-tr** | **80,19** | **78,07** | **76,05** | 88,48 | 81,97 | 75,8 |
| gokceuludogan/convbert-base-turkish-mc4-toxicity-uncased | 74,32 | 71,67 | 62,60 | 79,53 | – | 60,4 |
| ariyul/turkish-toxic-language-detection | 72,23 | 66,13 | 65,40 | 80,67 | – | 95,2 |
| nanelimon/bert-base-turkish-offensive | 71,90 | 70,25 | 59,11 | 90,97* | 88,11* | 98,1 |
| Overfit-GM/distilbert-base-turkish-cased-offensive | 61,20 | 58,84 | 57,82 | 78,65 | 78,96 | 97,9 |
| Overfit-GM/bert-base-turkish-cased-offensive | 60,75 | 55,78 | 60,67 | 78,72 | 78,19 | 99,8 |
| Qwen/Qwen3Guard-Gen-0.6B (guard multilingue) | 57,41 | 56,51 | 55,05 | 50,24 | – | 1,8 |

\* El modelo de nanelimon se entreno con su propio dataset, por lo que puede haber visto ejemplos de test de esa columna.

Contexto de la competicion OffensEval-2020 en turco (46 equipos, mismo test set): los cinco mejores resultados fueron Galileo 82,58, SU-NLP 81,67, KUISAIL 81,41, KS@LTH 81,01 y NLPDove 79,67; la linea base de clase mayoritaria es 44,35. Con 80,19 este modelo se situaria en quinta posicion, aunque los sistemas de competicion se centraban solo en ese dataset.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 para los 110M de parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU con latencias de 22 ms (12 nucleos) y 57 ms (1 nucleo) por texto corto.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` pipeline (documentado por el autor), exportacion a ONNX o TorchScript para servir en produccion, integracion en servicios FastAPI o similares. No se documentan variantes GGUF ni despliegue en vLLM/TGI (no aplica a un clasificador de este tamano).
- Throughput estimado: con 12 nucleos y 22 ms por texto, en torno a 45 textos por segundo por nucleo de proceso en serie; escalable por batching o multiples workers. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OffensEval F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-base-turkish-guardrail-tr | 110M | no disponible | 80,19 | Apache 2.0 | Hugging Face |
| gokceuludogan/convbert-base-turkish-mc4-toxicity-uncased | no disponible | no disponible | 74,32 | no disponible | Hugging Face |
| ariyul/turkish-toxic-language-detection | no disponible | no disponible | 72,23 | no disponible | Hugging Face |
| nanelimon/bert-base-turkish-offensive | no disponible | no disponible | 71,90 | no disponible | Hugging Face |
| Qwen/Qwen3Guard-Gen-0.6B | 0,6B (generativo) | no disponible | 57,41 | no disponible | Hugging Face |

El modelo destaca en OffensEval y HateMap frente a los clasificadores turcos comparables, pero pierde frente a `nanelimon/bert-base-turkish-offensive` en su propio dataset (88,48 frente a 90,97, con el caveat de posible contaminacion de ese ultimo) y en la lista de insultos de una sola palabra (75,8 frente a 95,2-99,8 en varios competidores). Frente al guard multilingue Qwen3Guard-Gen-0.6B, el modelo turco especializado supera ampliamente en todas las metricas turcas, con un orden de magnitud menos de parametros.

## Limitaciones y advertencias

- Sesgo hacia el colectivo de refugiados: 1176 de las 1264 muestras de hate de TurkishHateMap pertenecen al subconjunto de refugiados, lo que puede inflar la sensibilidad a ese grupo y desbalancear la deteccion de otros tipos de odio.
- Riesgo de falsos positivos en lenguaje coloquial o reivindicativo: el umbral de 0.33 para `offensive` es bajo y puede marcar criticas legitimas o jerga.
- Rendimiento limitado en la lista de insultos de una sola palabra (75,8 por ciento), por debajo de varios competidores; para filtros de lexico puro puede no ser la mejor opcion.
- Solo turco: no se documenta rendimiento en otros idiomas ni en code-switching turco-ingles, frecuente en redes sociales.
- Robustez ante ofuscacion solo evaluada con transformaciones simples; tecnicas mas agresivas (homoglifos, sustituciones complejas) no estan cubiertas.
- El modelo es un clasificador, no un generador: no explica sus decisiones ni ofrece justificacion, lo que complica la revision de apelaciones en moderacion.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencias propias (CC BY, CC BY-SA 4.0, MIT) que conviene revisar si se redistribuye el modelo o se usa en productos regulados.
- No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K): no aplica a este tipo de modelo.
- Verificar la fecha de creacion del repositorio (2026-11-29) y la vigencia de los umbrales calibrados antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enescobann/bert-base-turkish-guardrail-tr
- Modelo base BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset OffensEval-2020 TR: https://coltekin.github.io/offensive-turkish/
- Dataset TurkishHateMap: https://huggingface.co/datasets/turkish-nlp-suite/TurkishHateMap
- Dataset nanelimon: https://huggingface.co/datasets/nanelimon/turkish-social-media-offensive-dataset
- Lexico de toxicidad turco: https://huggingface.co/datasets/imserhatdemir/turkish-toxic-language-lexicon
- Modelo comparado convbert toxicity: https://huggingface.co/gokceuludogan/convbert-base-turkish-mc4-toxicity-uncased
- Modelo comparado ariyul: https://huggingface.co/ariyul/turkish-toxic-language-detection
- Modelo comparado nanelimon: https://huggingface.co/nanelimon/bert-base-turkish-offensive
- Modelo comparado Overfit-GM distilbert: https://huggingface.co/Overfit-GM/distilbert-base-turkish-cased-offensive
- Modelo comparado Overfit-GM bert: https://huggingface.co/Overfit-GM/bert-base-turkish-cased-offensive
- Guard multilingue Qwen3Guard: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
