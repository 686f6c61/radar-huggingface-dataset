# arkapravac366/synapse-x-cpos-verification-engine

## Resumen

Synapse-X CPoS Verification Engine es un clasificador tabular, empaquetado como artefacto `joblib`, disenado para verificar la autoria cognitiva de codigo Python y distinguir entre salidas generadas por IA y codigo escrito por ingenieros humanos. Lo desarrolla el usuario de Hugging Face arkapravac366 y se presenta como un modulo de integridad de codigo para auditoria institucional, orientado a entornos academicos y de contratacion tecnica.

A diferencia de los detectores de texto generico, el sistema no analiza tokens de lenguaje natural sino caracteristicas estructurales extraidas del arbol de sintaxis abstracta (AST) de Python: profundidad de anidamiento, complejidad ciclomatica, densidad sintactica y proporcion de comentarios. El modelo subyacente es un Random Forest con ponderacion de clases, entrenado sobre algo mas de 940 unidades de codigo procedentes del benchmark HumanEval y de bibliotecas open source como `requests`, `flask`, `click`, `jinja2`, `werkzeug` y `scikit-learn`.

La propuesta es relevante en el contexto actual de proliferacion de codigo generado por LLM en entornos educativos y procesos de seleccion, donde los detectores basados en texto fallan por fragilidad ante renombrado de variables y por falsos positivos en codigo boilerplate. El modelo declara inferencia en CPU con latencia de milisegundos y despliegue on-premise sin dependencias de nube, aunque el repositorio no contiene pesos en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest con optimizacion estratificada balanceada (clasificador tabular sobre caracteristicas AST) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; procesa unidades de codigo funcionales) |
| Tipos de cuantizacion | no disponible (artefacto `joblib`; el autor menciona "model artifact cuantizado" sin detallar el esquema) |
| Idiomas soportados | en (etiqueta declarada); el analisis es sobre codigo Python, no sobre lenguaje natural |
| Licencia | other (sin terminos concretos publicados) |
| Formato de pesos | joblib (`synapse_x_cpos_core.joblib`) |

## Arquitectura y entrenamiento

El modelo no es una red neuronal ni un transformer: es un clasificador tabular de tipo Random Forest que opera sobre ocho caracteristicas deterministas extraidas con el modulo estandar `ast` de Python. Las variables son `ast_node_count`, `ast_max_depth`, `cyclomatic_complexity`, `code_lines`, `comment_ratio`, `ast_density` (nodos AST divididos entre lineas ejecutables), `function_count` y `market_weighted_complexity`, esta ultima una complejidad ciclomatica ponderada por coeficientes derivados de 21 fuentes de noticias tecnicas y empleo.

El corpus de entrenamiento comprende mas de 940 unidades de codigo de produccion. La clase 0 (salidas de IA) se nutre de implementaciones del benchmark HumanEval de OpenAI; las clases 1 y 2 (codigo humano procedimental y arquitecturas heuristicas avanzadas) se extraen de modulos de `psf/requests`, `pallets/click`, `pallets/flask`, `urllib3`, `jinja2`, `werkzeug` y `scikit-learn`. La validacion se realizo con validacion cruzada estratificada de 5 folds sobre particiones de entrenamiento puras, con ponderacion inversamente proporcional de clases y sin inyeccion de ruido sintetico (el autor prohibe explicitamente `np.random` en el pipeline). No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa, que no aplican a esta familia de modelo.

## Capacidades

- Clasificacion de codigo Python en tres clases: artefactos de mimetismo sintactico (clase 0), constructores procedimentales deterministas (clase 1) y arquitectos heuristicos cognitivos (clase 2).
- Extraccion determinista de caracteristicas AST sin dependencia de tokenizacion de lenguaje natural.
- Robustez declarada frente a renombrado de variables y reformateo superficial del codigo.
- Deteccion de artefactos tipicos de LLM, como proporcion elevada de comentarios explicativos frente a codigo funcional.
- Inferencia en CPU con latencia de milisegundos, sin GPU.
- Despliegue on-premise y air-gapped mediante microservicio FastAPI y contenedor Docker.
- Integracion via webhook HTTP con portales LMS universitarios.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Solo procesa codigo Python; no hay soporte multilingue de programacion declarado.

## Casos de uso

- Verificacion de autoria en entregas academicas: el motor se integra en el portal del LMS mediante webhook y clasifica cada entrega Python, marcando como clase 0 las salidas de IA no verificadas para revision manual del docente.
- Triaje en procesos de seleccion tecnica: las pruebas tecnicas enviadas por candidatos se procesan en lote y se ordenan por clase estructural, permitiendo a los reclutadores priorizar revisiones sobre codigo con senales de mimetismo sintactico.
- Auditoria de repositorios internos: un equipo de ingenieria puede ejecutar el clasificador sobre commits o modulos para detectar bloques de codigo volcados por asistentes sin revision, como paso previo a la revision de codigo.
- Deteccion de boilerplate generado en pipelines de CI: integrado como check no bloqueante, el motor senala ficheros con `comment_ratio` anomalo y baja densidad AST para que el revisor humano decida.
- Investigacion sobre atribucion de codigo: el conjunto de caracteristicas deterministas y auditables permite reproducir experimentos sobre deteccion de codigo generado sin depender de modelos caja negra.
- Cumplimiento y privacidad de datos de estudiantes: al ejecutarse on-premise y sin llamadas a APIs externas, encaja en instituciones con requisitos estrictos de residencia de datos.
- Formacion de evaluadores: el desglose de caracteristicas por clase sirve como material didactico para explicar que senales estructurales diferencian codigo humano de codigo generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona validacion cruzada estratificada de 5 folds y una "distribucion de importancia de caracteristicas auditable", pero no incluye valores numericos de exactitud, precision, recall ni F1, ni comparaciones cuantitativas con otros detectores.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es en CPU.
- GPU recomendadas: ninguna; el autor declara inferencia en CPU a nivel de milisegundos.
- GPU de consumo: irrelevante para este modelo, al no ser una red neuronal.
- Memoria RAM: no disponible; un Random Forest sobre ocho caracteristicas y 940 muestras de entrenamiento ocupa un espacio reducido, pero el autor no publica cifras.
- Opciones de despliegue: FastAPI como microservicio, contenedor Docker on-premise, carga del artefacto con `joblib` y descarga via `huggingface_hub`.
- Latencia y throughput: el autor afirma latencia de milisegundos por unidad de codigo en CPU; no se publican medidas de throughput ni percentiles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synapse-X CPoS | Clasificador tabular (Random Forest) | Caracteristicas AST deterministas | No aplica | other | Repositorio Hugging Face, pesos no presentes en el momento de la consulta |
| Detectores de codigo basados en LLM (p. ej. clasificadores fine-tuned) | Transformer | Tokens de codigo y texto | Depende del modelo base | Variable | Amplia, pero con mayor coste computacional |
| Detectores de plagio estructural (p. ej. MOSS, JPlag) | Algoritmos de similitud | Comparacion entre pares de codigo | No aplica | Variable | Herramientas establecidas en ambito academico |
| Clasificadores de texto generado (p. ej. GPTZero y similares) | Modelos NLP | Perplejidad y patrones de texto | No aplica a codigo | Propietaria | Servicios comerciales |

La comparativa directa con cifras no esta disponible: el autor no publica resultados frente a alternativas. Frente a MOSS o JPlag, la diferencia conceptual es que Synapse-X clasifica autoria estructural en lugar de comparar similitud entre entregas; frente a clasificadores NLP, evita la tokenizacion de lenguaje natural.

## Limitaciones y advertencias

- El repositorio figura con 0.0 GB y 0 descargas; no esta confirmado que el artefacto `synapse_x_cpos_core.joblib` este realmente disponible para descarga.
- Solo procesa codigo Python; no cubre otros lenguajes ni codigo en lenguaje natural.
- La clase 0 se entrena exclusivamente con HumanEval, un benchmark de funciones cortas y bien delimitadas; la generalizacion a codigo generado por LLM en proyectos grandes es incierta.
- Las clases 1 y 2 se extraen de bibliotecas open source maduras, lo que puede introducir sesgo hacia el estilo de esas bases de codigo y penalizar estilos humanos legitimos pero atipicos.
- El componente `market_weighted_complexity` depende de 21 fuentes de noticias y empleo en tiempo real; su reproducibilidad y estabilidad no estan documentadas.
- Riesgo de falsos positivos en codigo muy comentado o didactico, que el modelo puede asimilar a mimetismo sintactico.
- Riesgo de falsos negativos ante codigo generado por LLM con estructura AST profunda o refactorizado manualmente.
- La licencia "other" no especifica condiciones de uso comercial; es necesario contactar con el autor antes de un despliegue productivo.
- No se publican metricas de rendimiento, matrices de confusion ni curvas ROC, lo que impide evaluar la fiabilidad real del clasificador.
- Uso en decisiones de contratacion o evaluacion academica sin supervision humana plantea riesgos eticos y de debido proceso.
- El autor no documenta sesgos demograficos ni linguisticos, aunque el entrenamiento se limita a codigo en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkapravac366/synapse-x-cpos-verification-engine
- Repositorio de HumanEval (OpenAI), citado como fuente de la clase 0: https://github.com/openai/human-eval
- psf/requests: https://github.com/psf/requests
- pallets/click: https://github.com/pallets/click
- pallets/flask: https://github.com/pallets/flask
- urllib3: https://github.com/urllib3/urllib3
- jinja2: https://github.com/pallets/jinja
- werkzeug: https://github.com/pallets/werkzeug
- scikit-learn: https://github.com/scikit-learn/scikit-learn
- Documentacion del modulo `ast` de Python: https://docs.python.org/3/library/ast.html
