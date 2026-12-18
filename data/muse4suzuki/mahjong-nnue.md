# muse4suzuki/mahjong-nnue

## Resumen

Mahjong NNUE es un evaluador experimental de estilo NNUE (Efficiently Updatable Neural Network) para mahjong riichi a cuatro jugadores, desarrollado por el usuario muse4suzuki. Su objetivo es ofrecer una alternativa pequena y rapida a una red profunda de tipo ResNet policy/value, aplicando la idea de las redes NNUE —populares en motores de ajedrez— al dominio del mahjong. El modelo puntua pares (estado, accion) para decisiones de descarte.

El proyecto explora dos rutas de entrenamiento: destilacion de Q-values desde un modelo profesor (Mortal-S42) y clonacion de comportamiento a partir de registros de jugadores humanos de elite. La arquitectura es un MLP ligero sobre caracteristicas dispersas binarias derivadas del tensor de observacion de Mortal, con agregacion por EmbeddingBag en media. La version mas grande (v5) alcanza un 61,6 % de acuerdo top-1 con el profesor y un 58,0 % con humanos en un conjunto de validacion de 52.080 descartes.

Es relevante como ejemplo de destilacion eficiente en un dominio de juego de informacion imperfecta, y porque publica datos etiquetados y scripts de entrenamiento, aunque el modelo es experimental y no una libreria lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP NNUE: EmbeddingBag (media) -> ReLU recortada -> Linear -> ReLU recortada -> Linear; salida escalar por par (estado, accion) |
| Parametros totales | no disponible (v5: FT 1024, hidden 512; tamano de fichero 143.227.289 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de una jugada) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en punto flotante) |
| Idiomas soportados | no aplica (modelo de evaluacion de mahjong, no de texto) |
| Licencia | AGPL-3.0 (heredada de Mortal) |
| Formato de pesos | PyTorch `.pt` (v5 dividido en dos partes `.part00` y `.part01`) |

## Arquitectura y entrenamiento

La red toma como entrada planos binarios dispersos del tensor de observacion de Mortal (1012 x 34, binarizado), mas una caracteristica de accion por cada accion candidata. La agregacion se hace con EmbeddingBag en modo media, seguida de dos capas lineales con ReLU recortada y una salida escalar. Las versiones v1 a v4 usan FT de 256 a 512 y hidden de 128 a 256; v5 usa FT 1024 y hidden 512. La v1 fallo porque la agregacion `sum` saturaba la ReLU recortada con unos 1.800 caracteristicas activas por posicion; la agregacion `mean` lo corrigio en v2.

El entrenamiento se hizo con datos de Tenhou Houou (sala de mayor nivel) del ano 2009: 6.897 partidas hanchan procedentes del dataset `nikketryhard/tenhou-houou-mjai`, convertidas con `NikkeTryHard/tenhou-to-mjai`. El profesor es `banxiaweiliang/Mortal-S42` (Mortal v4, 192 canales x 40 bloques), con Q-values generados mediante libriichi. La ruta de destilacion de Q usa hasta 3,51 millones de posiciones etiquetadas; la de clonacion de comportamiento usa 2,27 millones para descartes y 4,44 millones para todas las decisiones. La v5 incorpora una expansion de capacidad que preserva la funcion (`check_expand_v5.py`). No se menciona RLHF ni DPO.

## Capacidades

- Evaluacion de descartes en mahjong riichi a cuatro jugadores: puntua pares (estado, accion) y permite seleccionar el descarte con mayor puntuacion.
- Destilacion de Q-values de un profesor (Mortal-S42): las versiones v1 a v5 aprenden a reproducir los valores Q del profesor.
- Clonacion de comportamiento: aprende los descartes jugados por humanos de elite (Tenhou Houou).
- Inferencia rapida y ligera: el diseno NNUE busca baja latencia frente a una ResNet profunda.
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Motor de descarte en un bot de mahjong: el modelo evalua cada accion legal y elige la de mayor puntuacion, sustituyendo a una ResNet profunda cuando se prioriza velocidad.
- Destilacion de un profesor fuerte: usar los Q-values de Mortal-S42 como objetivo para entrenar evaluadores NNUE mas pequenos y desplegables en hardware limitado.
- Analisis de partidas: puntuar las decisiones de un jugador humano comparando su descarte con el del modelo para detectar errores.
- Investigacion sobre destilacion en juegos de informacion imperfecta: la publicacion de metricas por version y de los scripts permite reproducir y comparar rutas de destilacion frente a clonacion de comportamiento.
- Entrenamiento de agentes de refuerzo: usar el evaluador NNUE como funcion de valor ligera en busquedas o en politicas guiadas.
- Benchmarking de arquitecturas NNUE en dominios no-ajedrez: el proyecto sirve de referencia para adaptar EmbeddingBag y caracteristicas binarias a otros juegos.

## Benchmarks y rendimiento

Resultados en partidas de validacion 400-499 de Tenhou Houou 2009 (52.080 descartes). El techo de referencia (acuerdo profesor-humano top-1) es del 76,3 %.

| Modelo | Entrenamiento | Posiciones | Acuerdo profesor | Acuerdo humano | Pearson Q | MAE Q |
|---|---|---|---|---|---|---|
| v1 | Destilacion Q, FT sum | 206k | 17,1 % | no disponible | -0,007 | 3,06 |
| v2 | Destilacion Q, FT mean | 206k | 37,0 % | 35,2 % | 0,526 | 2,47 |
| v3 | Destilacion Q, mayor | 731k | 47,3 % | 45,3 % | 0,650 | 2,14 |
| v4 | Destilacion Q, mayor | 2,27M | 54,7 % | 52,1 % | 0,732 | 1,90 |
| v5 | Destilacion Q, FT 1024 | 3,51M | 61,6 % | 58,0 % | 0,796 | 1,63 |
| BC (descartes) | Clonacion de comportamiento | 2,27M | 59,5 % | 56,5 % | no disponible | no disponible |

Notas del autor: la BC supero a la destilacion Q a escala de 2,27M posiciones (v4), pero v5 recupero la delantera con mas datos y capacidad. El acuerdo top-1 no equivale a fuerza de juego: la BC hereda los errores humanos y no produce Q-values.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero de pesos de v5 ocupa 143.227.289 bytes, por lo que la inferencia cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU moderna (incluso integradas), dado el tamano reducido de la red.
- Opciones de despliegue: inferencia en PyTorch (los pesos son `.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mahjong NNUE (v5) | MLP NNUE sobre caracteristicas de Mortal | no disponible (143 MB en disco) | no aplica | 61,6 % acuerdo profesor; 58,0 % acuerdo humano | AGPL-3.0 | Hugging Face (muse4suzuki/mahjong-nnue) |
| Mortal-S42 (profesor) | ResNet policy/value (192ch x 40 bloques) | no disponible | no aplica | Techo de referencia en el conjunto de validacion | no disponible | banxiaweiliang/Mortal-S42 |
| Mortal (Equim-chan) | Framework de agente de mahjong | no disponible | no aplica | no disponible | AGPL-3.0 | Equim-chan/Mortal |

No se dispone de otros modelos NNUE de mahjong comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental; no es una libreria de produccion.
- El acuerdo top-1 con el profesor o con humanos no mide fuerza de juego real; la clonacion de comportamiento hereda errores humanos y no produce valores Q.
- Solo cubre decisiones de descarte en las versiones publicadas; el modelo de clonacion de comportamiento para todas las decisiones (llamadas, riichi, victorias) esta en preparacion y sus pesos no estan en el repositorio.
- Los pesos de la BC de descartes (`nnue_bc.pt`) no estan disponibles en el repositorio en el momento de la ficha.
- Depende del ecosistema Mortal/libriichi para la generacion de caracteristicas y la inferencia; no es autocontenido.
- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de distribucion o servicio en red; revisar implicaciones antes de uso comercial.
- Sesgos: entrenado unicamente con partidas de Tenhou Houou 2009, lo que puede limitar su generalizacion a otros estilos de juego o reglas.
- Riesgo de sobreajuste al profesor: la destilacion de Q reproduce los sesgos del modelo Mortal-S42.

## Enlaces

- Hugging Face: https://huggingface.co/muse4suzuki/mahjong-nnue
- Mortal (Equim-chan): https://github.com/Equim-chan/Mortal
- Mortal-S42: https://huggingface.co/banxiaweiliang/Mortal-S42
- Dataset Tenhou Houou: https://huggingface.co/datasets/nikketryhard/tenhou-houou-mjai
- Conversor Tenhou a mjai: https://github.com/NikkeTryHard/tenhou-to-mjai
