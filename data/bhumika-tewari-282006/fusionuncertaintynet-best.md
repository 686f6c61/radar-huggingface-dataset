# bhumika-tewari-282006/fusionuncertaintynet-best

## Resumen

FusionUncertaintyNet es un sistema de aprendizaje profundo evidencial para la prediccion de calidad por residuo en proteinas, desarrollado por Bhumika Tewari y Anamitra Sarkar. El modelo fusiona representaciones de tres fuentes complementarias: los embeddings de ESM-2 (modelo de lenguaje de proteinas de Meta), los embeddings de ProtT5 (modelo de lenguaje basado en T5) y las caracteristicas derivadas de AlphaFold (AF7). A traves de un mecanismo de gating adaptativo, combina estas señales y las procesa con una red de regresion evidencial (EDR) que produce una distribucion Gamma sobre la calidad predicha, ofreciendo asi una estimacion calibrada de la incertidumbre aleatoria y epistemica.

El checkpoint publicado en Hugging Face bajo el nombre `fusionuncertaintynet-best` es una version de demostracion con pesos inicializados aleatoriamente, pensada para verificar el cableado del sistema y la integracion con la API de Hugging Face. No ha sido entrenado sobre datos reales y sera reemplazado por una version completa entrenada sobre el conjunto de datos AFdb (501k proteinas). La relevancia de este proyecto radica en su enfoque de incertidumbre evidencial aplicada a la biologia estructural, un area donde la cuantificacion de la confianza en las predicciones es critica para la validacion de modelos de estructura de proteinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusion de embeddings (ESM2 1280->512, ProtT5 1024->512, AF7->512) + red de regresion evidencial (EDR: 512->512->256->128) con salida Gamma(k, theta) |
| Parametros totales | No disponible (el checkpoint demo no reporta el conteo exacto) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de prediccion por residuo, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de 0.0 GB, probablemente no se han subido los pesos en el checkpoint actual) |

## Arquitectura y entrenamiento

La arquitectura de FusionUncertaintyNet combina tres encoders de caracteristicas de proteinas: un proyector lineal para los embeddings de ESM-2 (1280 dimensiones), otro para ProtT5 (1024 dimensiones) y un tercero para las caracteristicas de AlphaFold2 (AF7, 512 dimensiones). Las salidas proyectadas se integran mediante un mecanismo de gating adaptativo, que asigna pesos dinamicos a cada fuente segun el contexto local del residuo. La representacion fusionada (512 dimensiones) se introduce en una red de regresion evidencial con capas de 512, 256 y 128 neuronas, que produce los parametros de una distribucion Gamma (k, theta). Esta parametrizacion permite calcular la incertidumbre aleatoria (aleatorica) y epistemica de forma conjunta.

El entrenamiento descrito en la model card utiliza el optimizador AdamW con una tasa de aprendizaje de 1e-4, programacion de decaimiento por coseno, precision mixta automatica (AMP) y acumulacion de gradientes de 2 pasos. La funcion de perdida combina tres terminos: error cuadratico medio (MSE), la log-verosimilitud negativa de la distribucion Gamma (NLL_Gamma) con un peso de 0.5, y una penalizacion de Ramachandran con peso 0.1 que incorpora informacion de estereoquimica. El checkpoint actual es una inicializacion aleatoria para pruebas de cableado, por lo que no se ha completado el entrenamiento real sobre el conjunto AFdb de 501k proteinas.

## Capacidades

- Prediccion de calidad por residuo en proteinas: estima la calidad de cada aminoacido en una estructura, a partir de los embeddings de ESM-2, ProtT5 y caracteristicas de AlphaFold.
- Cuantificacion de incertidumbre calibrada: mediante la regresion evidencial Gamma, el modelo proporciona intervalos de confianza sobre sus predicciones, lo que permite distinguir entre incertidumbre aleatoria y epistemica.
- Fusion adaptativa de multiples fuentes de informacion: el mecanismo de gating adaptativo pondera dinamicamente las contribuciones de cada encoder segun el contexto del residuo.
- Integracion con la familia de modelos de lenguaje de proteinas: usa representaciones de modelos como ESM-2 y ProtT5, por lo que hereda sus capacidades de capturar propiedades bioquimicas y evolutivas.
- Salida probabilistica: la distribucion Gamma permite interpretar la prediccion como un valor esperado con su varianza, util para procesos de validacion posterior.

## Casos de uso

- Validacion de modelos AlphaFold: dado que el modelo usa caracteristicas de AlphaFold (AF7), puede predecir la calidad de las estructuras generadas por AlphaFold, identificando regiones con alta incertidumbre que requieren validacion experimental adicional.

- Filtrado de estructuras en pipelines de biologia estructural: antes de usar una estructura predicha en simulaciones de dinamica molecular o docking, se puede aplicar FusionUncertaintyNet para descartar residuos de baja confianza.

- Analisis de variantes patogenicas: al predecir la calidad de los residuos en mutaciones especificas, se puede priorizar variantes que afecten a la estabilidad estructural, complementando herramientas de anotacion funcional.

- Integracion en bases de datos de proteinas: los scores de calidad y las incertidumbres asociadas pueden anadirse a bases de datos publicas como UniProt o AlphaFold DB para facilitar la seleccion de estructuras de alta calidad.

- Evaluacion de modelos de prediccion de estructura: como herramienta de referencia, puede comparar la calidad de estructuras generadas por distintos metodos (RoseTTAFold, ESMFold, etc.) mediante una metrica de calidad unificada.

- Entrenamiento de modelos aguas abajo: las caracteristicas de incertidumbre pueden usarse como caracteristicas adicionales en modelos de prediccion de funcion proteica o de interacciones proteina-proteina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint actual no esta entrenado y no se reportan metricas de rendimiento como MMLU, HumanEval o metricas especificas de calidad estructural (p.ej., lDDT o pLDDT). No se dispone de comparaciones con otros modelos de prediccion de calidad de residuos.

## Requisitos de hardware

- El entrenamiento descrito en la model card se realizo en una GPU P100 de Kaggle, con batch hint de 16 y acumulacion de gradientes de 2.
- Para inferencia, al ser un modelo de tamano modesto (proyecciones y una red de 512-512-256-128), se espera que pueda ejecutarse en una GPU con menos de 4 GB de VRAM, e incluso en CPU con un coste computacional bajo.
- No se han publicado requisitos de memoria especificos ni opciones de despliegue optimizadas.
- El modelo se integra con la API de Hugging Face Transformers, por lo que puede cargarse con `from_pretrained` y ejecutarse en entornos estandar de PyTorch.

## Comparativa con modelos similares

No disponible. No se han identificado modelos publicados con la misma combinacion de fusion de embeddings y regresion evidencial para la prediccion de calidad de residuos en proteinas. Modelos como AlphaFold2 o ESMFold proporcionan scores de confianza internos (pLDDT), pero no usan una arquitectura de fusion adaptativa ni una cuantificacion de incertidumbre evidencial explicita.

## Limitaciones y advertencias

- El checkpoint publicado es una inicializacion aleatoria, no entrenado: no es util para inferencia real, solo para pruebas de integracion.
- No se ha entrenado con el conjunto de datos AFdb completo, por lo que no se conocen sus capacidades reales ni sus sesgos.
- No hay informacion sobre la distribucion de los datos de entrenamiento, sesgos de composicion de proteinas o limitaciones en la cobertura de familias de proteinas.
- La licencia MIT permite uso comercial, pero el modelo en su estado actual no es apto para produccion.
- No se proporcionan instrucciones de cuantizacion ni formatos de pesos alternativos (GGUF, ONNX), lo que limita su despliegue en entornos de bajo consumo.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/bhumika-tewari-282006/fusionuncertaintynet-best
- Repositorio de GitHub: https://github.com/Anamitra-Sarkar/FusionUncertaintyNet
- Espacio de Hugging Face: https://huggingface.co/spaces/bhumika-tewari-282006/pghyfusiongn-model</think>## Resumen

FusionUncertaintyNet es un sistema de checkpoint evidencial para la prediccion de calidad de residuos en proteinas, desarrollado por Bhumika Tewari y Anamitra Sarkar. El modelo fusiona representaciones de tres fuentes complementarias: los embeddings de ESM-2, los de ProtT5 y las caracteristicas de AlphaFold2 (AF7). Mediante un mecanismo de gating adaptativo, combina estas señales y las procesa con una red de regresion evidencial (EDR) que produce una distribucion Gamma sobre la prediccion, permitiendo cuantificar la incertidumbre aleatorica y epistemica de forma calibrada. La arquitectura esta pensada para abordar un problema clave en biologia estructural: la validacion de modelos de prediccion de estructura como AlphaFold, donde conocer la confianza de cada residuo es critico.

El checkpoint publicado en Hugging Face bajo el nombre `fusionuncertaintynet-best` es una version de demostracion con pesos inicializados aleatoriamente, no entrenada, destinada a verificar el cableado de la red y la integracion con la API de Hugging Face. Segun la model card, sera reemplazado por una version completa entrenada sobre el conjunto AFdb (501.000 proteinas). El proyecto destaca por su enfoque en regresion evidencial aplicada a la calidad estructural, un campo con escasas soluciones que ofrezcan incertidumbre calibrada de forma nativa.

La licencia MIT permite uso comercial y academico sin restricciones, aunque el estado actual del checkpoint (sin entrenar) limita su aplicabilidad a pruebas de integracion y desarrollo. La relevancia de este trabajo reside en su potencial para mejorar la validacion de modelos de estructura de proteinas, un area de alto impacto en el descubrimiento de farmacos y la biologia computacional.
