# codewithraphael/classic-ml-from-scratch

## Resumen
`codewithraphael/classic-ml-from-scratch` no es un modelo de lenguaje ni una red neuronal preentrenada, sino un repositorio educativo publicado en Hugging Face con el tag `sklearn` que contiene implementaciones "desde cero" de algoritmos clasicos de machine learning en Python. Lo desarrolla el usuario `codewithraphael` y su objetivo explicito es didactico: ayudar a comprender como funcionan internamente regresion lineal, regresion logistica, K-Nearest Neighbors, Naive Bayes, arboles de decision y K-Means, sin depender de librerias de alto nivel como scikit-learn.

Aunque el repositorio se declara con `library_name: sklearn`, sus tags y la propia descripcion indican que los algoritmos estan codificados directamente en Python, con modulos auxiliares de preprocesado, metricas y visualizacion. Por tanto, su relevancia no reside en capacidades generativas ni en rendimiento de inferencia a escala, sino en su utilidad como material de estudio y referencia para quien quiera reproducir el funcionamiento matematico de los clasicos antes de pasar a frameworks de produccion.

Es importante senalar que la ficha se refiere a un proyecto de codigo y no a un modelo con parametros entrenados ni ventana de contexto; las filas de la tabla tecnica que no aplican se marcan como "no disponible" o "no aplica".

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de implementaciones de algoritmos clasicos de ML en Python: regresion lineal, regresion logistica, KNN, Naive Bayes, arboles de decision y K-Means) |
| Parametros totales | No aplica (no es un modelo de aprendizaje profundo con pesos entrenados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card y el tag `en`) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene codigo fuente Python, no artefactos de pesos del tipo safetensors o GGUF) |

## Arquitectura y entrenamiento
El proyecto no presenta una arquitectura de red neuronal, sino un conjuno de implementaciones independientes de algoritmos clasicos de aprendizaje automatico. La model card detalla la organizacion del codigo en carpetas: `algorithms/` contiene subdirectorios para `linear_regression`, `logistic_regression`, `kmeans`, `decision_tree`, `knn` y `naive_bayes`; `utils/` agrupa `preprocessing.py`, `metrics.py` y `visualization.py`; y complementa con `notebooks/experiments.ipynb`, `tests/test_algorithms.py`, `examples/demo.py` y `data/sample_datasets/`.

No se describe en la informacion disponible ningun proceso de entrenamiento a gran escala, numero de tokens, composicion de datasets, RLHF o DPO. El enfoque declarado es puramente educativo: cada implementacion esta disenada para ser simple, didactica y facil de seguir, de modo que el usuario pueda entender las matematicas y el flujo de entrenamiento y prediccion de cada algoritmo. Los datos de ejemplo parecen residir en `data/sample_datasets/`, pero no se especifican su tamano ni su contenido.

## Capacidades
- Implementaciones desde cero de regresion lineal y regresion logistica en Python.
- Implementacion desde cero de K-Nearest Neighbors.
- Implementacion desde cero de Naive Bayes.
- Implementacion desde cero de arboles de decision.
- Implementacion desde cero de K-Means clustering.
- Utilidades de preprocesado de datos, calculo de metricas y visualizacion.
- Notebook de experimentos para comparar y evaluar resultados.
- Conjunto de tests unitarios para los algoritmos.
- Script de demostracion (`examples/demo.py`) con ejemplos de uso.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio; no es un modelo generativo.

## Casos de uso
- Aprendizaje y docencia: usar el repositorio para estudiar como se implementan regresion lineal o logistica sin cajas negras, ejecutando los notebooks e inspeccionando cada paso matematico.
- Refuerzo de fundamentos en entrevistas tecnicas: repasar la implementacion de KNN o Naive Bayes para explicar derivaciones y complejidad computacional desde primeros principios.
- Prototipos didacticos de clasificacion: aplicar Naive Bayes o arboles de decision sobre conjuntos pequenos de `data/sample_datasets/` y comparar predicciones con implementaciones de scikit-learn.
- Practicas de clustering: ejecutar K-Means sobre datos sinteticos o de ejemplo para evaluar visualmente la particion resultante con `utils/visualization.py`.
- Pruebas de infraestructura de experimentacion: usar `tests/test_algorithms.py` y `examples/demo.py` como base para montar un pipeline simple de integracion de tests sobre algoritmos propios.
- Base para un port o una reimplementacion: partir del codigo modular de `algorithms/` para traducir cada algoritmo a NumPy vectorizado, a C++ u otro lenguaje, verificando la equivalencia con los tests incluidos.
- Material de formacion interna: distribuir el repositorio en bootcamps o cursos corporativos de introduccion al ML para que los alumnos implementen y evaluen cada algoritmo por si mismos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no aplica; el repositorio ejecuta codigo Python clasico y no requiere GPU para las implementaciones descritas.
- GPU recomendadas: ninguna en particular; es posible ejecutarlo en CPU. Los notebooks podrian beneficiarse de una GPU solo si el usuario anade aceleracion por ejemplo con frameworks como CuPy, extremo no documentado.
- Cabida en consumer GPU: no aplica; funciona en cualquier maquina con Python y las dependencias de `requirements.txt`.
- Opciones de despliegue: clonado directo del repositorio, `pip install` segun `requirements.txt` o `setup.py`, y ejecucion de `notebooks/experiments.ipynb` o `examples/demo.py`. No se contemplan servidores de inferencia como vLLM, TGI, llama.cpp u Ollama porque no hay modelos de lenguaje pesados.
- Latencia y throughput: no disponibles; dependen del tamano de los datos de ejemplo y de la implementacion concreta, ya que las versiones "from scratch" suelen ser mas lentas que las de librerias optimizadas.

## Comparativa con modelos similares
| Proyecto | Enfoque | Relevancia frente a este repositorio | Licencia |
|---|---|---|---|
| `scikit-learn` | Libreria madura y optimizada de ML clasico en Python | Es la referencia de produccion; este repositorio reimplementa desde cero para aprender su funcionamiento interno | BSD-3-Clause |
| `ML-From-Scratch` de Erik Linder-Noren (GitHub) | Coleccion amplia de algoritmos de ML y DL implementados desde cero en NumPy | Mismo espiritu educativo; aquel cubre mas terreno (incluye DL), este se centra en algoritmos clasicos | MIT |
| Implementaciones danas de regresion y clustering en repositorios personales en GitHub | Repositorios pequenos y similares en alcance | Comparabilidad alta por tamano y fin didactico, pero no siempre mantienen tests o nota de licencia | Variable |

No se dispone de datos de rendimiento comparado porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias
- No es un modelo de lenguaje ni un modelo preentrenado: no tiene parametros, contexto ni inferencia generativa; cualquier uso que asuma este tipo de comportamiento es erroneo.
- Las implementaciones "from scratch" estan pensadas para claridad y aprendizaje, no para produccion; en conjuntos grandes seran mas lentas y menos optimizadas que `scikit-learn`.
- No se han publicado benchmarks ni metricas de rendimiento en la informacion disponible.
- La unica muestra de cobertura de idioma es el ingles; no se documentan otros idiomas para la documentacion ni los datos.
- La descarga y la popularidad son minimas (0 descargas, 1 like al momento de la publicacion), lo que implica poca validacion comunitaria y riesgo de errores no detectados.
- Aunque la licencia MIT es permisiva y permite uso comercial, el repositorio es material educativo; conviene revisar las implementaciones antes de integrarlas en cualquier sistema.
- No se documentan sesgos ni alucinaciones porque el repositorio no genera contenido ni realiza predicciones sobre texto libre.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/codewithraphael/classic-ml-from-scratch
- Documentacion de scikit-learn (referencia externa no incluida en el repositorio): https://scikit-learn.org
- No se han proporcionado enlaces adicionales a papers, blogs, repositorios GitHub o demos en la informacion disponible.
