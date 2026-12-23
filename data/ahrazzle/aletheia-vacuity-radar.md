# ahrazzle/aletheia-vacuity-radar

## Resumen

Aletheia Vacuity Radar es un micro-modelo clasificador de 667.215 parametros desarrollado por Moissanite Labs / Foundation-0 (bajo el identificador `ahrazzle`), disenado para detectar vaciedad en pruebas y demostraciones formales escritas en Python y Lean 4. Su proposito es senalar fragmentos de codigo que parecen superar una verificacion pero no demuestran nada real: tautologias, tests saltados, asserts vacios, escapes por axiomas, mocks que anulan la comprobacion y otras ocho clases nombradas, ademas de localizar las lineas sospechosas.

El modelo combina caracteristicas estructurales por linea con un bag-of-ngrams hasheado de 768 dimensiones, procesado mediante convoluciones dilatadas y atencion aditiva por linea. Se distribuye en INT8 con carga sin pickle, funciona exclusivamente en CPU y esta pensado como herramienta de triaje previo a revision, no como sustituto de verificadores deterministas como AST o comprobadores estaticos de Lean.

Su relevancia actual radica en que ocupa un nicho poco cubierto: modelos ultraligeros (0,66 MiB) que caben en cualquier entorno de integracion continua y que abordan un problema especifico de calidad de pruebas y demostraciones formales, con licencia Apache 2.0 y sin dependencia de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador neuronal con convoluciones 1D dilatadas (dilation=1, 2) y atencion aditiva por linea, combinando features estructurales por linea (40 dim) con bag-of-ngrams hasheado (768 dim) |
| Parametros totales | 667.215 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Snippets de hasta 48 lineas |
| Tipos de cuantizacion | INT8 (pesos por canal simetricos de 8 bits en JSON base64; sesgos y normalizacion en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON base64 empaquetado sin pickle (`m2_radar_int8.json`), con verificacion dual SHA256SUMS y metadatos de config.json |

## Arquitectura y entrenamiento

El modelo procesa cada snippet bajo dos vistas complementarias. Por un lado, cada linea se describe mediante 40 caracteristicas estructurales, palabras clave y fragmentos de tokens hasheados, que se procesan con dos capas de convoluciones 1D dilatadas (dilation=1 y dilation=2) para ampliar el campo receptivo sin incrementar el numero de conexiones. Por otro lado, el snippet completo se representa como un bag-of-ngrams hasheado de 768 dimensiones que combina caracteres de 3 a 5 gramos y tokens. Una atencion aditiva aprendida asigna una puntuacion por linea, lo que permite localizar los tramos sospechosos y no solo emitir una etiqueta global.

El entrenamiento se realizo sobre 1.915 snippets con particiones estrictamente disjuntas por repositorio, fichero y contenido (637 de entrenamiento, 639 de validacion, 639 de prueba). La taxonomia cubre 12 clases de vaciedad mas una clase `CLEAN`, con etiquetas explicitas de abtencion (`CLEAN`, `SUSPECT`, `UNCERTAIN`). Como control, la misma arquitectura entrenada con etiquetas permutadas alcanza solo 0,0418 de Macro-F1, lo que indica que el rendimiento no proviene unicamente de la capacidad del modelo. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de snippets de Python y Lean 4 en 12 clases de vaciedad mas `CLEAN`.
- Localizacion de lineas sospechosas mediante atencion aditiva, con 99,07% de Top-3 en el conjunto de prueba anotado con spans (n=428).
- Deteccion de patrones adversariales ofuscados: tautologias, pass hardcodeados, tests saltados, asserts vacios, escapes por axiomas, mocks que anulan comprobaciones, gaming de metricas y otras clases nombradas.
- Abtencion explicita mediante etiquetas `CLEAN`, `SUSPECT` y `UNCERTAIN`.
- Inferencia en CPU sin GPU, con dependencias minimas (Python 3, torch CPU, numpy).
- Carga fail-closed sin pickle: apertura con `O_NOFOLLOW` y verificacion de checksums y metadatos.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Triaje de diffs en revision de codigo: antes de que un revisor humano examine un pull request, el modelo puede puntuar cada snippet modificado y senalar lineas sospechosas de tests vacios o asserts triviales, reduciendo el tiempo de revision en repositorios con muchos cambios pequenos.
- Auditoria de pruebas en pipelines de CI: integrado como paso previo a la ejecucion de la suite, el modelo puede marcar tests que pasan pero no comprueban nada, con latencia de milisegundos que no penaliza el tiempo total del pipeline.
- Revision de demostraciones Lean 4: en proyectos de formalizacion, el modelo puede priorizar ficheros con posibles axiomas de escape o tacticas que cierran objetivos sin demostrar el contenido, antes de pasar el comprobador estatico de Lean.
- Deteccion de gaming de metricas: en entornos de evaluacion automatizada, el modelo puede identificar codigo de evaluacion manipulado (mocks excesivos, hardcoded pass, tests saltados) que inflaria resultados sin validar el comportamiento real.
- Filtrado en conjuntos de datos de codigo: al construir datasets de entrenamiento o evaluacion, el modelo puede descartar snippets con pruebas vacias que contaminarian la calidad del corpus.
- Analisis de seguridad en entornos con restricciones de hardware: al ejecutarse en CPU con 0,66 MiB y sin pickle, es adecuado para entornos aislados o air-gapped donde no se permite cargar modelos grandes ni deserializacion insegura.
- Formacion y docencia: como herramienta ligera para ensenar a estudiantes a reconocer pruebas que no prueban nada, mostrando las lineas concretas que disparan la sospecha.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (global) | 0,9109 |
| Macro-AUROC (global) | 0,9928 |
| Recall en casos ofuscados | 0,9451 (vs 0,1154 de baseline regex) |
| Precision en casos ofuscados | 0,8075 (objetivo predeclarado 0,85, no alcanzado) |
| Localizacion Top-3 de lineas | 99,07% (n=428) |
| F1 en casos reales no ofuscados | 0,7425 (vs 0,9403 de baseline TF-IDF lineal) |
| Tasa de falsos positivos en casos limpios | 0,1943 (vs 0,0332 de baseline TF-IDF lineal) |
| Control con etiquetas permutadas | Macro-F1 0,0418 |
| Concordancia FP32 vs INT8 | 1,0000 (max_abs_err = 0,006188) |
| Latencia p50 / p99 (CPU i9-11900H) | 3,0611 ms / 7,2306 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo no es un LLM generativo sino un clasificador especializado.

## Requisitos de hardware

- VRAM: 0 (inferencia exclusivamente en CPU).
- Tamano en disco: 0,6592 MiB para los pesos INT8.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU consumer; medido en Intel Core i9-11900H.
- Dependencias: Python 3, torch (CPU) y numpy.
- Opciones de despliegue: carga directa desde JSON base64 con el codigo del repositorio Aletheia; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de este tipo).
- Latencia: 3,0611 ms en p50 y 7,2306 ms en p99 para snippets de hasta 48 lineas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia Vacuity Radar | 667.215 | 48 lineas | Clasificador de vaciedad en Python/Lean 4 | Apache 2.0 | Hugging Face |
| Baseline regex (mencionado en la model card) | No aplica | No aplica | Reglas | No disponible | Referencia interna |
| Baseline TF-IDF lineal (mencionado en la model card) | No disponible | No disponible | Clasificador lineal | No disponible | Referencia interna |
| Verificadores estaticos (AST, Lean checker) | No aplica | No aplica | Analisis determinista | Variable | Herramientas estandar |

No se conocen modelos publicos comparables de la misma categoria (clasificadores ultraligeros de vaciedad en pruebas y demostraciones formales) en la informacion disponible. Los unicos puntos de comparacion citados son los baselines internos regex y TF-IDF lineal de la propia model card.

## Limitaciones y advertencias

- Precision en casos ofuscados de 0,8075, por debajo del objetivo predeclarado de 0,85.
- En casos reales no ofuscados, el baseline TF-IDF lineal supera al modelo (F1 0,9403 frente a 0,7425) y tiene una tasa de falsos positivos mucho menor (0,0332 frente a 0,1943), lo que sugiere que el modelo esta optimizado para adversarial/obfuscado y puede sobrerreaccionar en codigo limpio.
- No sustituye a verificadores deterministas: la propia model card indica que AST, comprobadores estaticos de Lean y harnesses de mutacion siguen siendo la autoridad de aceptacion o rechazo.
- Ventana limitada a snippets de hasta 48 lineas; no procesa ficheros completos ni contexto entre ficheros.
- Solo soporta ingles en su etiquetado y documentacion; los identificadores de codigo son independientes del idioma, pero no hay validacion multilingue.
- Modelo con 72 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos y falsos negativos) en patrones no representados en el entrenamiento.
- La model card esta truncada en la informacion proporcionada (la lista de clases se corta en `V0`), por lo que no se dispone del listado completo de las 12 clases.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/aletheia-vacuity-radar
- Variante INT8 referenciada: https://huggingface.co/ahrazzle/Aletheia-VacuityRadar-INT8-mlabs
- Coleccion de especialistas Aletheia: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Repositorio GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/Aletheia-VacuityRadar-INT8-mlabs/blob/main/LICENSE
