# dromix/shashki

## Resumen

`dromix/shashki` es una colección de seis redes neuronales de evaluación entrenadas por autoaprendizaje para una implementación en Rust del juego de damas rusas (шашки, tablero de 8×8 con damas voladoras). El autor, identificado en Hugging Face como `dromix`, publica los seis campeones sucesivos que la propia implementación del motor fue validando frente al anterior mediante duelos de título automatizados. Las redes se entrenaron y evaluaron sobre máquinas gratuitas de Kaggle, sin infraestructura dedicada.

El componente modelo no es un transformador ni un modelo de lenguaje: es una red de evaluación específica de tablero (tipo NNUE, con actualización incremental de la primera capa) que puntúa una posición de damas rusas a partir de la disposición de las piezas. La versión más reciente (`champion6.bin`) amplía las dos arquitecturas anteriores a 512 de ancho oculto con cuatro capas pequeñas adicionales y se acompaña de una segunda red, `champion6-endings.bin`, especializada en finales. Los archivos son binarios de parámetros enteros que el motor carga directamente, no checkpoints exportables a frameworks de aprendizaje profundo.

La relevancia práctica es acotada pero específica: se trata de ficheros de pesos con licencia MIT, ligeros (el repositorio se aproxima a los 0,0 GB de tamaño total declarado), publicados con pruebas de Elo y scripts reproducibles, y orientados exclusivamente a la comunidad de análisis de damas rusas y a experimentos de refuerzo con búsqueda alfa-beta. No sirve para generación de texto, visión, código ni ninguna tarea de IA general: cualquier evaluación debe enmarcarse en el juego de damas rusas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de evaluación NNUE (red de rank, entrada por pares pieza-casilla con dos vistas de tablero, actualización incremental de la primera capa); formatos SHNN0001 y SHNN0002 |
| Parámetros totales | No disponible; anchos ocultos documentados: 128 (`champion1`), 256 (`champion2`–`champion4`), 256 + 4 capas pequeñas (`champion5`), 512 + 4 capas pequeñas (`champion6` y `champion6-endings`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (evaluación de posiciones de tablero); 128 entradas × 2 vistas en SHNN0001 |
| Tipos de cuantización | No disponible como cuantización general; pesos en enteros nativos (aritmética entera completa) |
| Idiomas soportados | No disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | Binario propio SHNN0001 / SHNN0002 (`champion1.bin` … `champion6.bin`, `champion6-endings.bin`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura se describe en la model card como sigue: SHNN0001 recibe 128 entradas por dos vistas (256 acumuladores × 2 vistas), aplica un activado recortado (*clipped square*) y produce 1 de 6 salidas según el número de piezas. Cada entrada es un par tipo de pieza-casilla (peones propios, damas propias, peones rivales, damas rivales sobre 32 casillas). La segunda vista es la misma red con el tablero invertido, técnica estándar en NNUE. Los pesos de la primera capa se actualizan de forma incremental según la referencia NNUE citada. SHNN0002 mantiene ese esquema y añade 32 unidades, una pila de cuatro capas pequeñas y pesos que dependen además de cuál de las siete casillas centrales ocupa el adversario. Todo el cómputo es aritmética entera; los diseños de bytes los generan `harness.py` y `designs.py`, y los lee `nnue.rs`.

El entrenamiento es autoaprendizaje a partir del campeón anterior: auto-juego a 5.000 nodos de búsqueda por jugada, con tablas de finales de hasta seis piezas. La diana combina un 40 % del resultado de la partida y un 60 % de la puntuación de la búsqueda, expresada como expectativa de resultado. Los campeones 4 y 5 incorporan además posiciones internas del árbol de búsqueda, lo que supone la mitad de la pérdida; el autor lo relaciona con Veness et al. (NIPS 2009) sobre *bootstrapping* desde la búsqueda. El campeón 5 se entrenó durante 110.000 pasos de 16.384 posiciones, 6 épocas, en una GPU de Kaggle, eligiendo el mejor de cuatro semillas. El campeón 6 duplica el ancho, mantiene posiciones y pasos, y se afina después en finales y en la duración de finales perdidas, con 500.000 posiciones por jugada y sin tablas.

Los datos de selección citados en la model card incluyen: `champion1`, +121,1 ± 16,7 Elo sobre la evaluación escrita a mano; `champion2`, +13,3 ± 9,3; `champion3`, +11,0 ± 7,9; `champion4`, +6,8 ± 4,3; `champion5`, +8,1 ± 5,5; `champion6`, +5,2 ± 1,3 sobre `champion5`. El propio autor advierte que los duelos de título favorecen al ganador y recomienda los re-emparejamientos neutrales: +118,8 ± 6,4 (campeón 2 frente a evaluación manual), +16,1 ± 3,4 (3 frente a 1), +11,1 ± 3,1 (4 frente a 2), +23,9 ± 3,9 (5 frente a 3) y -1,0 ± 2,5 (6 frente a 5). Frente a la evaluación manual, con 1.000 partidas por campeón en Kaggle, el autor reporta +117 ± 13, +128 ± 13, +119 ± 13, +132 ± 13, +153 ± 14 y +152 ± 14 Elo.

## Capacidades

- Evaluación de posiciones de damas rusas (8×8 con damas voladoras) mediante puntuación entera tipo NNUE.
- Integración directa como red de evaluación (`EvalFile`) en un motor de búsqueda alfa-beta en Rust; no genera texto ni jugadas por sí misma.
- Actualización incremental de la primera capa, pensada para búsqueda con miles de nodos por segundo.
- Variante SHNN0002 con dependencia de casillas centrales ocupadas por el rival y una pila de cuatro capas pequeñas.
- Red complementaria de finales (`champion6-endings.bin`) para el bando débil en finales, con 73,9 millones de tableros resueltos mencionados como datos de aprendizaje.
- Parámetros de ajuste de finales y ritmo en el motor: `EndFile`, `EndCap` (valor documentado 110), `EndWeaker`, `Endgame`, `pace`, `soft_pieces`. Los motores anteriores al 24 de diciembre de 2026 ignoran la segunda red y estos parámetros.
- Capacidades multimodales, tool calling, agentes, visión o audio: no disponibles (no aplicables).

## Casos de uso

- Análisis de finales de damas rusas: usar `champion6.bin` junto a `champion6-endings.bin` en un motor compatible para revisar posiciones con pocas piezas, aprovechando la red dedicada al bando débil.
- Estudio de partidas y errores: replantear posiciones concretas con el dialecto UCI del motor (`setoption name EvalFile`, `position fen`, `go movetime`) para identificar qué evaluación asigna el modelo.
- Experimentación en entrenamiento por autoaprendizaje: reproducir la receta del autor (auto-juego a 5.000 nodos, diana 40 % resultado / 60 % búsqueda) partiendo de los seis campeones publicados y comparando Elo con las mismas condiciones de medida.
- Laboratorio educativo de NNUE: estudiar cómo se codifican pares pieza-casilla, vista invertida y actualización incremental en un dominio distinto al ajedrez.
- Validación de ingenios de motor: utilizar los campeones como referencia reproducible en pruebas de regresión de búsqueda, reglas y cambios de formato binario (SHNN0001 frente a SHNN0002).
- Ensayos en GPU de consumo: entrenar variantes de menor ancho o afinar finales con presupuestos reducidos, siguiendo el guion de Kaggle del autor.
- Evaluación de damas en interfaz web: emplear el motor con los pesos cargados en un tablero de navegador para partidas contra el campeón 6, como propone el enlace de demostración.

## Benchmarks y rendimiento

| Comparación | Diferencia Elo (partidas) |
|---|---|
| `champion1` frente a evaluación manual | +121,1 ± 16,7 (duelo de título); +117 ± 13 (1.000 partidas) |
| `champion2` frente a evaluación manual | +118,8 ± 6,4 (re-emparejamiento); +128 ± 13 (1.000 partidas) |
| `champion3` frente a `champion1` | +16,1 ± 3,4 (re-emparejamiento); +119 ± 13 frente a manual |
| `champion4` frente a `champion2` | +11,1 ± 3,1 (re-emparejamiento); +132 ± 13 frente a manual |
| `champion5` frente a `champion3` | +23,9 ± 3,9 (re-emparejamiento); +153 ± 14 frente a manual |
| `champion6` frente a `champion5` | -1,0 ± 2,5 (re-emparejamiento); +152 ± 14 frente a manual; +5,2 ± 1,3 en duelo de título |
| Calidad en finales perdidas sin tablas | 1,1 semijugadas de pérdida para `champion6` frente a 6,2 del campeón anterior (120 partidas cada uno) |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u equivalentes) en la información disponible: el modelo no es un modelo de lenguaje y las métricas publicadas son exclusivamente Elo y calidad de juego en damas rusas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica; el tamaño del repositorio se declara como 0,0 GB y los ficheros son binarios enteros con anchos ocultos de 128 a 512 y cuatro capas pequeñas adicionales, por lo que el uso de memoria es mínimo.
- GPU recomendadas: no se especifican; la inferencia del motor en Rust no requiere GPU y la evaluación NNUE se ejecuta en CPU con aritmética entera.
- GPU de consumo: cabe en cualquier GPU de consumo e, incluso, en CPU; no se documentan requisitos mínimos.
- Opciones de despliegue: motor en Rust `grok-rs/draughts` (compilación con `cargo build --release`, Rust 1.100 o superior) con diálogo tipo UCI; tablero local mediante `play/play.py`; demostración web en Vercel; cuadernos de Kaggle para jugar, resolver y entrenar. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y no sería aplicable.
- Latencia y throughput: no disponible. Se documenta que el auto-juego de entrenamiento se ejecuta a 5.000 nodos de búsqueda por jugada y que el campeón 5 entrenó 110.000 pasos de 16.384 posiciones en una GPU de Kaggle, sin cifras de latencia por inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otros modelos o redes de evaluación de damas rusas comparables en tamaño, contexto, licencia y disponibilidad. La única referencia técnica ajena es la implementación NNUE de ajedrez enlazada en la model card, que no es un modelo equivalente de damas rusas.

## Limitaciones y advertencias

- Alcance estrictamente delimitado: el modelo solo evalúa posiciones de damas rusas en tablero de 8×8; no es un modelo de lenguaje y no se puede aplicar a generación de texto, código, visión ni otras tareas.
- Formatos binarios propietarios (SHNN0001/SHNN0002): no se pueden cargar en frameworks como PyTorch, Transformers ni safetensors sin escribir un cargador específico. Existen utilidades de referencia en `harness.py`, `designs.py` y `nnue.rs`.
- Compatibilidad del motor: la model card avisa de que motores anteriores al 24 de diciembre de 2026 ignoran la segunda red y los nuevos parámetros; usar `champion6.bin` con un motor antiguo degrada la evaluación de finales.
- Métricas de Elo frágiles: los márgenes de los cuatro primeros campeones se solapan y los duelos de título favorecen al ganador; el propio autor insta a fiarse de los re-emparejamientos. En esos re-emparejamientos el campeón 6 empató a -1,0 ± 2,5 frente al 5, por lo que no es más fuerte en partidas rápidas con tablas activadas.
- Cobertura de finales dependiente de tablas: las mejoras de `champion6` se centran en finales sin tablas; en condiciones con tablas de hasta seis piezas la ventaja desaparece.
- Idiomas soportados: no disponible; no hay capacidades lingüísticas ni multilingües que evaluar.
- Licencia MIT: permite uso comercial con atribución en la licencia; no se indican restricciones adicionales en la información disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos; el riesgo se limita a evaluaciones imprecisas cerca de posiciones de finales, donde el propio autor mide una pérdida de 1,1 semijugadas frente a tablas perfectas.
- Sesgo de datos: el entrenamiento proviene de auto-juego del campeón previo, por lo que la distribución de posiciones está sesgada hacia el estilo y la búsqueda de ese motor, sin datos externos.

## Enlaces

- Hugging Face: https://huggingface.co/dromix/shashki
- Repositorio del motor, código y pruebas: https://github.com/grok-rs/draughts
- Demostración web contra el campeón 6: https://shashki-champion-4.vercel.app
- Cuaderno de Kaggle para jugar, resolver y medir: https://www.kaggle.com/code/dromix/russian-draughts-engine-quickstart
- Cuaderno de Kaggle para entrenar una red desde cero: https://www.kaggle.com/code/dromix/train-a-draughts-network-from-zero
- Referencia NNUE citada: https://github.com/ynasu87/nnue
- Artículo citado sobre *bootstrapping* desde búsqueda: https://papers.nips.cc/paper/3722-bootstrapping-from-game-tree-search
