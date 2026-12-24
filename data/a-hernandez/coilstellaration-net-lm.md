# a-hernandez/coilstellaration-net-lm

## Resumen

`coilstellaration-net-lm` es un modelo de diseno de bobinas para el benchmark CoilStellaration, publicado por el autor `a-hernandez` en Hugging Face. No es un modelo de lenguaje convencional pese al sufijo "lm": se trata de un modelo neuronal que propone un conjunto de bobinas (coilset) a partir de un contorno de plasma, cuatro objetivos de diseno, el numero de periodos de campo y el numero de bobinas, y lo entrega como un unico fichero ONNX listo para inferencia.

El problema que resuelve es el de la optimizacion de geometria de bobinas para dispositivos de fusion de tipo estelarator, donde es necesario ajustar la forma de las bobinas para satisfacer simultaneamente varios objetivos fisicos. El modelo combina una red neuronal que genera una propuesta inicial con un optimizador de Levenberg-Marquardt embebido en el mismo grafo computacional, de forma que la refinacion ocurre dentro de la propia inferencia ONNX sin dependencias externas.

Su relevancia radica en dos puntos: por un lado, declara ambos tracks del benchmark CoilStellaration; por otro, el autor afirma que el split de evaluacion del benchmark no se uso en entrenamiento, ajuste ni seleccion de modelo. El repositorio ocupa 0,4 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de propuesta de coilset con optimizador Levenberg-Marquardt embebido en el mismo grafo computacional |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no especificado en la model card) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (un unico fichero) |

## Arquitectura y entrenamiento

La model card describe un esquema en dos etapas dentro de un mismo grafo: una red neuronal propone un coilset y, a continuacion, un optimizador de Levenberg-Marquardt refina esa propuesta contra los cuatro objetivos del benchmark. La entrada del modelo incluye el contorno de plasma, los cuatro objetivos, el numero de periodos de campo y el numero de bobinas; la salida es un unico coilset. No se detallan en la informacion disponible el numero de capas, el tipo de bloques (MLP, transformer, etc.), el numero de parametros ni la composicion del dataset de entrenamiento.

El autor indica que el split de evaluacion del benchmark no se utilizo en entrenamiento, ajuste ni seleccion de modelo, y que el modelo declara los dos tracks del benchmark. Tambien se documentan mejoras de eficiencia reimplementadas a partir de modelos del mismo autor: calcular el lado de bobina del campo una sola vez por coilset, evaluar los puntos de pico de la rejilla del scorer solo tras un chequeo fallido, construir partes de las ecuaciones normales unicamente cuando se da un paso y reutilizar tablas trigonometricas en el refinamiento de punto mas cercano. Ademas, las distancias al cuadrado del campo se escriben como un unico producto matricial siguiendo el producto escalar de cinco componentes de la segunda version de `coilstellaration-ctbv-fixed`. El autor aclara que las redes y el entrenamiento no proceden de esos dos modelos.

## Capacidades

- Propuesta de conjuntos de bobinas (coilset) condicionada por contorno de plasma, cuatro objetivos, numero de periodos de campo y numero de bobinas.
- Refinamiento interno de la propuesta mediante Levenberg-Marquardt dentro del mismo grafo ONNX.
- Ejecucion en un unico fichero ONNX, lo que permite despliegue con runtimes ONNX sin dependencias de codigo del autor.
- Cobertura declarada de ambos tracks del benchmark CoilStellaration.
- Sin capacidades de lenguaje natural, tool calling, agentes, vision ni audio documentadas.

## Casos de uso

- Optimizacion de bobinas en diseno de estelaratores: se introduce el contorno de plasma objetivo y los cuatro objetivos de diseno, y el modelo devuelve un coilset refinado en una sola pasada de inferencia ONNX, lo que acelera la exploracion de disenos.
- Barrido de hiperparametros geometricos: al parametrizar el numero de periodos de campo y el numero de bobinas en la entrada, se pueden lanzar barridos sistematicos de configuraciones sin reentrenar ni recodificar el optimizador.
- Comparacion de propuestas iniciales: la salida del modelo puede servir como inicializacion para un optimizador externo de mayor fidelidad con campos magneticos mas costosos de evaluar.
- Validacion frente al benchmark CoilStellaration: al declarar ambos tracks y no haber usado el split de evaluacion, el modelo puede evaluarse directamente contra el benchmark sin preocupaciones documentadas de fuga de datos.
- Integracion en pipelines de diseno asistido por ordenador: el formato ONNX permite incrustar la inferencia en herramientas de escritorio o servicios en Python con `onnxruntime`, sin GPU obligatoria.
- Reproduccion y auditoria cientifica: al ser un unico ONNX y estar bajo MIT, otros grupos pueden reproducir la inferencia, inspeccionar el grafo y sustituir componentes de eficiencia documentados.
- Estudio de tecnicas de optimizacion embebida en grafos: el modelo ejemplifica como combinar una red neuronal con un optimizador numerico clasico en un unico artefacto desplegable, util como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo declara ambos tracks del benchmark CoilStellaration y que el split de evaluacion no se uso en desarrollo, pero no incluye valores numericos de las metricas del benchmark ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria deberia ser del orden de cientos de MB en precision original, sin confirmacion del autor.
- GPU recomendadas: no disponible. El modelo es un grafo ONNX con un optimizador numerico embebido; la inferencia puede ejecutarse en CPU con `onnxruntime` y en GPU con los execution providers de ONNX Runtime, pero no hay recomendaciones publicadas.
- Compatibilidad con GPU de consumo: no confirmada; por tamano de repo (0,4 GB) es plausible que quepa en GPUs de consumo, pero no hay datos de memoria de activaciones ni de picos intermedios del optimizador.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA/DirectML), integracion en Python con `onnxruntime`, y cualquier runtime compatible con ONNX. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `a-hernandez/coilstellaration-net-lm` | Propuesta de coilset + refinamiento Levenberg-Marquardt (ONNX) | no disponible | no disponible | MIT | Hugging Face |
| `NannaQin123/coilstellaration-ctbv-variable` | Copia optimizada en velocidad de una version anterior del mismo modelo | no disponible | no disponible | MIT | Hugging Face |
| `NannaQin123/coilstellaration-ctbv-fixed` | Version fija que usa una version anterior como solver de respaldo | no disponible | no disponible | MIT | Hugging Face |

Los dos modelos de `NannaQin123` son, segun la propia model card, versiones editadas de iteraciones anteriores de este modelo y comparten autor original; no se dispone de datos de parametros, contexto ni benchmarks para comparar cuantitativamente.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinacion ni limites de dominio; al no ser un modelo de lenguaje, la alucinacion en sentido textual no aplica, pero si la posibilidad de que el coilset propuesto no cumpla los objetivos si la refinacion no converge.
- No se especifican los objetivos de diseno concretos, la tolerancia del optimizador ni el numero maximo de iteraciones, por lo que el comportamiento en casos fuera de distribucion es desconocido.
- No hay datos publicados de benchmarks, latencia ni consumo de memoria; cualquier afirmacion de rendimiento en produccion requeriria medicion propia.
- El modelo se creo el 18 de noviembre de 2026 y se actualizo el 19 de diciembre de 2026, con 0 descargas y 0 likes: no existe validacion externa de la comunidad.
- La model card reconoce un error de atribucion en la primera subida de la version anterior (commit 55ccf0b), corregido despues; conviene revisar el historial de commits antes de citar el modelo en trabajos academicos.
- La licencia MIT permite uso comercial y modificacion, pero no se documentan restricciones adicionales sobre los datos de entrenamiento ni sobre posibles derechos de terceros derivados de los modelos de los que se reimplementaron mejoras.
- La entrada y la salida son numericas y propias del benchmark: el modelo no acepta texto ni produce explicaciones, por lo que no debe tratarse como un asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a-hernandez/coilstellaration-net-lm
- `NannaQin123/coilstellaration-ctbv-variable`: https://huggingface.co/NannaQin123/coilstellaration-ctbv-variable
- `NannaQin123/coilstellaration-ctbv-fixed`: https://huggingface.co/NannaQin123/coilstellaration-ctbv-fixed
