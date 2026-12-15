# Bleepest/phase2-v2-lite6

## Resumen

Bleep lite-6 es un conjunto de adaptadores de interpretabilidad desarrollado por Bleepest para el modelo base thinkingmachines/Inkling-2-Mini, publicado en el contexto del Looped Lens Challenge organizado por NDIF. No es un modelo generativo completo: su funcion es actuar como sonda de interpretabilidad, transformando el estado interno y los bloques previos de las capas finales de Inkling-2-Mini para leer conceptos a partir de activaciones en una unica posicion.

El repositorio ocupa 0,3 GB e incluye seis adaptadores en FP32 para CPU correspondientes a las visitas 42 a 47, junto con dos tablas de limpieza de vocabulario en enteros. Se entrenó con 256.000 ejemplos y semilla 20261215. La licencia del componente propio es MIT, mientras que el modelo base y las fuentes de datos conservan sus propios terminos.

Su relevancia radica en que proporciona una herramienta reutilizable para investigacion en interpretabilidad mecanicista sobre modelos looped, aunque no sirve como modelo de proposito general ni como base para despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de lectura de activaciones (sondas) para el modelo base Inkling-2-Mini |
| Parametros totales | No disponible (el repositorio no incluye parametros del backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 en CPU para los adaptadores; no disponible para el base |
| Idiomas soportados | No disponible |
| Licencia | MIT (componente Bleep); el modelo base y las fuentes conservan sus terminos |
| Formato de pesos | Adaptadores en FP32; tablas de vocabulario en enteros |

## Arquitectura y entrenamiento

El componente no es un transformer independiente, sino un conjunto de seis adaptadores que operan sobre el estado en ejecucion y los bloques previos de las capas finales de Inkling-2-Mini. Cada adaptador corresponde a una visita concreta (42 a 47) dentro del esquema de lecturas repetidas del modelo base. Las tablas de limpieza de vocabulario en enteros se emplean para depurar la salida de tokens antes de interpretar la lectura.

El entrenamiento se realizo sobre 256.000 ejemplos con semilla 20261215. Los datos proceden de prompts transformados, ejercicios generados, recortes y etiquetas de fuentes como LVIS, COCO, COCO-Stuff, TextOCR, Open Images, CLEVR, DocVQA, UltraChat, Tulu 3, OASST, TyDi QA, FineWeb-Edu, 2WikiMultihopQA, MuSiQue, MQuAKE, PopQA, Wikidata5M, GSM8K, SVAMP, MathQA y CRUXEval, ademas de recursos lexicos como WordNet, CMUdict, ChartQA, DROP, HotpotQA y varios WordNets multilingues. El autor no publica detalles sobre la funcion de perdida, el regimen de entrenamiento ni si hubo ajuste por refuerzo.

## Capacidades

- Lectura de activaciones en una unica posicion sobre las capas finales de Inkling-2-Mini.
- Transformacion del estado en ejecucion y de bloques previos para seis visitas (42 a 47).
- Limpieza de vocabulario mediante dos tablas de enteros.
- Integracion con el codigo de Phase 2 lens y con el modelo base Inkling-2-Mini.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling por si mismo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar los adaptadores para leer conceptos en posiciones concretas de Inkling-2-Mini y estudiar como se representan internamente.
- Reproduccion de experimentos del Looped Lens Challenge: los seis adaptadores de visitas 42 a 47 permiten replicar lecturas del esquema de lens propuesto por NDIF.
- Analisis de representaciones en modelos looped: comparar las lecturas entre visitas para detectar deriva de conceptos a lo largo de las iteraciones.
- Depuracion de vocabulario: aplicar las tablas de limpieza en enteros para normalizar tokens antes de interpretar resultados.
- Docencia y formacion: emplear el conjunto como ejemplo practico de sondas de activacion con nnsight en un modelo base publico.
- Auditoria exploratoria: identificar si una lectura nombra un concepto tardio o pierde un concepto, como advertencia de sesgo en la sonda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los adaptadores son FP32 en CPU y el repositorio ocupa 0,3 GB, por lo que la inferencia de las sondas puede ejecutarse en CPU sin GPU dedicada.
- El modelo base Inkling-2-Mini requiere su propio hardware, no especificado en la informacion disponible.
- No se indica si cabe en GPU de consumo; depende del modelo base.
- Opciones de despliegue: integracion con el codigo Phase 2 lens y con nnsight; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bleep lite-6 (este) | Adaptadores de sonda | No disponible | No disponible | MIT (componente) | Hugging Face |
| Inkling-2-Mini | Modelo base | No disponible | No disponible | No disponible | Hugging Face |
| Otras sondas de interpretabilidad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Una lectura puede perder un concepto o nombrar una respuesta posterior; debe tratarse como sonda de interpretabilidad, no como fuente de verdad.
- El repositorio no incluye parametros del backbone, estado del optimizador, registros de entrenamiento, casos de evaluacion ni credenciales.
- El componente depende del codigo Phase 2 lens y del modelo base Inkling-2-Mini; sin ellos no es funcional.
- Las fuentes de datos empleadas tienen licencias diversas (GPL-3.0, CC BY-SA 4.0, CC BY-SA 3.0, CC BY 3.0, WordNet) cuyos terminos pueden afectar a los parametros aprendidos; el autor no resuelve esa cuestion.
- No es apto para generacion de texto, atencion al cliente, codigo en produccion ni tareas generativas.
- No hay informacion sobre sesgos, alucinacion ni cobertura idiomatica del componente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bleepest/phase2-v2-lite6
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- CMUdict: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- DROP: https://huggingface.co/datasets/ucinlp/drop
- HotpotQA: https://hotpotqa.github.io/
- Open Dutch WordNet: https://github.com/omwn/omw-data/tree/main/wns/nld
- OpenWN-PT: https://github.com/omwn/omw-data/tree/main/wns/por
- MultiWordNet: https://github.com/omwn/omw-data/tree/main/wns/ita
