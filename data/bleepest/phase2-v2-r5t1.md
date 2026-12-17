# Bleepest/phase2-v2-r5t1

## Resumen

Bleep R5T1 es un conjunto de adaptadores de interpretabilidad (activation readers) publicado por el usuario Bleepest para el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo generativo independiente: es un artefacto que lee activaciones internas en posiciones concretas de la red y produce predicciones sobre el contenido que el modelo base procesa o acabara respondiendo. Se enmarca en el Looped Lens Challenge de NDIF, un reto de interpretabilidad mecanicista orientado a modelos con computacion en bucle (looped transformers).

El repositorio, de 0,9 GB, contiene adaptadores en FP32 para CPU, tablas de enrutamiento de tokens derivadas de Inkling-2-Mini y tablas de limpieza de vocabulario y atributos. El modelo soporta lectura de texto e imagen: los lectores de imagen combinan tres activation readers por visita usando la normalizacion final y la cabeza de salida de Inkling-2-Mini, y se entrenaron con un profesor offline de color basado en Qwen2.5-VL-32B-Instruct.

Su relevancia es metodologica: permite inspeccionar representaciones intermedias en las visitas 27, 29, 36, 42, 43, 44, 45, 46 y 47 de un transformer en bucle sin acceso a los pesos del backbone, y sin afirmar causalidad sobre el razonamiento del modelo. La licencia es MIT para la contribucion de Bleep, con creditos y terminos de terceros preservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de lectura de activaciones (activation readers) sobre transformer en bucle; no es un modelo autonomo |
| Parametros totales | No disponible (adaptadores FP32 en CPU; tamano de repo 0,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Inkling-2-Mini) |
| Tipos de cuantizacion | No disponible; el repositorio almacena adaptadores en FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT (contribucion de Bleep); modelo base y fuentes de terceros con sus propios terminos |
| Formato de pesos | Safetensors (adaptadores FP32, tablas de enrutamiento y de vocabulario/atributos) |

## Arquitectura y entrenamiento

El artefacto implementa lectores de activacion de posicion unica para las visitas 27, 29, 36, 42, 43, 44, 45, 46 y 47 del modelo Inkling-2-Mini. Cada llamada utiliza unicamente la posicion suministrada en esa visita. La ruta de texto combina un lector de sufijo con un lector directo, y compuertas lineales controlan la contribucion de un especialista de puente en cada visita. Los lectores transforman el estado actual y los bloques precedentes.

La ruta de imagen combina tres activation readers por visita mediante la normalizacion final y la cabeza de salida de Inkling-2-Mini; las predicciones de color y de caracter o forma pueden reservar hasta dos posiciones en el top diez. Los lectores de vision y las tablas de enrutamiento provienen de Bleep R4V1 (MIT); los tensores de imagen especificos por visita omiten la visita 39. No se destilaron logits de profesores externos: todos los objetivos KL de subpreguntas se obtuvieron de Inkling-2-Mini. Para la sintesis de prompts b5_text se uso offline Inkling-2-Small. Qwen2.5-VL-32B-Instruct actuo como profesor offline de color, sin ejecucion en inferencia.

El entrenamiento utilizo prompts transformados, ejercicios generados, recortes y etiquetas de fuentes como LVIS, COCO, COCO-Stuff, TextOCR, Open Images, CLEVR, DocVQA, UltraChat, Tulu 3, OASST, TyDi QA, FineWeb-Edu, 2WikiMultihopQA, MuSiQue, MQuAKE, PopQA, Wikidata5M, GSM8K, SVAMP, MathQA y CRUXEval, ademas de anotaciones de Visual Genome, ChartQA, DROP y HotpotQA, y recursos lexicos como WordNet, CMUdict y Open Multilingual Wordnet.

## Capacidades

- Lectura de activaciones en posiciones concretas de las visitas 27, 29, 36, 42, 43, 44, 45, 46 y 47 de Inkling-2-Mini.
- Prediccion de contenido adyacente o de la respuesta eventual del modelo base a partir del estado de una posicion.
- Lectura multimodal de imagen: predicciones de color y de caracter o forma mediante tres lectores combinados con la cabeza de salida de Mini.
- Enrutamiento de tokens mediante dos vectores de referencia derivados de Inkling-2-Mini y normalizados para comparacion con el estado de bloque suministrado.
- Tablas de limpieza de vocabulario y de atributos incluidas en el safetensors.
- No es un modelo de chat ni de generacion autonoma; requiere el codigo del lens de Fase 2 y el modelo base para funcionar.

## Casos de uso

- Analisis de interpretabilidad en transformers en bucle: el lector permite inspeccionar que informacion es linealmente accesible en una posicion dada durante visitas especificas, util para estudiar como evoluciona la representacion a lo largo de las iteraciones del bucle.
- Evaluacion en el Looped Lens Challenge: el artefacto esta disenado para participar en el reto de NDIF, de modo que un equipo puede cargar los adaptadores y ejecutar el lens de Fase 2 sobre Inkling-2-Mini para obtener predicciones por visita.
- Auditoria de sesgos y contenido adyacente: al predecir contenido que rodea a una posicion, permite detectar que asociaciones activa el modelo base antes de emitir una respuesta, como apoyo a revisiones de seguridad.
- Investigacion de lectura visual: los lectores de imagen permiten sondear si el modelo base codifica atributos de color o forma en posiciones concretas, usando la cabeza de salida de Mini sin entrenar un clasificador adicional.
- Estudio de enrutamiento de tokens: los dos vectores de referencia y las tablas de enrutamiento permiten comparar como se seleccionan tokens entre visitas, util para analizar atencion y flujo de informacion.
- Reproducibilidad de experimentos: al liberar adaptadores FP32 y tablas de vocabulario, otros grupos pueden reproducir lecturas sobre el mismo modelo base sin reentrenar, comparando sus resultados con los publicados por el autor.
- Docencia en mecanicismo interpretativo: el conjunto sirve como ejemplo practico de activation reading con nnsight sobre un modelo en bucle, con codigo y artefactos acotados y ligeros (0,9 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el artefacto en si (adaptadores FP32 en CPU, repo de 0,9 GB); la VRAM real depende del modelo base Inkling-2-Mini, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible; el autor indica que los adaptadores se almacenan para CPU en FP32, por lo que la ejecucion puede plantearse en CPU para los lectores, con la carga del backbone en GPU si el modelo base lo requiere.
- Cabe en GPU consumer: no disponible; depende del backbone Inkling-2-Mini.
- Opciones de despliegue: el artefacto se usa con el codigo del Looped Lens Challenge de Fase 2 y la libreria nnsight; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bleep R5T1 (este) | Activation readers para Inkling-2-Mini | No disponible (repo 0,9 GB) | No disponible | MIT (con terminos de terceros) | Hugging Face, 0 descargas |
| Bleep R4V1 | Activation readers de vision y enrutamiento (base de R5T1) | No disponible | No disponible | MIT | Hugging Face (commit df8b7ab) |
| Qwen2.5-VL-32B-Instruct | Modelo multimodal generativo usado como profesor offline de color | 32B | No disponible en la informacion | Apache-2.0 | Hugging Face |
| Inkling-2-Small | Modelo base usado offline para sintesis de prompts b5_text | No disponible | No disponible | Apache-2.0 (segun creditos) | Hugging Face |

No se dispone de otros artefactos comparables de interpretabilidad en la informacion proporcionada.

## Limitaciones y advertencias

- Las predicciones pueden describir contenido adyacente o la respuesta eventual; no establecen una explicacion causal del razonamiento del modelo.
- El artefacto no funciona de forma autonoma: requiere el codigo del lens de Fase 2 y el modelo base Inkling-2-Mini.
- La visita 39 queda excluida en los tensores de imagen especificos por visita.
- El repositorio excluye backbone, registros de entrenamiento, imagenes, elementos de evaluacion, estado del optimizador y credenciales; no sirve para reproducir el entrenamiento completo.
- La licencia MIT cubre la contribucion de Bleep, pero el modelo base, los vectores de enrutamiento y las fuentes de datos conservan sus propios terminos (Apache-2.0, CC BY-SA, GPL-3.0, WordNet, etc.), cuya aplicacion a parametros aprendidos el autor no resuelve.
- Los creditos de terceros deben preservarse en redistribuciones, incluido el aviso de Princeton WordNet 3.0.
- Uso comercial: permitido para la contribucion MIT, pero sujeto a revision de terminos de terceros; no hay garantia de idoneidad para produccion.
- Riesgo de alucinacion: no aplica como modelo generativo, pero las lecturas son aproximaciones lineales del estado y pueden no reflejar el contenido real procesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bleepest/phase2-v2-r5t1
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Inkling-2-Small: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- Bleep R4V1 (commit referenciado): https://huggingface.co/Bleepest/phase2-v2-r4v1/tree/df8b7ab0c98df944088732cb4ee249b72f7b3337
- Qwen2.5-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct
- Visual Genome: https://visualgenome.org/
- LVIS: https://www.lvisdataset.org/
- Open Images: https://storage.googleapis.com/openimages/web/factsfigures.html
- ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- DROP: https://huggingface.co/datasets/ucinlp/drop
- HotpotQA: https://hotpotqa.github.io/
- CMUdict: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- Open Dutch WordNet: https://github.com/omwn/omw-data/tree/main/wns/nld
- OpenWN-PT: https://github.com/omwn/omw-data/tree/main/wns/por
- MultiWordNet: https://github.com/omwn/omw-data/tree/main/wns/ita
- Wikidata5M (entidades): https://huggingface.co/datasets/Vijaysr4/en_wikidata_5M_entities
- Wikidata label maps: https://huggingface.co/datasets/hell0ks/wikidata-label-maps-2025-en-ko
- Wikidata descripciones: https://huggingface.co/datasets/derenrich/wikidata-en-descriptions
