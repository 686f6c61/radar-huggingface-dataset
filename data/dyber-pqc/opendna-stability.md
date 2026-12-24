# dyber-pqc/opendna-stability

## Resumen

OpenDNA Stability es un modelo de lenguaje de proteinas afinado para predecir cambios en la estabilidad termodinamica (delta-delta-G, ddG) causados por mutaciones puntuales en secuencias de aminoacidos. Lo desarrolla dyber-pqc y se distribuye en Hugging Face dentro del ecosistema OpenDNA, bajo la licencia comunitaria opendna-community-1.0 con acceso restringido que exige aceptar condiciones previas a la descarga.

El modelo parte de un backbone ESM-2 de 150 millones de parametros (esm2_t30_150M_UR50D) y se reformula como una tarea de regresion supervisada sobre pares secuencia-mutacion, en lugar de emplear el modelo base directamente como extractor de embeddings. Su proposito es servir de herramienta de prediccion de efectos de variantes en proteinas (variant effect prediction) con un coste computacional bajo, ejecutable en GPU de consumo.

Es relevante ahora porque la prediccion fiable de ddG acelera el cribado de variantes en ingenieria de proteinas y en interpretacion de variantes de significado incierto en genomica clinica, y porque el modelo se publica como artefacto abierto (aunque con acceso controlado) dentro de una familia de modelos de proteinas orientada a reproducibilidad. La ficha se basa exclusivamente en la metadata disponible del repositorio; no se han publicado detalles de entrenamiento ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ESM-2 (encoder) con cabeza de regresion, derivado de esm2_t30_150M_UR50D |
| Parametros totales | 150 millones (heredados del modelo base) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en secuencias de aminoacidos, alfabeto proteins) |
| Licencia | opendna-community-1.0 |
| Formato de pesos | no disponible (libreria opendna; tamano del repo 0.0 GB en la metadata) |

## Arquitectura y entrenamiento

El modelo utiliza como columna vertebral ESM-2 en su variante de 30 capas y 150 millones de parametros (esm2_t30_150M_UR50D), un encoder transformer preentrenado con enmascaramiento de residuos sobre secuencias de proteinas en el alfabeto UR50D. Sobre esa representacion, el afinado convierte la salida en un valor escalar de regresion que estima la variacion de energia libre de plegamiento (ddG) asociada a una mutacion.

El conjunto de datos declarado es dyber-pqc/opendna-stability, orientado a regresion de estabilidad. No se dispone de informacion sobre numero de tokens o secuencias de entrenamiento, composicion del dataset, esquema de particion por identidad de secuencia, ni sobre el uso de tecnicas de alineamiento como RLHF o DPO, que en un modelo de regresion de proteinas no serian el mecanismo habitual. Tampoco se documenta en la informacion disponible ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, cabezas multiples de tarea o ensembles).

## Capacidades

- Prediccion de ddG para mutaciones puntuales en secuencias de proteinas como tarea de regresion numerica.
- Extraccion de representaciones de secuencia heredadas del backbone ESM-2, si el repositorio expone el encoder.
- Evaluacion de efectos de variantes (variant effect prediction) sobre mutantes individuales.
- Procesamiento de secuencias de aminoacidos en alfabeto UR50D; no procesa texto natural ni codigo.
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo predictivo de un solo paso.
- No consta modo thinking, capacidades de vision ni audio.
- Capacidades multilingues no aplicables: la entrada no es linguistica.

## Casos de uso

- Cribado de variantes en ingenieria de proteinas: dada una proteina de interes, generar mutantes puntuales y puntuar cada uno con ddG para priorizar los que probablemente mantienen estabilidad antes de sintetizarlos en laboratorio.
- Estudio de variantes de significado incierto: usar la prediccion de ddG como evidencia computacional adicional al interpretar variantes missense en informes de investigacion, combinada con predictores de patogenicidad.
- Diseno de librerias de mutagensis dirigida: ordenar la libreria completa por ddG previsto para reducir el numero de clones a ensayar por calorimetria diferencial de barrido o desplazamiento termico.
- Analisis de barrido de alanina: calcular ddG por mutacion a residuo de alanina en posiciones candidatas para localizar residuos con contribucion estructural importante.
- Filtro en pipelines de diseno de enzimas: descartar propuestas de diseno o mutantes de bajo ddG previsto antes de pasar a simulaciones de dinamica molecular o a expresion heterologa.
- Investigacion en interpretabilidad de modelos de proteinas: comparar la prediccion supervisada con la probabilidad de residuo del backbone ESM-2 para analizar si la senal de estabilidad coincide con la de plausibilidad evolutiva.
- Ejecucion local en GPU de consumo: al tener 150 millones de parametros, permite inferencia en estaciones de trabajo modestas, lo que facilita barridos de miles de variantes sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP32: aproximadamente 1,2-1,6 GB solo para pesos (150 millones de parametros) mas activaciones y memoria de secuencias; en FP16/BF16 el peso baja a unos 300-600 MB.
- Cabe con holgura en GPU de consumo: GTX 1660 6 GB, RTX 3060 6-12 GB, RTX 4060 8 GB, RTX 4090 24 GB.
- Para lotes grandes de variantes o secuencias largas, se recomienda 8-12 GB de VRAM; GPU de datacenter (A100, H100) solo si se necesita throughput masivo.
- Opciones de despliegue: la libreria declarada es opendna; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada y, al ser un modelo de regresion de proteinas y no un modelo generativo de texto, esas herramientas no son aplicables de forma directa. El uso esperado es via Python con transformers/opendna o exportacion a ONNX si el repositorio lo permite (no disponible).
- Latencia y throughput estimados: no disponibles. Como referencia estructural, un encoder de 150 millones de parametros procesa secuencias de unos cientos de residuos en decenas de milisegundos por lote en GPU de consumo, pero es una estimacion no verificada con datos del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dyber-pqc/opendna-stability | 150 M | no disponible | Regresion ddG (efecto de variantes) | opendna-community-1.0 | Acceso restringido (gated) en Hugging Face |
| biohub/esm2_t30_150M_UR50D | 150 M | no disponible | Modelo de lenguaje de proteinas (MLM), representaciones | consultar model card | Publico en Hugging Face |
| Otros predictores de ddG (p. ej. ThermoNet, ACDC-NN, PROSTATA) | del orden de 10^5-10^7 | no aplica | Regresion ddG / clasificacion de variantes | variable segun proyecto | Codigo y pesos en repositorios academicos; no verificado en esta ficha |

La comparativa cuantitativa de rendimiento entre estas alternativas no puede establecerse: no se han facilitado metricas de Spearman, MAE, RMSE ni de clasificacion directa frente a predictores de ddG academicos, y no se dispone de un benchmark comun en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en sentido estadistico: un modelo de regresion puede producir ddG plausibles pero incorrectos para mutaciones fuera de la distribucion de entrenamiento (por ejemplo, mutantes multiples o proteias de familias poco representadas).
- No se documentan sesgos conocidos, pero la calidad dependera de la cobertura del dataset dyber-pqc/opendna-stability en familias de proteinas, tipos estructurales y rangos de temperatura.
- Entrada restringida al alfabeto de aminoacidos en formato UR50D; no procesa mutaciones multiples ni inserciones/delecciones si no estan soportadas en el esquema (no disponible).
- Contexto maximo no documentado: secuencias muy largas pueden requerir truncado o segmentacion, con impacto desconocido en la prediccion.
- Licencia opendna-community-1.0: es una licencia custom de tipo comunitario, no una licencia OSI estandar; debe revisarse el texto integro antes de uso comercial o redistribucion, y el acceso esta restringido (gated) exigiendo aceptar condiciones.
- No consta informacion sobre uso clinico ni validacion regulatoria; cualquier aplicacion en interpretacion de variantes debe considerarse de investigacion.
- El tamano del repositorio figura como 0.0 GB en la metadata y la libreria opendna no es una libreria de proposito general; verificar la presencia real de los archivos de pesos tras obtener el acceso.
- No hay datos de latencia, throughput ni benchmarks publicados que permitan avalar afirmaciones de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/dyber-pqc/opendna-stability
- Modelo base: https://huggingface.co/biohub/esm2_t30_150M_UR50D
- Dataset declarado: https://huggingface.co/datasets/dyber-pqc/opendna-stability
- Paper de ESM-2 (referencia del backbone): https://www.science.org/doi/10.1126/science.ade2574
- Repositorio oficial de ESM (Facebook Research): https://github.com/facebookresearch/esm
- No se han encontrado en la busqueda web otros enlaces (blog, demo, repositorio de codigo de OpenDNA, papers especificos del modelo).
