# muse4suzuki/mahjong-nnue

## Resumen

Mahjong NNUE (experimental) es un conjunto de evaluadores de estilo NNUE (efficiently updatable neural network) para mahjong riichi a cuatro jugadores, desarrollado por el usuario muse4suzuki. El proyecto se plantea como una alternativa pequena y rapida a las redes ResNet profundas de tipo policy/value que dominan la literatura de agentes de mahjong, concretamente frente al framework Mortal y su modelo Mortal-S42. La idea central es sustituir una red profunda por una red lineal con capas ocultas pequenas que puntua pares (estado, accion) a partir de caracteristicas dispersas binarias.

El repositorio explora dos rutas de entrenamiento: destilacion de valores Q desde el profesor Mortal-S42 (para decisiones de descarte) y clonacion de conducta (behavior cloning) sobre descartes de jugadores humanos de elite de la sala Tenhou Houou. Se publican cinco versiones destiladas (v1 a v5) con metricas de validacion, y se anuncia un modelo de clonacion de conducta de accion completa en preparacion. La version mas reciente, v5, alcanza un 61,6 % de acuerdo top-1 con el profesor sobre un conjunto de validacion de 52.080 descartes.

El modelo es relevante por su enfoque de eficiencia: demuestra que una arquitectura NNUE con agregacion por media y expansion de capacidad preservadora de funcion puede aproximarse razonablemente a un profesor ResNet de 192 canales y 40 bloques, con un coste computacional muy inferior. No obstante, se trata de un proyecto experimental, sin pipeline declarado, sin licencia propia mas alla de la heredada AGPL-3.0 de Mortal y con pesos parcialmente no disponibles en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NNUE: EmbeddingBag (media) -> ReLU recortada -> Linear -> ReLU recortada -> Linear -> puntuacion escalar por par (estado, accion) |
| Parametros totales | no disponible (FT 1024, hidden 512 en v5; FT 256-512 y hidden 128-256 en v1-v4) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 1012 x 34 caracteristicas binarias dispersas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 (heredada de Mortal) |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

La arquitectura es una red NNUE que toma planos binarios dispersos del tensor de observacion de Mortal (1012 x 34, binarizado) mas una caracteristica de accion por cada accion candidata. La entrada pasa por una capa EmbeddingBag con agregacion por media, seguida de dos capas lineales con activacion ReLU recortada, que producen una puntuacion escalar para cada par (estado, accion). Las versiones v1-v4 usan entre 256 y 512 caracteristicas de entrada y 128-256 unidades ocultas; v5 escala a 1024 caracteristicas y 512 unidades ocultas mediante una expansion de capacidad preservadora de funcion (script `check_expand_v5.py`).

El entrenamiento se realizo sobre 6.897 partidas hanchan de la sala Tenhou Houou del ano 2009, procedentes del dataset `nikketryhard/tenhou-houou-mjai`. La ruta principal es destilacion de valores Q desde el profesor Mortal-S42 (Mortal v4, 192 canales x 40 bloques), generando los valores Q con libriichi. La ruta alternativa es clonacion de conducta sobre descartes humanos. La model card documenta un hallazgo tecnico relevante: la agregacion `sum` en EmbeddingBag saturaba la ReLU recortada con ~1.800 caracteristicas activas por posicion y hacia fallar v1; el cambio a `mean` lo corrigio en v2.

## Capacidades

- Evaluacion de decisiones de descarte en mahjong riichi a cuatro jugadores: puntua pares (estado, accion) para seleccionar el descarte.
- Destilacion de valores Q: las versiones v1-v5 aproximan las Q values del profesor Mortal-S42, con correlacion de Pearson de hasta 0,796 en v5.
- Clonacion de conducta de descartes humanos: el modelo BC de descartes alcanza un 56,5 % de acuerdo con jugadores humanos de elite.
- Expansion de capacidad preservadora de funcion: permite escalar la red sin perder el comportamiento aprendido.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.
- Modelo de accion completa (llamadas, riichi, victorias) en preparacion, no disponible en el repositorio.

## Casos de uso

- Analisis de partidas de mahjong riichi: el modelo puede puntuar cada descarte alternativo de una posicion dada y generar informes de errores para jugadores que quieran revisar sus decisiones.
- Entrenamiento de jugadores: al comparar el descarte elegido por el humano con el descarte de mayor puntuacion del modelo, se puede senalar donde se desvia de la politica del profesor Mortal-S42.
- Motor de apoyo en bots de mahjong: integrado como evaluador rapido de descartes en un bot que combine el NNUE con una busqueda ligera, gracias a su bajo coste computacional frente a un ResNet de 40 bloques.
- Investigacion en destilacion de redes: sirve como caso de estudio reproducible de destilacion de un profesor ResNet profundo a una red NNUE pequena, con scripts de construccion de dataset y entrenamiento incluidos.
- Investigacion en clonacion de conducta: el modelo BC de descartes permite estudiar cuanto se aproxima la imitacion de humanos de elite a la politica de un profesor fuerte y donde divergen.
- Benchmarking de arquitecturas eficientes: util para comparar el compromiso entre capacidad, datos y acuerdo top-1 en un dominio de juego de informacion imperfecta.
- Prototipado educativo: el repositorio incluye scripts de dataset y entrenadores que facilitan reproducir el pipeline en entornos de investigacion.

## Benchmarks y rendimiento

Resultados sobre partidas de validacion 400-499 de Tenhou Houou 2009 (52.080 descartes). El techo de referencia (acuerdo profesor-humano top-1) es del 76,3 %.

| Modelo | Entrenamiento | Posiciones de entrenamiento | Acuerdo con profesor | Acuerdo con humano | Pearson Q | MAE Q |
|---|---|---|---|---|---|---|
| v1 | Destilacion Q, FT sum | 206k | 17,1 % | no disponible | -0,007 | 3,06 |
| v2 | Destilacion Q, FT mean | 206k | 37,0 % | 35,2 % | 0,526 | 2,47 |
| v3 | Destilacion Q, mayor | 731k | 47,3 % | 45,3 % | 0,650 | 2,14 |
| v4 | Destilacion Q, mayor | 2,27M | 54,7 % | 52,1 % | 0,732 | 1,90 |
| v5 | Destilacion Q, FT 1024 | 3,51M | 61,6 % | 58,0 % | 0,796 | 1,63 |
| BC (descartes) | Clonacion de conducta | 2,27M | 59,5 % | 56,5 % | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,2 GB, por lo que los pesos individuales son muy ligeros y caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch; el modelo es lo bastante pequeno para ejecutarse en CPU en escenarios de evaluacion por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier modelo (GTX 1060 o superior, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo (pesos `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo afirma que es una alternativa "pequena y rapida" al ResNet profundo, sin cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mahjong NNUE v5 | NNUE (destilacion Q) | no disponible (FT 1024, hidden 512) | no aplica | 61,6 % acuerdo con profesor | AGPL-3.0 | Pesos `.pt` en el repo |
| Mortal-S42 | ResNet policy/value (192ch x 40 bloques) | no disponible | no aplica | Profesor de referencia; techo humano 76,3 % | AGPL-3.0 | Hugging Face (`banxiaweiliang/Mortal-S42`) |
| Mortal (framework) | ResNet policy/value | no disponible | no aplica | Framework base del profesor | AGPL-3.0 | GitHub (Equim-chan/Mortal) |

No se dispone de datos de otros modelos comparables de mahjong en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto experimental: la propia model card lo etiqueta como "experimental"; no hay pipeline declarado ni garantias de estabilidad.
- Pesos incompletos: los pesos de clonacion de conducta de descartes (`nnue_bc.pt`) estan almacenados en otra maquina y no estan disponibles en el repositorio; solo se publican sus metricas.
- Modelo de accion completa en preparacion: las llamadas, riichi y victorias no estan cubiertas por los pesos publicados.
- El acuerdo top-1 no equivale a fuerza de juego: la model card advierte explicitamente que la clonacion de conducta hereda errores humanos y carece de valores Q.
- Dependencia de datos de 2009: el entrenamiento usa solo partidas de Tenhou Houou de 2009, lo que puede limitar la generalizacion a estilos de juego mas recientes.
- Licencia AGPL-3.0: cualquier uso comercial o distribucion derivada debe cumplir las obligaciones de copyleft de la AGPL, heredadas de Mortal.
- Sin datos de sesgos, alucinacion o limitaciones de idioma aplicables, al no ser un modelo de lenguaje.
- No se documentan tasas de error fuera del conjunto de validacion ni evaluacion en partidas completas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muse4suzuki/mahjong-nnue
- Profesor Mortal-S42: https://huggingface.co/banxiaweiliang/Mortal-S42
- Framework Mortal (Equim-chan): https://github.com/Equim-chan/Mortal
- Dataset Tenhou Houou: https://huggingface.co/datasets/nikketryhard/tenhou-houou-mjai
- Conversor Tenhou a mjai: https://github.com/NikkeTryHard/tenhou-to-mjai
