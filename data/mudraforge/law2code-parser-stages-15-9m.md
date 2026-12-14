# MudraForge/law2code-parser-stages-15.9m

## Resumen

MudraForge `law2code-parser-stages-15.9m` es una pila de cuatro etapas neuronales supervisadas (15.933.743 parametros en total) disenada para convertir texto estatutario en representaciones estructuradas tipo AST y codigo Catala. Lo desarrolla MudraForge como componente downstream del proyecto law2code, cuyo objetivo es transformar lenguaje legal (en particular normativa fiscal y corporativa) en codigo ejecutable y verificable. Frente a los grandes modelos generativos, este sistema apuesta por una arquitectura modular y ligera, con etapas especializadas que se encadenan de forma determinista.

El modelo no es un LLM generativo: es un stack de parsers neuronales de proposito especifico. La etapa 1 extrae constantes y operadores estatutarios (importes, tipos, fechas, duraciones, terminos definidos, referencias cruzadas); la etapa 1.5 se especializa en operandos algebraicos y condiciones Catala; la etapa 2 factoriza el estatuto en clausulas ejecutables; y la etapa 2B refina los limites de clausula. Todo ello se complementa con una etapa 3 determinista (critico de reflexion y emisor Catala/AST) que no requiere pesos neuronales.

Su relevancia actual radica en dos factores: por un lado, la licencia Apache 2.0 y el tamano reducido (repo de 0,1 GB) lo hacen desplegable en entornos modestos; por otro, incorpora aprendizaje continuo mediante bancos de prototipos versionados por mes (`YYYY-MM`), lo que permite actualizar el conocimiento normativo sin reentrenar los pesos base. Esta pensado para pipelines de legal-tech, regtech y automatizacion de cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stack de parsers neuronales multi-etapa (encoder compartido + cabezas de etiquetado BILOU y punteros de limites); etapa 3 determinista |
| Parametros totales | 15.933.743 (Stage 1: 4,62 M; Stage 1.5: 6,26 M; Stage 2: 4,58 M; Stage 2B: 0,47 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de la disposicion estatutaria de entrada) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos PyTorch (.pt) y exportaciones ONNX |
| Idiomas soportados | no disponible (corpus de entrenamiento: disposiciones estatutarias de EE. UU., incluido el Internal Revenue Code) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento

El sistema es una cascada de cuatro modulos neuronales con un encoder de linaje comun (inicializado desde `law2code-tax-t1-encoder`, compatible con `law2code-corporate-f1-encoder`). La etapa 1 recibe IDs de token (palabra/caracter/subpalabra), geometria de discurso de 36 dimensiones e indices de clausula, y emite estados ocultos de 256 dimensiones y log-probabilidades sobre 37 etiquetas BILOU que cubren 9 clases (`MONEY`, `RATE`, `DATE`, `DURATION`, `COUNT`, `ACTOR_SCOPE`, `DEFINED_TERM`, `OP`, `XREF`). La etapa 1.5 anade una condicion de 10 canales procedentes de la etapa 1 y clasifica operandos y condiciones en cuatro ramas raiz Catala (`NUMERIC_METRIC`, `CATEGORY_FILTER`, `DOC_POINTER`, `COMPLIANCE_ATTESTATION`), con 17 etiquetas de salida y un router de entropia (umbral H >= 0,50) que deriva frases fuera de distribucion a revision humana mediante memoria de prototipos.

La etapa 2 consume las 41 etiquetas combinadas de las etapas 1 y 1.5 y factoriza el estatuto en ambitos de clausula (`COND`, `EXCEPTION`, `RULE_EFFECT`, `INLINE_DEF`), produciendo representaciones de clausula y logits de ancla de inicio y fin. La etapa 2B es un refinador de punteros de 0,47 M de parametros que ajusta los limites en una ventana de +/-6 tokens. El entrenamiento es supervisado sobre 250 disposiciones estatutarias anotadas (`ground_truth_250.json`, 2,33 MB), evaluado con validacion cruzada de 5 pliegues y entrenamiento sobre corpus completo; la evaluacion fuera de distribucion usa 7 disposiciones no vistas del Internal Revenue Code (`sara_gold_eval_20.json`, 951 spans atomicos y 137 spans de operando). El aprendizaje continuo se implementa mediante instantaneas de memoria episodica (M1/M1.5/M2) y bancos de prototipos `teach-leaf` versionados por mes, que permiten actualizar el comportamiento sin reentrenar los pesos. Las exportaciones ONNX presentan diferencias maximas frente a PyTorch del orden de 1e-05 a 3e-05.

## Capacidades

- Extraccion de entidades estatutarias: importes monetarios, tipos, fechas, duraciones, recuentos, ambitos de actor, terminos definidos, operadores y referencias cruzadas.
- Etiquetado de secuencias con esquema BILOU (37 etiquetas en la etapa 1, 17 en la etapa 1.5).
- Extraccion de operandos algebraicos y condiciones en cuatro ramas Catala.
- Factorizacion de estatutos en clausulas ejecutables con condiciones, excepciones, efectos de regla y definiciones en linea.
- Refinamiento de limites de clausula a nivel de token.
- Enrutamiento de casos fuera de distribucion a revision humana mediante umbral de entropia y memoria de prototipos.
- Emision determinista de AST y codigo Catala (etapa 3, sin pesos neuronales).
- Aprendizaje continuo sin reentrenamiento: actualizacion de bancos de prototipos `teach-leaf`.
- Inferencia en PyTorch y ONNX Runtime con paridad numerica verificada.
- No soporta tool calling, function calling, agentes generativos, vision, audio ni modo de razonamiento explicito; no es un modelo conversacional.

## Casos de uso

- Conversion de normativa fiscal a codigo Catala: el stack transforma disposiciones del Internal Revenue Code en AST y codigo Catala ejecutable, lo que permite auditar reglas tributarias de forma programatica. La etapa 3 determinista garantiza que la emision sea reproducible.
- Automatizacion de cumplimiento normativo (regtech): a partir de un texto legal, las etapas 1 y 1.5 identifican importes, tipos, plazos y condiciones de cumplimiento, que pueden alimentar motores de reglas o sistemas de alerta.
- Extraccion de terminos definidos y referencias cruzadas: util para construir grafos de dependencias entre articulos y detectar referencias obsoletas tras una reforma normativa.
- Generacion de clausulas condicionales ejecutables: la etapa 2 factoriza excepciones y condiciones en ambitos separados, lo que facilita la generacion de arboles de decision legales verificables.
- Revision asistida de contratos y politicas internas: el refinador de limites (etapa 2B) permite segmentar documentos en clausulas con precision de token, base para herramientas de comparacion y versionado.
- Actualizacion mensual de normativa sin reentrenar: los bancos de prototipos versionados por `YYYY-MM` permiten incorporar cambios de la Ley de Presupuestos o reformas estatutarias mediante aprendizaje continuo ligero.
- Despliegue en entornos con recursos limitados: al ser un stack de 15,9 M de parametros y 0,1 GB de repo, puede ejecutarse en CPU o GPU de gama baja dentro de pipelines de legal-tech, con exportacion ONNX para integracion en servicios.
- Investigacion en parsing legal estructurado: sirve como baseline reproducible para experimentos de extraccion de informacion juridica y evaluacion de tecnicas de aprendizaje continuo.

## Benchmarks y rendimiento

Resultados internos publicados por el autor (no comparables directamente con benchmarks estandar como MMLU o HumanEval, ya que la tarea es parsing estatutario):

| Etapa | Metrica | Valor |
|---|---|---|
| Stage 1 | F1 exacto OOF ciego (5 pliegues) | 91,97 % (P 90,48 %, R 93,52 %) |
| Stage 1 | F1 exacto corpus completo | 99,17 % (relajado 99,36 %, P 99,26 %, R 99,08 %) |
| Stage 1.5 | F1 no tipado pliegue 1 ciego (IoU@50) | 85,41 % (`NUMERIC_METRIC` 88,2 %, `COMPLIANCE_ATTESTATION` 76,2 %, router 94,8 %, hoja Catala exacta 97,3 %) |
| Stage 1.5 | F1 exacto corpus completo | 98,52 % (P 97,49 %, R 99,57 %, hoja Catala exacta 97,6 %) |
| Stage 2 | F1 IoU@50 corpus completo | 97,05 % (exacto 87,73 %, P 95,0 %, R 99,2 %) |
| Stage 2B | F1 exacto refinado | 94,93 % (+7,20 sobre 87,73 % base, solapamiento 97,05 %, 0,0 % perdida de recall) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para los 15,93 M de parametros (los ficheros .pt suman aproximadamente 66 MB; los ONNX, entre 17,6 y 22,9 MB por etapa). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: si, en todas las gamas actuales, e incluso en entornos embebidos.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (exportaciones verificadas con diferencias de 1e-05 a 3e-05), integracion en servicios Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de parsing estatutario con estas caracteristicas especificas (stack multi-etapa de ~16 M de parametros para Catala/AST). Como referencia de categoria, se puede comparar con enfoques genericos:

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| law2code-parser-stages-15.9m | 15,93 M | Parsers neuronales multi-etapa + emisor determinista | no disponible | Apache 2.0 | Hugging Face |
| LLM generico de 7-8 B (p. ej. familia Llama o Mistral) | 7-8 B | Generacion autoregresiva con prompting | 8 K-128 K | licencias variables | Hugging Face |
| Modelos NER legales especializados | 100 M-500 M | Etiquetado de secuencias de una sola etapa | 512-2 K tokens | Apache 2.0 / MIT | Hugging Face |

La comparacion directa no es posible porque los benchmarks publicados son internos y especificos del corpus del autor. Los LLM genericos ofrecen mayor flexibilidad conversacional pero menor determinismo y mayor coste computacional; los NER legales de una etapa no producen AST ni codigo Catala.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido: 250 disposiciones anotadas y evaluacion fuera de distribucion con solo 7 disposiciones del Internal Revenue Code. La generalizacion a otras jurisdicciones o tradiciones legales no esta demostrada.
- Idiomas soportados no documentados; el material disponible sugiere un sesgo hacia normativa estadounidense en ingles.
- Riesgo de alucinacion estructural: aunque las etapas son discriminativas, la etapa 3 determinista puede emitir AST incorrectos si las etapas previas cometen errores de segmentacion o clasificacion.
- Las metricas de corpus completo (99,17 % en Stage 1) no son comparables con las de validacion cruzada ciega (91,97 %); existe riesgo de sobreajuste al corpus de 250 disposiciones.
- El router de entropia (umbral H >= 0,50) deriva casos a revision humana, lo que implica que el sistema no es completamente autonomo en produccion.
- No soporta tool calling, agentes, vision ni audio; no debe emplearse como sustituto de un LLM conversacional.
- Dependencia de la memoria de prototipos `teach-leaf` para el aprendizaje continuo: su actualizacion incorrecta puede degradar el comportamiento sin que los pesos base lo reflejen.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud legal de las salidas; no debe usarse como asesoramiento juridico sin revision humana.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ausencia de validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MudraForge/law2code-parser-stages-15.9m
- Demo live law2code: https://huggingface.co/spaces/yamero999/law2code
- Encoder de linaje Tax T1: https://huggingface.co/MudraForge/law2code-tax-t1-encoder
- Encoder compatible Corporate F1: https://huggingface.co/MudraForge/law2code-corporate-f1-encoder
