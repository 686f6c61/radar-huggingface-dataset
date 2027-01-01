# ddzhou/PLACE

## Resumen

PLACE es un modelo fundacional para reduccion de dimensionalidad desarrollado por Doudou Zhou. A diferencia de metodos clasicos como PCA, t-SNE o UMAP, que requieren elegir parametros como la metrica de distancia o el numero de vecinos, PLACE aprende directamente de los datos cuantas dimensiones son necesarias y como comparar las observaciones, sin intervencion del usuario. Recibe un conjunto de datos tabular y devuelve coordenadas listas para analisis (regresion, clustering, distancias) y una visualizacion en dos o tres dimensiones.

El modelo es una red neuronal de 389.518 parametros entrenada una unica vez sobre 2,6 millones de conjuntos de datos simulados con posiciones verdaderas conocidas. Se aplica tal cual a datos nuevos y sus coordenadas son invariantes a reordenaciones, reescalados, desplazamientos y cambios de signo de las variables. Su relevancia radica en que elimina la seleccion manual de hiperparametros, un punto critico en analisis exploratorio de datos de alta dimension.

La arquitectura exacta de la red no se detalla en la model card. El modelo se distribuye con licencia MIT, en formato safetensors, a traves de la libreria `place-dr`, y esta orientado a extraccion de caracteristicas y visualizacion de datos tabulares y estadisticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (tipo concreto no disponible; el modelo card solo indica que es una red de 389.518 parametros) |
| Parametros totales | 389.518 (metadatos del Hub: 389.743) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de reduccion de dimensionalidad, no de texto); requiere al menos 40 observaciones y 15 variables |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precision completa; el modelo card no menciona cuantizacion) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` incluido en la instalacion) |

## Arquitectura y entrenamiento

PLACE es una red neuronal de 389.518 parametros entrenada una sola vez sobre 2,6 millones de conjuntos de datos simulados con posiciones verdaderas conocidas. La model card no especifica la arquitectura interna (numero de capas, tipo de bloques, mecanismo de atencion o similar), por lo que este dato no esta disponible. El modelo decide a partir de los datos el numero de dimensiones necesarias y la forma de comparar las observaciones, sin que el usuario elija distancia, numero de vecinos ni otros parametros.

Una propiedad tecnica destacable es la invarianza de las coordenadas: no cambian al reordenar, reescalar o desplazar las variables, ni al invertir sus signos. El modelo se aplica a los datos tal cual, sin reentrenamiento. La instalacion incluye los pesos en `model.safetensors`, de modo que no es necesario descargar nada adicional. El codigo de uso expone `r.d` (dimensiones elegidas), `r.coordinates()`, `r.visualization()`, `r.recovered` (proporcion estimada de posiciones recuperadas) y `r.error` (error cuadratico esperado por observacion).

## Capacidades

- Reduccion de dimensionalidad automatica sobre datos tabulares: el modelo elige el numero de dimensiones (`r.d`) sin hiperparametros del usuario.
- Generacion de coordenadas para regresion, clustering y comparacion de distancias (`r.coordinates()`).
- Visualizacion en dos o tres dimensiones (`r.visualization()`, `r.visualization(3)`).
- Estimacion de calidad del resultado mediante `r.recovered` y `r.error`.
- Invarianza a reordenacion, reescalado, desplazamiento y cambio de signo de variables.
- Procesamiento de conjuntos de datos con mas de 1000 observaciones mediante particion en bloques que comparten observaciones de referencia.
- Tratamiento de valores ausentes mediante imputacion por la mediana de cada variable.
- Ejecucion en GPU opcional (`fit(X, device="cuda")`).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues en el sentido habitual.

## Casos de uso

- Analisis exploratorio de datos tabulares de alta dimension: el modelo recibe la matriz de variables y devuelve coordenadas y visualizacion sin que el analista tenga que probar combinaciones de distancia, perplexity o numero de vecinos, lo que acelera la inspeccion inicial de conjuntos como los 46 datasets publicos evaluados.
- Clustering previo a modelos supervisados: las coordenadas generadas por `r.coordinates()` se pueden pasar directamente a algoritmos de clustering; en los 7 conjuntos publicos evaluados, PLACE alcanza un adjusted Rand index de 0,55 frente a 0,36 de PCA y 0,50 de t-SNE y UMAP.
- Visualizacion de datos con grupos conocidos: `r.visualization()` produce una proyeccion en la que el 79% de los vecinos pertenecen al mismo grupo en los 7 conjuntos publicos evaluados, util para comunicar estructura a equipos no tecnicos.
- Analisis de datos con variables calculadas o redundantes: en los 46 conjuntos publicos evaluados, PLACE conserva el 72% de los vecinos al anadir variables derivadas, frente al 40% de PCA y t-SNE y el 39% de UMAP, lo que lo hace adecuado cuando el conjunto de caracteristicas crece.
- Pruebas estadisticas de dos muestras sobre datos de grabaciones: con las coordenadas de PLACE, las pruebas de dos muestras alcanzan una potencia del 66% en 127 pares de grupos, frente al 55% de PCA y el 12% de UMAP.
- Reduccion de dimensionalidad para modelos predictivos: las coordenadas sirven como entrada a regresion; PLACE explica el 39% de la varianza en 26 resultados continuos (igual que PCA) y obtiene un 61% de exactitud en 21 resultados categoricos.
- Recuperacion de estructura en datos con ruido o con pocas dimensiones informativas: en el ejemplo de la model card, con 1000 observaciones y solo 100 variables relevantes, PLACE recupera el 99,7% de las posiciones frente al 13% de UMAP y menos del 1% de PCA y t-SNE.

## Benchmarks y rendimiento

Resultados publicados en la model card (proporcion de los 20 vecinos mas cercanos reales que se conservan en la salida, salvo que se indique otra metrica):

| Conjunto / tarea | PLACE | PCA | MDS | t-SNE | UMAP |
|---|---|---|---|---|---|
| 21 tipos de datos simulados (200 obs., 100 variables), precision media | 71% | 62% | no disponible | 52% | 51% |
| Vecinos conservados al anadir variables calculadas, 46 conjuntos publicos | 72% | 40% | 22% | 40% | 39% |
| Vecinos del mismo grupo en la visualizacion, 7 conjuntos publicos | 79% | no disponible | 50% | 74% | 71% |
| Adjusted Rand index de clusters frente a grupos conocidos, 7 conjuntos publicos | 0,55 | 0,36 | 0,30 | 0,50 | 0,50 |
| Angulos mas cercanos recuperados en objetos rotados (visualizacion) | 77% | 73% | 57% | 70% | 68% |
| Potencia de pruebas de dos muestras, 127 pares de grupos de grabaciones | 66% | 55% | 43% | 20% | 12% |
| Exactitud de prediccion, 21 resultados categoricos | 61% | 59% | 59% | 52% | 58% |
| Varianza explicada por las coordenadas, 26 resultados continuos | 39% | 39% | 39% | 22% | 29% |

En los 21 tipos de datos simulados, PLACE es el mejor metodo o esta a menos de 0,02 del mejor en todos los casos, mientras que el resto de metodos falla en alguno de ellos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a este modelo) en la informacion disponible.

## Requisitos de hardware

- Con 389.518 parametros, el modelo es extremadamente ligero: los pesos en safetensors ocupan menos de 2 MB en precision de 32 bits, por lo que cabe en cualquier GPU consumer, incluida una GTX 1060 o una iGPU con suficiente memoria, y tambien en CPU.
- GPU recomendadas: no se especifica ninguna en la model card; el uso de GPU es opcional (`fit(X, device="cuda")`). Cualquier GPU con CUDA es suficiente por el tamano del modelo.
- Despliegue: el modelo se instala con `pip install git+https://github.com/DoudouZhou/place` y se usa mediante la libreria `place_dr` (funcion `fit`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a la pagina USAGE.md del repositorio para tiempos de computo.
- El consumo de memoria dominante no es el modelo sino la matriz de entrada: el modelo card recomienda al menos 40 observaciones y 15 variables, y divide conjuntos de mas de 1000 observaciones en bloques con observaciones de referencia.

## Comparativa con modelos similares

| Criterio | PLACE | PCA | t-SNE | UMAP |
|---|---|---|---|---|
| Parametros | 389.518 (red entrenada) | Sin parametros entrenados | Sin parametros entrenados | Sin parametros entrenados |
| Seleccion de dimensiones | Automatica (`r.d`) | Manual (varianza acumulada) | Manual (perplexity, dimensiones) | Manual (n_neighbors, min_dist) |
| Precision media en 21 datos simulados | 71% | 62% | 52% | 51% |
| Vecinos conservados al anadir variables (46 conjuntos) | 72% | 40% | 40% | 39% |
| Varianza explicada (26 resultados continuos) | 39% | 39% | 22% | 29% |
| Licencia | MIT | Libreria de uso general | Libreria de uso general | Libreria de uso general |
| Disponibilidad | safetensors en Hugging Face (`ddzhou/PLACE`) | Implementaciones en scikit-learn y similares | Implementaciones en scikit-learn y similares | Paquete `umap-learn` |

No se dispone de datos de benchmarks para MDS en los 21 tipos simulados ni de otros modelos fundacionales de reduccion de dimensionalidad con los que comparar; ese dato figura como no disponible.

## Limitaciones y advertencias

- El modelo esta pensado para conjuntos con al menos 40 observaciones y 15 variables; por debajo de esos umbrales su comportamiento no esta garantizado.
- Con mas de 1000 observaciones, PLACE divide el conjunto en bloques que comparten observaciones de referencia, lo que puede afectar la coherencia global de las coordenadas.
- Los valores ausentes se imputan por la mediana de la variable y las variables categoricas deben codificarse como indicadores; no hay tratamiento nativo de categoricas.
- Si `r.recovered` es cercano a cero, los datos contienen poca estructura recuperable y no deben interpretarse los grupos aparentes de la visualizacion.
- En varianza explicada de resultados continuos (39%) PLACE iguala a PCA pero no lo supera; en precision de prediccion categorica (61%) la mejora sobre PCA (59%) es pequena.
- La model card no documenta sesgos especificos ni riesgos de alucinacion, que no aplican en el sentido habitual a un modelo de reduccion de dimensionalidad.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero la model card no incluye clausulas adicionales de uso responsable.
- La arquitectura interna y los detalles del entrenamiento (composicion exacta de los 2,6 millones de conjuntos simulados, funcion de perdida) no estan documentados en la informacion disponible, lo que limita la reproducibilidad del entrenamiento.
- El repositorio de Hugging Face registra 0 descargas y 0 likes en el momento de la consulta, y el modelo se publico el 1 de enero de 2027; se trata de un lanzamiento muy reciente sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/ddzhou/PLACE
- Paper (arXiv): https://arxiv.org/abs/2612.48748
- Codigo: https://github.com/DoudouZhou/place
- Demo: https://doudouzhou.github.io/place
- Probar con datos propios: https://doudouzhou.github.io/place/try.html
- Resultados completos: https://doudouzhou.github.io/place/results.html
- Guia de uso: https://github.com/DoudouZhou/place/blob/main/USAGE.md
