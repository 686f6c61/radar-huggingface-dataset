# csoai/meok-process-world-v0

## Resumen

MEOK experimental process-world predictor v0 es un componente neuronal experimental publicado por Council of AI (CSOAI) bajo el identificador `csoai/meok-process-world-v0`. No es un modelo de lenguaje ni un modelo fundacional de mundo fisico: es un predictor tabular de regresion que estima el siguiente estado agregado de seleccion de proveedores dentro de un proceso sintetico de compras declarado. Se deriva del motor de ensayo sintetico de CSOAI (`CSOAI-ORG/councilof-ai`), no de un ajuste fino de Cosmos ni de ningun modelo preentrenado de terceros.

El modelo seleccionado es un perceptron multicapa (`mlp-32-16-seed17`) con 980 parametros aprendidos, elegido por MAE de validacion entre 14 variantes comparadas (nueve redes neuronales con tamanos ocultos 8, 16 y 32→16 y semillas 7, 17 y 29, mas Ridge, extra-trees, persistencia, ensemble de salida y un hibrido restringido). Se entreno sobre 320 episodios sinteticos y 2.560 transiciones (1.600 filas de entrenamiento, 400 de validacion, 560 de test reservado).

Su relevancia es metodologica mas que de rendimiento: documenta de forma explicita un caso medido de combinacion de aproximacion aprendida con estructura conocida (proyeccion al simplejo y regla de caducidad del permiso), y advierte que el motor determinista exacto sigue siendo la autoridad para este dominio. El autor lo declara candidato de investigacion no cualificado para decidir acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) tabular, capas ocultas 32 y 16 |
| Parametros totales | 980 parametros aprendidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos exportados en JSON portable) |
| Idiomas soportados | Ingles (etiqueta `en`; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | JSON portable (`weights.json`) con verificacion SHA-256 |
| Libreria | scikit-learn (entorno de entrenamiento: Python 3.12, numpy 2.2.6, scipy 1.15.3, scikit-learn 1.7.2) |
| Tarea | `tabular-regression` (prediccion de estado siguiente) |
| Entradas | Vector de 11 caracteristicas numericas |
| Salidas | 4 componentes de estado (proporciones de poblacion sintetica) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de dos capas ocultas (32 y 16 neuronas) sobre un vector de entrada de 11 caracteristicas tabulares que describe el estado agregado de un proceso sintetico de seleccion de proveedores. El modelo predice cuatro componentes de estado correspondientes a proporciones de una poblacion sintetica, por lo que las salidas son fracciones que idealmente suman uno.

El entrenamiento se ejecuto en un job de CPU de Hugging Face (`csoai/6af27aba9737d9a9e08ea042`) a partir del motor fijado en el commit `4070aa6d3140ba10226677840f4873fbedd2467e` de `CSOAI-ORG/councilof-ai`. Se generaron 320 episodios sinteticos con 2.560 transiciones: 200 episodios (1.600 filas) para entrenamiento, 50 (400 filas) para validacion y 70 (560 filas) para test reservado. Se compararon 14 variantes: nueve redes (ocultas 8, 16 y 32→16 con semillas 7, 17 y 29), Ridge, extra-trees, persistencia, un ensemble de salida y un hibrido restringido. La seleccion se hizo por MAE de validacion, no por resultados de test.

La innovacion tecnica destacable es el hibrido restringido: aplica una regla conocida cuando el permiso de simulacion ha caducado y, en caso contrario, proyecta la prediccion sobre el simplejo (proporciones no negativas que suman uno). Los pesos JSON exportados se replicaron de forma independiente usando solo la biblioteca estandar de Python sobre las 560 filas de test, rechazando discrepancias de digest, entradas malformadas y valores no finitos. No se usaron pesos preentrenados ni salidas de modelos de terceros.

## Capacidades

- Prediccion de regresion tabular: estima el siguiente estado agregado (cuatro componentes de proporcion) a partir de un vector de 11 caracteristicas.
- Proyeccion estructurada: el hibrido aplica proyeccion al simplejo y una regla determinista de caducidad de permiso.
- Ejecucion sin framework de modelos: inferencia mediante `predict.py` con pesos JSON y verificacion SHA-256.
- Rechazo de entradas invalidas: descarta digest incorrecto, entradas malformadas y valores no finitos.
- Salida etiquetada: el resultado se marca explicitamente como `MODEL_PREDICTION_NOT_OBSERVED`.
- Sin capacidades de texto, codigo, matematicas simbolicas, vision, audio, tool calling, agentes ni razonamiento multi-paso.
- Monolingue en la practica: no procesa lenguaje; la etiqueta `en` aplica a la documentacion.

## Casos de uso

- Validacion de pipelines de simulacion sintetica: usar el modelo como aproximacion rapida del siguiente estado en el proceso de compras sintetico para comprobar que la logica de transicion del motor determinista se comporta como se espera en casos de prueba generados.
- Estudio de hibridos aprendizaje-estructura: emplear el hibrido restringido como ejemplo reproducible de como combinar una prediccion neuronal con una regla conocida (caducidad de permiso) y una restriccion geometrica (simplejo), midiendo la mejora de MAE de 0,00613 a 0,00288.
- Benchmark de seleccion de modelos tabulares: reutilizar el conjunto de 14 variantes comparadas (nueve MLP, Ridge, extra-trees, persistencia, ensemble e hibrido) como referencia para evaluar metodologias de seleccion por validacion en dominios sinteticos pequenos.
- Auditoria de reproducibilidad: verificar la cadena de procedencia (commit del motor, job de entrenamiento, hashes de origen y replica independiente sobre 560 filas de test) como plantilla para publicaciones experimentales trazables.
- Docencia e investigacion sobre limites de la aproximacion aprendida: ilustrar con datos medidos que un MAE medio bajo (0,00613) puede convivir con un error maximo por componente de 0,8377, y por que eso descalifica al modelo para decidir acciones.
- Pruebas de integracion de inferencia sin dependencias: ejecutar `predict.py` en entornos restringidos donde no se permite instalar frameworks de aprendizaje profundo, aprovechando que la inferencia solo requiere la biblioteca estandar de Python.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado (560 filas, 70 episodios), en fracciones de poblacion sintetica promediadas sobre cuatro componentes de estado:

| Variante | MAE medio en test | Peor error absoluto por componente |
|---|---:|---:|
| Neuronal seleccionada (mlp-32-16-seed17) | 0,006131327 | 0,837697423 |
| Neuronal + proyeccion al simplejo + regla de caducidad conocida | 0,002879733 | 0,749907660 |
| Ensemble de salida de nueve redes | 0,009127069 | 0,357089498 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje. El autor indica que no se ha establecido ninguna ventaja de velocidad o precision frente al motor determinista exacto, que sigue siendo la autoridad para este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el modelo tiene 980 parametros y los pesos se almacenan en un JSON portable.
- GPU recomendadas: no requiere GPU; el entrenamiento se ejecuto en un job de CPU de Hugging Face.
- Compatibilidad con GPU de consumo: irrelevante, cabe en cualquier CPU, incluidos entornos embebidos.
- Opciones de despliegue: script `predict.py` con Python 3.12 y biblioteca estandar; el entrenamiento y la comparacion de variantes requieren numpy 2.2.6, scipy 1.15.3 y scikit-learn 1.7.2. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera del orden de microsegundos a milisegundos por prediccion en CPU, sin cifras publicadas.
- Almacenamiento: pesos JSON de tamano despreciable; el conjunto de datos sintetico y los fixtures ocupan mas que el propio modelo.

## Comparativa con modelos similares

No hay modelos comparables directos publicados en la informacion disponible: se trata de un predictor tabular especifico de un dominio sintetico de compras, no de un modelo fundacional. La comparativa relevante es interna, entre las 14 variantes evaluadas por el autor:

| Variante | Tipo | MAE medio en test | Peor error por componente | Licencia |
|---|---|---:|---:|---|
| mlp-32-16-seed17 | MLP (32, 16) | 0,006131327 | 0,837697423 | MIT |
| Hibrido restringido | MLP + regla + simplejo | 0,002879733 | 0,749907660 | MIT |
| Ensemble de nueve redes | Ensemble neuronal | 0,009127069 | 0,357089498 | MIT |
| Ridge, extra-trees, persistencia | Baseline estadistico | No disponible en la informacion proporcionada | No disponible | MIT |

Frente al motor determinista exacto de CSOAI, el autor no reporta ventaja de precision ni de velocidad; el motor exacto permanece como referencia autoritativa.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no esta cualificado para decidir acciones: el hibrido restringido mantiene un peor error por componente cercano a 0,75 pese a su MAE medio bajo.
- Un MAE medio pequeno no implica predicciones individuales fiables; el peor error por componente de la variante neuronal seleccionada es 0,8377.
- El modelo usa proporciones de perfil completo del simulador (observacion privilegiada); no se ha probado la generalizacion a observacion parcial, dominio fisico ni dominio de cliente.
- No es un modelo de chat de proposito general ni un modelo fundacional de mundo fisico; no contiene pesos de NVIDIA Cosmos.
- Los permisos del fixture sintetico son controles logicos de simulacion, no aprobaciones humanas autenticadas.
- No se reclama ninguna puntuacion canonica GSPC, credencial de seguridad, resultado de cliente ni resultado fisico fotonico o cuantico.
- La inferencia no ejecuta red, herramientas, pagos, entrenamiento ni escritura GSPC; la salida se etiqueta como prediccion no observada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el de extrapolacion fuera de la distribucion sintetica de entrenamiento, no medida.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo es un candidato de investigacion experimental y su uso en produccion para decisiones no esta respaldado por los resultados publicados.
- Cualquier optimizacion futura contra el conjunto de test publicado exige un conjunto de evaluacion nuevo y no tocado para evitar fuga de datos.
- Sesgos conocidos: no documentados; el dominio sintetico y el tamano de la muestra (320 episodios) limitan la representatividad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csoai/meok-process-world-v0
- Dataset de transiciones: https://huggingface.co/datasets/csoai/meok-process-world-transitions-v0
- Codigo fuente canonico (commit fijado): https://github.com/CSOAI-ORG/councilof-ai/tree/1571ac990bb954f37a8e21d7677c11d33172d73b/harness/meok-process-lab
- Repositorio del motor: https://github.com/CSOAI-ORG/councilof-ai (commit `4070aa6d3140ba10226677840f4873fbedd2467e`)
- Job de entrenamiento en CPU de Hugging Face: `csoai/6af27aba9737d9a9e08ea042`
