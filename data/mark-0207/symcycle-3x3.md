# mark-0207/symcycle-3x3

## Resumen

SymCycle-3x3 es una red neuronal equivariante bajo el grupo diédrico D4 diseñada específicamente para el juego del tres en raya (3×3 Tic-Tac-Toe). Desarrollada por el usuario mark-0207 y publicada en Hugging Face, resuelve el problema de aprender una política de juego óptima sin supervisión: se entrena exclusivamente mediante self-play con PPO, sin etiquetas de Minimax, sin libro de aperturas y sin heurísticas de bifurcaciones.

El modelo destaca por su eficiencia extrema: 1.046 parámetros entrenables (4,09 KB en disco; 1.009 en inferencia). Pese a su tamaño, la auditoría exhaustiva contra un Minimax exacto muestra un resultado de 100% de tablas (0 victorias, 0 derrotas) en ambos bandos, lo que lo convierte en un jugador imbatible. El hallazgo técnico central es que el bucle de resonancia de líneas con pesos compartidos (Line-Resonance Loop) necesita exactamente K=3 iteraciones para propagar las amenazas de línea; con K=1 y K=2 se registran derrotas del 66,67% y del 22,69%, respectivamente.

Su relevancia actual es didáctica y de investigación: es un ejemplo reproducible, entrenable en CPU en minutos, de cómo la simetría incorporada en la arquitectura (equivarianza exacta, error máximo de 2,38e-06) permite resolver un juego con un número de parámetros tres órdenes de magnitud inferior al de redes genéricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal equivariante D4 con Line-Resonance Loop de pesos compartidos (K iteraciones) |
| Parametros totales | 1.046 entrenables; 1.009 en inferencia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija: observación 9×3 del tablero) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`checkpoints/best.pt`) |

## Arquitectura y entrenamiento

La red procesa una observación de 9×3 (una fila por casilla del tablero de 3×3) mediante una proyección de entrada más un embedding de órbita. A continuación aplica el Line-Resonance Loop, un bloque de pesos compartidos repetido K veces que combina relaciones fila/columna (A_rc), relaciones diagonales (A_diag) y una media global, con mensaje con puerta (gated message) y LayerNorm. La salida es una cabeza de política por casilla; la cabeza de valor usa un readout invariante D4 con pooling por órbitas (centro, borde, esquina). Todas las relaciones son equivariantes D4 por construcción, de modo que los logits de política permutan exactamente con el tablero y el valor es invariante a la simetría.

El entrenamiento se realizó con PPO en self-play contra un pool formado por el propio modelo, snapshots congelados y un oponente aleatorio con probabilidad decreciente (del 25% al 5%). Minimax se emplea únicamente para la evaluación y para guardar el mejor checkpoint (actualización 60), nunca como etiqueta de entrenamiento. La ablación de K demuestra que el bucle necesita las 3 iteraciones para propagar amenazas de línea.

## Capacidades

- Juego del tres en raya (3×3) en ambos bandos (X y O) con política óptima verificada: 0 derrotas en 4 ramas como X y en 111 ramas como O.
- Equivarianza exacta D4: los logits permutan con el tablero (error máximo de 2,38e-06 sobre las 8 simetrías) y el valor es invariante.
- Política y valor en una única red de 1.046 parámetros, con inferencia pura en PyTorch.
- Exportación a arena jugable en navegador con la red implementada en JavaScript puro (`arena/symcycle_arena.html`), sin servidor ni dependencias.
- No dispone de tool calling, agentes, razonamiento multi-paso general, visión, audio ni capacidades multilingües más allá de la documentación en inglés.

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproduce un pipeline completo de self-play PPO con auditoría contra Minimax exacto, útil como banco de pruebas para estudiar estabilidad del entrenamiento y colapso de políticas.
- Estudio de equivarianza: sirve para medir cómo la incorporación de simetría D4 reduce el número de parámetros necesarios para resolver la tarea, comparando el error de equivarianza (2,38e-06) frente a redes no equivariantes.
- Docencia en deep learning: con 1.046 parámetros y entrenamiento en CPU en minutos, es un ejemplo didáctico completo de arquitectura, loss y evaluación.
- Análisis de ablaciones de profundidad: la curva de K=1, 2 y 3 permite estudiar cómo se propaga la información de amenazas en un grafo de pesos compartidos.
- Demostración interactiva en navegador: la arena HTML autónoma permite mostrar un agente imbatible en cualquier navegador sin instalación, útil para charlas y talleres.
- Generación de componentes ligeros para entornos de juego: la red se puede integrar como oponente de referencia en entornos vectorizados de NumPy/Tic-Tac-Toe.

## Benchmarks y rendimiento

Auditoría exhaustiva contra Minimax exacto (datos de la model card):

| Loops K | Victoria | Tablas | Derrota | Imbatible |
|---:|---:|---:|---:|:---:|
| 1 | 0,00% | 33,33% | 66,67% | No |
| 2 | 0,00% | 77,31% | 22,69% | No |
| 3 | 0,00% | 100,00% | 0,00% | Sí |

- Derrotas: 0/4 ramas como X y 0/111 ramas como O.
- Error de equivarianza D4 (máximo sobre las 8 simetrías): 2,38e-06.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB; el modelo tiene 1.046 parámetros y ocupa 4,09 KB en disco.
- GPU recomendadas: ninguna en particular; el entrenamiento completo se ejecuta en CPU en minutos.
- Cabida en GPU de consumo: sí, en cualquier GPU (y también en CPU sin aceleración).
- Opciones de despliegue: script de inferencia PyTorch (`play_local.py`), entrenador PPO (`train_symcycle.py`) y arena HTML independiente en navegador (`arena/symcycle_arena.html`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la búsqueda. A modo de referencia de categoría, se compara con AlphaZero/azul de tableros pequeños basados en CNN sin equivarianza, pero no hay datos públicos en la información proporcionada para rellenar números.

| Modelo | Parámetros | Simetría | Contexto / tablero | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SymCycle-3x3 | 1.046 | D4 equivariante exacta | Tablero 3×3 | MIT | Hugging Face |
| Alternativas de la misma tarea | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio restringido: solo está entrenado y validado para el tres en raya 3×3; no generaliza a tableros mayores ni a otros juegos.
- La evaluación de equilibrio perfecto depende de Minimax exacto como juez; no hay métricas fuera de ese marco.
- El error de equivarianza es casi cero pero no nulo (2,38e-06), por lo que la simetría exacta es numérica, no formal.
- La licencia MIT permite uso comercial y modificación, con atribución y aviso de licencia; no presenta restricciones de uso adicionales documentadas.
- No hay soporte multilingüe ni de herramientas/agentes; la documentación está en inglés.
- No se documentan sesgos de datos (el entrenamiento es self-play sobre un juego combinatorio cerrado), pero tampoco se ofrece análisis de robustez frente a estados fuera de distribución.
- El checkpoint referido es el de la actualización 60; la model card no documenta variabilidad entre semillas ni intervalos de confianza sobre la auditoría.

## Enlaces

- Hugging Face: https://huggingface.co/mark-0207/symcycle-3x3
- Archivos del repositorio: `checkpoints/best.pt`, `symcycle_model.py`, `ttt_env.py`, `train_symcycle.py`, `play_local.py`, `arena/symcycle_arena.html`, `arena/arena_template.html` (disponibles en el repositorio de Hugging Face)
- No se han encontrado papers, blogs o demos externos en la búsqueda web proporcionada.
