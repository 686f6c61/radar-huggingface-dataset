# koboshchan/pawnstar

## Resumen

Pawnstar es un motor de ajedrez basado en un transformer encoder bidireccional de 50,6 millones de parametros, desarrollado por el usuario koboshchan. A diferencia de los motores clasicos como Stockfish o Leela Chess Zero, Pawnstar funciona sin busqueda arborea (searchless): selecciona su jugada mediante un unico forward pass, aplicando argmax legal sobre los logits de su cabeza de politica. El modelo combina una cabeza de politica (1968 movimientos UCI posibles) con una cabeza de valor que estima la probabilidad de victoria del jugador en turno.

El modelo se entrena sobre el dataset Lichess/chess-position-evaluations, con posiciones evaluadas por Stockfish, y posteriormente se refina mediante destilacion de RL con PUCT y un proceso de DAgger interactivo contra Stockfish 19. El checkpoint recomendado, `pawnstar-medium-v3-dagger.pt`, alcanza un Elo calibrado de 1946,6 segun la escala UCI_Elo de Stockfish 19, con un intervalo de confianza del 95% de [1900,2, 1991,7], lo que supone una mejora de +43 Elo respecto al baseline puramente supervisado.

Es relevante ahora porque demuestra que un transformer compacto de 50M de parametros puede alcanzar un nivel de juego intermedio-alto (en torno a 1900-1950 Elo) sin ningun tipo de busqueda, lo que abre la puerta a despliegues de muy baja latencia y a la investigacion en arquitecturas searchless para juegos de tablero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional Pre-LN (policy + value heads) |
| Parametros totales | 50.558.769 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 69 tokens discretos (64 casillas, 4 derechos de enroque, 1 columna de al paso) |
| Tipos de cuantizacion | no disponible (pesos en FP32; se menciona exportacion a ONNX) |
| Idiomas soportados | no disponible (modelo especifico de ajedrez, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch); exportacion a ONNX disponible via `training.export_onnx` |

## Arquitectura y entrenamiento

La arquitectura `PolicyValue` (configuracion `medium`) es un transformer encoder bidireccional con `norm_first=True` y activacion GELU. Tiene una anchura oculta `d_model=640`, 10 capas, 10 cabezas de atencion y una dimension FFN de 2560 (4x la anchura). Tras la `LayerNorm` final se aplica mean pooling. La entrada es una secuencia de 69 tokens discretos con un vocabulario de 25 simbolos: 64 casillas del tablero (a1..h8), 4 derechos de enroque y 1 columna de captura al paso. Las posiciones se canonizan segun el lado en turno (las posiciones con negras en turno se reflejan por rango y se intercambian colores, revirtiendo la jugada elegida). La cabeza de politica es una capa `Linear(640, 1968)` sobre el vocabulario ordenado de movimientos UCI, con mascara legal en inferencia. La cabeza de valor es `Linear(640, 1)` que predice la probabilidad de victoria del jugador en turno mediante `sigmoid(logit)`.

El entrenamiento tiene tres fases. Primero, preentrenamiento supervisado `medium-v3` durante una epoca completa sobre aproximadamente 294M posiciones del dataset Lichess/chess-position-evaluations (287.550 pasos AdamW, batch efectivo 1024, BF16, LR coseno 1.32e-4, CE de politica con mascara legal + 0.5 x BCE de valor, EMA 0.9999). La validacion final sin mascara sobre 23.592 posiciones dio `val_policy=3.9424`, `val_value=0.5654` y `val_top1=34.80%`. Segundo, destilacion de RL con PUCT: se destilaron 212.594 posiciones de un profesor PUCT de 128 simulaciones (FPU=0.10, Elo SF19 2585,2) con ancla KL (kl=0.10, lr=1e-5, EMA 0.99), mejorando el Elo sin busqueda de 1903,6 a 1922,2. Tercero, DAgger interactivo contra Stockfish 19: juego on-policy sin busqueda contra Stockfish 19 multinivel (1500/1800/2100/2400), con coaching de Stockfish 19 a plena fuerza (depth=12, MultiPV=2, peso 3x en errores), entrenando 50/50 mezclado con 4,9M posiciones ancla supervisadas de Lichess (kl=0.25, lr=5e-6, EMA 0.99), lo que elevo el Elo sin busqueda hasta 1946,6.

## Capacidades

- Seleccion de jugada de ajedrez mediante un unico forward pass, sin busqueda arborea (argmax legal sobre logits de politica).
- Evaluacion de posicion: la cabeza de valor estima la probabilidad de victoria del jugador en turno.
- Canonizacion por lado en turno, lo que permite jugar con blancas y negras con la misma red.
- Inferencia en CPU o GPU (`device="cuda"` o `"cpu"` en el `Player`).
- Exportacion a ONNX para despliegue en otros runtimes.
- Ejecucion como motor UCI minimo mediante `python -m training.play`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues; es un modelo especifico de ajedrez.

## Casos de uso

- Motor de ajedrez de baja latencia en dispositivos sin GPU: al requerir un unico forward pass de 50M de parametros, puede ejecutarse en CPU con latencias muy bajas, adecuado para apps de ajedrez en movil o web.
- Analisis de posiciones en tiempo real: la cabeza de valor proporciona una estimacion de probabilidad de victoria que puede mostrarse como barra de evaluacion en interfaces de analisis.
- Entrenamiento y experimentacion en arquitecturas searchless: el codigo de entrenamiento, los checkpoints completos y el vocabulario de movimientos permiten reproducir y modificar el pipeline (supervisado, PUCT, DAgger).
- Generacion de datasets de ajedrez etiquetados: el modelo puede etiquetar grandes volumenes de posiciones con politica y valor para entrenar otros modelos o para aumentar datasets existentes.
- Benchmarking de motores: sirve como referencia searchless para comparar contra motores con busqueda y medir la contribucion de la busqueda frente al conocimiento puro de la red.
- Integracion en pipelines de analisis por lotes: la exportacion a ONNX y la ausencia de busqueda permiten procesar lotes de posiciones de forma vectorizada en servidores.
- Educacion e investigacion: util como caso de estudio de destilacion de RL y DAgger aplicado a juegos de tablero con un presupuesto de computo modesto.

## Benchmarks y rendimiento

Evaluacion con Elo calibrado de Stockfish 19 (`UCI_LimitStrength`, `movetime=100ms`), aperturas emparejadas con intercambio de colores y pesos EMA:

| Checkpoint y modo | Elo MLE | IC 95% | Partidas | Delta vs supervisado |
|---|---:|---|---:|---:|
| `pawnstar-medium-v3.pt` (supervisado, 0 busqueda) | 1903,6 | [1850,7, 1958,1] | 274 | 0,0 |
| `stage-013-step-1500` (+ PUCT RL, 0 busqueda) | 1922,2 | [1873,3, 1971,1] | 276 | +18,6 |
| `pawnstar-medium-v3-dagger.pt` (+ DAgger SF19, 0 busqueda) | 1946,6 | [1900,2, 1991,7] | 276 | +43,0 |
| `stage-013` + PUCT 128 sims (FPU=0.10) | 2585,2 | [2495,3, 2683,0] | 95 | +681,6 (50% vs SF 2750) |

Desglose por nivel de `pawnstar-medium-v3-dagger.pt` sin busqueda:

| UCI_Elo de Stockfish 19 | Partidas | V / E / D | Puntuacion | Elo implicado |
|---:|---:|---|---:|---:|
| 1500 | 24 | 19 / 4 / 1 | 87,5% | 1838 |
| 1800 | 24 | 11 / 6 / 7 | 58,3% | 1859 |
| 1850 | 60 | 17 / 15 / 28 | 40,8% | 1786 |
| 2000 | 60 | 14 / 21 / 25 | 40,8% | 1936 |
| 2100 | 24 | 6 / 9 / 9 | 43,8% | 2056 |
| 2150 | 60 | 13 / 22 / 25 | 40,0% | 2080 |
| 2400 | 24 | 3 / 8 / 13 | 29,2% | 2246 |

## Requisitos de hardware

- VRAM estimada: el checkpoint recomendado ocupa aproximadamente 202 MB en FP32, por lo que cabe holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM incluyendo overhead de runtime).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 4090, A100 o H100 no son necesarias, pero aceleran el throughput en procesamiento por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (`training.play`), exportacion a ONNX via `training.export_onnx`, y ejecucion como motor UCI minimo con `python -m training.play <ckpt> --device cuda`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explicita; al ser un unico forward pass de 50M de parametros, la latencia por jugada es del orden de milisegundos en GPU y decenas de milisegundos en CPU, aunque no se aportan mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Elo (sin busqueda) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pawnstar medium-v3-dagger | 50,6M | 69 tokens | 1946,6 (SF19 calibrado) | no disponible | Hugging Face + GitHub |
| Leela Chess Zero (redes pequenas) | variable (millones a decenas de millones) | tablero + historia | depende de la red y de la busqueda | GPL (codigo) | lczero.org |
| Stockfish (NNUE) | no disponible (red NNUE) | tablero + historia | Elo muy superior con busqueda | GPLv3 | stockfishchess.org |
| Maia (redes por nivel) | no disponible | tablero + historia | orientado a imitar niveles humanos | no disponible | GitHub (CSSLab) |

No se dispone de datos comparativos directos publicados en la informacion proporcionada para emparejar Pawnstar con alternativas searchless de tamano similar; la comparativa anterior es orientativa y las cifras de Elo no son directamente equiparables entre metodologias de evaluacion.

## Limitaciones y advertencias

- La codificacion de tablero de 69 tokens es sin estado: no incluye historial de movimientos ni contadores de tablas, lo que limita el manejo de repeticiones y reglas de tablas.
- El Elo reportado (1946,6) corresponde a la escala calibrada de Stockfish 19 con `UCI_LimitStrength` y `movetime=100ms`, no a Elo humano ni a Elo de torneo; no es directamente comparable con ratings FIDE.
- Rendimiento irregular por nivel: contra Stockfish 19 a 1850 y 2000 el modelo puntua un 40,8%, y cae a un 29,2% contra 2400, lo que indica fragilidad frente a oponentes mas fuertes.
- Riesgo de alucinacion en el sentido de jugadas suboptimas o errores tacticos: al no haber busqueda, el modelo no verifica lineas y puede pasar por alto tacticas de varias jugadas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un caveat importante para produccion.
- Sin capacidades linguisticas, de vision, audio ni tool calling; no es un modelo de proposito general.
- El repo ocupa 1,2 GB e incluye checkpoints completos de entrenamiento (809 MB) que no son necesarios para inferencia.
- No se han publicado resultados de benchmarks estandar de ajedrez (por ejemplo, CCRL o TCEC) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koboshchan/pawnstar
- Repositorio de codigo: https://github.com/koboshchan/pawnstar
- Dataset de entrenamiento: https://huggingface.co/datasets/Lichess/chess-position-evaluations
