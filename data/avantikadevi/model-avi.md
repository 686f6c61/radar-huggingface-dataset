# avantikadevi/model-avi

## Resumen

`avantikadevi/model-avi` es un repositorio de Hugging Face que contiene modelos de aprendizaje automatico clasico para segmentacion de clientes, no un modelo de lenguaje. Lo publica el usuario avantikadevi (junto con Laveena, segun la model card) y agrupa cuatro artefactos serializados con `joblib` entrenados con scikit-learn 1.9.1 sobre el dataset UCI Online Retail.

El repositorio compara dos enfoques de clustering sobre las variables RFM (recency, frequency, monetary): k-means sobre datos transformados con `log1p` y escalado, y una alternativa que anade un paso de PCA antes de un modelo de mezcla gaussiana (GMM). Se publican variantes con 3 y 5 segmentos.

Su relevancia es limitada y de caracter academico: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas, y el tamano del repo figura como 0.0 GB. Es util como ejemplo reproducible de un flujo de segmentacion RFM, no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: k-means y PCA + Gaussian mixture (scikit-learn) |
| Parametros totales | No disponible (modelos clasicos; el numero de parametros no aplica) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (artefactos `joblib`, no cuantizables como un LLM) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `joblib` (`.joblib`), serializacion de scikit-learn |
| Libreria | scikit-learn 1.9.1 |
| Entradas | recency (dias), frequency (pedidos), monetary (GBP) |
| Numero de segmentos | 3 y 5 |
| Dataset de entrenamiento | UCI Online Retail |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El repositorio contiene cuatro ficheros: `model_A_k3.joblib` y `model_A_k5.joblib`, que aplican `log1p`, escalado y k-means con 3 y 5 clusters; y `model_B_k3.joblib` y `model_B_k5.joblib`, que aplican `log1p`, escalado, PCA y un Gaussian mixture con 3 y 5 componentes. Todo el pipeline se entreno con scikit-learn 1.9.1 sobre el dataset UCI Online Retail.

La model card no detalla el numero de registros, la composicion del dataset ni los hiperparametros concretos (por ejemplo, el numero de componentes de PCA o el tipo de covarianza del GMM). Tampoco se indica si hubo seleccion de caracteristicas, validacion cruzada o criterios de eleccion entre los dos enfoques mas alla de las metricas de clustering reportadas.

## Capacidades

- Agrupacion no supervisada de clientes en 3 o 5 segmentos a partir de tres variables RFM.
- Transformacion previa de las variables mediante `log1p` y escalado, integrada en los artefactos `joblib`.
- Reduccion de dimensionalidad con PCA en la variante B, antes del ajuste del Gaussian mixture.
- Asignacion de nuevos clientes a un cluster existente mediante `predict` de scikit-learn, siempre que se respete el mismo preprocesado.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Segmentacion RFM de una base de clientes de comercio electronico: aplicar el pipeline sobre recency, frequency y monetary para obtener 3 o 5 grupos y disenar campanas diferenciadas por segmento.
- Analisis exploratorio academico: reproducir la comparacion entre k-means y PCA + GMM reportada en la model card como ejercicio de evaluacion de clustering.
- Priorizacion de clientes de alto valor: usar el cluster con mayor `monetary` y `frequency` para identificar cuentas VIP y orientar acciones de retencion.
- Deteccion de clientes inactivos: el cluster con mayor `recency` sirve para lanzar campanas de reactivacion.
- Prototipado rapido en notebooks: al ser artefactos `joblib` pequenos, se cargan con `joblib.load` en segundos para experimentar con etiquetas de segmento.
- Comparacion de metricas internas de clustering: usar los valores de silhouette y Davies-Bouldin publicados como referencia al evaluar otros algoritmos sobre el mismo dataset.

## Benchmarks y rendimiento

Metricas internas de clustering reportadas en la model card:

| Modelo | Segmentos | Silhouette | Davies-Bouldin |
|---|---|---|---|
| k-means | 3 | 0.337 | 1.048 |
| PCA + GMM | 3 | 0.221 | 1.166 |
| k-means | 5 | 0.316 | 0.988 |
| PCA + GMM | 5 | 0.286 | 1.036 |

En todos los casos k-means obtiene mejor silhouette (mas alto es mejor) y mejor Davies-Bouldin (mas bajo es mejor) que PCA + GMM. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; son modelos clasicos de scikit-learn que se ejecutan en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo: el repositorio ocupa 0.0 GB y los artefactos `joblib` son ligeros.
- Despliegue: carga directa con `joblib.load` en Python con scikit-learn 1.9.1; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del volumen de datos y del hardware de CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de segmentacion RFM publicados en Hugging Face con los que contrastar parametros, metricas o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; conviene contactar con el autor antes de reutilizarlo.
- Entrenado sobre un unico dataset (UCI Online Retail): los clusters pueden no generalizar a otros dominios o a otras definiciones de RFM.
- Dependencia de version: los artefactos se generaron con scikit-learn 1.9.1; versiones distintas pueden producir avisos o incompatibilidades al cargarlos.
- Preprocesado obligatorio: cualquier dato nuevo debe pasar por `log1p` y escalado con los mismos parametros ajustados en entrenamiento; de lo contrario las asignaciones de cluster no son validas.
- Sin informacion sobre sesgos, tamano de muestra, hiperparametros ni validacion: la reproducibilidad es limitada.
- Metricas de silhouette moderadas (0.221-0.337): la separacion entre clusters es debil y los segmentos pueden solaparse.
- Repositorio sin descargas ni likes y con fecha de creacion futura en los metadatos (2026-12-23): tratar con cautela su procedencia y mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/avantikadevi/model-avi
- Dataset UCI Online Retail: https://archive.ics.uci.edu/dataset/352/online+retail
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
