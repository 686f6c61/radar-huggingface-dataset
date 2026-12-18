# Bleepest/phase2-v2-r6ms1-opt

## Resumen

Bleepest/phase2-v2-r6ms1-opt es un adaptador de lectura de activaciones (activation reader) de una sola posicion, disenado para el Looped Lens Challenge organizado por NDIF. No es un modelo de lenguaje completo, sino un conjunto de adaptadores y tablas de enrutamiento que se acoplan al modelo base thinkingmachines/Inkling-2-Mini para inspeccionar su estado interno en visitas concretas (27, 29, 36, 42, 43, 44, 45, 46 y 47) y producir predicciones sobre el contenido que el modelo procesa o la respuesta eventual.

El repositorio ocupa 0,8 GB e incluye dos ficheros principales: vision.safetensors para posiciones de imagen y text.safetensors para posiciones de texto, ambos con adaptadores en FP32 para CPU, referencias de enrutamiento de tokens derivadas de Inkling-2-Mini y tablas de limpieza de vocabulario y atributos. La licencia es MIT, aunque el modelo base y las fuentes de terceros mantienen sus propios terminos.

Su relevancia es acotada pero tecnica: sirve como herramienta de interpretabilidad y evaluacion de lentes sobre modelos con procesamiento iterado (looped), no como modelo generativo desplegable en produccion. El autor advierte explicitamente de que las predicciones obtenidas no constituyen una explicacion causal del razonamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de lectura de activaciones sobre el modelo base thinkingmachines/Inkling-2-Mini (arquitectura del base no disponible) |
| Parametros totales | No disponible (el repo contiene adaptadores y tablas, no pesos completos; tamano del repo 0,8 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores en CPU FP32; portadores nativos en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT (la contribucion de Bleepest); el modelo base y las fuentes de terceros conservan sus propios terminos |
| Formato de pesos | safetensors (vision.safetensors y text.safetensors), tablas enteras y booleanas |

## Arquitectura y entrenamiento

El artefacto implementa un lector de activaciones por posicion que opera en visitas especificas del modelo base: 27, 29, 36, 42, 43, 44, 45, 46 y 47. Cada llamada utiliza unicamente la posicion suministrada en esa visita y predice contenido adyacente o la respuesta eventual. Los lectores de texto transforman el estado actual y los bloques precedentes. Los lectores de vision combinan tres lectores de activaciones por visita usando la normalizacion final y la cabeza de salida de Inkling-2-Mini; las predicciones de color y de caracter o forma pueden reservar hasta dos posiciones en el top diez.

El componente CodaH0 emplea modulacion FiLM continua a partir del estado del primer bloque normalizado con RMS; su sufijo termina antes de la capa 23 en la visita 36 y antes de la capa 24 en el resto. En cada visita se mezclan probabilidades logaritmicas con el lector Direct R2B congelado (a3v24): Direct recibe el 25 % hasta la visita 43, el 35 % en 44-46 y el 20 % en 47. No hay puerta Spec-C ni especialista. Los lectores de vision y las tablas de enrutamiento provienen de Bleep R4V1 (MIT) y el fichero de vision completo se conserva de R5T1-Opt, que obtuvo un 96,67 % en el Dataset A.

El entrenamiento empleo prompts transformados, ejercicios generados, recortes y etiquetas de fuentes como LVIS, COCO, COCO-Stuff, TextOCR, Open Images, CLEVR, DocVQA, UltraChat, Tulu 3, OASST, TyDi QA, FineWeb-Edu, 2WikiMultihopQA, MuSiQue, MQuAKE, PopQA, Wikidata5M, GSM8K, SVAMP, MathQA y CRUXEval. Qwen2.5-VL-32B-Instruct actuo como profesor offline de color y Qwen3.5-397B-A17B se uso offline para generacion de prompts; no se destilaron logits de profesores externos y todos los objetivos KL de subpreguntas provinieron de Inkling-2-Mini. No se cargan pesos de modelos desde servicios privados durante la inferencia.

## Capacidades

- Lectura de activaciones en posiciones de texto e imagen del modelo base en las visitas 27, 29, 36, 42, 43, 44, 45, 46 y 47.
- Prediccion de contenido adyacente o de la respuesta eventual a partir de una unica posicion suministrada.
- Lectores de vision que combinan tres lectores por visita con la normalizacion final y la cabeza de salida de Inkling-2-Mini.
- Predicciones de color, caracter y forma con reserva de hasta dos posiciones en el top diez.
- Mezcla de probabilidades logaritmicas con el lector Direct R2B (a3v24) con pesos dependientes de la visita.
- Carga perezosa de vision.safetensors para posiciones de imagen y text.safetensors para posiciones de texto.
- No es un modelo generativo: no ofrece generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues propias.
- No dispone de modo de pensamiento ni de soporte de audio.

## Casos de uso

- Investigacion de interpretabilidad en modelos con procesamiento iterado: el lector permite inspeccionar el estado interno de Inkling-2-Mini en visitas concretas para estudiar como evoluciona la representacion a lo largo de las iteraciones.
- Evaluacion de lentes en el Looped Lens Challenge: el adaptador se usa junto con el codigo Phase 2 correspondiente para obtener predicciones por visita y comparar con el Dataset A, donde la variante R5T1-Opt alcanzo un 96,67 %.
- Analisis de representaciones visuales: los lectores de vision combinan tres lectores por visita y la cabeza de salida del base para predecir color, caracter o forma en posiciones de imagen, util en estudios de alineacion vision-lenguaje.
- Auditoria de atributos y vocabulario: las tablas de limpieza de vocabulario y atributos permiten mapear predicciones del lector a tokens y atributos concretos en experimentos controlados.
- Comparacion de estrategias de mezcla: los pesos variables de Direct (25 % hasta la visita 43, 35 % en 44-46, 20 % en 47) permiten estudiar el efecto de la mezcla de lectores en la calidad de las predicciones.
- Reproducibilidad de experimentos: al publicarse bajo MIT con ficheros safetensors y tablas enteras y booleanas, el artefacto sirve para replicar resultados de interpretabilidad en entornos de investigacion con CPU y GPU.
- Analisis de rutas de tokens: las dos referencias de enrutamiento derivadas de Inkling-2-Mini permiten comparar estados de bloque normalizados con vectores de referencia en estudios de mecanismos internos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Dataset A (variante R5T1-Opt, fichero de vision heredado) | 96,67 % | Dato proporcionado en la model card; no se reportan resultados del propio R6MS1-Opt |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el repo ocupa 0,8 GB y los adaptadores se ejecutan en CPU FP32, por lo que el consumo depende del modelo base Inkling-2-Mini que se cargue aparte.
- GPU recomendadas: no disponibles; el artefacto no especifica requisitos de GPU y los adaptadores estan pensados para CPU.
- Cabe en GPU consumer: no disponible; al no incluir el backbone, la viabilidad depende del modelo base.
- Opciones de despliegue: carga perezosa de vision.safetensors y text.safetensors con el codigo Phase 2 del Looped Lens Challenge y nnsight; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bleepest/phase2-v2-r6ms1-opt | Adaptador de lectura de activaciones | No disponible (repo 0,8 GB) | No disponible | MIT | Hugging Face |
| Bleepest/phase2-v2-r5t1-opt | Adaptador de lectura de activaciones (version previa) | No disponible | No disponible | MIT | Hugging Face |
| Bleepest/phase2-v2-r4v1 | Lectores de vision y tablas de enrutamiento | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes salvo el 96,67 % de R5T1-Opt en el Dataset A. No se conocen otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Las predicciones pueden describir contenido adyacente o la respuesta eventual, pero no establecen una explicacion causal del razonamiento del modelo.
- El artefacto excluye el backbone, los registros de entrenamiento, las imagenes, los elementos de evaluacion, el estado del optimizador y las credenciales; no es un modelo autonomo.
- Requiere el codigo Phase 2 correspondiente y el modelo base thinkingmachines/Inkling-2-Mini para funcionar.
- El fichero de vision omite la visita 39 en los tensores de imagen especificos de visita.
- La licencia MIT cubre la contribucion de Bleepest, pero el modelo base (Apache 2.0) y las fuentes de terceros (GPL-3.0, CC BY-SA 4.0, CC BY-SA 3.0, CC BY 3.0, licencia de WordNet 3.0) conservan sus propios terminos, cuya aplicacion a parametros aprendidos no queda resuelta.
- El aviso de Princeton WordNet 3.0 impone condiciones de copyright y descargo de responsabilidad en copias y modificaciones.
- No se han publicado datos de sesgos, alucinacion, contexto o idiomas para este artefacto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion o mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Bleepest/phase2-v2-r6ms1-opt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Variante R4V1: https://huggingface.co/Bleepest/phase2-v2-r4v1/tree/df8b7ab0c98df944088732cb4ee249b72f7b3337
- Variante R5T1-Opt: https://huggingface.co/Bleepest/phase2-v2-r5t1-opt/tree/1ee0eb9c95cd1841f142f16e132fb5592ee91694
- Qwen2.5-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct
- Qwen3.5-397B-A17B: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Thinking Machines Lab Inkling-2-Small: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Visual Genome: https://visualgenome.org/
- Open Images: https://storage.googleapis.com/openimages/web/factsfigures.html
- LVIS: https://www.lvisdataset.org/
- ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- DROP: https://huggingface.co/datasets/ucinlp/drop
- HotpotQA: https://hotpotqa.github.io/
- CMUdict: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- Open Dutch WordNet: https://github.com/omwn/omw-data/tree/main/wns/nld
- OpenWN-PT: https://github.com/omwn/omw-data/tree/main/wns/por
- MultiWordNet: https://github.com/omwn/omw-data/tree/main/wns/ita
- Dataset de entidades Wikidata: https://huggingface.co/datasets/Vijaysr4/en_wikidata_5M_entities
- Mapas de etiquetas Wikidata: https://huggingface.co/datasets/hell0ks/wikidata-label-maps-2025-en-ko
- Descripciones Wikidata: https://huggingface.co/datasets/derenrich/wikidata-en-descriptions
