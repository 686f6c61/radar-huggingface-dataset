# kaupane/Pondera-Base

## Resumen

Pondera-Base es un modelo autoregresivo de 99.829.544 parámetros (~100 M) especializado en ajedrez, desarrollado por el autor kaupane como hito de preentrenamiento supervisado del proyecto Pondera (previo a la fase de aprendizaje por refuerzo). Su propuesta central es internalizar la búsqueda en árbol y la planificación dentro de un único flujo de tokens y estado oculto, de modo que el modelo explora líneas, evalúa posiciones y se autocorrige sin recurrir a un motor de búsqueda externo en inferencia.

El modelo emplea Kimi Delta Attention con cabezas cronológicas y cabezas que rebobinan estado ante los tokens `BACK` y `RESET`, una programación de 16 bloques únicos ejecutados como 32 bloques efectivos (4 de prelude, 8 intermedios repetidos 3 veces con mensajes entre pasadas y 4 de coda) y un vocabulario de 8.192 tokens construido sobre átomos de ajedrez y de traza sin pérdida. Se entrenó sobre 24.592.904 documentos (48,2B tokens empaquetados, 1 época) del dataset propio `kaupane/chess-reasoning`.

Su relevancia actual es doble: por un lado demuestra que un modelo de 100 M puede recuperar fuerza de juego con escalado en tiempo de inferencia (de ~1515 Elo sin pensar a ~1640-1680 Elo con traza de razonamiento) y con auto-verificación interna fiel al 97,51% en movimientos legales; por otro, se publica bajo Apache-2.0 con pesos abiertos, demo interactiva y un motor UCI listo para usar, lo que permite reproducir y auditar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con Kimi Delta Attention; 16 bloques unicos ejecutados como 32 efectivos (4 prelude + 8 intermedios repetidos 3x + 4 coda) |
| Parametros totales | 99.829.544 (~100 M) |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | No disponible en la documentacion; el presupuesto de razonamiento es configurable (`reasoning_tokens` entre 256 y 2048) |
| Tipos de cuantizacion | No disponibles; los pesos publicados son FP32 (`model.safetensors`, 381 MiB) y se ejecuta en autocast BF16 en GPU/NPU |
| Idiomas soportados | No disponibles (dominio especifico de ajedrez y traza de razonamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

Pondera-Base es un transformer de anchura `hidden_size = 768` y `intermediate_size = 1280` con activación SiTU-GLU. La profundidad no es fija: 16 bloques únicos se ejecutan como 32 bloques efectivos con un esquema de 4 bloques de prelude, 8 bloques intermedios repetidos tres veces con mensajes entre pasadas (gated cross-pass messages) y 4 bloques de coda. La atención combina Kimi Delta Attention con 9 cabezas cronológicas y 3 cabezas que siguen la pila y rebobinan estado cuando el modelo emite `BACK` o `RESET`, más atención softmax con grouped-query (12 cabezas Q / 3 KV) con lecturas de navegación por la ruta del ajedrez. Incorpora Block Attention Residuals y una cabeza de movimientos factorizada.

El entrenamiento se realizó en una sola época sobre 24.592.904 documentos presentados del dataset `kaupane/chess-reasoning` (48,2B tokens empaquetados, 48.517 actualizaciones), con una NLL de validación de 0,5370 sobre 2.000 documentos retenidos (3.792.419 tokens etiquetados). El vocabulario de 8.192 tokens se compone de 3.006 átomos base sin pérdida para ajedrez y traza más 5.186 fusiones aprendidas. No se documenta en la información disponible el uso de RLHF, DPO ni aprendizaje por refuerzo: el propio autor lo describe como hito de preentrenamiento supervisado anterior a la fase de RL. La innovación técnica destacable es precisamente la fidelidad de la búsqueda interna: de 50.353 movimientos buscados internamente, el 97,51% son legales, y el 98,06% de las comprobaciones `BOARD` (5.915) son exactas.

## Capacidades

- Generación de movimientos de ajedrez en notación legal con decisión en la raíz enmascarada por legalidad (`legal_decision=True`).
- Búsqueda en árbol y planificación internalizadas en el flujo de tokens, sin motor de búsqueda externo.
- Modo de razonamiento con traza explícita (etiquetas think y tokens de presupuesto `reasoning_tokens`), que mejora la calidad de la decisión frente al modo zero-think.
- Autoverificación y autocorrección: explora líneas, emite `RESET` para volver a la raíz, reevalúa su candidato zero-think y fija `FINAL`.
- Reconstrucción mental del tablero mediante comprobaciones `BOARD` con una tasa de exactitud del 98,06%.
- Emisión de valoración de la posición (por ejemplo `+0.997`, `-0.978`) y de línea principal (PV).
- Soporte de envoltorio UCI para funcionar como motor de ajedrez junto a Stockfish u otras interfaces.
- Streaming token a token de la traza (`predictor.stream`) para visualizar el árbol de búsqueda en vivo.
- Tool calling y function calling: no disponibles.
- Capacidades de agentes, visión, audio o multilingüismo general: no disponibles (modelo de dominio cerrado).

## Casos de uso

- Análisis táctico de posiciones: con `reasoning_tokens` en el rango 256-2048, el modelo explora líneas de hasta seis plies y devuelve PV y valoración; resulta adecuado porque su pérdida de centipeones en la raíz cae un 33% con razonamiento (de 82,4 a 55,1 cp loss) frente al modo zero-think.
- Motor de ajedrez embebido sin dependencias pesadas: al no necesitar buscador externo, se despliega como motor UCI (`pondera.inference.vanilla_uci`) con 381 MiB de pesos FP32, con una fuerza estimada de ~1515 Elo en modo rápido y ~1640-1680 Elo con traza.
- Investigación en búsqueda interna y fidelidad de la cadena de razonamiento: el modelo expone tokens de control (`BACK`, `RESET`, `BOARD`, `FINAL`) y métricas de fidelidad (97,51% de movimientos internos legales), lo que permite estudiar si el razonamiento declarado se corresponde con el cómputo.
- Entrenamiento de piezas y fines de partida: la pérdida de puntuación esperada en finales con 12 piezas o menos baja un 67% con razonamiento (de 0,131 a 0,044), por lo que es un banco de pruebas útil para posiciones finales densas en cálculo.
- Composición de ejercicios y puzzles: con una puntuación de 1831 Elo con razonamiento en puzzles de Lichess estratificados (25,0% acierto en los de 2200+), puede usarse para generar soluciones explicadas y variantes de entrenamiento.
- Evaluación y benchmarking reproducibles: el proyecto publica emparejamientos contra Stockfish 17.1 (a 1500 y 1700 Elo, y a profundidades fijas d1/d4/d8), lo que permite montar comparativas reproducibles con presupuesto de tokens controlado.
- Generación de partidas variadas para autorreesolucionado: con muestreo moderado (temperature 0.4-0.6, top_p 0.95) mantiene el 100% de legalidad en la decisión de raíz, útil para generar corpus de partidas etiquetadas con trazas.
- Demostración y enseñanza de razonamiento en vivo: la demo interactiva del Space y el streaming token a token permiten mostrar a estudiantes cómo un modelo evalúa, descarta y elige una jugada.

## Benchmarks y rendimiento

| Metrica | Zero-think (0 tok) | Con razonamiento |
|---|---:|---:|
| Elo UCI frente a Stockfish 17.1 (partidas emparejadas) | ~1515 Elo (+3,5 vs SF-1500, 300 partidas) | ~1640-1680 Elo (+124,5 cara a cara a 512 tok; -21,7 vs SF-1700 a 256 tok) |
| Frente a Stockfish 17.1 a profundidad fija (d1 / d4 / d8, 100 partidas cada una) | -92,5 / -214,9 / -603,9 Elo | +113 a +179 Elo más fuerte que ChessFormer-SL histórico incluso a 0 tok |
| Puzzles de Lichess retenidos (96 estratificados) | 1691 Elo (12,5% en los de 2200+) | 1831 Elo (+140 Elo) (25,0% en los de 2200+) |
| Puzzles de Lichess retenidos, 512 zero-think | 1650,4 Elo (99,77% de legalidad bruta, 63,3% primer movimiento) | No disponible |
| Calidad de raíz retenida (96 raíces, SF 17.1 10k nodos/jugada) | 82,4 cp loss; 15,7% de errores graves (>=200 cp) | 55,1 cp loss (-33%); 8,3% de errores graves (4096 tok) |
| Pérdida de puntuación esperada en finales (<=12 piezas) | 0,131 | 0,044 (-67%) |
| Fidelidad de búsqueda interna (50.353 movimientos buscados) | No disponible | 97,51% de movimientos internos legales; 98,06% de comprobaciones `BOARD` exactas (5.915 comprobaciones) |
| Tasa de aprobación estricta de `replay()` de extremo a extremo (4096 tok) | No disponible | 83,3% (89,6% excluyendo cortes de presupuesto a mitad de `BOARD`) |

No se han publicado resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible: el modelo es de dominio cerrado y sus métricas son específicas de ajedrez.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 381 MiB en FP32; en autocast BF16 el peso neto ronda los 190-200 MiB, y sumando KV cache y buffers de la traza, un presupuesto de 0,5-1 GB es razonable para 512-2048 tokens de razonamiento.
- GPU recomendadas: el autor valida ejecución en CPU y CUDA; para un modelo de 100 M cualquier GPU con CUDA sirve. Una RTX 4090 (24 GB), una A100 (40/80 GB) o una H100 (80 GB) dejarían el modelo fuertemente limitado por latencia y no por memoria; configuraciones multi-GPU no tienen sentido en este tamaño.
- Cabe sobradamente en cualquier GPU de consumo: GTX 1650 (4 GB), RTX 3060 (12 GB), RTX 4090 (24 GB), además de Apple Silicon vía MPS y CPU pura.
- Opciones de despliegue: el repositorio `Mtrya/pondera` (Python 3.13+, Rust para la extensión de ajedrez) incluye `Predictor.from_pretrained`, generación en streaming y un servidor UCI (`pondera.inference.vanilla_uci`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible; el peso publicado es safetensors en FP32, no GGUF.
- Latencia y throughput: no se han publicado cifras de latencia ni tokens por segundo en la información disponible. El coste principal escala con `reasoning_tokens` (256-2048 recomendado; 4096 usado en las pruebas de calidad de raíz y de `replay()`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / presupuesto | Fuerza declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pondera-Base | 99,8 M | No disponible; `reasoning_tokens` 256-2048 | ~1515 Elo sin pensar; ~1640-1680 Elo con traza; 1831 Elo en puzzles retenidos | Apache-2.0 | Pesos en HF, demo en Space, código en GitHub |
| Stockfish 17.1 (referencia de motor) | No disponible | Búsqueda por nodos/profundidad | Referencia: se ha comparado contra SF-1500 y SF-1700 | GPL-3.0 | Motor clásico, distribución estándar |
| ChessFormer-SL (hito histórico citado por el autor) | No disponible | No disponible | Entre +113 y +179 Elo por debajo de Pondera-Base incluso a 0 tok | No disponible | No disponible |

La documentación solo compara Pondera-Base con Stockfish 17.1 (con y sin ajuste de Elo) y con el hito histórico ChessFormer-SL; no se dispone de comparativas directas con otros modelos de ajedrez neuronal en la información proporcionada.

## Limitaciones y advertencias

- Es un hito de preentrenamiento supervisado, no un modelo con ajuste por refuerzo: el autor lo describe explícitamente como etapa previa a la fase de RL del proyecto.
- Saturación en tiempo de prueba: según la model card, aproximadamente el 90% de la ganancia en Elo de puzzles llega con el presupuesto inicial de tokens, por lo que subir mucho `reasoning_tokens` aporta rendimiento marginal.
- La calidad de `replay()` de extremo a extremo cae al 83,3% a 4096 tokens, y buena parte del fallo restante (hasta el 89,6% de los casos válidos) proviene de cortes de presupuesto a mitad de una comprobación `BOARD`, es decir, errores de formato por truncamiento más que de contenido.
- Riesgo de ilegalidad: aunque la decisión de raíz con enmascaramiento de legalidad alcanza alta tasa de movimientos legales (99,77% bruto reportado; 100% con muestreo moderado según el autor), las trazas internas tienen un 2,49% de movimientos ilegales, lo que puede propagarse en usos didácticos o de análisis automático.
- Sesgos y cobertura: el entrenamiento procede de un único dataset doméstico (`kaupane/chess-reasoning`) de 48,2B tokens; no hay información sobre la composición por niveles de Elo, aperturas ni orígenes, lo que introduce sesgos de distribución desconocidos.
- Idiomas: el modelo no está concebido para lenguaje natural general; su vocabulario de 8.192 tokens es de átomos de ajedrez y traza. No es un modelo de chat ni multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor advierte en su hardware recomendado (Python 3.13+, Rust) y el proyecto depende de una extensión propia; conviene revisar la licencia de dichos componentes y del dataset asociado antes de un despliegue comercial.
- Reproducibilidad: el repositorio de Hugging Face registra 0 descargas y 0 «likes» en el momento de la consulta, y la model card no publica cifras de latencia ni de throughput ni la longitud máxima de contexto, lo que dificulta dimensionar un despliegue en producción.
- El modelo no implementa tool calling, agentes, visión ni audio, por lo que no debe emplearse en pipelines de razonamiento general.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kaupane/Pondera-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/kaupane/chess-reasoning
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/kaupane/Pondera
- Repositorio GitHub del proyecto: https://github.com/Mtrya/pondera
- Informe de evaluación de Pondera-Base: https://github.com/Mtrya/pondera/blob/main/results/pondera_base.md
- Gráfica de escalado en tiempo de prueba: `pondera_base_scaling.svg` (incluida en el repositorio del modelo)
- Gráfica de fuerza de juego y desglose por fase: `pondera_base_strength.svg` (incluida en el repositorio del modelo)
