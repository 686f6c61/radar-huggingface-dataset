# brandonlanexyz/Dualist-Hyper-v2

## Resumen

Dualist-Hyper-v2 es un motor de inteligencia artificial especializado en Othello (Reversi), no un modelo de lenguaje. Lo desarrolla el usuario brandonlanexyz y combina dos componentes: una red neuronal convolucional de 20.217.382 parámetros (un ResNet de doble flujo con bloques Squeeze-and-Excitation y modulación FiLM) y un motor de búsqueda en C++20 con instrucciones SIMD AVX2/BMI2 compilado como DLL, derivado del proyecto Egaroucid de Takuto Yamana. El problema que resuelve es la selección de jugadas de alto nivel en Othello mediante una combinación de evaluación neuronal y búsqueda NegaScout con poda.

El modelo resulta relevante dentro de su nicho porque demuestra que una red de solo 20 millones de parámetros, entrenada desde cero mediante aprendizaje por refuerzo y datos de patrones, puede competir con motores clásicos fuertes. Según la model card, alcanza un 55% de victorias contra Egaroucid nivel 11 en 200 partidas pareadas sin libro de aperturas, y un 100% contra el nivel 1. Además, incluye pesos en safetensors y una exportación ONNX FP32, lo que facilita la integración en pipelines de Python y C++.

No es un modelo generativo ni multilingüe: su dominio está acotado al tablero de 8x8 de Othello. La arquitectura está pensada para inferencia de baja latencia (3,69 ms por lote de 1 en ONNX Runtime CUDA sobre una GTX 1080) y para alimentar un motor de búsqueda que resuelve finales exactos con hasta 22 casillas vacías.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dual-Stream FiLM-SE-ResNet (16 bloques, 256 canales, SE r=4, FiLM cada 4 bloques) + motor de búsqueda C++20 NegaScout |
| Parámetros totales | 20.217.382 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija: tensor espacial [B,16,8,8] + escalar [B,32]) |
| Tipos de cuantización | FP32 (safetensors y ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors, ONNX (FP32), tabla de patrones `.egev2` (int16) y DLL compilada |

## Arquitectura y entrenamiento

La red `DualistNetHyper` recibe dos flujos de entrada. El flujo espacial es un tensor `[B, 16, 8, 8]` con bitboards de jugador, oponente y casillas vacías, movimientos legales, fronteras, discos incondicionalmente estables, máscaras de paridad por cuadrante y planos de esquinas y bordes. El flujo escalar es un vector `[B, 32]` con 16 escalares de patrón más fase de juego, movilidad, recuento de discos, estabilidad y paridad. El backbone son 16 bloques residuales de 256 canales con Squeeze-and-Excitation (`r=4`) y modulación FiLM cada cuatro bloques, condicionada por un MLP de patrones de 128 dimensiones. La red produce cuatro salidas: `log_policy` de 65 dimensiones (64 casillas más el slot PASS), `pred_score` con la diferencia esperada de discos en `[-64, +64]`, `wdl_logits` de 3 clases y `dist_logits` de 129 bins.

El motor de búsqueda `dualist_e2.egev2` se entrenó desde pesos inicializados a cero mediante Sparse AdaGrad sin bloqueos con 8 hilos y particionado por fase, sobre 88.901.875 estados de tablero, con un MAE de validación de 4,9814 discos en posiciones no vistas del holdout de nivel 11. La búsqueda usa Iterative Deepening NegaScout con profundidad 13, Multi-ProbCut recursivo en dos etapas, ventanas de aspiración, tabla de transposición de 4,19 millones de entradas con 2 vías, heurísticas Killer e History, resolución exacta de hojas con 9 o menos casillas vacías y un solucionador de finales de bitboard puro para hasta 22 casillas vacías. El checkpoint neuronal corresponde al paso 15.700 (4.780 partidas jugadas) con pesos EMA. No se documenta el uso de RLHF ni DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Evaluación de posiciones de Othello 8x8 mediante política enmascarada sobre 64 casillas más PASS.
- Predicción de la diferencia final de discos (`pred_score`) y distribución de 129 bins.
- Clasificación win/draw/loss mediante `wdl_logits`.
- Búsqueda de jugadas con NegaScout de profundidad 13 y Multi-ProbCut.
- Resolución exacta de finales con hasta 22 casillas vacías.
- Inferencia en CPU mediante el motor SIMD y en GPU mediante PyTorch o ONNX Runtime.
- Exportación ONNX FP32 con concordancia top-1 de 1,000 respecto a PyTorch.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Análisis de partidas de Othello: el motor puede evaluar posiciones intermedias y finales para generar informes de errores y jugadas óptimas, gracias a su búsqueda exacta de finales con hasta 22 casillas vacías.
- Entrenamiento de jugadores humanos: integrado en una interfaz de tablero, ofrece sugerencias de jugada con evaluación en discos y probabilidad de victoria, útil para estudiar aperturas y medios juegos.
- Benchmarking de motores de Othello: sirve como referencia reproducible en partidas pareadas XOT sin libro de aperturas, con métricas de win rate y latencia documentadas.
- Investigación en aprendizaje por refuerzo para juegos de tablero: el paquete incluye el checkpoint neuronal, la tabla de patrones y el manifiesto de exportación, lo que permite reproducir el pipeline de entrenamiento y evaluar variantes.
- Desarrollo de bots para torneos o aplicaciones online: la DLL de C++20 con AVX2/BMI2 y la exportación ONNX permiten desplegar el motor en servidores Windows con latencia de decenas de milisegundos por jugada.
- Educación en técnicas de búsqueda: el código y los artefactos sirven para ilustrar NegaScout, Multi-ProbCut, tablas de transposición y resolución exacta de finales en un dominio acotado.
- Prototipado de sistemas híbridos neuro-simbólicos: combina una red neuronal de evaluación con un motor de búsqueda clásico, un patrón reutilizable en otros juegos de tablero.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| Egaroucid Lv1, 200 partidas `-nobook` | 200W / 0D / 0L (100,00%), dif. media +46,70 discos, Elo est. 2258 | Latencia Dualist 110,9 ms vs 0,1 ms |
| Egaroucid Lv11, 200 partidas `-nobook` | 96W / 28D / 76L (55,00%), dif. media +0,17 discos, Elo est. 2095 | Latencia Dualist 104,0 ms vs 11,2 ms |
| FFO Endgame Suite #40-#59 (20 posiciones) | 18/20 óptimas (90,0%), 19/20 a ≤2 discos, regret medio 0,30 discos, 369,6 ms/pos | Egaroucid Lv11: 17/20 óptimas, regret 0,70 discos, ~30 ms/pos |
| Latencia PyTorch Eager FP32 (GTX 1080) | 6,96 ms (bs=1), 10,67 ms (bs=16), 13,46 ms (bs=32) | — |
| Latencia ONNX Runtime CUDA FP32 (GTX 1080) | 3,69 ms (bs=1), 11,53 ms (bs=16), 14,10 ms (bs=32) | Concordancia top-1 1,000, MAE de score 1,24e-05 |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 20,2 millones de parámetros en FP32, aproximadamente 81 MB de pesos; la inferencia cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: GTX 1080 (medida documentada), RTX 3060/4060 o superiores para mayor throughput; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con soporte CUDA y al menos 2 GB de VRAM; también funciona en CPU mediante el motor SIMD AVX2/BMI2.
- Opciones de despliegue: PyTorch Eager, ONNX Runtime (CUDA o CPU), DLL de C++20 en Windows con AVX2/BMI2 y binding de Python (`bridge_binding.py`).
- Latencia y throughput: 3,69 ms por lote de 1 en ONNX Runtime CUDA sobre GTX 1080; 104-111 ms por jugada en búsqueda completa con profundidad 13 y finales exactos a 22 casillas; 369,6 ms por posición en la suite FFO.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / dominio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dualist-Hyper-v2 | 20,2 M | Tablero Othello 8x8 | 55% vs Egaroucid Lv11; 90% óptimas en FFO #40-#59 | GPL-3.0 | Hugging Face, safetensors + ONNX + DLL |
| Egaroucid (referencia) | no disponible | Tablero Othello 8x8 | Nivel 11 como referencia; 85% óptimas en FFO #40-#59 | no disponible en la información | Proyecto externo citado |
| Motores Othello clásicos basados en patrones | no disponible | Tablero Othello 8x8 | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos neuronales de Othello en la información proporcionada.

## Limitaciones y advertencias

- Dominio acotado exclusivamente a Othello/Reversi 8x8; no es un modelo de lenguaje ni admite otras tareas.
- La licencia GPL-3.0 es copyleft y obliga a liberar el código derivado si se distribuye; puede ser incompatible con productos propietarios.
- La DLL `egaroucid_bridge.dll` está compilada para Windows con AVX2/BMI2; requiere CPU compatible y no se documenta soporte para Linux o macOS.
- Los resultados de benchmarks provienen de la propia model card y no de una evaluación independiente.
- El paquete excluye los datos de entrenamiento de Egaroucid, los pesos de evaluación y los libros de aperturas; no se puede reproducir el entrenamiento completo solo con este repositorio.
- El modelo tiene 50 descargas y 0 likes en el momento de la ficha, por lo que la validación comunitaria es mínima.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no genera texto.
- La estimación de Elo (2095) es una aproximación del autor, no una calificación oficial de torneo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brandonlanexyz/Dualist-Hyper-v2
- Proyecto Egaroucid: https://www.egaroucid.nyanyan.dev/
