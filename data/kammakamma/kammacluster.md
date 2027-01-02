# kammakamma/KammaCluster

## Resumen

KammaCluster (`KAMMA-LSS-01`) es un modelo de clasificacion tabular desarrollado por KammaKamma para astronomia, concretamente para identificar galaxias que pertenecen a un cumulo de galaxias a partir de catalogos de gran estructura a escala cosmologica. No es un modelo de lenguaje: segun la model card, se trata de un promedio de varios ensamblados de arboles con boosting de gradiente (gradient-boosted trees) entrenados de forma diversa, incluyendo copias con entradas ausentes y ruidosas para mejorar la robustez.

El modelo se entrena con 35.113 galaxias del 2MASS Redshift Survey (2MRS), de las cuales 2.457 pertenecen a cumulos identificados en rayos X (catalogo MCXC). Su relevancia radica en que ofrece una alternativa estadistica para recuperar miembros de cumulos debiles en rayos X, con una AUC de 0,944 en validacion cruzada por region del cielo y un 41 % de miembros recuperados con un 1 % de falsas alarmas.

El repositorio tiene un tamano de 0,0 GB, no registra descargas ni likes, y la carga se realiza mediante codigo Python propio (`kamma_models.load`) que requiere `numpy`, `scipy` y `huggingface_hub`. Se publica bajo licencia CC BY 4.0 para pesos y textos, y MIT para el codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Promedio de ensamblados de arboles con boosting de gradiente (gradient-boosted trees) entrenados con datos aumentados (ruido y valores ausentes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica: no son pesos de red neuronal) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | CC BY 4.0 (pesos y textos), MIT (codigo) |
| Formato de pesos | no disponible; carga via `kamma_models.load` con `huggingface_hub`; sin ficheros pickle |

## Arquitectura y entrenamiento

El modelo es un promedio de varios ensamblados de arboles con boosting de gradiente entrenados de forma diferente entre si. Ademas, se entrenaron copias con entradas ausentes y con ruido para que el predictor degrade de forma controlada cuando los datos de entrada no son completos. La model card no detalla el numero de arboles, la profundidad, la tasa de aprendizaje ni el numero exacto de ensamblados.

Los datos de entrenamiento son 35.113 galaxias del 2MASS Redshift Survey (Huchra et al. 2012), con 2.457 galaxias etiquetadas como pertenecientes a cumulos en rayos X procedentes del catalogo MCXC (Piffaretti et al. 2011) a traves de HEASARC. Las entradas son posicion en grados (RA, Dec), velocidad radial `cz` en km/s, magnitud K de 2MASS y tipo morfologico (T type, con NaN permitido); se restringe a latitud galactica superior a 10 grados. La validacion es cruzada por region del cielo, con todos los pasos de entrenamiento dentro de los pliegues; la version publicada se reentreno despues con todos los objetos. No se indica uso de RLHF ni DPO, algo esperable en un modelo tabular.

## Capacidades

- Clasificacion binaria de pertenencia de una galaxia a un cumulo, sobre el conjunto completo del survey (no sobre galaxias individuales).
- Robustez ante entradas ausentes o mas ruidosas: la AUC baja de 0,944 a 0,919, frente a 0,880 de la version simple del mismo modelo.
- Recuperacion de cumulos debiles en rayos X mediante la prediccion sobre todo el catalogo de galaxias.
- Inferencia en CPU sin necesidad de GPU, con dependencias ligeras (`numpy`, `scipy`, `huggingface_hub`).
- No incluye generacion de texto, tool calling, agentes, vision ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Identificacion de miembros de cumulos en 2MRS: aplicar `m.predict(ra, dec, cz, k_mag, morph)` sobre todo el catalogo para obtener probabilidades de pertenencia y construir una muestra de galaxias de cumulo.
- Busqueda de grupos candidatos sin contrapartida en rayos X: los 19 grupos de 20 sin cumulo en rayos X que coinciden con un cumulo Abell conocido muestran que el modelo recupera estructuras debiles ausentes en MCXC.
- Validacion cruzada de catalogos de cumulos: usar las predicciones como comprobacion independiente de catalogos existentes, flaggeando posibles falsos positivos o candidatos omitidos.
- Seleccion de objetivos para seguimiento espectroscopico: priorizar galaxias con alta probabilidad de pertenencia en regiones sin cobertura de rayos X, reduciendo el numero de espectros necesarios.
- Analisis de gran estructura a escala de 1.500 a 15.000 km/s: caracterizar la distribucion espacial de cumulos y su entorno en ese rango de profundidades de 2MRS.
- Estudios de robustez de catalogos: evaluar como cambian las predicciones al eliminar la magnitud K o forzar valores ausentes en el tipo morfologico, gracias al entrenamiento con datos ruidosos.
- Docencia y reproducion metodologica: ejemplo reproducible de learning-to-rank/clasificacion tabular con validacion por region del cielo para cursos de astroinformatica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUC, validacion cruzada por region del cielo | 0,944 |
| Miembros recuperados con 1 % de falsas alarmas | 41 % |
| AUC con entradas parcialmente ausentes o ruidosas | 0,919 |
| AUC de la version simple (sin aumentar datos) | 0,880 |
| AUC usando solo el numero de vecinos | 0,905 |
| Cumulos con al menos 5 galaxias recuperados (version simple) | 50 de 141 |
| Grupos sin cumulo en rayos X que coinciden con Abell | 19 de 20 |

No se han publicado resultados de benchmarks en la informacion disponible. Las cifras anteriores son de validacion del propio autor y proceden de la model card; no son comparables directamente con benchmarks de modelos de lenguaje.

## Requisitos de hardware

- No requiere GPU: la model card indica explicitamente que funciona en CPU.
- VRAM estimada: no disponible; con 35.113 galaxias de entrenamiento y ensamblados de arboles, el consumo de memoria es bajo, pero no se publican cifras.
- GPU recomendadas: no aplica; cualquier CPU convencional es suficiente.
- Cabe en GPU de consumo: no aplica (no hay pesos en el sentido habitual).
- Opciones de despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI; el unico camino documentado es `huggingface_hub.snapshot_download` seguido de `kamma_models.load`.
- Latencia y throughput: no disponibles; la model card solo senala que la inferencia es factible en CPU.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencias conceptuales de la misma tarea (clasificacion de pertenencia a cumulos de galaxias) cabria considerar metodos basados en densidad como Friends-of-Friends o el uso directo de la densidad de vecinos, para el cual el propio autor reporta una AUC de 0,905 frente a 0,944 de KammaCluster. No obstante, no hay datos de parametros, licencia ni rendimiento de esos metodos en la informacion disponible, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Requiere el survey completo: no esta disenado para clasificar galaxias por separado, sino para predecir sobre el catalogo entero con sus vecindades.
- Ajustado a la profundidad de 2MRS (1.500 a 15.000 km/s); su uso fuera de ese rango o en otro survey no esta validado.
- Restriccion de latitud galactica: solo validado para latitud galactica superior a 10 grados.
- Los catalogos de rayos X no detectan cumulos debiles, por lo que parte de las "falsas alarmas" pueden ser grupos reales; las metricas de precision dependen de la completitud del catalogo de referencia.
- El entrenamiento y la documentacion se hicieron con ayuda de IA (Claude), segun indica el autor; conviene revisar el codigo y los resultados antes de usarlo en produccion cientifica.
- Licencia CC BY 4.0 para pesos y textos, MIT para el codigo: uso comercial permitido con atribucion.
- No se publican detalles de hiperparametros ni de numero de ensamblados, lo que limita la reproducibilidad exacta.
- Sin descargas ni likes registrados en el momento de la consulta: no hay evidencia de uso en la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaCluster
- Repositorio de codigo, tests y modelos KAMMA: https://github.com/KammaKamma/kamma-models
- HEASARC (proveedor de MCXC): https://heasarc.gsfc.nasa.gov/
- Fuente de datos: 2MASS Redshift Survey, Huchra et al. 2012 (referencia citada en la model card)
- Fuente de etiquetas: MCXC, Piffaretti et al. 2011 (referencia citada en la model card)
