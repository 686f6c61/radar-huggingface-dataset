# efe-T/cok-gelecekli-satranc

## Resumen

Çok Gelecekli Satranç (Multi-Future Chess) es un modelo de ajedrez de 6,6 millones de parametros desarrollado por efe-T, un proyecto personal alojado en Hugging Face. El modelo combina prediccion de jugadas con un filtro bayesiano de hipotesis y una memoria recurrente por jugador, de modo que mantiene simultaneamente varias conjeturas sobre el futuro de la partida en lugar de una sola linea de prediccion.

Arquitectura y tamano: se trata de un modelo recurrente pequeno (6,6M de parametros) entrenado desde cero sobre partidas generadas por el propio motor mini del proyecto. La innovacion principal es el mecanismo de hipotesis latentes: seis hipotesis predicen cada una la siguiente jugada, se actualizan con la regla de Bayes tras cada jugada real y las que fallan se sustituyen por nuevas generadas desde la memoria. Ademas, el modelo "imagina" avanzando sus propias predicciones varios medios movimientos y mezcla la respuesta esperada con la peor respuesta posible.

Su relevancia es fundamentalmente academica y experimental: demuestra un enfoque de modelado del oponente con memoria por jugador y decodificacion basada en hipotesis multiples, con codigo y un motor de reglas en C escrito desde cero. La fuerza de juego es modesta (aproximadamente 1530 Elo en la escala de Stockfish), por lo que no compite con motores clasicos como Stockfish sino que sirve como banco de pruebas de ideas de modelado de oponente y planificacion con incertidumbre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo recurrente de prediccion de jugadas con 6 hipotesis latentes y memoria recurrente por jugador; motor de reglas en C |
| Parametros totales | 6,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (memoria recurrente por jugador, sin ventana de contexto explicita) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) y ingles (en) para documentacion e interfaz; el modelo opera sobre representaciones de ajedrez |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`), con variante experimental `modeller/gm_deneme.pt` |

## Arquitectura y entrenamiento

El modelo se basa en un mecanismo de filtrado de hipotesis: seis hipotesis latentes compiten por predecir la siguiente jugada y, tras cada jugada real, las creencias se actualizan mediante la regla de Bayes; las hipotesis que fallan se descartan y se generan nuevas a partir de la memoria. Cada jugador dispone de una memoria recurrente independiente que se actualiza con el error de prediccion cometido sobre las jugadas de ese lado. Para seleccionar jugada, el modelo despliega sus propias predicciones durante unos medios movimientos (imaginacion, configurada a 3 medios movimientos en las evaluaciones) y combina la respuesta esperada con el peor caso.

El entrenamiento de `model.pt` se realizo desde cero exclusivamente con partidas autogeneradas por el motor mini del propio proyecto. La variante experimental `modeller/gm_deneme.pt` fue afinada brevemente sobre 15.649 partidas publicas de blitz y rapid de grandes maestros obtenidas de la API publica de Chess.com y sobre unas 66.000 posiciones etiquetadas por Stockfish 19; esas partidas no se redistribuyen. El repositorio incluye scripts de entrenamiento, GRPO (escrito y con tests unitarios, pero no ejecutado todavia), etiquetado con Stockfish y evaluacion. El codigo y los comentarios estan en turco.

## Capacidades

- Prediccion de la siguiente jugada en ajedrez, con filtrado bayesiano de hipotesis latentes.
- Modelado del oponente mediante memoria recurrente independiente por jugador, actualizada con el error de prediccion.
- Planificacion por imaginacion: despliegue de medio movimientos propios y mezcla de respuesta esperada y peor caso.
- Motor de reglas de ajedrez completo escrito desde cero en C (`cokgelecek/kurallar.c`), compilado en el primer uso.
- Interfaz web local (`izle.py`, `izle.html`) para jugar contra el bot y visualizar hipotesis y futuros imaginados.
- Herramientas de partidas y evaluacion (`mac.py`, `sinav.py`, `degerlendir.py`, `feda.py`).
- Soporte de oponentes Stockfish externos (binario no incluido, licencia GPL-3.0).
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio.

## Casos de uso

- Investigacion en modelado de oponente: el modelo permite estudiar como una memoria por jugador afecta a la prediccion de movimientos; en las pruebas del autor la memoria aporto una mejora pequena pero medible de aproximadamente 0,05 nat en prediccion de jugada.
- Experimentos de planificacion con incertidumbre: el mecanismo de seis hipotesis y la imaginacion a varios medios movimientos sirven como banco de pruebas para comparar decodificacion con multiples futuros frente a una unica prediccion.
- Ensenanza y demostracion de inferencia bayesiana secuencial: la interfaz local `izle.py` muestra en tiempo real las hipotesis activas y como se actualizan tras cada jugada.
- Bot de ajedrez para practica de nivel principiante: con unos 1530 Elo en la escala de Stockfish, puede usarse como oponente asequible en partidas locales.
- Evaluacion comparativa de motores: los scripts `mac.py` y `sinav.py` permiten enfrentar el modelo contra el motor mini del proyecto o contra Stockfish con fuerza limitada para obtener metricas de victorias, tablas y derrotas.
- Prototipado de agentes de juego con reglas propias: el motor de reglas en C y los scripts de entrenamiento permiten adaptar el pipeline a otras variantes o dominios de juego con estado secuencial.

## Benchmarks y rendimiento

Resultados de `model.pt` con imaginacion (3 medios movimientos), 100 partidas por oponente contra el motor mini del proyecto:

| Oponente | Victorias | Tablas | Derrotas |
|---|---|---|---|
| Jugador aleatorio | 100 | 0 | 0 |
| Motor mini, profundidad 1 | 80 | 20 | 0 |
| Motor mini, profundidad 2 | 60 | 24 | 16 |
| Motor mini, profundidad 4 | 16 | 28 | 56 |

Contra Stockfish 19 con fuerza limitada (100 ms por jugada, 20 partidas por ajuste):

| Ajuste de fuerza | Victorias | Tablas | Derrotas |
|---|---|---|---|
| 1320 | 14 | 1 | 5 |
| 1600 | 9 | 0 | 11 |

Elo estimado: aproximadamente 1530 (intervalo del 95 %: 1415 a 1650) en la escala propia de Stockfish, que no equivale a una puntuacion de Chess.com, Lichess o FIDE.

Para `gm_deneme.pt`, en un conjunto de validacion pequeno, la coincidencia con la mejor jugada de Stockfish paso del 40,3 % al 43,4 % durante la segunda etapa de afinado, mientras que la prediccion de la jugada realmente jugada empeoro ligeramente. Su fuerza de juego es desconocida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 6,6 M de parametros en PyTorch, la huella de pesos en precision completa es de decenas de MB, por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeno para ejecutarse en CPU. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) es mas que suficiente si se desea acelerar.
- Cabe en GPU consumer: si, con amplio margen, e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y la interfaz web local `izle.py` (http://localhost:8765); requiere Python 3, PyTorch, NumPy y un compilador de C en macOS o Linux. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Çok Gelecekli Satranç (este modelo) | 6,6 M | Memoria recurrente, sin ventana explicita | ~1530 Elo en escala Stockfish (95 %: 1415-1650) | Apache 2.0 | Hugging Face, codigo y scripts incluidos |
| Motor mini del proyecto (oponente interno) | No disponible | No aplica | Profundidad 1-4; derrota al modelo en 56 de 100 partidas a profundidad 4 | No disponible | Incluido en el repositorio |
| Stockfish 19 (referencia externa) | No disponible | No aplica | Fuerza limitada configurable; 1320 y 1600 en las pruebas | GPL-3.0 | Descarga separada desde stockfishchess.org |

No se dispone de datos de otros modelos neuronales de ajedrez comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto personal (hobby), mucho mas debil que los motores de ajedrez reales; falla en tacticas a pocos movimientos de profundidad, como horquillas tras el enroque.
- La memoria por jugador aporto una mejora pequena pero medible (aproximadamente 0,05 nat) en prediccion de jugada; usar seis hipotesis en lugar de una no produjo ninguna mejora medible.
- La variante `gm_deneme.pt` es experimental: no ha sido probada en partidas y su fuerza de juego es desconocida; se recomienda usar `model.pt` si hay dudas.
- El Elo de ~1530 se mide en la escala propia de Stockfish y no es comparable con puntuaciones de Chess.com, Lichess o FIDE.
- Licencia Apache 2.0 para codigo y pesos, lo que permite uso comercial, modificacion y redistribucion; el binario de Stockfish, si se usa como oponente, tiene licencia GPL-3.0 y no se incluye.
- Requiere compilador de C y funciona en macOS o Linux; no se menciona soporte para Windows.
- El codigo y los comentarios estan en turco, lo que puede dificultar el mantenimiento a terceros.
- Las partidas de grandes maestros utilizadas para la variante experimental no se redistribuyen en el repositorio.
- Riesgo de alucinacion en el sentido de predicciones de jugada erroneas: el modelo no verifica legalidad por si mismo, sino que depende del motor de reglas en C.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efe-T/cok-gelecekli-satranc
- Stockfish (oponente externo, descarga separada): https://stockfishchess.org
