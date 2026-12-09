# MR0b0t/tinynnue-edge

## Resumen

TinyNNUE Edge es una red neuronal de evaluación de posiciones de ajedrez con arquitectura de tipo NNUE (Efficiently Updatable Neural Network), desarrollada por MR0b0t. No es un modelo de lenguaje ni un motor de ajedrez completo: es un evaluador estático que recibe una posición codificada como 769 características binarias y devuelve una puntuación en centipeones desde el punto de vista de las blancas. Su relevancia radica en que sirve como caso de estudio de inferencia entera: el autor entrena la red en fp32 y la cuantiza a int8 con acumuladores int32, demostrando actualizaciones incrementales exactas bit a bit.

El modelo tiene 102.721 parámetros y una topología 769 → 128 → 32 → 1. Se entrenó con etiquetas generadas por búsquedas de Stockfish 19 sobre posiciones extraídas de la base de datos abierta de Lichess. El repositorio incluye los pesos en safetensors (fp32), un binario int8 con multiplicadores en coma fija y un binario fp32 en el formato que lee el núcleo de inferencia en C++.

La relevancia práctica es acotada: con un error medio de 147 centipeones frente a Stockfish, es un evaluador débil y no sustituye a un motor. Su interés es técnico y educativo, orientado a quienes estudian cuantización post-entrenamiento, aritmética entera y actualizaciones incrementales en redes de ajedrez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo NNUE, perceptrón multicapa 769 → 128 → 32 → 1 |
| Parametros totales | 102.721 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada fija de 769 características) |
| Tipos de cuantizacion | int8 con sesgos int32 y multiplicadores en coma fija; pesos fp32 originales |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32), binario int8 (`tinynnue_int8.bin`), binario fp32 (`tinynnue_fp32.bin`) |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa de tres capas con activación no especificada en la información disponible y una escala de salida de 400 centipeones aplicada sobre la salida de la red en fp32. La entrada son 769 características binarias: 12 planos de 64 casillas (piezas blancas y negras por tipo) más un indicador de turno. La primera capa `W1` tiene forma [769, 128] en orden feature-major, seguida de `W2` [32, 128] y `W3` [32].

El entrenamiento usó 108.960 posiciones tranquilas etiquetadas con búsquedas de 10.000 nodos de Stockfish 19, procedentes de partidas de Lichess de 2013. Se excluyeron posiciones en jaque, posiciones cuya mejor jugada es una captura o promoción, y puntuaciones de mate. La cuantización es simétrica por tensor (PTQ), sin recalibración ni quantización consciente del entrenamiento. El modelo sobreajusta: WDL-MSE de 0,0049 en entrenamiento frente a 0,0111 en validación.

La innovación destacable es la ruta de inferencia entera con actualizaciones incrementales: los acumuladores int32 permiten actualizar la primera capa al mover una pieza sin recalcular toda la red, y el autor verifica que estas actualizaciones coinciden bit a bit con el recálculo completo en 18.342 pasos de prueba (enroque, al paso, promociones y deshacer).

## Capacidades

- Evaluación estática de posiciones de ajedrez: devuelve centipeones desde el punto de vista de las blancas.
- Inferencia en fp32 y en int8 con acumuladores int32.
- Actualizaciones incrementales exactas de la primera capa tras un movimiento.
- Codificación de entrada determinista: índice `plano*64 + casilla`, más el índice 768 para el turno.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No procesa lenguaje natural ni imágenes.
- No es compatible con ficheros `.nnue` de Stockfish ni se integra en motores existentes.

## Casos de uso

- Estudio de cuantización post-entrenamiento: comparar la salida fp32 e int8 (7,1 cp de media, 25,4 cp en p99, 39,2 cp de máximo) para entender el impacto de la PTQ en redes pequeñas.
- Docencia de aritmética entera: el binario int8 con multiplicadores en coma fija sirve para ilustrar inferencia sin coma flotante en un caso real y verificable.
- Referencia de actualizaciones incrementales: implementar y validar acumuladores int32 en redes de ajedrez siguiendo el patrón descrito en `nnue.cpp`.
- Pruebas de despliegue en entornos de recursos limitados: el fichero int8 ocupa 103.244 bytes frente a 410.900 en fp32, útil para validar pipelines de empaquetado en dispositivos empotrados.
- Benchmark de latencia en CPU: el autor reporta 3.830 ns (fp32 completo) y 535 ns (int8 incremental) con `-O3 -march=native` en un Ryzen 5 4600H, útil como punto de comparación para optimizaciones propias.
- Base para experimentos de destilación o ampliación: la topología y el pipeline de etiquetado con Stockfish son reutilizables para entrenar evaluadores mayores.
- Validación de tests de regresión en motores: los 18.342 pasos de prueba con enroque, al paso y promociones sirven como suite de verificación de correctitud.

## Benchmarks y rendimiento

Conjunto de test: 6.072 posiciones de partidas no vistas.

| Modelo | WDL-space MSE | cp MAE (\|etiqueta\| ≤ 1000) |
|---|---|---|
| Recuento de material | 0,01737 | 195,2 |
| fp32 | 0,01086 | 146,9 |
| int8 | 0,01089 | 147,1 |

Diferencia int8 frente a fp32: 7,1 cp de media, 25,4 cp en p99, 39,2 cp de máximo. Tamaño: 410.900 B en fp32 frente a 103.244 B en int8.

Latencia por evaluación en AMD Ryzen 5 4600H, un hilo, g++ 13.3 (WSL2), medianas: con `-O3 -march=native`, fp32 completo 3.830 ns e int8 incremental 535 ns; añadiendo `-ffast-math`, fp32 incremental 192 ns e int8 incremental 472 ns. La ruta int8 no es más rápida que fp32 en este código C++ escalar.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU con 103.244 B (int8) o 410.900 B (fp32) de pesos.
- GPU recomendadas: no aplica; el núcleo de inferencia es C++ escalar para CPU.
- Cabe en cualquier CPU consumer; el autor midió en un AMD Ryzen 5 4600H.
- Opciones de despliegue: núcleo C++ propio (`nnue.cpp`) del repositorio de GitHub; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 3.830 ns (fp32 completo) y 535 ns (int8 incremental) con `-O3 -march=native`; 192 ns (fp32 incremental) con `-ffast-math`. Throughput no reportado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras redes NNUE de ajedrez ni con evaluadores alternativos.

## Limitaciones y advertencias

- Error medio de 147 cp frente a Stockfish: evaluador débil para uso competitivo.
- Sobreajuste: WDL-MSE de 0,0049 en entrenamiento frente a 0,0111 en validación.
- Etiquetas ruidosas: búsquedas de 10.000 nodos de Stockfish 19.
- Cobertura restringida: solo posiciones tranquilas de partidas de Lichess de 2013; se excluyen jaques, capturas, promociones y mates.
- Cuantización simétrica por tensor únicamente, sin técnicas de calibración avanzadas.
- Latencia medida en un solo portátil bajo WSL2; no extrapolable a otros entornos.
- No es un motor de ajedrez: no incluye búsqueda.
- No es compatible con ficheros `.nnue` de Stockfish.
- Licencia MIT permite uso comercial, pero las etiquetas derivan de Stockfish 19 (GPLv3), usado como herramienta y no redistribuido; conviene revisar la implicación si se redistribuyen datos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/MR0b0t/tinynnue-edge
- Repositorio de código, tests y núcleo C++: https://github.com/debtirthasaha/tinynnue-edge
- Artículo técnico: https://debtirthasaha.github.io/blog/2026/tinynnue-edge/
- Documentación de nnue-pytorch: https://official-stockfish.github.io/docs/nnue-pytorch-wiki/docs/nnue.html
- Dataset de etiquetas: https://huggingface.co/datasets/MR0b0t/tinynnue-stockfish-labels
