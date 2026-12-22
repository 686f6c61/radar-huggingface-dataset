# MaddoxC/SQuadGen

## Resumen

SQuadGen es un marco generativo basado en difusion para sintetizar layouts de cuadrilateros simples sobre formas 3D. Lo desarrollan Youkang Kong, Yang Liu, Yue Dong, Xin Tong y Heung-Yeung Shum, con afiliacion a la Universidad de Tsinghua y Microsoft Research Asia. El modelo introduce los Chart Distance Fields (CDF), una representacion continua sobre la superficie que hace que la generacion de layouts de cuadrilateros sea abordable mediante aprendizaje neuronal, manteniendo al mismo tiempo una estructura util para modelado y edicion posteriores.

El sistema se compone de tres piezas: un autoencoder geometrico (Geom-AE, aproximadamente 107M parametros), un autoencoder cuantizado de cuadrilateros (SQ-VAE, aproximadamente 112M) y un transformer de difusion latente (SQ-Diffuse, aproximadamente 802M, basado en SiT-XL). La entrada es una malla triangular y la salida son campos CDF/DCDF por vertice, a partir de los cuales se extraen los layouts de cuadrilateros.

Es relevante porque propone una representacion intermedia aprendible para una tarea tradicionalmente resuelta con heuristicas geometricas y optimizacion combinatoria, y publica checkpoints en PyTorch con licencia MIT. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion latente (SiT-XL) condicionado por representaciones de Geom-AE y decodificado con SQ-VAE |
| Parametros totales | Aproximadamente 1.021M en total: Geom-AE ~107M, SQ-VAE ~112M, SQ-Diffuse ~802M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (checkpoints nativos en PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible (modelo de geometria 3D, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints nativos de PyTorch (`.pth`) con ficheros de configuracion `.yaml` |

## Arquitectura y entrenamiento

SQuadGen combina un autoencoder geometrico que codifica la malla triangular de entrada en una representacion latente, un SQ-VAE que modela el layout de cuadrilateros en un espacio latente discreto y un transformer de difusion latente tipo SiT-XL que genera los campos CDF/DCDF condicionado por la representacion geometrica. La inferencia de SQ-Diffuse requiere cargar simultaneamente `sqvae_geomae.pth` (que contiene SQ-VAE y Geom-AE) y `sqdiffuse.pth`. La innovacion central es la representacion CDF: un campo continuo definido sobre la superficie de la malla que codifica la distancia a las lineas de chart, lo que permite formular la generacion de layouts como un problema de difusion sobre superficies.

Los modelos se entrenaron con conjuntos de datos 3D publicos: Objaverse, Amazon Berkeley Objects (ABO) y ShapeNet. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de ajuste por refuerzo o preferencias; esos datos no estan disponibles en la informacion proporcionada. La evaluacion se realizo sobre benchmarks academicos de quad-meshing y reconstruccion descritos en el paper.

## Capacidades

- Generacion de layouts de cuadrilateros simples sobre mallas triangulares 3D.
- Codificacion y decodificacion de geometria 3D mediante Geom-AE y SQ-VAE.
- Prediccion de campos CDF/DCDF por vertice sobre la superficie de la malla.
- Extraccion de layouts de cuadrilateros a partir de los campos generados.
- Procesamiento de mallas con distintos niveles de resolucion (la model card reporta tiempos para 4096 y 8192 puntos).
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingues ni de procesamiento de lenguaje.
- No dispone de modo de razonamiento (etiquetas think) ni de entrada/salida de audio o imagen.

## Casos de uso

- Remallado de cuadrilateros en pipelines de contenido 3D: dada una malla triangular, SQuadGen genera un layout de cuadrilateros que puede servir como punto de partida para retopologia en herramientas de modelado, reduciendo el trabajo manual de definicion de charts.
- Investigacion en geometria y aprendizaje generativo: el modelo permite reproducir los experimentos del paper sobre generacion de layouts y evaluar representaciones CDF frente a alternativas, con checkpoints y scripts de inferencia publicos.
- Prototipado de activos para videojuegos y animacion: la generacion de layouts simples de cuadrilateros facilita obtener topologias adecuadas para deformacion y subdivision antes de un refinado manual.
- Edicion y modelado posterior: los campos CDF/DCDF intermedios conservan estructura util para tareas de edicion y modelado, por lo que pueden usarse como representacion intermedia en herramientas propias.
- Evaluacion comparativa de metodos de quad-meshing: los benchmarks academicos descritos en el paper permiten usar el modelo como referencia en estudios de reconstruccion y remallado.
- Generacion de assets a partir de datasets 3D publicos: integrable en procesos que parten de mallas de Objaverse, ABO o ShapeNet para producir layouts de cuadrilateros de forma automatizada en fase de prototipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card unicamente reporta tiempos de inferencia en una NVIDIA A100:

| Configuracion | 4096 puntos | 8192 puntos |
|---|---|---|
| Codificacion Geom-AE | 0,4 s | 1,2 s |
| Codificacion/decodificacion SQ-VAE | 0,4 s / 0,4 s | 1,3 s / 1,2 s |
| Generacion SQ-Diffuse | 65,9 s | 171,7 s |

La codificacion de SQ-VAE incluye la codificacion de Geom-AE. La evaluacion cuantitativa sobre benchmarks academicos se describe en el paper (arXiv:2604.27329), pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 4,1 GB, por lo que los checkpoints en precision nativa rondan esa cifra; se recomienda al menos 8-12 GB de VRAM para cargar los tres componentes, aunque la cifra exacta no esta publicada.
- GPU recomendadas: NVIDIA A100, unica GPU con tiempos de inferencia reportados (65,9 s para 4096 puntos y 171,7 s para 8192 puntos en la fase de difusion).
- Encaje en GPU de consumo: no confirmado en la informacion disponible; el tamano de los checkpoints sugiere que podria caber en GPUs de consumo con 12 GB o mas, pero no hay datos publicados.
- Opciones de despliegue: scripts de inferencia del repositorio oficial de GitHub (https://github.com/microsoft/SQuadGen), con checkpoints nativos de PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: los tiempos de la tabla anterior son la unica referencia; la generacion por difusion domina el coste (65,9 s a 4096 puntos y 171,7 s a 8192 puntos en A100).

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con modelos de terceros y el autor declara explicitamente que la publicacion no reclama una comparacion estandarizada unificada frente a otros modelos.

## Limitaciones y advertencias

- Es un prototipo de investigacion para codificacion de geometria 3D y generacion de layouts de cuadrilateros; no esta pensado para uso critico, de alto riesgo, en tiempo real ni totalmente autonomo.
- No debe emplearse en flujos de produccion de CAD, ingenieria, simulacion o fabricacion sin validacion y salvaguardas adicionales.
- El rendimiento depende de la cobertura de los datasets de entrenamiento (Objaverse, ABO, ShapeNet): es mejor en categorias de objetos comunes y mallas limpias, y puede degradarse en formas raras o muy complejas, mallas ruidosas o no manifold, topologias irregulares y restricciones estrictas de CAD.
- No ofrece garantias de correccion geometrica, validez de malla, fabricabilidad, robustez ni consistencia entre datasets y resoluciones.
- Los layouts generados y las representaciones intermedias son aproximaciones aprendidas; conviene validar la geometria de entrada y la calidad de salida, aplicar heuristicas de respaldo y mantener revision humana en decisiones de diseno, simulacion, ingenieria o fabricacion.
- El usuario debe verificar que la geometria de entrada tiene un origen legal y adecuado.
- La licencia MIT del modelo no exime de cumplir los terminos, requisitos de atribucion y usos permitidos de los datasets de entrenamiento (Objaverse, ABO, ShapeNet) al trabajar con ellos o con activos derivados.
- No procesa lenguaje ni toma decisiones en dominios sensibles como sanidad o servicios legales.
- No hay informacion publicada sobre sesgos, tasas de alucinacion ni comportamiento fuera de distribucion mas alla de lo indicado.

## Enlaces

- Hugging Face: https://huggingface.co/MaddoxC/SQuadGen
- Hugging Face (organizacion Microsoft): https://huggingface.co/microsoft/SQuadGen
- Paper: https://arxiv.org/abs/2604.27329
- Repositorio GitHub: https://github.com/microsoft/SQuadGen
- Pagina del proyecto: https://youkang-kong.github.io/squadgen/
- Dataset Objaverse: https://huggingface.co/datasets/allenai/objaverse
- Dataset Amazon Berkeley Objects: https://www.amazon.science/code-and-datasets/amazon-berkeley-objects-abo-dataset
- Dataset ShapeNet: https://shapenet.org/
