# koboshchan/pawnstar

## Resumen

Pawnstar es un motor de ajedrez neuronal de 50,6 millones de parametros desarrollado por koboshchan. Se trata de un transformer encoder bidireccional con doble cabeza (politica y valor) que sigue la filosofia "searchless chess": en lugar de integrar una busqueda clasica de arbol, el modelo aprende a predecir directamente la mejor jugada y la evaluacion de la posicion a partir del estado del tablero. El checkpoint recomendado, `pawnstar-medium-v3-puct32-r041.pt`, combina entrenamiento supervisado sobre posiciones evaluadas por Stockfish con un ciclo de aprendizaje por refuerzo PUCT de doble modo.

El modelo parte de un baseline supervisado entrenado sobre el dataset Lichess Position Evaluations y se mejora mediante tecnicas inspiradas en KataGo: un profesor con capacidad de 192 simulaciones PUCT, poda de objetivos de politica consciente de Q, reparacion de puntos ciegos tacticos con Stockfish 19 MultiPV=4 y repeticion de anclas supervisadas de Lichess. El resultado es un salto de mas de 65 puntos Elo respecto al baseline supervisado en juego sin busqueda.

La relevancia actual de Pawnstar reside en su tamano compacto (202 MB en FP32, 55 MB en INT8 ONNX) y su capacidad de ejecutarse en el navegador mediante WebGPU, lo que lo convierte en un candidato practico para motores de ajedrez ligeros, analisis en tiempo real y aplicaciones web interactivas sin infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional Pre-LN con cabezas de politica y valor (policy-value) |
| Parametros totales | 50,6 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (representacion de tablero, no secuencia de texto) |
| Tipos de cuantizacion | FP32 (checkpoint PyTorch), INT8 (export ONNX) |
| Idiomas soportados | No aplica (modelo de ajedrez, no linguistico) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`), ONNX (`.onnx`), JSON para configuracion y vocabulario de jugadas |

## Arquitectura y entrenamiento

Pawnstar es un transformer encoder bidireccional con normalizacion Pre-LN que procesa la representacion del tablero y produce dos salidas: una distribucion de politica sobre un vocabulario de 1.968 movimientos UCI (definido en `moves.json`) y un valor escalar de evaluacion de la posicion. El modelo se entrena inicialmente de forma supervisada sobre el dataset Lichess Position Evaluations, que contiene posiciones evaluadas por Stockfish.

Sobre ese baseline supervisado se aplica un ciclo de aprendizaje por refuerzo de doble modo estilo KataGo. El profesor de RL utiliza 192 simulaciones PUCT como techo de playout, con poda de objetivos de politica consciente de Q, reparacion de puntos ciegos tacticos mediante Stockfish 19 con MultiPV=4, y repeticion de anclas supervisadas de Lichess para evitar el olvido catastrofico. El checkpoint final `round-041-step-0600` incorpora pesos EMA compactos en FP32. Existe tambien una exportacion INT8 ONNX para WebGPU con un 98,34% de paridad en argmax respecto a FP32 sobre 1.024 posiciones de validacion.

## Capacidades

- Prediccion de la mejor jugada en ajedrez mediante cabeza de politica sobre 1.968 movimientos UCI.
- Evaluacion de posiciones mediante cabeza de valor.
- Juego sin busqueda (0 simulaciones) con un nivel estimado de 1969,3 Elo Stockfish 19.
- Juego con busqueda PUCT integrada: 2402,5 Elo a 32 simulaciones y 2421,9 Elo a 64 simulaciones (FPU=0.10).
- Exportacion ONNX INT8 para inferencia en navegador con WebGPU.
- No soporta tool calling, function calling, agentes ni capacidades multilingues: es un modelo especializado exclusivamente en ajedrez.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Motor de ajedrez en navegador: la exportacion INT8 ONNX de 55 MB permite ejecutar el modelo directamente en el cliente mediante WebGPU, como demuestra la demo en chess.kjt.lol, eliminando la necesidad de backend para analisis de partidas.
- Analisis de posiciones en tiempo real: la variante sin busqueda (0 simulaciones) ofrece evaluaciones inmediatas con un nivel cercano a 1970 Elo, adecuada para interfaces que requieren respuesta instantanea mientras el usuario mueve piezas.
- Entrenamiento y estudio de ajedrez: con 32 o 64 simulaciones PUCT el modelo alcanza niveles de 2400 Elo, suficiente para analisis de partidas de club y generacion de lineas alternativas.
- Aplicaciones moviles o embebidas: el checkpoint FP32 de 202 MB o el INT8 de 55 MB caben en dispositivos con recursos limitados, permitiendo motores de ajedrez offline en telefonos o Raspberry Pi.
- Investigacion en searchless chess: el modelo sirve como baseline reproducible para estudiar la contribucion de la busqueda PUCT frente a la politica pura, con checkpoints intermedios publicados (supervisado, DAgger, RL).
- Generacion de datasets de ajedrez: las evaluaciones y distribuciones de politica del modelo pueden utilizarse para etiquetar posiciones o filtrar partidas en pipelines de datos.
- Educacion y tutoria de ajedrez: la cabeza de valor proporciona evaluaciones calibradas que pueden integrarse en herramientas de ensenanza para explicar la calidad de una posicion.

## Benchmarks y rendimiento

Resultados de Elo calibrado con Stockfish 19 (`UCI_LimitStrength`, `movetime=100ms`), evaluados sobre aperturas emparejadas con cambio de color y pesos EMA:

| Checkpoint y modo | Elo MLE | IC 95% | Partidas |
|---|---:|---|---:|
| `pawnstar-medium-v3.pt` (supervisado, 0 busqueda) | 1903,6 | [1850,7; 1958,1] | 274 |
| `stage-013-step-1500` (RL PUCT 1 etapa, 0 busqueda) | 1922,2 | [1873,3; 1971,1] | 276 |
| `pawnstar-medium-v3-dagger.pt` (DAgger SF19, 0 busqueda) | 1946,6 | [1900,2; 1991,7] | 276 |
| `pawnstar-medium-v3-puct32-r041.pt` (RL doble modo, 0 busqueda) | 1969,3 | [1917,6; 2020,8] | 274 |
| `stage-013-step-1500` (PUCT 32 sims, FPU=0.10) | 2352,0 | [2238,0; 2459,0] | 96 |
| `pawnstar-medium-v3-puct32-r041.pt` (PUCT 32 sims, FPU=0.10) | 2402,5 | [2330,4; 2460,8] | 192 |
| `pawnstar-medium-v3-puct32-r041.pt` (PUCT 64 sims, FPU=0.10) | 2421,9 | [2368,9; 2473,0] | 192 |
| `stage-013-step-1500` (PUCT 128 sims, FPU=0.10) | 2585,2 | [2495,3; 2683,0] | 95 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (modelo de 202 MB) y aproximadamente 100-200 MB en INT8 ONNX, incluyendo buffers de activacion.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante ONNX; para la variante PyTorch, GPUs consumer como RTX 3060, RTX 4060 o superiores son mas que suficientes. A100 o H100 no aportan ventaja significativa dado el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en iGPU con WebGPU.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime con WebGPU, integracion via el repositorio de GitHub (github.com/koboshchan/pawnstar). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion de benchmarks usa `movetime=100ms` para el oponente Stockfish, pero no se especifica la latencia de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Elo (sin busqueda) | Elo (con busqueda) | Licencia | Formato |
|---|---|---:|---|---:|---|---|
| Pawnstar medium-v3 r041 | 50,6 M | Transformer policy-value | 1969,3 (0 sims) | 2402,5 (32 sims PUCT) | No disponible | PyTorch, ONNX INT8 |
| Leela Chess Zero (redes pequenas) | Variable (millones) | ResNet policy-value | No disponible | No disponible | GPL v3 (codigo) | Protocolo LC0 |
| Stockfish NNUE | No disponible | Red neuronal + alpha-beta | No aplica | Referencia de calibracion | GPL v3 | NNUE |
| Maia Chess | Variable | ResNet por nivel | No disponible | No disponible | No disponible | PyTorch |

No se dispone de datos publicados de benchmarks comparativos directos entre Pawnstar y estos motores en la informacion proporcionada. La comparacion con Leela Chess Zero y Maia requeriria condiciones de evaluacion homogeneas que no se detallan.

## Limitaciones y advertencias

- Es un modelo especializado exclusivamente en ajedrez; no procesa lenguaje natural ni tiene capacidades generales.
- La licencia no esta especificada en la model card, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor antes de integrarlo en productos comerciales.
- El rendimiento sin busqueda (1969 Elo) queda por debajo de motores clasicos con busqueda; para niveles competitivos es necesario integrar PUCT con al menos 32 simulaciones.
- El vocabulario de politica esta limitado a 1.968 movimientos UCI; posiciones con jugadas fuera de ese vocabulario no pueden representarse correctamente.
- El modelo se entrena sobre evaluaciones de Stockfish y partidas de Lichess, por lo que hereda los sesgos y estilo de esas fuentes; puede no reflejar el estilo humano en contextos educativos.
- Riesgo de errores tacticos en posiciones poco representadas en el dataset, aunque el ciclo de RL con reparacion MultiPV=4 mitiga parcialmente este problema.
- La exportacion INT8 ONNX tiene un 98,34% de paridad en argmax con FP32, lo que implica un pequeno porcentaje de discrepancias en la jugada seleccionada.
- No hay informacion sobre latencia, throughput ni consumo energetico en produccion.
- El modelo tiene pocas descargas (35) y ningun like, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koboshchan/pawnstar
- Repositorio de codigo: https://github.com/koboshchan/pawnstar
- Demo en navegador (32 sims PUCT): https://chess.kjt.lol
- Dataset de entrenamiento: https://huggingface.co/datasets/Lichess/chess-position-evaluations
