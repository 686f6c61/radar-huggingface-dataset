# BertilBraun/alphazero-chess

## Resumen

AlphaZero Chess es un modelo de red neuronal entrenado mediante self-play con el algoritmo AlphaZero para jugar al ajedrez. Lo desarrolla Bertil Braun y se distribuye bajo licencia MIT. El modelo resuelve el problema de evaluar posiciones de ajedrez: recibe un tablero codificado como tensor de 52x8x8 y produce una política sobre 1.880 acciones legales (movimientos de casilla a casilla) junto con un valor escalar de victoria/empate/derrota (W/D/L). Es relevante porque demuestra que un presupuesto de entrenamiento muy reducido (2,5 días en 8x RTX 4070 SUPER, unos 43,20 USD) basta para alcanzar un nivel de juego calibrado en torno a 3.251 Elo con 100.000 búsquedas, y porque publica artefactos cuantizados INT8 listos para despliegue en producción.

La arquitectura es una red convolucional residual de 14 capas con anchura 160 y bloques post-activación escalados, con pooling global de contexto cada dos bloques y una cabeza de política con atención from-to específica del ajedrez. El modelo de producción tiene 6.315.378 parámetros entrenables y se sirve en precisión INT8 mediante cuantización QAT (quantization-aware training) a través de TensorRT. El checkpoint activo es la generación 1026.

Además del modelo de producción, el repositorio incluye un modelo de atención posterior (archivado, no desplegado) de 10 capas, anchura 192, 6 cabezas y smolgen, con 11.908.643 parámetros en la red de juego, que supera al CNN pero no se usa en el sitio de juego ni en los alias `latest`. El modelo no es un LLM: no procesa lenguaje natural ni tiene ventana de contexto textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (14 capas, anchura 160, bloques post-activacion escalados, pooling global de contexto cada 2 bloques) con cabeza de politica de atencion from-to |
| Parametros totales | 6.315.378 (modelo de produccion, generacion 1026) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de tablero 52x8x8) |
| Tipos de cuantizacion | INT8 QAT (TensorRT); export TorchScript en coma flotante; el modelo de atencion archivado usa float16 |
| Idiomas soportados | No disponible (modelo especifico de ajedrez, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`), PyTorch (`model.pt`), TorchScript (`model.jit.pt`) |
| Entrada / salida | Entrada 52x8x8; salida 1.880 acciones de ajedrez + valor W/D/L |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo de producción es una red convolucional residual de 14 capas con anchura 160, usando bloques post-activación escalados y pooling global de contexto cada segundo bloque. La cabeza de política emplea atención from-to específica del ajedrez con tamaño de clave 128, sobre un espacio de 1.880 acciones legales. La entrada es un tensor de 52x8x8 y la salida combina la distribución de política con un valor escalar W/D/L.

El entrenamiento se realizó mediante self-play con AlphaZero sobre 8x RTX 4070 SUPER durante una ventana reportada de 2,5 días y un coste de 43,20 USD. La receta final usó SGD con momento Nesterov 0,9, un schedule de learning rate de 0,1 con suelo en 0,01, clipping de gradiente en 1,0, ratio de replay 4, capacidad de replay de 20 millones de posiciones, peso de pérdida de política 1,0 y 800 visitas de self-play. El self-play utilizó la ruta INT8 QAT de TensorRT. La cuantización INT8 se aplicó con QAT para que el artefacto desplegado coincida exactamente con el evaluado (digest SHA-256 `d634abac...`).

Existe además un modelo de atención archivado y no desplegado: 10 capas encoder post-norm, embedding 192, 6 cabezas, feed-forward 768 con squared-ReLU, sesgo de atención smolgen (32/192/192) con un banco de plantillas compartido, cabeza de política from-to con clave 192 y 11.908.643 parámetros de red de juego (12.022.145 con cabezas auxiliares). Se entrenó con AdamW en 8x RTX 4080 SUPER durante unas 56 horas (unos 89 USD) y se sirve en float16.

## Capacidades

- Evaluación de posiciones de ajedrez: produce política sobre 1.880 movimientos legales y valor W/D/L.
- Juego con búsqueda MCTS: el rendimiento escala con el presupuesto de búsqueda (desde política pura hasta 100.000 búsquedas).
- Inferencia cuantizada INT8 en producción mediante TensorRT, con export ONNX y TorchScript.
- Compatibilidad con despliegue por lotes (el modelo de atención archivado usa batch fijo 320).
- Sin capacidades de lenguaje natural, visión general, audio ni tool calling.
- Sin soporte multilingüe ni de agentes conversacionales; es un motor de ajedrez especializado.

## Casos de uso

- Motor de ajedrez en sitio web interactivo: el autor lo despliega en chess.bertil-braun.de usando el artefacto INT8 ONNX con digest fijado y motores TensorRT específicos de hardware construidos en almacenamiento persistente de Modal.
- Análisis de partidas y posiciones: dado un tablero, el modelo devuelve la distribución sobre movimientos legales y una evaluación W/D/L, útil para anotar partidas o detectar errores.
- Entrenamiento de motores propios: el checkpoint PyTorch (`model.pt`) y la configuración resuelta permiten continuar el entrenamiento o hacer fine-tuning sobre datos propios.
- Benchmarking de ajedrez: la escalera de Elo calibrada por presupuesto de búsqueda sirve para comparar implementaciones de MCTS o de cuantización contra anclas fijas de Stockfish 13.
- Investigación en AlphaZero: el repositorio documenta la receta completa (SGD, replay, visitas, coste) y permite reproducir el pipeline de self-play con un presupuesto de cómputo muy bajo.
- Despliegue en producción con requisitos de latencia: el artefacto INT8 QAT y la exportación ONNX permiten servir en GPUs de consumo con TensorRT, reduciendo el coste frente a precisiones flotantes.
- Educación y divulgación: el modelo y su ladder de fuerza permiten ilustrar cómo escala la fuerza de juego con el presupuesto de búsqueda.

## Benchmarks y rendimiento

Resultados reportados por el autor: 100 partidas por escalón con aperturas emparejadas contra Stockfish 13, con Elo calibrado mediante la curva de fuerza por nodos de Stockfish 13 de Marco Meloni (ratings de escalera, no FIDE).

| Presupuesto de busqueda | Oponente | W/D/L | Elo calibrado aproximado |
| ---: | ---: | ---: | ---: |
| Solo politica | Stockfish 13, 1.000 nodos | 32/24/44 | 1.658 [1.608–1.710] |
| 100 busquedas | Stockfish 13, 10.000 nodos | 39/18/43 | 2.456 [2.400–2.512] |
| 1.000 busquedas | Stockfish 13, 50.000 nodos | 21/48/31 | 2.925 [2.875–2.977] |
| 10.000 busquedas | Stockfish 13, 100.000 nodos | 30/44/26 | 3.114 [3.065–3.163] |
| 100.000 busquedas | Stockfish 13, 200.000 nodos | 25/56/19 | 3.251 [3.206–3.297] |

Modelo de atención archivado (no desplegado):

| Presupuesto de busqueda | Oponente | W/D/L | Elo calibrado aproximado |
| ---: | ---: | ---: | ---: |
| 100.000 busquedas (8 en paralelo) | Stockfish 13, 200.000 nodos | 39/52/9 | 3.338 [3.293–3.381] |

Los intervalos entre corchetes son estimaciones de partidas emparejadas al 95 % condicionadas a las anclas fijas de Stockfish; la incertidumbre de calibración y de lista de ratings es adicional. La evaluación de 100 y 1.000 búsquedas usó una búsqueda en paralelo, la de 10.000 usó cuatro y la de 100.000 usó dieciséis.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,3 M de parámetros el modelo es muy pequeño y el artefacto INT8 ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU moderna.
- GPU de entrenamiento reportadas: 8x RTX 4070 SUPER (modelo de producción) y 8x RTX 4080 SUPER (modelo de atención archivado).
- GPU de consumo: sí, cabe en RTX 4070 SUPER, RTX 4080 SUPER y previsiblemente en gamas inferiores; el autor despliega con TensorRT sobre Modal.
- Opciones de despliegue: TensorRT (ruta de producción, INT8 QAT), ONNX Runtime (artefacto `model.int8.onnx`), PyTorch (`model.pt`) y TorchScript (`model.jit.pt`).
- Latencia y throughput: no disponibles en la información proporcionada; el modelo de atención archivado usa batch fijo 320 en float16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Fuerza reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaZero Chess (este) | 6,3 M (CNN); 11,9 M (atencion archivada) | Tablero 52x8x8 | 3.251 Elo calibrado a 100.000 busquedas | MIT | ONNX, PyTorch, TorchScript en Hugging Face |
| Lc0 (Leela Chess Zero) | No disponible | Tablero | No disponible | GPL (segun proyecto) | Pesos y binarios publicos |
| Stockfish 13 (ancla de evaluacion) | No aplica (motor clasico) | Tablero | Ancla por nodos usada en la calibracion | GPLv3 | Binarios publicos |

La comparación directa con Lc0 o Stockfish a plena fuerza no está disponible en la información proporcionada; los Elo del modelo son ratings de escalera calibrados contra anclas de Stockfish 13 por número de nodos, no ratings FIDE ni de plataformas online.

## Limitaciones y advertencias

- Modelo especializado en ajedrez: no procesa lenguaje natural, no tiene ventana de contexto textual y no sirve para tareas generales.
- Los Elo reportados son ratings de escalera calibrados contra Stockfish 13 por nodos, no ratings FIDE, de plataformas online ni de Stockfish a plena fuerza; la calibración y la incertidumbre de lista de ratings son adicionales a los intervalos publicados.
- El artefacto TorchScript (`model.jit.pt`) es una exportación de compatibilidad en coma flotante, no el artefacto cuantizado evaluado ni desplegado; para reproducibilidad hay que fijar un commit completo y usar la ruta descriptiva.
- El modelo de atención archivado es más fuerte pero no está desplegado ni cubierto por los alias `latest`; no debe asumirse que el sitio de juego lo usa.
- El entrenamiento usó solo self-play: no hay datos de sesgos sociales ni de alucinación en el sentido de lenguaje, pero sí puede haber puntos ciegos estratégicos propios del régimen de self-play y de la receta concreta.
- La licencia MIT permite uso comercial, pero conviene verificar los términos de las dependencias (TensorRT, ONNX Runtime) en producción.
- El repositorio es de 0,4 GB y tiene 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/BertilBraun/alphazero-chess
- Demo interactiva: https://chess.bertil-braun.de/
- Código y documentación: https://github.com/BertilBraun/alphazero-chess
- Curva de fuerza por nodos de Stockfish 13 (calibración): https://www.melonimarco.it/en/2021/03/08/stockfish-and-lc0-test-at-different-number-of-nodes/
