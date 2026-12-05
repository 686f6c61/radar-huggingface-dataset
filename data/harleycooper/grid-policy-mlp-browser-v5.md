# HarleyCooper/grid-policy-mlp-browser-v5

## Resumen

grid-policy-mlp-browser-v5 es un checkpoint de política para un agente de aprendizaje por refuerzo que juega a una variante de Breakout en un visualizador web. Lo desarrolla HarleyCooper y deriva del modelo base grid-policy-mlp mediante una edición completa de pesos (weight editing) anclada a la física exacta del juego del navegador. No es un modelo de lenguaje: es un perceptrón multicapa (MLP) de 17.253 parámetros con arquitectura 500 → 32 → 32 → 5 y activación tanh, que mapea observaciones del estado del juego a cinco acciones discretas de movimiento de la pala.

El problema que resuelve es concreto: las versiones anteriores (v1–v4) se entrenaron y evaluaron sobre la física de un entorno de gym que no coincide con la del visualizador web (pala de 3 celdas frente a 2, límites de paso distintos, reglas de colisión diferentes). Por eso fallaban en el navegador real. Esta versión se ajusta contra un port exacto en Python de la lógica JavaScript del visualizador y consigue, en los 10 juegos deterministas posibles, limpiar los 24 ladrillos, y en el 95,3% de 20.000 partidas muestreadas con softmax.

Su relevancia es metodológica más que de escala: demuestra que una edición pequeña y global de todos los pesos (L2 total 4,31) basta para corregir una política defectuosa cuando se dispone de un oráculo exacto y de un entorno determinista simulable, y que las ediciones locales (solo la capa de salida) se quedan estancadas por interferencia entre decisiones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) 500 → 32 → 32 → 5, activación tanh |
| Parámetros totales | 17.253 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 500 dimensiones por paso) |
| Tipos de cuantización | no disponible (pesos en float32 en `policy_weights.npz`; JSON con listas anidadas) |
| Idiomas soportados | no aplica (modelo de política, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `weights.json` (formato del navegador, listas anidadas) y `policy_weights.npz` (float32) |

## Arquitectura y entrenamiento

La red es un MLP de tres capas densas con tanh: entrada de 500 valores, dos capas ocultas de 32 unidades y salida de 5 acciones. No hay atención, recurrencia ni mecanismo de contexto; cada decisión se toma a partir de la observación actual del grid. El entrenamiento parte de los pesos del modelo base y aplica DAgger con un oráculo exacto: como la trayectoria de la bola no depende de la pala salvo en las capturas, una única simulación hacia delante revela todas las columnas de captura futuras, y la programación dinámica calcula el conjunto de acciones que maximizan los pasos sobrevivibles. La pérdida es −log P(conjunto de acciones seguras), lo que optimiza directamente el modo muestreado por softmax del navegador, no solo el argmax.

Cada iteración de DAgger juega con la política editada actual (muestreo, greedy y un 15% de acciones aleatorias), etiqueta cada estado visitado con el oráculo y reajusta todos los pesos con Adam y un anclaje L2 (λ = 1e-4) hacia los pesos originales. Se ejecutaron 18 iteraciones en CPU solo con numpy; la release es la iteración 13 (76.178 estados etiquetados). El tamaño de la edición por tensor es: W1 3,3%, W2 6,1%, W3 3,7%, b1 41%, b2 11%, b3 4,6%. El checkpoint se produjo y evaluó mediante un Hugging Face Job (`publish_job.py`), de modo que el fichero publicado es el que se puntuó.

## Capacidades

- Control de política en un entorno de Breakout con física de navegador: selección entre 5 acciones de movimiento de pala.
- Juego determinista perfecto: en los 10 arranques posibles del navegador limpia los 24 ladrillos en el mínimo de pasos del oráculo (249–346 pasos).
- Juego estocástico (muestreo softmax): supera el paso 20 en el 99,995% de 20.000 partidas y limpia el tablero en el 95,3%.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No tiene modo thinking, visión ni audio.
- Integrable en el visualizador web cargando `weights.json` desde la URL de resolución de Hugging Face.

## Casos de uso

- Evaluación de métodos de edición de pesos: sirve como banco de pruebas reproducible para comparar cirugía cerrada, ajuste solo de la capa de salida y edición global anclada, con métricas de L2 y tasas de limpieza del tablero.
- Investigación en DAgger e imitación con oráculo exacto: el par entorno + oráculo permite estudiar cómo escala la corrección de políticas con el número de iteraciones y de estados etiquetados.
- Docencia de aprendizaje por refuerzo: un MLP diminuto de 17.253 parámetros que se entrena en CPU con numpy es un ejemplo manejable para explicar interferencia entre decisiones y estabilidad de políticas.
- Validación de ports de entornos: el port `browser_env.py`, verificado contra el JavaScript real en Node (3.954 pasos aleatorios, 0 diferencias), sirve de referencia para auditar discrepancias entre simuladores.
- Demostración interactiva en navegador: el visualizador público carga los pesos y muestra el agente jugando, útil para divulgar resultados de RL sin infraestructura de GPU.
- Reproducibilidad de pipelines de publicación: el uso de un Hugging Face Job que entrena, puntúa y sube el checkpoint documenta un flujo de trabajo reproducible de extremo a extremo.
- Análisis de robustez en modo muestreado: con 20.000 partidas se puede medir la cola de fallos (1 partida de 20.000 pierde antes del paso 20) y estudiar la varianza entre ejecuciones (97,8% frente a 95,3% de limpieza en dos runs).

## Benchmarks y rendimiento

Resultados sobre la física del navegador en partidas no vistas:

| Pesos | L2 de la edición | Greedy: pasado 20 / limpieza (10 juegos) | Muestreado: pasado 20 | Muestreado: limpieza |
|---|---:|---|---:|---:|
| PPO original | 0 | 50% / 0% | 48,1% | 0% |
| v4 reparado | 6,11 | 60% / 0% | 55,2% | 0% |
| A — cirugía cerrada de W3 (3/40 ediciones retenidas) | 1,15 | 50% / 0% | 56,2% | 0% |
| B — solo readout (W3, b3; 165 números) | 11,09 | 60% / 0% | 62,3% | 0% |
| D — edición completa, anclaje fuerte (λ = 3e-3) | 2,16 | 100% / 30% | 99,7% | 12,8% |
| C — edición completa (este checkpoint) | 4,31 | 100% / 100% | 99,995% | 95,3% |

Las filas muestreadas corresponden a 5.000 partidas cada una, salvo este checkpoint (20.000 partidas; 1 perdida antes del paso 20, mediana de 288 pasos). Las filas A, B y D son ejecuciones locales recogidas en `experiments_eval.json`. En modo greedy, cada uno de los 10 juegos se limpia en el mínimo de pasos del oráculo. Verificado además con el código real de `main.js` en Node: 0 de 2.000 partidas muestreadas perdidas antes del paso 20.

## Requisitos de hardware

- VRAM estimada: despreciable; el modelo ocupa unos 69 KB en float32 (17.253 parámetros × 4 bytes).
- GPU recomendadas: ninguna necesaria; el entrenamiento y la evaluación se ejecutaron en CPU solo con numpy.
- Cabe en cualquier GPU consumer y en CPU embebida; también se ejecuta directamente en el navegador con JavaScript.
- Opciones de despliegue: carga de `weights.json` en el visualizador web, inferencia en Python con `policy_weights.npz` y numpy, o integración en Node con el código de `main.js`.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño del modelo, la inferencia es de microsegundos por paso en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Entorno | Licencia | Resultado destacado |
|---|---|---|---|---|
| grid-policy-mlp-browser-v5 | 17.253 | Breakout, física de navegador | MIT | 95,3% de limpieza muestreada; 100% greedy |
| grid-policy-mlp (original) | 17.253 | Breakout, física de gym | MIT | 48,1% pasado 20 muestreado; 0% limpieza en navegador |
| grid-policy-mlp-repaired (v1–v4) | 17.253 | Breakout, física de gym | MIT | 55,2% pasado 20 muestreado; 0% limpieza en navegador |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Las puntuaciones solo aplican a la física del navegador; el checkpoint no se evaluó en `game.py` y no se espera que rinda bien allí.
- El modo muestreado no ofrece garantías: aproximadamente 1 de cada 20.000 partidas pierde pronto y cerca del 5% no llega a limpiar el tablero.
- El método asume un entorno determinista y simulable con oráculo exacto; no es trasladable directamente a entornos estocásticos o no simulables.
- Existe variación real entre ejecuciones: una ejecución local con los mismos ajustes dio 97,8% de limpieza frente al 95,3% de esta.
- Las ediciones a una sola decisión no permanecen locales: la cirugía cerrada de W3 retuvo solo 3 de 40 ediciones bajo la puerta de juego muestreado.
- Las características ocultas congeladas limitan el ajuste: el ajuste solo de readout se estanca cerca del 62%.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas ni multilingües, y no debe evaluarse con benchmarks como MMLU o HumanEval.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar la cadena de modelos base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarleyCooper/grid-policy-mlp-browser-v5
- Modelo original: https://huggingface.co/HarleyCooper/grid-policy-mlp
- Reparaciones v1–v4: https://huggingface.co/HarleyCooper/grid-policy-mlp-repaired
- Visualizador en vivo: https://harleycoops.github.io/breakout-policy-visualizer/
- Pesos para el visualizador: https://huggingface.co/HarleyCooper/grid-policy-mlp-browser-v5/resolve/main/weights.json
