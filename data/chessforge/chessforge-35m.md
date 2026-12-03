# chessforge/chessforge-35m

## Resumen

chessforge-35m es un modelo fundacional de ajedrez humano desarrollado por Rishiraj Acharya (investigador independiente) y Soumik Rakshit (eka.care), publicado bajo la organizacion chessforge. No es un motor de ajedrez convencional orientado a jugar lo mejor posible, sino un modelo de imitacion del comportamiento humano que predice la jugada que realizaria una persona segun su nivel (Elo), su titulo FIDE y el formato de juego. Resuelve el problema de la alineacion humano-IA en ajedrez: modelar la distribucion de jugadas humanas en lugar de la jugada optima de un motor.

El modelo tiene 35.241.837 parametros y esta implementado en JAX / Flax NNX. A pesar de ser 2,24 veces mas pequeno que MAIA-3-79M (78,90M), lo supera en todas las metricas de evaluacion declaradas, tanto en ajedrez online de titulados como en partidas clasicas FIDE over-the-board. Incorpora ademas un modelado conjunto de jugada y esfuerzo cognitivo (System-1 frente a System-2) y unos pesos afinados con DPO anti-motor que suprimen las elecciones de Stockfish en posiciones donde humanos y motor discrepan de forma razonable.

La relevancia actual del modelo reside en su enfoque de bajo coste computacional (512M ejemplos de entrenamiento frente a los 4,10B de MAIA-3-79M) y en su capacidad de generar jugadas estadisticamente plausibles para un perfil humano concreto, lo que lo hace util para analisis de partidas, entrenamiento personalizado, generacion de datos sinteticos de estilo humano y motores UCI que juegan como personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo chessformer (16 bloques Pre-RMSNorm, D=384, 12 cabezas QK-Norm con head_dim=32, MLP SwiGLU con mlp_ratio=2.67, residual stream en fp32) con trunk de tokens cuadrados S=64 y CrossAttentionPool de 2 queries |
| Parametros totales | 35.241.837 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (representacion de estado con 8 ply de historia relativa de piezas) |
| Tipos de cuantizacion | No disponible (pesos en formato msgpack para Flax) |
| Idiomas soportados | No aplica (modelo especifico de ajedrez, sin capacidades de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Flax NNX, msgpack (model.msgpack); incluye pesos DPO en dpo_c1p5/model.msgpack |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo chessformer con trunk de 16 bloques Pre-RMSNorm de dimension 384 y 12 cabezas de atencion con QK-Norm. El tablero se representa como tokens cuadrados de tamano S=64, con una tiling estricta orientada a hardware (3.235,6 posiciones por segundo en una TPU v6e-1). Tras el trunk, un CrossAttentionPool de dos queries ([CLS_VALUE, CLS_PONDER]) produce las representaciones de valor y de esfuerzo. La representacion de estado (v3) incluye 8 ply de historia relativa de piezas, metadatos de Markov de 8 dimensiones (enroque, al paso, repeticiones por Zobrist), objetivo de en passant espacial, coordenadas de tablero de 4 dimensiones y log-clocks enmascarados de 6 dimensiones.

El condicionamiento de contexto se realiza mediante un RBF gaussiano de 16 bases sobre Elo (mu entre 800 y 2900, sigma=160), la diferencia de rating, el titulo humano oficial (CM/NM hasta GM) y el formato (Blitz/Rapid/OTB), todo proyectado a un cuello de botella AdaLN de 128 dimensiones. La capa Zero-Copy Ray-GAB incorpora atencion geometrica con mascaras analiticas exactas de 8 canales (4 de linea de vision clara y 4 de bloqueo unico para clavadas, horquillas y rayos X) mas una tabla de relaciones por pares de 12 clases. La cabeza conjunta de jugada y esfuerzo combina un bilineal From-To de dimension 384, una prior de origen, un residual de atencion de las dos ultimas capas, una prior de esfuerzo HL-Gauss de 16 bins y un EffortMoveResidual de rango 16 que anade solo 12.608 parametros.

El entrenamiento usa 512M ejemplos (frente a los 4,10B de MAIA-3-79M) e incluye behavioral cloning y una etapa de DPO anclada en KL (kl_coef=0.75) con valor congelado sobre 800.000 posiciones de titulados anotadas con Stockfish (delta_cp <= 35). Esta etapa anti-motor reduce la tasa de eleccion de jugadas de Stockfish sin degradar la precision global.

## Capacidades

- Prediccion de la jugada humana mas probable dada una posicion y un perfil de jugador (Elo, titulo, formato).
- Prediccion top-3 de jugadas humanas plausibles.
- Estimacion del valor de la posicion en formato WDL (win/draw/loss).
- Modelado conjunto de esfuerzo cognitivo: distribucion sobre 16 bins de esfuerzo (System-1 intuitivo frente a System-2 calculado).
- Condicionamiento por Elo en el rango 800-2900 y por titulo FIDE (CM/NM hasta GM).
- Diferenciacion por formato de juego (Blitz, Rapid, OTB).
- Pesos DPO anti-motor que suprimen elecciones de Stockfish en desacuerdos humano-motor razonables.
- Funcionamiento como motor UCI (tag uci-engine).
- Sin capacidades de lenguaje natural, vision, audio ni tool calling.

## Casos de uso

- Analisis de partidas con perfil humano: dado el Elo y el titulo de un jugador, el modelo estima que jugadas eran plausibles en cada posicion, permitiendo distinguir errores humanos tipicos de jugadas improbables para ese nivel.
- Entrenamiento personalizado: un jugador puede generar un oponente sintetico que juega con su mismo estilo y nivel, usando el condicionamiento por Elo y formato para calibrar la dificultad.
- Generacion de datos sinteticos de estilo humano: el modelo produce distribuciones de jugadas humanas que pueden usarse para aumentar datasets de ajedrez con variedad de estilos y niveles.
- Motores UCI que juegan como personas: integrado como motor UCI, permite a plataformas ofrecer oponentes con comportamiento mas humano que un motor clasico, con ajuste fino del Elo simulado.
- Investigacion en alineacion humano-IA: el modelado System-1/System-2 y los pesos DPO anti-motor sirven para estudiar como se desvia la conducta humana de la optima y como alinear agentes hacia comportamientos humanos.
- Deteccion de trampas y analisis anti-motor: la tasa de eleccion de Stockfish (19,08% en titulados online) y los pesos DPO permiten comparar la probabilidad de una jugada bajo un perfil humano frente a un motor, util en revisiones de fair play.
- Simulacion de esfuerzo cognitivo: la prediccion de esfuerzo por jugada permite estudiar en que momentos un jugador humano tiende a calcular mas, con aplicaciones en docencia y psicologia del ajedrez.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre conjuntos de evaluacion posteriores al corte (agosto-septiembre de 2025).

| Tarea / conjunto | Metrica | chessforge-35m | MAIA-3-79M (referencia del autor) |
|---|---|---|---|
| Human Move Prediction (Titled Online) | Move Accuracy (%) | 62,98 | 62,52 |
| Human Move Prediction (Titled Online) | Top-3 Move Accuracy (%) | 88,87 | No disponible |
| Human Move Prediction (Titled Online) | Move Perplexity | 2,894 | No disponible |
| Human Move Prediction (Titled Online) | WDL Value Accuracy (%) | 62,12 | No disponible |
| Human Move Prediction (FIDE Classical OTB) | Move Accuracy (%) | 58,50 | 55,80 |
| Human Move Prediction (FIDE Classical OTB) | Top-3 Move Accuracy (%) | 86,37 | No disponible |
| Human Move Prediction (FIDE Classical OTB) | Move Perplexity | 3,300 | No disponible |
| Human Move Prediction (FIDE Classical OTB) | WDL Value Accuracy (%) | 63,89 | 57,08 |

Datos adicionales declarados: con `--mask_titles` en OTB alcanza 58,86% de Move Accuracy y 65,57% de Value Accuracy. Los pesos DPO (dpo_c1p5) reducen la tasa de eleccion de Stockfish online al 18,10% con 69,84% de preferencia por pares humana, manteniendo 62,76% de Move Accuracy online y 58,03% en OTB. El modelado de esfuerzo alcanza un Pearson r de 0,6747 (MAE 0,0999, NLL posterior 2,0289, informacion mutua 0,0265 nats).

## Requisitos de hardware

- VRAM estimada para inferencia: con 35,24M parametros, en fp32 los pesos ocupan aproximadamente 141 MB; en bf16/fp16 unos 70 MB. El repositorio completo ocupa 0,7 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor reporta 3.235,6 posiciones por segundo en una TPU v6e-1. Para lotes grandes se recomienda una RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060 en adelante) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: al estar implementado en JAX / Flax NNX, el despliegue natural es mediante el codigo del repositorio chessforge; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de ajedrez). Se ofrece como motor UCI.
- Latencia y throughput: 3.235,6 posiciones por segundo en TPU v6e-1 segun el autor; no se proporcionan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Move Accuracy Titled Online | Move Accuracy FIDE OTB | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chessforge-35m | 35,24M | No disponible | 62,98% | 58,50% | Apache 2.0 | Hugging Face (flax) |
| MAIA-3-79M | 78,90M | No disponible | 62,52% | 55,80% | No disponible | No disponible en la informacion |
| chessforge-5m | 5M (aproximado) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (hermano compacto) |

El autor declara que chessforge-35m supera a MAIA-3-79M en las nueve metricas de Titled Online y en las de FIDE OTB, con 2,24 veces menos parametros y 8 veces menos ejemplos de entrenamiento. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de ajedrez: no procesa lenguaje natural ni tiene capacidades de vision, audio o tool calling; no debe evaluarse como un LLM.
- Resultados no verificados: las metricas del model-index estan marcadas como `verified: false` y proceden del propio autor; no han sido replicadas de forma independiente.
- Sesgos de datos: al imitar el comportamiento humano, reproduce los sesgos y errores sistematicos de los jugadores del dataset, incluidos sesgos por nivel, titulo y formato.
- Riesgo de alucinacion en sentido amplio: puede asignar alta probabilidad a jugadas plausibles pero incorrectas para un perfil dado; no garantiza optimalidad ni legalidad fuera de la representacion entrenada.
- Cobertura de Elo limitada al rango 800-2900; fuera de ese rango la calibracion puede degradarse.
- Diferencias entre dominios: el rendimiento cae en OTB (58,50%) frente a online (62,98%), y el uso de priors de titulo online requiere la opcion `--mask_titles` para OTB.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la idoneidad para fair play automatizado.
- Dependencia del ecosistema JAX / Flax NNX: el despliegue requiere el codigo del repositorio chessforge; no hay formatos GGUF ni integraciones estandar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chessforge/chessforge-35m
- Modelo hermano compacto: https://huggingface.co/chessforge/chessforge-5m
- Repositorio de codigo: https://github.com/soumik12345/chessforge
- Organizacion en Hugging Face: https://huggingface.co/chessforge
- Perfil del autor Rishiraj Acharya: https://profile.google.com/@rishirajacharya
- Web de eka.care (Soumik Rakshit): https://eka.care
