# KCB1/Lift

## Resumen

Lift es un repositorio de investigacion publicado por el usuario KCB1 en Hugging Face que acompania al trabajo "Lift: Rethinking 3D Attribute Fitting through Geometric Acquisition". No se trata de un modelo de lenguaje generativo, sino de un conjunto de materiales experimentales sobre como construir atributos 3D persistentes (lenguaje, temperatura, normales de superficie y partes de objetos) a partir de vistas registradas y geometria de escena. El nucleo metodologico es DirectLift, un procedimiento que combina observaciones entre vistas mediante correspondencias geometricas y construye campos de atributos antes de aplicar un ajuste especifico por escena.

El interes del trabajo reside en su analisis critico del fitting: los autores muestran que la ganancia del ajuste depende del campo de partida y de la escena, y que una mejor renderizacion puede coexistir con consultas 3D locales menos precisas. En el estudio de normales sobre Replica, el ajuste redujo el error de renderizacion retenido de 14,12° a 10,33°, pero el error de consulta al Gaussiano mas cercano subio de 13,56° a 36,62°.

El repositorio tiene un tamano de 3,2 TB y contiene principalmente artefactos de evaluacion, modelos gaussianos, campos guardados y archivos de escenas, no pesos de un modelo neuronal en el sentido habitual. La model card no proporciona arquitectura de red, numero de parametros ni ventana de contexto, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el trabajo describe campos de atributos 3D construidos sobre vistas registradas y geometria; no se detalla una arquitectura neuronal concreta en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (etiqueta `language: en` en la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene modelos gaussianos, campos guardados y salidas de evaluacion; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de red neuronal con capas, atencion o parametros. El objeto de estudio son los campos de atributos 3D: representaciones persistentes de propiedades como lenguaje, temperatura, normales de superficie y partes de objetos, construidas a partir de vistas registradas y su geometria asociada. El metodo DirectLift combina evidencia entre vistas mediante correspondencias geometricas y genera un campo de atributos antes de cualquier ajuste especifico de escena.

El entrenamiento o ajuste se plantea como un proceso de fitting por escena sobre esos campos. Los experimentos comparan el campo construido directamente con variantes ajustadas y miden el efecto en nuevas vistas y en consultas a localizaciones 3D fijas. No se indican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni el uso de RLHF o DPO, ya que el trabajo no es un modelo de lenguaje. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Construccion de campos de atributos 3D de lenguaje a partir de vistas registradas, evaluados en LERF-OVS y 3D-OVS.
- Estimacion y ajuste de normales de superficie, con evaluacion en Replica mediante error de renderizacion y error de consulta espacial.
- Modelado de temperatura en escenas, evaluado en ThermoScenes y RGBT.
- Segmentacion de partes de objetos, con puntuaciones por objeto para 200 objetos en PartObjaverse-Tiny y salidas de lineas base de segmentacion.
- Analisis comparativo entre adquisicion directa y ajuste especifico de escena, cuantificando la ganancia en mIoU y el compromiso entre calidad de render y precision de consultas locales.
- Publicacion de materiales de reproduccion: campos guardados, modelos gaussianos, salidas de evaluacion y comparaciones con metodos de referencia.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision general, audio ni modo de razonamiento.

## Casos de uso

- Investigacion en campos de atributos 3D: el repositorio permite reproducir los experimentos de LERF-OVS y 3D-OVS para estudiar como la adquisicion geometrica afecta a las predicciones de lenguaje en 3D.
- Evaluacion de metodos de fitting por escena: los materiales de Replica permiten medir el compromiso entre error de renderizacion y error de consulta espacial, util para disenar pipelines de reconstruccion.
- Segmentacion semantica de partes de objetos: las puntuaciones por objeto y las lineas base de PartObjaverse-Tiny sirven para comparar nuevos metodos de part segmentation.
- Termografia y atributos fisicos en 3D: los datos de ThermoScenes y RGBT permiten estudiar la fusion de temperatura con geometria de escena.
- Reproduccion de resultados academicos: los archivos de paper-results y reproduction permiten verificar cifras y configuraciones sin reentrenar desde cero.
- Desarrollo de sistemas de consulta 3D: las salidas de consulta espacial sirven para calibrar la precision de consultas a localizaciones fijas en escenas reconstruidas.
- Benchmarking de lineas base: las carpetas baseline y partseg_baseline facilitan la comparacion con metodos alternativos en las mismas escenas.

## Benchmarks y rendimiento

Los unicos resultados cuantitativos publicados en la model card son los siguientes.

| Estudio | Metrica | Resultado |
|---|---|---|
| LERF-OVS, holdout de atributos (4 escenas) | Mejora del campo latent-first tras fitting | +6,00 puntos de mIoU |
| LERF-OVS, holdout de atributos (4 escenas) | Diferencia de una construccion directa alternativa respecto al resultado ajustado | dentro de 1,94 puntos |
| Replica, estudio de normales (8 escenas) | Error de render retenido antes del fitting | 14,12° |
| Replica, estudio de normales (8 escenas) | Error de render retenido despues del fitting | 10,33° |
| Replica, estudio de normales (8 escenas) | Error de consulta al Gaussiano mas cercano antes del fitting | 13,56° |
| Replica, estudio de normales (8 escenas) | Error de consulta al Gaussiano mas cercano despues del fitting | 36,62° |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks de modelos de lenguaje, ya que el trabajo no es de esa categoria.

## Requisitos de hardware

- No disponible: la model card no especifica VRAM, GPU recomendadas ni latencia de inferencia.
- El repositorio ocupa 3234,8 GB, por lo que su descarga y almacenamiento requieren infraestructura de almacenamiento de varios terabytes, no una GPU consumer.
- Los materiales incluyen modelos gaussianos y campos guardados; su carga depende del framework de reconstruccion 3D empleado, que no se detalla.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefactos.
- No se dispone de estimaciones de throughput ni de latencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de parametros, contexto o licencia de alternativas. El repositorio incluye carpetas de lineas base (baseline y partseg_baseline) con salidas de metodos de comparacion, pero la model card no las nombra ni cuantifica en esta ficha.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial esta permitido.
- No se especifican sesgos conocidos ni evaluaciones de robustez fuera de las escenas de los benchmarks citados.
- El alcance linguistico declarado es unicamente ingles.
- Los resultados se limitan a cuatro escenas en LERF-OVS y ocho en Replica, ademas de ThermoScenes, RGBT y PartObjaverse-Tiny; la generalizacion a otras escenas no esta documentada.
- El estudio de Replica muestra que el fitting puede degradar la precision de consultas 3D locales (de 13,56° a 36,62°) aunque mejore el render, un riesgo relevante para aplicaciones que consulten atributos en puntos concretos.
- El repositorio es un archivo de investigacion de 3,2 TB con artefactos de evaluacion, no un modelo listo para produccion; no hay pipeline declarado ni instrucciones de inferencia.
- No se dispone de informacion sobre alucinacion, ya que no es un modelo generativo de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KCB1/Lift
- Resultados del paper: https://huggingface.co/KCB1/Lift/tree/main/paper-archive/paper-results
- Materiales de reproduccion: https://huggingface.co/KCB1/Lift/tree/main/paper-archive/reproduction
- Datasets (LERF-OVS, 3D-OVS, Replica): https://huggingface.co/KCB1/Lift/tree/main/data
- Lineas base: https://huggingface.co/KCB1/Lift/tree/main/baseline
- Lineas base de segmentacion de partes: https://huggingface.co/KCB1/Lift/tree/main/partseg_baseline
- Experimentos relacionados: https://huggingface.co/KCB1/Lift/tree/main/paper-archive/related-experiments
