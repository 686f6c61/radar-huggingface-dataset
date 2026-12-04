# Linusnie/GGL

## Resumen

GGL (Generative Shape Reconstruction with Geometry-Guided Langevin Dynamics) es un modelo de reconstruccion de formas 3D a partir de nubes de puntos dispersas o incompletas. Lo desarrolla un equipo de la Universidad Tecnica de Munich (TUM) y el Munich Center for Machine Learning, con Linus Härenstam-Nielsen como primer autor, y se presenta en el articulo asociado al identificador arXiv 2603.27016, con fecha de publicacion prevista en WACV 2027. El modelo aborda el problema clasico de completar geometria 3D cuando la observacion es escasa, un escenario habitual en escaneo 3D, robotica y digitalizacion de objetos.

La innovacion central es el uso de dinamica de Langevin guiada por geometria en el espacio latente de un autoencoder de formas de estilo VecSet, empleando como prior un modelo de difusion latente no condicionado. En lugar de generar la forma directamente, GGL optimiza latentes mediante un proceso iterativo que combina el gradiente de la verosimilitud de los puntos observados con el prior aprendido. El repositorio incluye tres checkpoints: el autoencoder, el modelo de difusion no condicionado (el prior de GGL) y una variante condicionada por clase.

El modelo es relevante para investigadores que trabajan en reconstruccion 3D generativa, ya que ofrece una alternativa a los enfoques de regresion directa o de difusion sobre puntos, con pesos publicados en safetensors y codigo abierto. El tamano del repositorio es de 5,8 GB e incluye los pesos de los tres modelos y los experimentos de ablacion del articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de formas estilo VecSet (10 capas de decoder) + modelo de difusion latente (prior) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo 3D, sin capacidades linguisticas) |
| Licencia | MIT (pesos y codigo), con restricciones derivadas de ShapeNet para los datos de entrenamiento |
| Formato de pesos | safetensors (checkpoints con metadatos de entrenamiento) |

## Arquitectura y entrenamiento

GGL se compone de dos piezas. Por un lado, un autoencoder de formas con un decoder de 10 capas que codifica nubes de puntos en un espacio latente compacto de estilo VecSet, una representacion de conjuntos de vectores habitualmente usada en generacion 3D. Por otro, un modelo de difusion latente entrenado sobre ese espacio latente, que actua como prior generativo. La reconstruccion se realiza ejecutando dinamica de Langevin guiada por geometria: en cada paso se combina el prior de difusion con una fuerza que empuja los latentes hacia formas consistentes con los puntos observados, lo que permite manejar entradas dispersas o incompletas sin un entrenamiento especifico para cada nivel de escasez.

El entrenamiento se realizo exclusivamente con formas de ShapeNet. El repositorio incluye el modelo de difusion no condicionado (checkpoint en el paso 5000) y una variante condicionada por clase (checkpoint en el paso 5000), ambos sobre el espacio latente del autoencoder principal (checkpoint en el paso 4500). El articulo incluye una ablacion del autoencoder que compara 25 capas (configuracion VecSet original), 10 capas (la usada por GGL) y 1 capa, cada una emparejada con un modelo de difusion entrenado sobre sillas en el espacio latente correspondiente. Los checkpoints almacenan unicamente los pesos y contadores de entrenamiento (epoch, batch global, muestra), sin estado del optimizador.

## Capacidades

- Reconstruccion de formas 3D a partir de nubes de puntos dispersas o incompletas.
- Completado de geometria: infiere partes ausentes de un objeto a partir de observaciones parciales.
- Generacion de formas mediante el prior de difusion no condicionado en el espacio latente.
- Generacion condicionada por clase mediante el checkpoint `class_conditioned`.
- Reconstruccion guiada por geometria mediante dinamica de Langevin en el espacio latente.
- No soporta generacion de texto, codigo, matematicas, vision 2D, tool calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingues ni de modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de objetos escaneados: a partir de una nube de puntos parcial obtenida con un escaner 3D o un sensor de profundidad, GGL completa la geometria del objeto para obtener una malla o representacion completa, util en catalogacion de patrimonio o diseno industrial.
- Robotica de manipulacion: cuando un robot solo observa una cara de un objeto, el modelo reconstruye la forma completa para planificar agarres y evitar colisiones con partes no visibles.
- Realidad aumentada: reconstruccion de objetos fisicos a partir de pocas vistas para insertarlos en escenas virtuales con geometria coherente.
- Investigacion en vision 3D: banco de pruebas reproducible para comparar metodos de reconstruccion generativa sobre ShapeNet, con pesos y codigo publicados.
- Prototipado en diseno de producto: generacion de variantes de formas condicionadas por clase (por ejemplo, sillas) como punto de partida para modelado posterior.
- Completado de datos en pipelines de aprendizaje: relleno de nubes de puntos incompletas en conjuntos de datos de entrenamiento para mejorar la robustez de otros modelos 3D.
- Docencia: uso del modelo y sus ablaciones para ilustrar difusion latente y dinamica de Langevin en cursos de aprendizaje generativo 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una tabla de ablacion del autoencoder (25, 10 y 1 capas de decoder) descrita en el articulo, pero no incluye cifras numericas de metricas como Chamfer Distance, F-score o IoU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 5,8 GB, pero el consumo depende del tamano de lote y de la resolucion de la nube de puntos.
- GPU recomendadas: el entrenamiento se realizo en configuraciones de 8 GPU (segun los nombres de las ejecuciones), por lo que se recomienda al menos una GPU con memoria suficiente para cargar los tres checkpoints; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; probablemente viable en GPUs de gama alta si se carga un unico checkpoint y lotes pequenos, pero no hay datos oficiales.
- Opciones de despliegue: el codigo del repositorio GitHub (`Linusnie/ggl`) con scripts como `fit_latents.py` y los cargadores de checkpoints en safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GGL | Autoencoder VecSet + difusion latente con Langevin guiado | no disponible | no aplica | MIT (con restricciones ShapeNet) | Pesos en Hugging Face y codigo en GitHub |
| VecSet (referencia del articulo) | Autoencoder de formas | no disponible | no aplica | no disponible | Configuracion de 25 capas incluida como ablacion |
| Modelos de difusion sobre puntos (genericos) | Difusion directa sobre nubes de puntos | no disponible | no aplica | variable | no disponible |

No se dispone de datos numericos comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente con ShapeNet, por lo que la generalizacion a categorias, escalas o dominios fuera de ese conjunto no esta garantizada.
- El uso comercial de los modelos esta condicionado por los terminos de uso de ShapeNet, que restringen el uso a investigacion y educacion no comercial, aunque la licencia del codigo y los pesos sea MIT.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento simbolico.
- Riesgo de reconstrucciones plausibles pero incorrectas en regiones completamente no observadas, inherente a los priors generativos.
- La calidad depende del nivel de escasez y del ruido de la nube de puntos de entrada; no se documentan umbrales oficiales.
- Los checkpoints no incluyen estado del optimizador, lo que limita reanudar el entrenamiento exactamente desde el punto guardado.
- No se han publicado resultados de benchmarks en la informacion disponible, lo que dificulta evaluar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Linusnie/GGL
- Articulo (arXiv): https://arxiv.org/abs/2603.27016
- Codigo: https://github.com/Linusnie/ggl
- ShapeNet (datos de entrenamiento): https://shapenet.org/
