# MudraForge/law2code-NeuSym-MuStage-Parser-F1

## Resumen

MudraForge NeuSym MuStage Parser F1 es un modelo de etiquetado de tokens (token-classification) disenado especificamente para el analisis estructural de textos legales y financieros en ingles. Lo desarrolla MudraForge y forma parte de una arquitectura neuro-simbolica denominada NeuSym, que combina percepcion neuronal con compilacion simbolica determinista para extraer entidades y relaciones de estatutos corporativos, comerciales y financieros (Companies Act, IBC, SEBI, Internal Revenue Code, entre otros).

El modelo resuelve un problema concreto: la traduccion de lenguaje legal en codigo formalmente verificable (DSL Catala, solvers SMT, motores de reglas) exige precision matematica, y los modelos generativos introducen alucinaciones estocasticas mientras que los etiquetadores monolíticos sufren degradacion de etiquetas. NeuSym aborda esto mediante un Concept Bottleneck Model basado en prototipos (Proto-CBM) que proyecta tokens en subespacios metricos de 32 dimensiones, garantizando interpretabilidad geometrica y decisiones acotadas por similitud a ejemplares.

La arquitectura MuStage reparte la tarea entre tres micro-especialistas (cantidades y terminos definidos, referencias cruzadas legislativas y operadores deonticos) que suman menos de 820K parametros totales. El modelo se distribuye como checkpoint PyTorch (`.pt`) y esta pensado para infraestructura de compliance y legal-tech donde la determinacion y la auditabilidad son requisitos criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica: Proto-CBM (Concept Bottleneck Model basado en prototipos) con ensemble de tres micro-especialistas (MuStage) |
| Parametros totales | Menos de 820K (817K segun la model card) |
| Parametros activos | No aplica (no es MoE; ensemble de tres micro-especialistas) |
| Longitud de contexto | No disponible (procesa ventanas de contexto a nivel de token; longitud exacta no especificada) |
| Tipos de cuantizacion | No disponible (pesos binarios de 6.5 MB; no se documentan esquemas de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); tres checkpoints: `stage1_micro_qty_term_pure_v1.pt`, `stage1_micro_xref_pure_v1.pt`, `stage1_micro_op_pure_v1.pt` |

## Arquitectura y entrenamiento

El modelo implementa el paradigma NeuSym, que separa la percepcion neuronal continua de la compilacion simbolica discreta. Cada especialista es un Proto-CBM: un encoder localizado proyecta tokens y contextos de ventana en subespacios metricos L2-normalizados de 32 dimensiones, donde las preguntas estatutarias se evaluan contra prototipos positivos y negativos aprendidos (M prototipos YES frente a M NO, incluyendo foils de casi-acierto). La decision queda acotada por similitud geometrica a ejemplares, lo que proporciona interpretabilidad inherente y permite auditar el prototipo ganador y el margen de similitud.

El ensemble MuStage divide el ciclo de parsing en tres micro-especialistas acotados: S1A-M1 extrae cantidades monetarias, tasas, fechas, duraciones, conteos y terminos definidos; S1A-M2 reconoce referencias cruzadas legislativas multinivel (secciones, subsecciones, clausulas, provisos, anexos) sin gazetteers de titulos predefinidos; S1A-M3 clasifica 18 opcodes estatutarios (`OP`), distinguiendo obligaciones (`shall`, `must`) de autorizaciones (`may`), comparadores relacionales (`within`, `not exceeding`, `more than`) y junturas de excepcion (`unless`, `provided that`). La compilacion simbolica posterior convierte las representaciones candidatas en nodos AST formalmente tipados mediante invariantes de frontera y protocolos de consenso en dos fases.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card enfatiza que el pipeline opera sin expresiones regulares y sin diccionarios de clase abierta hardcodeados.

## Capacidades

- Extraccion determinista de entidades legales: importes monetarios (`MONEY`), tasas y porcentajes (`RATE`), fechas (`DATE`), plazos (`DURATION`), conteos (`COUNT`) y terminos definidos (`DEFINED_TERM`).
- Reconocimiento de referencias cruzadas legislativas multinivel (`XREF`) sin gazetteers predefinidos.
- Clasificacion de modalidades deonticas y operadores relacionales en 18 opcodes (`OP`).
- Token-classification con salida interpretable: identificador del prototipo ganador y margen de similitud para verificacion auditable.
- Determinismo completo: ejecucion reproducible sin muestreo estocastico.
- Latencia de microsegundos a nivel de token y forward neuronal por debajo de 150 ms.
- Capacidad de alimentar pipelines de compilacion a codigo formal (Catala DSL, solvers SMT, motores de reglas).
- No soporta tool calling ni function calling en el sentido de los LLM generativos; su funcion es la extraccion estructurada.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Compilacion de estatutos a codigo verificable: el modelo extrae cantidades, plazos y referencias cruzadas que alimentan un compilador hacia Catala DSL o restricciones SMT, permitiendo verificar formalmente el cumplimiento de normativa corporativa.
- Auditoria de compliance regulatorio: dado que cada prediccion expone el prototipo ganador y el margen, un auditor puede reconstruir por que un termino se clasifico como obligacion o como autorizacion discrecional.
- Extraccion de umbrales financieros en informes regulatorios: S1A-M1 identifica caps y floors monetarios y tasas escalonadas en textos del Companies Act o del Internal Revenue Code para alimentar motores de reglas empresariales.
- Analisis de estructura normativa en legal-tech: S1A-M2 resuelve citas jerarquicas entre secciones, provisos y anexos, lo que permite construir grafos de dependencia normativa sin mantenimiento de diccionarios.
- Deteccion de obligaciones y excepciones en contratos comerciales: S1A-M3 distingue `shall` de `may` y aísla clausulas `unless` o `provided that`, util para sistemas de gestion de riesgos contractuales.
- Preprocesado en pipelines de document understanding legal: al ser un modelo de 817K parametros con latencia de 124 ms neuronales, puede desplegarse como etapa de bajo coste en un pipeline mayor que luego invoque modelos generativos solo para tareas de sintesis.
- Enriquecimiento de bases de datos regulatorias: clasificacion masiva de corpus estatutarios para etiquetar terminos definidos y referencias cruzadas con salida determinista y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de eficiencia: 817K parametros totales, 6.5 MB de binario, menos de 180 MB de VRAM, 124.0 ms de latencia neuronal y 338.4 ms de latencia extremo a extremo por provision.

## Requisitos de hardware

- VRAM estimada: menos de 180 MB segun la model card, lo que permite ejecucion en practicamente cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 1 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100 funcionan sobradamente).
- Cabe en GPU consumer: si, con margen amplio; tambien es viable en CPU dado el tamano de 6.5 MB.
- Opciones de despliegue: los pesos son checkpoints PyTorch (`.pt`); no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, que estan orientados a LLM generativos. El despliegue previsible es via PyTorch directamente o mediante un servidor de inferencia personalizado.
- Latencia y throughput: 124.0 ms de forward neuronal y 338.4 ms extremo a extremo por provision; clasificacion a escala de microsegundos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MudraForge NeuSym MuStage Parser F1 | 817K | No disponible | Proto-CBM neuro-simbolico, determinista | Apache 2.0 | Hugging Face |
| LegalBERT | 110M | 512 tokens | Transformer monolítico de etiquetado | Apache 2.0 (variantes) | Hugging Face |
| RoBERTa base | 125M | 512 tokens | Transformer monolítico de etiquetado | MIT | Hugging Face |
| GPT-4 / LLaMA (generativos) | 7B–70B+ | Variable | Generacion autoregresiva estocastica | Propietaria / variable | API / Hugging Face |

La comparativa cualitativa de la model card situa a NeuSym MuStage con menor huella (817K parametros frente a 110M–350M de los etiquetadores genericos y 7B–70B de los generativos), menor latencia (124 ms frente a 300–800 ms y 1.500–4.000 ms) y determinismo completo, a costa de estar especializado exclusivamente en parsing estatutario en ingles.

## Limitaciones y advertencias

- Especializacion estrecha: solo cubre parsing estatutario corporativo, comercial y financiero; no es un modelo de proposito general.
- Idioma: unicamente ingles; no soporta castellano ni otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo; el rendimiento depende de la representatividad de los prototipos aprendidos respecto a las jurisdicciones cubiertas.
- Riesgo de alucinacion: bajo por diseno (salida determinista y acotada por prototipos), pero puede producir falsos positivos o negativos en textos con estructuras normativas no vistas durante el entrenamiento.
- Limitaciones de contexto: la longitud de ventana no esta especificada; textos muy largos requeriran segmentacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento normativo del dominio de aplicacion.
- Caveat para produccion: la ausencia de benchmarks publicados impide validar el rendimiento frente a alternativas; se recomienda evaluacion propia sobre el corpus objetivo antes de desplegar.
- No es un modelo generativo: no produce texto ni razonamiento en lenguaje natural; su salida son etiquetas de token y representaciones para compilacion simbolica.

## Enlaces

- Hugging Face: https://huggingface.co/MudraForge/law2code-NeuSym-MuStage-Parser-F1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
