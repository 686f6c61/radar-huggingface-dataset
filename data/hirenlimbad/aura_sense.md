# hirenlimbad/aura_sense

## Resumen

AuraSense es un pipeline de aprendizaje automatico en tres etapas, acoplado a fisica, que predice la evolucion temporal de formulaciones de fragancia multi-ingrediente a partir de sus cadenas SMILES y sus proporciones. Lo desarrolla el autor independiente hirenlimbad y publica los pesos preentrenados y los artefactos de calibracion en este repositorio de Hugging Face, que complementa al codigo disponible en GitHub bajo licencia MIT.

El sistema no es un modelo de lenguaje: es un conjunto de modelos quimicos y de percepcion olfativa. La etapa 1 predice propiedades cuanticas y de evaporacion (punto de ebullicion, presion de vapor, coeficiente de particion, actividad y logKoa) mediante ensembles de redes equivariantes 3D (GF-PaiNN-v2), transformadores 2D+3D (Q-GraphGPS) y clasificadores encadenados en joblib. La etapa 2 proyecta las moleculas sobre una variedad sensorial de 64 dimensiones (esfera S^63) con GINEConv, MLP tabular, FiLM y pooling GPCR. La etapa 3 realiza QSAR de umbral de deteccion olfativa, clasificacion semantica multiescala y calibracion conforme.

Su relevancia radica en la combinacion de modelado fisico, grafos moleculares y prediccion conforme con intervalos de confianza, orientada a formulacion de perfumes. El repositorio ocupa aproximadamente 0,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: ensembles de grafos equivariantes 3D (GF-PaiNN-v2), transformadores 2D+3D (Q-GraphGPS), GINEConv con MLP tabular, FiLM y pooling GPCR, clasificadores joblib y calibracion conforme |
| Parametros totales | No disponible (los checkpoints individuales oscilan entre 28 KB y 366 MB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante nativo, formatos .pt y .joblib) |
| Idiomas soportados | No disponible (entrada basada en SMILES y proporciones numericas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), joblib (.joblib) y JSON para parametros de psicofisica |

## Arquitectura y entrenamiento

El pipeline se organiza en tres etapas secuenciales. La etapa 1A agrupa un superensemble de modelos cuanticos: dos semillas (42 y 777) de GF-PaiNN-v2, un modelo equivariante 3D de 4,8 MB cada uno, y dos semillas de Q-GraphGPS, un transformador 2D+3D de 6,0 MB cada uno. La etapa 1B contiene un predictor multitarea de escape en joblib de 319 MB que estima punto de ebullicion (BP), presion de vapor (MP), presion de vapor (VP), actividad (A), parametro B y logKoa mediante ensembles con validacion cruzada por scaffold encadenada.

La etapa 2 proyecta las representaciones moleculares sobre una variedad sensorial de 64 dimensiones (S^63) combinando GINEConv, un MLP tabular, modulacion FiLM y pooling GPCR; el checkpoint pesa 3,2 MB. La etapa 3 incorpora un clasificador de actividad olfativa en dos fases (clasificador de 480 dimensiones y regresor de potencia de 482 dimensiones, 27 MB), un clasificador semantico multiescala con tres bolsas de 366 MB y varios artefactos de calibracion: matriz ZCA de blanqueo 64x64, prototipos conformes jerarquicos con alpha = 0,10, parametros de lectura residual, vocabulario de descriptores multiescala y parametros de psicofisica de mezclas basados en ley de potencia de Stevens de 7 parametros con enmascaramiento coseno.

No se dispone de informacion sobre el numero de tokens o moleculas de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, ya que no es un modelo de lenguaje. La innovacion tecnica destacable es la integracion de fisica de evaporacion, representaciones de grafos 2D y 3D, y prediccion conforme jerarquica con intervalos calibrados.

## Capacidades

- Prediccion de propiedades cuanticas y fisicoquimicas de moleculas a partir de SMILES: punto de ebullicion, presion de vapor, actividad y logKoa.
- Modelado de evaporacion temporal de mezclas multi-ingrediente con proporciones especificadas.
- Proyeccion de moleculas sobre una variedad sensorial de 64 dimensiones entrenada con datos de receptores GPCR.
- Clasificacion de actividad olfativa (umbral de deteccion) y regresion de potencia odorante.
- Clasificacion semantica multiescala de notas olfativas con vocabulario de descriptores de perfumeria.
- Prediccion conforme con intervalos de confianza calibrados (alpha = 0,10) mediante prototipos jerarquicos.
- Modelado psicofisico de mezclas mediante ley de potencia de Stevens y enmascaramiento coseno.
- No soporta generacion de texto, tool calling, agentes, vision ni capacidades multilingues.

## Casos de uso

- Diseno de formulaciones de perfume: el pipeline permite introducir una mezcla de moleculas con sus proporciones y obtener la evolucion temporal de las notas olfativas, lo que facilita iterar sobre composiciones antes de producir muestras fisicas.
- Cribado virtual de materias primas: la etapa 1 predice punto de ebullicion, presion de vapor y logKoa de candidatos, permitiendo descartar ingredientes con volatilidad incompatible con la nota objetivo sin sintetizarlos.
- Analisis de durabilidad de fragancias: al modelar la evaporacion por etapas, se puede estimar que componentes dominaran las notas de fondo a distintas horas desde la aplicacion.
- Clasificacion automatica de notas: el clasificador semantico de la etapa 3 asigna descriptores de perfumeria a moleculas nuevas, util para catalogar bibliotecas de ingredientes.
- Estimacion de umbral de deteccion olfativa: el QSAR de actividad olfativa permite priorizar moleculas con mayor probabilidad de ser percibidas a bajas concentraciones.
- Investigacion en percepcion olfativa: la proyeccion sobre S^63 y el modelo psicofisico de mezclas sirven para estudiar interacciones de enmascaramiento entre compuestos.
- Calibracion de modelos quimicos: los artefactos conformes y la matriz ZCA pueden reutilizarse para cuantificar la incertidumbre de predicciones en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta limites conocidos: exactitud del 20,0% en la prediccion simultanea de las tres subnotas especialistas, tasa de falsos positivos del 97,7% en prediccion de anosmia especifica sin oraculo sobre moleculas no vistas, y limitacion de los fingerprints 2D de las etapas 2 y 3 para distinguir enantimeros quirales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,8 GB, por lo que la inferencia puede ejecutarse en CPU o en GPU de gama media con holgura.
- Checkpoints individuales: el mayor es el clasificador semantico joblib (366 MB) y el predictor de escape (319 MB); los modelos de grafos (.pt) son inferiores a 7 MB.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer con 4-8 GB de VRAM es suficiente, y la ejecucion en CPU es viable.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: carga directa con PyTorch y joblib desde el repositorio de codigo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (prediccion olfativa y evaporacion de mezclas de fragancia) en la informacion disponible.

## Limitaciones y advertencias

- Evaluacion retrospectiva contra benchmarks publicados, datasets publicos y formulaciones comunitarias raspadas; no se han realizado mediciones de laboratorio GC-MS de espacio de cabeza ni paneles sensoriales humanos ciegos.
- Exactitud del 20,0% en la prediccion simultanea de las tres subnotas especialistas, lo que limita su uso como sustituto de evaluacion experta.
- Tasa de falsos positivos del 97,7% en prediccion de anosmia especifica sin oraculo sobre moleculas no vistas.
- Los fingerprints 2D de las etapas 2 y 3 no distinguen enantimeros quirales, por lo que moleculas quiralmente distintas pueden recibir predicciones identicas.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni genera texto.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad de las predicciones en produccion.
- El repositorio no registra descargas ni likes, y fue creado y actualizado en la misma fecha, lo que sugiere un proyecto reciente sin validacion externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/hirenlimbad/aura_sense
- Repositorio de codigo: https://github.com/hirenlimbad/aurasense
