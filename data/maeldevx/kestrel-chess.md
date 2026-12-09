# maeldevx/kestrel-chess

## Resumen

Kestrel es un transformer ajedrecístico de 983.979 parámetros (1,977 MB en FP16) desarrollado por Emanuel Soares y Gemini Neon. Se entrena desde cero sobre representaciones crudas del tablero de 64 casillas, sin características de ajedrez hechas a mano, y resuelve el problema de la planificación amortizada en ajedrez mediante un bucle bidireccional con profundidad recurrente que permite escalado de cómputo en tiempo de inferencia (test-time scaling) sin búsqueda explícita sobre el árbol de jugadas.

La relevancia del modelo reside en su eficiencia extrema: con menos de 2 MB en disco supera en precisión a modelos mucho mayores como el AC-9M de Google DeepMind (18 MB) en el benchmark de 10.000 puzzles de DeepMind, con 9,1 veces menos parámetros y 9,4 veces menos FLOPs por jugada. Emplea una arquitectura de transformer recurrente en profundidad (R=2, R=3 o R=4 bucles sobre 10, 14 o 18 capas) que reutiliza pesos para simular planificación latente.

El modelo se publica con licencia MIT, pesos en safetensors FP16 y variantes adicionales (base, ablación V1 y teacher denso de 8,9M parámetros). Está pensado para investigación en ajedrez por ordenador, planificación amortizada y escalado de cómputo en inferencia, no como motor de ajedrez de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con bucle recurrente en profundidad (recurrent-depth), representación cruda de 64 casillas |
| Parametros totales | 983.979 (variante campeona); 926.731 (ablación V1); 8.899.379 (teacher denso) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de tablero de 64 casillas) |
| Tipos de cuantizacion | FP16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | No aplica (modelo específico de ajedrez, sin capacidades de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

Kestrel es un transformer bidireccional que procesa la posición como una secuencia de 64 casillas sin ingeniería de características. La innovación principal es el bucle recurrente en profundidad: el modelo aplica repetidamente un bloque de capas (R=2 con 10 capas, R=3 con 14 capas o R=4 con 18 capas) reutilizando los mismos pesos, lo que permite aumentar el cómputo efectivo en inferencia sin incrementar el número de parámetros. Esta recurrencia implementa una forma de planificación amortizada latente: el modelo "piensa" iterando sobre representaciones internas en lugar de explorar el árbol de jugadas.

El entrenamiento se realizó desde cero excluyendo explícitamente las 56.488 claves FEN correspondientes a los 10.000 puzzles de test de DeepMind, tanto para el modelo Teacher como para el Student, garantizando ausencia de fuga de datos de evaluación. Se distinguen dos fases: un modelo Teacher denso de 12 capas y 8,9M parámetros (82,61% en 1 forward) que destila conocimiento en el Student recurrente, y una fase de cooldown que produce los pesos campeones. El modelo admite dos modos de inferencia: 0-ply (un único forward por jugada) y 1-ply con búsqueda superficial sobre los Top-5 o Top-8 movimientos candidatos (PureVal o Hybrid con beta=4.5).

## Capacidades

- Evaluación de posiciones de ajedrez y selección de jugada a partir de la representación cruda del tablero.
- Predicción de probabilidad de victoria (win probability) junto con la jugada seleccionada.
- Modo 0-ply: selección de jugada en un único forward pass (207-372 MFLOPs según configuración R).
- Modo 1-ply: búsqueda superficial sobre Top-5 (PureVal) o Top-8 (Hybrid) candidatos, con 6-9 forwards por jugada.
- Escalado de cómputo en tiempo de inferencia mediante el número de bucles R (R=2, R=3, R=4).
- Planificación amortizada latente sin búsqueda explícita sobre el árbol completo de jugadas.
- No dispone de capacidades de lenguaje natural, tool calling, agentes, visión ni audio.

## Casos de uso

- Investigación en planificación amortizada: Kestrel sirve como banco de pruebas para estudiar cómo la recurrencia en profundidad sustituye a la búsqueda explícita en dominios de decisión secuencial, gracias a su tamaño mínimo y a la reproducibilidad de sus ablaciones publicadas.
- Evaluación comparativa de eficiencia de arquitecturas: con menos de 2 MB permite comparar frentes de Pareto (precisión frente a FLOPs) contra modelos como AC-9M o pawn en hardware modesto, sin necesidad de clústeres.
- Análisis de escalado en tiempo de inferencia: el modo 1-ply con Top-5/Top-8 y distintos valores de R permite estudiar empíricamente el compromiso entre número de forwards y precisión (de 77,95% a 87,05% en el benchmark de 10k).
- Benchmarking de motores de ajedrez ligeros: puede enfrentarse a Stockfish 16 en niveles 1600-2200 para caracterizar el rendimiento de motores neuronales de tamaño reducido en partidas completas.
- Educación e investigación en IA para ajedrez: su API mínima (select_move con board y loops) facilita su integración en cuadernos y cursos sobre transformers aplicados a juegos.
- Desarrollo de sistemas embebidos o de borde: con 1,977 MB en FP16 cabe en memoria de dispositivos con recursos muy limitados, permitiendo experimentos de inferencia en entornos sin GPU dedicada.
- Estudio de destilación Teacher-Student: la variante teacher de 8,9M parámetros y las ablaciones V1 permiten analizar la transferencia de conocimiento entre modelos densos y recurrentes.

## Benchmarks y rendimiento

Resultados publicados en la model card (DeepMind 10k, conjunto limpio de 9.360 y subconjuntos por Elo):

| Regimen | Forwards / jugada | FLOPs / jugada | DeepMind 10k (PT / JAX) | Clean 9.360 | 2000-2399 | 2400-2799 |
|---|---:|---:|---:|---:|---:|---:|
| 0-ply 1-forward (R=2, 10L) | 1 | 207,31 M | 75,14% / 75,10% | 76,24% | 38,41% | 14,41% |
| 0-ply 1-forward (R=3, 14L) | 1 | 289,44 M | 77,64% / 77,66% | 78,64% | 44,17% | 19,00% |
| 0-ply 1-forward (R=4, 18L) | 1 | 371,58 M | 77,95% / 78,10% | 79,01% | 44,46% | 18,58% |
| 1-ply Top-5 PureVal (R=4) | 6 | 2,229 G | 86,26% / 86,28% | 87,20% | 63,05% | 30,27% |
| 1-ply Top-8 Hybrid (beta=4,5, R=4) | 9 | 3,344 G | 87,05% / 87,10% | 87,95% | 63,85% | 30,48% |

Comparativas adicionales reportadas:
- 0-ply frente a d3xvn/pawn (942K, 74,61%): +3,34 pp en 10k puzzles (McNemar z = 9,381, p = 6,52e-21) y 69W-99D-32L (59,25%, +65,0 ± 34,3 Elo trinomial) en 200 partidas con colores intercambiados.
- 0-ply frente a Stockfish 16 (niveles 1600/1900/2200, 90 partidas): 71,7% bruto / 66,1% conservador ajustado por repetición (90,0% a 1600, 78,3% a 1900).
- 1-ply frente a Google DeepMind AC-9M (85,5%, 18 MB, ~30 forwards, 31,36 GFLOPs): +1,55 a +1,60 pp con 9,1 veces menos parámetros y 9,4 veces menos FLOPs.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para los pesos (1,977 MB en disco); el consumo real depende del framework y del tamaño de lote, pero es despreciable en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 4090, A100, H100 y también en GPUs de gama baja o integradas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en CPU para inferencia 0-ply.
- Opciones de despliegue: paquete Python `kestrel` (instalable desde el repositorio de GitHub) con soporte para PyTorch y JAX; pesos en safetensors cargables con `KestrelModel.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican mediciones de latencia ni throughput; los FLOPs por jugada (207-372 M en 0-ply, 2,2-3,3 G en 1-ply) permiten estimar que la inferencia es del orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Contexto / entrada | Rendimiento (DeepMind 10k) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Kestrel (0-ply, R=4) | 983.979 | 1,977 MB | Tablero 64 casillas | 77,95% / 78,10% | MIT | Hugging Face + GitHub |
| Kestrel (1-ply Top-8 Hybrid) | 983.979 | 1,977 MB | Tablero 64 casillas | 87,05% / 87,10% | MIT | Hugging Face + GitHub |
| d3xvn/pawn | 942.000 | no disponible | Tablero | 74,61% | no disponible | Hugging Face |
| Google DeepMind AC-9M | ~9.000.000 | 18 MB | Tablero | 85,5% | no disponible | no disponible |

Kestrel supera a pawn en 3,34 pp con un único forward y a AC-9M en 1,55-1,60 pp en modo 1-ply, con 9,1 veces menos parámetros y 9,4 veces menos FLOPs.

## Limitaciones y advertencias

- Modelo específico de ajedrez: no procesa lenguaje natural ni admite otras tareas; no es un modelo de propósito general.
- Sin datos de sesgo documentados: la model card no analiza sesgos, aunque al entrenarse sobre posiciones de ajedrez el riesgo de sesgo social es nulo y el sesgo relevante sería hacia estilos de juego concretos.
- Riesgo de alucinación en el sentido de jugadas legales: el modelo selecciona jugadas sobre representaciones crudas, por lo que la legalidad debe validarse externamente; la API devuelve la jugada pero no se documenta un mecanismo interno de enmascaramiento de jugadas ilegales.
- Rendimiento limitado en posiciones de alto Elo: en el subconjunto 2400-2799 la precisión cae al 18,58-30,48%, muy inferior a la de motores clásicos.
- Sin soporte multilingüe ni de instrucciones: no acepta prompts en lenguaje natural.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se distribuye como preprint de investigación sin garantías de soporte ni mantenimiento.
- Fecha de creación futura (2026-12-09) y cero descargas/likes: el modelo es muy reciente y no ha sido validado por la comunidad; conviene tratar sus resultados como no replicados de forma independiente.
- Dependencia del paquete `kestrel` externo: la carga de pesos requiere instalar código desde GitHub, lo que introduce un riesgo de cadena de suministro a evaluar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/maeldevx/kestrel-chess
- Código y paper: https://github.com/maelrx/kestrel-chess
- Modelo comparable pawn: https://huggingface.co/d3xvn/pawn
- Paper de referencia DeepMind AC-9M: no disponible en la información proporcionada
