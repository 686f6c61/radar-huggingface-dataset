# hoangnam12332/bank-marketing-rf

## Resumen

`hoangnam12332/bank-marketing-rf` es un pipeline de scikit-learn basado en Random Forest para clasificacion tabular binaria: estima la probabilidad de que un cliente de banca suscriba un deposito a plazo en una campana telefonica. Lo publica el usuario `hoangnam12332` el 28 de diciembre de 2026 y se entrenó sobre el dataset UCI Bank Marketing (`bank-additional-full.csv`), disponible en el mismo espacio del autor.

El modelo no es una red neuronal ni un modelo de lenguaje: es un artefacto tabular serializado en `.pkl` que se carga con `joblib.load` y espera un DataFrame de pandas con las columnas originales de la llamada, sin la variable `duration`. Su interes practico reside en el tratamiento explicito de la fuga de datos (`duration` solo se conoce despues de la llamada) y en la metrica de negocio Precision@Top12 %, pensada para priorizar una cola de llamadas con capacidad limitada.

El repositorio ocupa 0,0 GB, no registra descargas ni likes en el momento de la consulta y se distribuye bajo licencia MIT. El autor lo presenta como la pieza de puntuacion de un proyecto con codigo fuente y aplicacion web en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn con clasificador Random Forest (bolsa de arboles de decision sobre caracteristicas tabulares preprocesadas) |
| Parametros totales | No disponible (no aplicable a un bosque aleatorio de scikit-learn) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia; entrada tabular de una fila por cliente) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones; los estimadores de scikit-learn no soportan GGUF ni formatos similares) |
| Idiomas soportados | No disponible (entrada tabular, no textual) |
| Licencia | MIT |
| Formato de pesos | `.pkl` serializado con joblib (`bank_marketing_rf.pkl`) |
| Libreria | scikit-learn |
| Tarea (pipeline) | tabular-classification |
| Dataset de entrenamiento | `hoangnam12332/bank-marketing-uci` (`bank-additional-full.csv`, UCI Bank Marketing) |
| Metricas declaradas | precision_at_top12_pct, lift_at_top12_pct, roc_auc, pr_auc |
| Tamano del repositorio | 0,0 GB |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento

El artefacto es un `Pipeline` de scikit-learn que encadena un preprocesamiento (codificacion one-hot de las columnas categoricas, escalado de las columnas numericas y derivacion de la caracteristica `was_contacted_before`, tratando `pdays=999` como ausencia de contacto previo) con un clasificador Random Forest. El autor indica que la columna `duration` se elimina de forma deliberada antes de la particion, la validacion cruzada y el ajuste, porque solo se conoce una vez finalizada la llamada y no debe influir en una puntuacion previa al contacto.

El entrenamiento usa validacion cruzada estratificada de 5 pliegues sobre el conjunto de entrenamiento y reporta resultados sobre un conjunto de test reservado. No se documentan el numero de arboles, la profundidad maxima, el tamaño minimo de hoja ni otros hiperparametros del bosque, ni el numero de caracteristicas tras el one-hot encoding. El dataset fuente es `bank-additional-full.csv`, con 41.188 registros segun la fraccion de capacidad citada (5.000 / 41.188). No hay informacion sobre tecnicas de ponderacion de clases, calibracion de probabilidades ni reentrenamiento periodico.

## Capacidades

- Clasificacion binaria tabular: asigna a cada fila una puntuacion de probabilidad de suscripcion de deposito a plazo.
- Ranking de leads: las metricas Precision@Top12 % y Lift@Top12 % estan calculadas para priorizar el 12 % superior de la cola de llamadas.
- Preprocesamiento integrado: el pipeline acepta columnas originales y aplica one-hot encoding, escalado y la variable derivada `was_contacted_before`.
- Prediccion sin fuga de informacion: excluye `duration`, por lo que la puntuacion es utilizable antes de realizar la llamada.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Sin capacidades multilingues ni multimodalidad.
- Sin modo de razonamiento ni salida estructurada mas alla de la prediccion del estimador de scikit-learn.

## Casos de uso

- Priorizacion de campanas telefonicas: ordenar una lista de contactos potenciales por probabilidad estimada de suscripcion y llamar solo al 12 % superior, donde el modelo reporta un lift de 4,58x frente a la tasa base del conjunto de test.
- Dimensionamiento de equipos de telemarketing: con la capacidad de llamadas diaria como restriccion, seleccionar el umbral de puntuacion que maximiza suscripciones por hora de operador.
- Asignacion de leads por canal y perfil: usar las puntuaciones junto con variables de contacto previo (`was_contacted_before`, `pdays`) para decidir a que cola de agente o que secuencia de seguimiento enviar cada cliente.
- Integracion en un CRM como microservicio: cargar `bank_marketing_rf.pkl` con `joblib.load` y exponer un endpoint que reciba un DataFrame con el esquema de la llamada y devuelva la probabilidad.
- Analisis de sensibilidad comercial: evaluar como cambia la cola priorizada ante distintos escenarios de variables de campana (mes, duracion de la campana previa, indicadores macroeconomicos del dataset).
- Reproduccion academica y comparativa de modelos tabulares: el benchmark de validacion cruzada del autor sirve como linea base (ROC-AUC 0,7707 del bosque frente a 0,7889 de la regresion logistica) para nuevos experimentos sobre el mismo dataset.
- Prototipado en aplicaciones web: el autor enlaza una aplicacion web sobre este artefacto, util para demostraciones de scoring de leads sin infraestructura de GPU.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado, segun la model card:

| Metrica | Valor |
|---|---:|
| ROC-AUC | 0,8131 |
| PR-AUC | 0,4937 |
| F1 | 0,5226 |
| Precision | 0,4474 |
| Recall | 0,6282 |
| Precision@Top12 % | 0,5155 |
| Lift@Top12 % | 4,58x |

La fraccion Top 12 % corresponde a la capacidad de ranking (5.000 / 41.188); en la muestra estratificada de test, la fraccion superior evaluada contiene 1.001 leads. El lift compara la tasa de conversion del grupo seleccionado con la linea base aleatoria del conjunto de test.

Benchmark de validacion cruzada estratificada de 5 pliegues sobre la particion de entrenamiento:

| Modelo | ROC-AUC | PR-AUC | F1 |
|---|---:|---:|---:|
| Dummy | 0,5000 | 0,1127 | 0,0000 |
| Regresion logistica | 0,7889 | 0,4493 | 0,3386 |
| Arbol de decision | 0,6206 | 0,1790 | 0,3196 |
| Random Forest | 0,7707 | 0,4092 | 0,3669 |

El bosque obtiene el mejor F1 del benchmark en validacion cruzada, pero la regresion logistica lo supera en ROC-AUC y PR-AUC.

## Requisitos de hardware

- VRAM: no se requiere GPU. El modelo es un pipeline de scikit-learn que se ejecuta en CPU.
- Memoria RAM: no se especifica; el artefacto `.pkl` ocupa menos de 0,1 GB segun el tamaño de repositorio declarado (0,0 GB) y se carga completo en memoria.
- GPU recomendadas: ninguna. Cualquier CPU sirve para inferencia; el coste dominante es la transformacion de las columnas tabulares.
- Despliegue: `joblib.load` en un proceso Python con pandas y scikit-learn; tambien es viable servirlo con FastAPI, Flask o BentoML.
- Opciones no aplicables: vLLM, llama.cpp, Ollama y TGI no soportan este tipo de artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Escalado: al ser un bosque aleatorio, el coste de inferencia crece con el numero de arboles y filas; el autor no publica el numero de arboles.

## Comparativa con modelos similares

Comparativa con los modelos evaluados en el propio benchmark del autor sobre la misma particion de entrenamiento:

| Modelo | ROC-AUC (CV) | PR-AUC (CV) | F1 (CV) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Random Forest (este modelo) | 0,7707 | 0,4092 | 0,3669 | MIT | Hugging Face, `hoangnam12332/bank-marketing-rf` |
| Regresion logistica | 0,7889 | 0,4493 | 0,3386 | No disponible en la informacion | Solo como resultado del benchmark |
| Arbol de decision | 0,6206 | 0,1790 | 0,3196 | No disponible en la informacion | Solo como resultado del benchmark |
| Dummy | 0,5000 | 0,1127 | 0,0000 | No disponible en la informacion | Solo como resultado del benchmark |

No se dispone de comparativas con otros modelos publicados en Hugging Face para el mismo dataset ni con variantes de gradient boosting (XGBoost, LightGBM, CatBoost): no disponible.

## Limitaciones y advertencias

- Sesgo potencial del dataset UCI Bank Marketing: los datos provienen de una campana concreta de una entidad bancaria portuguesa y de un periodo historico fijo; el modelo puede degradarse en poblaciones o mercados distintos.
- Fuga de datos evitada a proposito: `duration` se excluye, de modo que el rendimiento reportado no es comparable con el de modelos que la usan; cualquier comparacion con cifras publicadas que incluyan `duration` no es valida.
- Riesgo de sobreajuste al esquema de entrada: el pipeline espera exactamente las columnas originales de la llamada, sin `duration`; un DataFrame con columnas adicionales, faltantes o con tipos distintos puede fallar o producir resultados incorrectos.
- Sin calibracion documentada: las probabilidades del bosque no se declaran calibradas, por lo que no deben usarse directamente como probabilidades de negocio sin validacion adicional.
- Desempeño modesto en la clase positiva: PR-AUC de 0,4937 y precision de 0,4474 en test implican una tasa relevante de falsos positivos, lo que afecta al coste por llamada.
- Licencia MIT permisiva para uso comercial, sin restricciones de atribucion mas alla de conservar el aviso de copyright; el dataset fuente se distribuye bajo CC BY 4.0 (Moro, Rita y Cortez, 2014) y requiere atribucion.
- Repositorio sin descargas ni likes en el momento de la consulta: no existe comunidad que haya validado el artefacto fuera del proyecto del autor.
- Sin informacion sobre versiones de scikit-learn y pandas usadas, lo que puede provocar incompatibilidades al cargar el `.pkl` en entornos actuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoangnam12332/bank-marketing-rf
- Dataset en Hugging Face: https://huggingface.co/datasets/hoangnam12332/bank-marketing-uci
- Codigo fuente y aplicacion web: https://github.com/NamNguyenHoangVn/bank-marketing-random-forest
- Dataset original UCI Bank Marketing, DOI: https://doi.org/10.24432/C5K306
- Referencia: Moro, S., Rita, P., y Cortez, P. (2014), Bank Marketing, UCI Machine Learning Repository (licencia CC BY 4.0).
