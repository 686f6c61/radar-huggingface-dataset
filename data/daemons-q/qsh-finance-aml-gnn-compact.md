# Daemons-Q/qsh-finance-aml-gnn-compact

## Resumen

`Daemons-Q/qsh-finance-aml-gnn-compact` es un modelo compacto de red neuronal de grafos (GNN) orientado a clasificacion tabular para deteccion de blanqueo de capitales (AML, anti-money laundering) en transacciones financieras. Lo desarrolla el usuario Daemons-Q como parte del proyecto de orquestacion cuantica-segura QSMPC-QKD-QHE-AI-Hybrid, y esta disenado para ejecutarse bajo cifrado homomorfico (CKKS) y circuitos garbled, de modo que la inferencia se realize sobre datos privados sin exponerlos.

Tecnicamente combina un canal GNN que hace paso de mensajes sobre un arbol fijo y publico de 16 aristas vecinas por transaccion (2 extremos y 4 slots de vecinos por direccion en cada uno, con mapas lineales compartidos por slot y sin sesgo, mas una suma por direccion y una segunda capa por extremo) con un canal MLP sobre 114 caracteristicas por transaccion. El modelo tiene 34.962 parametros y 608 ReLU, y fue destilado de forma generalizada a partir del maestro Multi-PNA+EU de IBM sobre ventanas de entrenamiento de 2.843.872 filas.

Su relevancia radica en que consigue un rendimiento competitivo en la metrica que importa (F1 de la clase minoritaria, 0,6585) con un modelo lo bastante pequeno y regular como para que sus operaciones lineales se ejecuten en CKKS y sus ReLU y argmax en circuitos garbled, una restriccion que normalmente penaliza mucho el diseno de arquitecturas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN de paso de mensajes sobre arbol fijo (16 aristas vecinas por transaccion) + MLP sobre 114 caracteristicas |
| Parametros totales | 34.962 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (clasificacion tabular por transaccion); vecindad limitada a 16 aristas y ventana por lote de 2.048 transacciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo tabular, sin texto) |
| Licencia | cdla-sharing-1.0 (Community Data License Agreement - Sharing, version 1.0) |
| Formato de pesos | `weights.json` (JSON) y `eval_sample.json` (JSON), junto con `metrics.json` del proyecto |
| Numero de caracteristicas | 114 |
| Slots por direccion | 4 |
| ReLU totales | 608 |
| Semilla | 0 |
| Tamano de lote / ventana | 2.048 transacciones |

## Arquitectura y entrenamiento

El modelo es una GNN compacta con paso de mensajes sobre un arbol fijo y publico de 16 aristas vecinas por transaccion. Cada transaccion tiene dos extremos (endpoints); en cada extremo se consideran 4 slots de vecinos por direccion. El paso de mensajes usa un mapa lineal compartido por slot, sin termino de sesgo, y una suma por direccion, seguida de una segunda capa por extremo. En paralelo existe un canal MLP que opera sobre las mismas 114 caracteristicas de entrada (las mismas que usa el maestro de gradient boosting de la pagina de demostracion). En total, la red tiene 608 funciones de activacion ReLU y 34.962 parametros.

El entrenamiento emplea pesos de clase y una destilacion generalizada (Lopez-Paz et al., ICLR 2016) desde el maestro Multi-PNA+EU de IBM (semilla 1), cuyas estadisticas de BatchNorm se recalcularon sobre la ventana de ajuste. La funcion objetivo combina 0,7 veces la etiqueta real y 0,3 veces la probabilidad predicha por el maestro para la misma transaccion y ventana; el peso se selecciono en validacion. Conviene senalar que las vecindades de PNA incluyen transacciones posteriores de la ventana de entrenamiento, que llegan a este modelo unicamente a traves de sus objetivos de entrenamiento. Las vecindades y caracteristicas del modelo ven transacciones hasta el final de su lote de 2.048. El escalado de endpoints y la semilla se eligieron sobre la ventana de validacion.

La calibracion utiliza un mapa de Platt ajustado en el split de validacion (710.969 filas, 801 positivas) y evaluado en el split de test reservado (1.523.504 filas, 2.321 positivas), con parametros `a = -2,0734007532756435` y `b = 0,7289620159205462`. El umbral ajustado se incorpora al sesgo de la ultima capa, de modo que el punto de operacion queda en `q = 0,5`.

## Capacidades

- Clasificacion binaria de transacciones como blanqueo o no blanqueo (tarea tabular de AML), con dos logits de salida (`z0`, `z1`) y probabilidad derivada `q = sigma(z1 - z0)`.
- Procesamiento de caracteristicas tabulares de 114 dimensiones por transaccion.
- Incorporacion de contexto relacional mediante agregacion de hasta 16 aristas vecinas (4 slots por direccion en cada uno de los dos extremos) en una vecindad fija y publica.
- Inferencia compatible con privacidad reforzada: los mapas lineales pueden ejecutarse bajo esquema CKKS y las 608 ReLU mas el argmax en circuitos garbled, apto para computacion multiparte (MPC).
- Salida calibrada opcional mediante mapa de Platt (`a`, `b`) para interpretar el score como riesgo.
- No dispone de generacion de texto ni capacidades linguisticas: no es un modelo de lenguaje.
- No dispone de tool calling ni de razonamiento multi-paso.

## Casos de uso

- Deteccion de blanqueo en el monitoreo de transacciones de una entidad financiera: el modelo clasifica cada operacion a partir de sus 114 caracteristicas y las de hasta 16 aristas vecinas, ofreciendo un F1 de clase minoritaria de 0,658 en validacion con un umbral ajustado (0,932849).
- Analisis colaborativo entre instituciones bajo cifrado: al ejecutarse los mapas lineales en CKKS y las ReLU en circuitos garbled, permite a varias entidades evaluar transacciones compartidas sin revelar los datos subyacentes a las demas partes.
- Triaje de alertas en colas de cumplimiento: el score calibrado (Brier 0,00079092 tras mapa de Platt, frente a 0,00181364 sin calibrar) puede usarse para priorizar revisiones humanas y reducir falsos positivos con una precision medida de 0,697.
- Monitorizacion en tiempo casi real por lotes: con una ventana de 2.048 transacciones y un alcance de lote de 17 minutos (`batch_reach_minutes`), es adecuado para ciclos de evaluacion periodicos sobre flujos de pago.
- Evaluacion comparativa de modelos AML en entornos cuasi-temporales: sirve como referencia ligera frente a arquitecturas mayores (Multi-PNA+EU, ExSTraQt, MEGA) para reproducir resultados sobre los mismos splits.
- Integracion en sistemas con requisitos regulatorios de privacidad: al ser un modelo pequeno (34.962 parametros) y con operaciones lineales y ReLU explicitas, facilita la auditoria del grafo de computo y la verificacion del cumplimiento de esquemas criptograficos.
- Prototipado en investigacion de GNN + MPC: su arbol fijo de vecindad y su pequeno numero de parametros lo convierten en un banco de pruebas para nuevas tecnicas de cifrado homomorfico aplicadas a grafos.

## Benchmarks y rendimiento

Metricas declaradas por el autor (split de test, 1.523.504 filas, 2.321 positivas):

| Metrica | Valor |
|---|---|
| Accuracy | 0,999014 |
| AUPRC | 0,668699 |
| AUPRC baseline | 0,00152346 |
| AUROC | 0,989631 |
| Precision | 0,697159 |
| Recall | 0,623869 |
| Minority class F1 (seed 0) | 0,658481 |
| Max minority class F1 (semillas) | 0,658602 |
| Median minority class F1 (semillas) | 0,651029 |
| Min minority class F1 (semillas) | 0,64177 |
| Threshold on validation | 0,932849 |
| Brier score (crudo) | 0,00181364 |
| Brier score (calibrado) | 0,00079092 |
| Log-loss (crudo) | 0,01270609 |
| Log-loss (calibrado) | 0,00392862 |
| CORP MCB (crudo -> calibrado) | 0,00107541 -> 0,00005269 |
| CORP UNC (base-rate) | 0,00152114 |
| Wall-clock (entrenamiento o ejecucion) | 262,9 s |

Lineas base publicadas con las que se compara (protocolos distintos entre estudios, segun el autor):

| Modelo | Referencia | Metrica | Valor |
|---|---|---|---|
| Multi-PNA+EU | Egressy et al., AAAI 2024 (arXiv:2306.11586), Tabla 2 | Minority-class F1 | 68,16 +/- 2,65 (cinco ejecuciones) |
| GFP+XGBoost | Línea base del gradient boosting | Minority-class F1 | 63,23 |
| ExSTraQt | Tariq y Hassani, ACM SAC '26 (via arXiv:2604.02898v1), Tabla 2 | Minority-class F1 | 78,90 +/- 0,23 (split GFP); 80,89 +/- 0,32 (split FraudGT) |
| TCEE-PNA | Savvidi et al., ACM ICAIF '26 (arXiv:2610.29667) | Minority-class F1 | 77,88 +/- 1,34 (split 64/19/17, embeddings Chronos-2) |
| Multi-GNN (mismo estudio) | Savvidi et al., ACM ICAIF '26 | Minority-class F1 | 49,28 |
| Multi-FraudGT | MEGA, TMLR 08/2026 (arXiv:2412.00241v3), Tabla 16 | Minority-class F1 | 75,81 +/- 0,75 |

La metrica objetivo declarada es minority-class F1, y la linea base a batir por este modelo es 0,6816 (Multi-PNA+EU). Este modelo obtiene 0,658481 en semilla 0 y 0,658602 como maximo entre semillas, por debajo de la linea base que dice destilar. El techo publicado vigente indicado por el autor es 0,789 (ExSTraQt). El autor tambien indica que `auprc` se reporta junto al F1 porque el accuracy agregado puede parecer alto incluso con un F1 minoritario modesto.

## Requisitos de hardware

- VRAM o memoria: al tener 34.962 parametros, el modelo es muy pequeno y cabe en memoria de CPU. Con pesos en precision de 32 bits, la huella aproximada es de unos 140 KB para los parametros, mas las estructuras de grafos y las 114 caracteristicas por transaccion. No se proporcionan medidas de VRAM concretas.
- GPU recomendadas: no disponibles. El autor no documenta hardware especifico; por tamano, el modelo deberia ejecutarse en practicamente cualquier GPU consumer, CPU o incluso en un entorno pequeño, pero no hay validacion publicada.
- Cabe en GPU consumer: por tamano, si, aunque no se documenta ninguna prueba.
- Opciones de despliegue: no se mencionan integraciones con vLLM, llama.cpp, Ollama, TGI ni frameworks de grafos estandar; el modelo se distribuye como `weights.json` (JSON) y `eval_sample.json`, y la arquitectura se describe en la model card. El pipeline declarado en Hugging Face es `tabular-classification` y la libreria es `transformers`.
- Latencia y throughput: `wall_clock_s = 262,9` y `batch_reach_minutes = 17` para una ventana de 2.048 transacciones. No se desglosa si ese tiempo corresponde a entrenamiento o a una ejecucion cifrada; el autor indica que `batch_reach_minutes` es la latencia por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / vecindad | Minority-class F1 reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`qsh-finance-aml-gnn-compact`) | 34.962 | 16 aristas vecinas, ventana 2.048 | 0,6585 (test propio); max entre semillas 0,6586 | cdla-sharing-1.0 | Hugging Face, JSON |
| Multi-PNA+EU (IBM) | No disponible | Muestra de todo el grafo de test | 68,16 +/- 2,65 (cinco semillas) | No disponible | Codigo de IBM |
| ExSTraQt | No disponible | Grafo cuasi-temporal completo | 78,90 +/- 0,23 (split GFP); 80,89 +/- 0,32 (split FraudGT) | No disponible | No disponible |
| GFP+XGBoost | No disponible | Gradient boosting sobre caracteristicas | 63,23 | No disponible | No disponible |

Conviene subrayar que las comparaciones no son estrictamente homogeneas: este modelo opera con una vecindad limitada a 16 aristas por transaccion, mientras que los modelos de referencia leen muestras del grafo completo de la ventana de test, y los splits pueden diferir entre estudios.

## Limitaciones y advertencias

- Rendimiento inferior a la linea base que dice destilar: el F1 minoritario medido (0,6585) queda por debajo de los 0,6816 atribuidos a Multi-PNA+EU. El autor lo reconoce.
- Dependencia del maestro: el modelo se entreno por destilacion a partir de Multi-PNA+EU, cuyas vecindades incluyen transacciones posteriores de la ventana, lo que introduce informacion que este modelo no ve en inferencia salvo a traves de sus objetivos de entrenamiento.
- La precision es de 0,697 y el recall de 0,624, lo que refleja una tasa relevante de falsos positivos y falsos negativos sobre la clase de interes; el accuracy global (0,999) es enganoso por el fuerte desbalanceo.
- El score no debe interpretarse directamente como riesgo: la model card advierte explicitamente que la probabilidad mostrada en la demo es la sigmoide cruda del logit sin calibrar frente al umbral de operacion, y que el mapa de Platt solo esta ajustado sobre validacion. La calibracion se aplico a una distribucion concreta de datos.
- Dependencia de la ventana: las vecindades y caracteristicas ven transacciones hasta el final del lote de 2.048 (17 minutos). El rendimiento sobre transacciones en tiempo real, con vecindad incompleta, no esta documentado.
- Idioma y dominios: no soporta texto ni idiomas; es un modelo tabular especifico de AML. Reutilizarlo en otros dominios de fraude o con otro esquema de caracteristicas de 114 dimensiones invalida sus resultados.
- Licencia CDLA-Sharing-1.0: es una licencia de datos compartidos; las condiciones de uso comercial y redistribucion deben revisarse antes de desplegarlo en produccion.
- Riesgo de que las comparativas publicadas se basen en protocolos distintos: el propio autor lo advierte; no todos los numeros citados son directamente comparables.
- Sesgos: no se han publicado analisis de sesgo ni evaluaciones por subgrupos (tipo de entidad, region, importe).
- Riesgo de sobreajuste al umbral: el threshold se selecciono en validacion (0,932849) y se pliega en el sesgo de la ultima capa; su estabilidad en datos con drift no esta documentada.
- Uso en produccion: no se han publicado resultados de auditoria, pruebas con datos externos ni evaluaciones independientes; las descargas e interacciones son 0 en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-gnn-compact
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Paper de Multi-PNA+EU (Egressy et al., AAAI 2024): arXiv:2306.11586
- Paper sobre Extraccion de transacciones de blanqueo (Tariq y Hassani, ACM SAC '26): arXiv:2604.02898
- Paper de TCEE-PNA / series temporales para delitos financieros (Savvidi et al., ACM ICAIF '26): arXiv:2610.29667
- Paper de MEGA (TMLR 08/2026): arXiv:2412.00241
- Referencia adicional declarada en las etiquetas: arXiv:2507.08835
- Referencia adicional declarada en las etiquetas: arXiv:2611.18914
- DOI del paper de ExSTraQt en ACM SAC '26: 10.1145/3748522.3779790
