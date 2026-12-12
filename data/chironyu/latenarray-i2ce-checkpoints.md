# chironYu/latenarray-i2ce-checkpoints

## Resumen

I-CE checkpoints es una coleccion de 299 checkpoints de los codificadores de conjuntos ("torres") entrenados para el articulo *Invariant Game Representation Learning from Steam Reviews* (AICCC 2026), publicada por el autor chironYu. No se trata de un modelo generativo ni de un LLM al uso: cada torre es una red pequena de atencion con pooling de aproximadamente 0,36 M de parametros que aprende representaciones vectoriales de videojuegos a partir de resenas de Steam. Su proposito es producir un unico vector L2-normalizado de 128 dimensiones por juego, invariante a la vista concreta de resenas que se le presente.

El modelo resuelve un problema de aprendizaje de representaciones: dado un conjunto variable de resenas de un juego (codificadas previamente con Qwen3-Embedding-0.6B en vectores de 1.024 dimensiones), la torre agrega esa informacion mediante un mecanismo de cross-attention con queries latentes y la proyecta a un espacio de 128 dimensiones. La innovacion central es el objetivo I-CE (Invariant Cross-Entropy), que combina aprendizaje contrastivo con invariancia entre vistas (documento reescrito por LLM, subconjuntos de resenas, etc.).

Es relevante ahora porque el repositorio incluye no solo los pesos finales sino todo el material experimental reproducible: los checkpoints de los cinco folds, los controles DINO-style y SimCLR, los barridos de hiperparametros (numero de vistas, tamano de vista, temperatura aprendible) y los checkpoints de trayectoria a lo largo del entrenamiento. El repositorio ocupa 0,7 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Set encoder con cross-attention (queries latentes sobre embeddings de frases) + MLP de proyeccion |
| Parametros totales | ~0,36 M por torre |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre conjuntos de hasta 2.048 frases de resenas) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en coma flotante) |
| Idiomas soportados | no disponible (las resenas de Steam son mayoritariamente en ingles; el encoder subyacente Qwen3-Embedding-0.6B es multilingue) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) |
| Dimension de entrada | 1.024 (embeddings de Qwen3-Embedding-0.6B) |
| Dimension de salida | 128 (L2-normalizada) |
| Tamano del repo | ~0,7 GB (626 MiB de checkpoints) |
| Numero de checkpoints | 299 |

## Arquitectura y entrenamiento

Cada torre es una red de pooling por atencion: un conjunto de queries latentes hace cross-attention sobre los embeddings de frases en cache de las resenas de un juego (Qwen3-Embedding-0.6B, 1.024-d) y un MLP mapea el resultado agregado a un vector L2-normalizado de 128 dimensiones. El entrenamiento emplea el objetivo I-CE, una variante de entropia cruzada contrastiva con invariancia entre vistas, y se compara contra lineas base SimCLR-style, CE, BYOL y un control DINO-style.

Los checkpoints cubren multiples regimenes experimentales: los cinco folds del articulo principal, un split fijo, barridos de numero de vistas (V = 3, 5, 6, 7) y de tamano minimo de vista (8, 16, 32, 64, 128 frases), packs de anclaje de 512, 1.024, 2.048 y pool completo (mediana de 2.068 frases), runs inicializados desde una torre BYOL, documentos reescritos por LLM como vista y runs sin vista de documento. Los runs guardaban checkpoint cada 50 epocas y la regla de seleccion por rango de validacion (Seccion 5 del articulo) eligio entre ellos; los checkpoints de trayectoria permiten leer la evolucion a lo largo del entrenamiento.

## Capacidades

- Generacion de representaciones vectoriales de 128 dimensiones para videojuegos a partir de conjuntos de resenas.
- Agregacion de conjuntos de tamano variable (desde 8 hasta mas de 2.000 frases) mediante attention pooling.
- Invariancia entre vistas: la representacion es estable frente a la vista concreta de resenas presentada (documento reescrito, subconjuntos, distinto numero de frases).
- Aprendizaje contrastivo con temperatura aprendible.
- No es un modelo generativo: no produce texto, no razona, no ejecuta codigo ni soporta tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles de forma directa; dependen del encoder Qwen3-Embedding-0.6B usado para precomputar los embeddings.

## Casos de uso

- Sistemas de recomendacion de videojuegos: la representacion de 128 dimensiones por juego permite calcular similitud coseno entre titulos y alimentar un motor de recomendacion basado en contenido, usando las resenas como senal.
- Clasificacion y agrupamiento de catalogo: agrupar juegos por genero implicito, tono o comunidad a partir de sus resenas, sin necesidad de metadatos etiquetados.
- Busqueda semantica de juegos: indexar los vectores de 128 dimensiones en una base vectorial para responder consultas del tipo "juegos parecidos a X" con bajo coste de almacenamiento.
- Deteccion de resenas atipicas o campanas coordinadas: comparar la representacion de un juego calculada con distintos subconjuntos de resenas y medir la deriva; la invariancia entre vistas del modelo hace que desviaciones fuertes sean senal de inconsistencia.
- Investigacion en aprendizaje de representaciones: los 299 checkpoints permiten reproducir los experimentos del articulo, estudiar la evolucion del entrenamiento por epocas y comparar objetivos (I-CE, SimCLR, CE, BYOL, DINO-style).
- Analisis de comunidad y sentimiento agregado: la torre condensa la opinion colectiva de un juego en un vector que puede correlacionarse con ventas, retencion o resenas posteriores.
- Prototipado rapido en pipelines de datos de Steam: al ser un modelo de 0,36 M de parametros, se puede ejecutar en CPU sobre embeddings precomputados sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas del articulo (Tables 2, A1-A19, S1-S4) y a los ficheros de planificacion de checkpoints, pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; con 0,36 M de parametros, el modelo ocupa unos pocos MB en coma flotante de 32 bits.
- GPU recomendadas: cualquier GPU, incluso integrada; el cuello de botella real es el encoder Qwen3-Embedding-0.6B usado para precomputar embeddings, que requiere GPU para uso interactivo.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `.pt`); no hay versiones GGUF ni soporte directo en vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al operar sobre embeddings en cache, la inferencia de la torre es del orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I-CE checkpoints | ~0,36 M | conjunto de hasta 2.048 frases | vector 128-d | MIT | Hugging Face |
| SimCLR-style (incluido como linea base) | ~0,36 M | idem | vector 128-d | MIT | incluido en este repo |
| BYOL tower (incluido como init) | ~0,36 M | idem | vector 128-d | MIT | incluido en este repo |
| Qwen3-Embedding-0.6B | 0,6 B | 32 K tokens (tipico) | embedding de 1.024-d | Apache 2.0 | Hugging Face |

No se dispone de otros modelos comparables de representacion de juegos a partir de resenas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe esperarse generacion de texto, razonamiento, codigo ni tool calling.
- Depende de embeddings precomputados con Qwen3-Embedding-0.6B; el rendimiento esta acotado por la calidad de ese encoder y por el formato exacto de los datos de `chironYu/latenarray-i2ce-data`.
- Entrenado exclusivamente sobre resenas de Steam; puede no generalizar a otras plataformas, idiomas o dominios.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de resenas de usuarios de Steam, puede heredar sesgos de la comunidad (idioma, genero, popularidad).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las representaciones pueden ser poco fiables para juegos con pocas resenas o resenas muy heterogeneas.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar la licencia de los datos de entrada y del encoder subyacente.
- Caveat de produccion: los checkpoints estan pensados para reproducir el articulo; la seleccion de checkpoint por regla de rango de validacion implica que no todos los ficheros son intercambiables sin conocer el fold y el pack de anclaje.
- El repositorio no incluye pipeline de inferencia empaquetado; hay que usar el codigo del repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/chironYu/latenarray-i2ce-checkpoints
- Dataset de tensores de entrada: https://huggingface.co/datasets/chironYu/latenarray-i2ce-data
- Codigo, apendices y suplemento: https://github.com/Nice9Tian/I2CE-GameRepresention-by-SteamReviews
- Paper: *Invariant Game Representation Learning from Steam Reviews* (AICCC 2026), referencia citada en la model card; no se proporciona enlace directo.
