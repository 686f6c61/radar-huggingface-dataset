# NathMen12/TerraChess-1.0-3M

## Resumen

TerraChess-1.0-3M es un transformer encoder de 3,1 millones de parametros desarrollado por NathMen12 que juega al ajedrez mediante imitacion de partidas humanas (behavior cloning). A diferencia de los motores clasicos basados en busqueda alfa-beta o en aprendizaje por refuerzo contra Stockfish, este modelo no emplea motor de busqueda, reglas codificadas ni libro de aperturas: aprende directamente la distribucion de movimientos humanos a partir de la base de datos abierta de Lichess.

El modelo procesa una secuencia fija de 69 tokens (1 token CLS, 64 casillas y 4 tokens auxiliares con turno, derechos de enroque, columna de captura al paso y relojes) y produce dos salidas: una cabeza de politica con 1968 logits que cubren el universo completo de movimientos geometricamente posibles, y una cabeza de valor con tres clases (victoria, tablas, derrota) desde la perspectiva del jugador al que le toca mover. Con 3,1 millones de parametros es lo bastante pequeno para ejecutarse en CPU o en GPUs de consumo, lo que lo hace relevante como caso de estudio de transformers aplicados a juegos de tablero y como base ligera para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-LN |
| Parametros totales | 3.108.723 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 69 tokens (secuencia fija: 1 CLS + 64 casillas + 4 auxiliares) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo no linguistico; entrada y salida son representaciones de tablero) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cargables con PyTorch) |

Dimensiones internas: d_model 192, 6 bloques, 6 cabezas de atencion. Cabeza de politica de 1968 logits; cabeza de valor de 3 clases (WDL).

## Arquitectura y entrenamiento

El modelo es un transformer encoder con normalizacion pre-LN de 6 bloques, d_model 192 y 6 cabezas de atencion. La entrada se serializa en 69 tokens: un token CLS, los 64 escaques y cuatro tokens auxiliares que codifican el turno, los derechos de enroque, la columna de captura al paso y los relojes (regla de los 50 movimientos y numero de jugada). La cabeza de politica emite 1968 logits que corresponden exactamente al conjunto de movimientos geometricamente posibles en ajedrez (desplazamientos de dama, torre, alfil, caballo y rey, enroques e1g1/e1c1 y las cuatro promociones). Este vocabulario es determinista y cerrado bajo simetria de espejo, de modo que ningun movimiento legal puede quedar fuera del vocabulario.

El entrenamiento se realizo por behavior cloning sobre la base de datos abierta de Lichess (dump 2017-01), filtrando partidas con Elo >= 2000 en ambos bandos. El corpus contiene 10.753.354 posiciones almacenadas en tensores binarios de 74 bytes. Se aplico aumento de datos por espejo vertical e intercambio de colores. La funcion de perdida combina cross-entropy de politica y cross-entropy de valor, sin mascara de legalidad durante el entrenamiento (la etiqueta es legal por construccion). Se optimizo con AdamW, learning rate 3e-4, warmup con decaimiento coseno, precision bf16, batch de 3072 y 10 epocas, sobre una unica RTX 5060 Ti de 16 GB.

## Capacidades

- Generacion de movimientos legales en ajedrez: la cabeza de politica puntua los 1968 movimientos posibles; en inferencia los logits se restringen a los movimientos legales de la posicion, por lo que no es posible jugar una jugada ilegal.
- Estimacion de valor WDL (victoria, tablas, derrota) de tres clases desde la perspectiva del jugador al que le toca mover.
- Codificacion completa del estado de la partida: turno, derechos de enroque, captura al paso y relojes de la regla de los 50 movimientos y numero de jugada.
- Aprendizaje puramente por imitacion de jugadores humanos de Elo >= 2000, sin motor de busqueda ni libro de aperturas.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo especifico de ajedrez, no un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis de partidas humanas: el modelo permite obtener, para cada posicion, la distribucion de probabilidad sobre los movimientos legales y la estimacion WDL, util para estudiar donde un jugador humano se desvia de la politica aprendida de jugadores de 2000 Elo.
- Motor de ajedrez ligero para entornos con recursos limitados: con 3,1 millones de parametros y pesos en safetensors, puede ejecutarse en CPU o en GPUs de consumo para jugar partidas sin busqueda, adecuado en demos, prototipos o entornos embebidos.
- Investigacion en behavior cloning para juegos de tablero: sirve como linea base reproducible para comparar tecnicas de codificacion de tablero, aumentacion por simetria o funciones de perdida en tareas de imitacion de ajedrez.
- Generacion de posiciones de entrenamiento y evaluacion de politicas: la cabeza de politica puede usarse para muestrear movimientos y estudiar la cobertura del espacio de jugadas o la calibracion de la distribucion aprendida.
- Ensenanza de arquitecturas transformer aplicadas a juegos: el codigo `terrachess/model.py` y `terrachess/encoding.py` incluido en el repositorio permite inspeccionar de forma autocontenida como se serializa un tablero en 69 tokens y como se mapean los movimientos al vocabulario de 1968 indices.
- Componente de valor para experimentos de busqueda: aunque el modelo no incorpora busqueda, su cabeza de valor WDL puede combinarse externamente con algoritmos de busqueda en arbol para evaluar posiciones en prototipos de investigacion.

## Benchmarks y rendimiento

Evaluacion sobre una muestra uniforme de 8192 posiciones del corpus completo:

| Metrica | Valor |
|---|---|
| top-1 (movimiento humano) | 0.4181 |
| top-5 | 0.7906 |
| value accuracy (WDL) | 0.5787 |
| masa de probabilidad sobre movimientos legales | 0.9271 |
| argmax ilegal (antes de mascara) | 0.0222 |

No se ha publicado la puntuacion Elo contra un motor con limitacion de fuerza; el autor indica que queda por medir.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (3,1 millones de parametros en float32 ocupan aproximadamente 12 MB de pesos; las activaciones para batch 1 son minimas).
- GPU recomendadas: cualquier GPU moderna es suficiente; el propio entrenamiento completo se realizo en una unica RTX 5060 Ti de 16 GB, por lo que una RTX 3060, RTX 4060 o superior ejecuta inferencia sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: carga directa en PyTorch con `safetensors.torch.load_file` y `huggingface_hub.hf_hub_download`, segun el snippet de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, los motores de ajedrez clasicos (Stockfish, Leela Chess Zero) emplean busqueda en arbol y redes de mayor tamano, pero no se han facilitado metricas de comparacion directa con TerraChess-1.0-3M.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TerraChess-1.0-3M | 3.108.723 | 69 tokens | top-1 0.4181; value acc. 0.5787 | Apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo imita a jugadores humanos de Elo >= 2000 y reproduce sus imprecisiones; no supera a motores de busqueda ni pretende hacerlo.
- La cabeza de valor se aprende sobre resultados de partidas, una senal ruidosa, lo que limita su precision (0.5787 en WDL).
- Antes de aplicar la mascara de legalidad, el 2,22 % de los argmax son movimientos ilegales; es obligatorio restringir los logits a los movimientos legales en inferencia.
- La masa de probabilidad sobre movimientos legales es 0.9271, lo que indica que el modelo asigna probabilidad no despreciable a movimientos fuera de la legalidad de la posicion concreta.
- No se ha medido la fuerza Elo real contra un motor; no debe asumirse un nivel de juego concreto en produccion.
- El modelo no es linguistico: no procesa texto ni responde a instrucciones, por lo que no aplica a tareas de NLP.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: los pesos y el codigo se publican bajo Apache-2.0, que permite uso comercial; los datos de entrenamiento (Lichess open database) son CC0.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/NathMen12/TerraChess-1.0-3M
- Base de datos de Lichess (datos de entrenamiento): https://database.lichess.org
