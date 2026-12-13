# domino14/macondo-value-nets

## Resumen

Macondo value nets es una familia de redes de valor (value networks) para Macondo, un motor de ajedrez de palabras cruzadas (Scrabble y juegos similares) desarrollado por domino14. El modelo resuelve un problema concreto: dado un tablero tras un movimiento candidato, predecir la probabilidad de que el jugador que hizo ese movimiento gane la partida. Macondo lo usa en su bot `FAST_ML_BOT`, que puntua los 50 mejores movimientos por equity estática con la red y juega el de mayor probabilidad de victoria, sin búsqueda hacia delante.

La relevancia es práctica: una sola pasada forward por candidato rinde al nivel de una simulación Monte Carlo de dos plies, lo que abarata enormemente la evaluación de posiciones frente a los bots de simulación clásicos. La familia incluye cuatro redes: `macondo-tf` (por defecto, léxico NWL23), `macondo-tf-csw` (léxico CSW24 de Collins), `macondo-tf-selfplay` (NWL23) y `macondo-tf-spanish` (léxico FILE2017, español).

Son transformers pequeños (entre 3,7M y 9,6M de parámetros) empaquetados como ONNX, con un repositorio de 0,1 GB. No son modelos de lenguaje: no generan texto ni soportan tool calling. Su única función es evaluar posiciones de Scrabble.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) con cabezas auxiliares; entrada de tablero convolucional por planos |
| Parametros totales | 9,6M (`macondo-tf`, `macondo-tf-csw`); 3,7M (`macondo-tf-selfplay`); no disponible (`macondo-tf-spanish`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de tablero 15x15 y vector de escalares) |
| Tipos de cuantizacion | no disponible (se publican pesos ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (NWL23, CSW24) y español (FILE2017); el resto no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`model.onnx`), con layout de repositorio Triton |

## Arquitectura y entrenamiento

Las redes son transformers con 12 capas x 256 y 8 cabezas (9,6M parámetros) en los modelos principales, y 8 capas x 192 con 6 cabezas (3,7M) en `macondo-tf-selfplay` y `macondo-tf-spanish`. La entrada es un tensor de tablero `[batch, 85, 15, 15]` (85 planos para el alfabeto inglés de 26 letras: planos por letra, comodín, cross-checks horizontales y verticales, casillas premium vacías e historia) más un vector de escalares `[batch, 72]` con la ficha sobrante (leave), recuentos de fichas no vistas, último movimiento del rival, balance vocal/consonante, puntuación del candidato, fichas en la bolsa y spread. La versión española amplía la entrada a `[batch, 91, 15, 15]` y `[batch, 76]` por las 28 letras del español (CH, LL, Ñ y RR son fichas únicas).

El entrenamiento parte de partidas de self-play de HastyBot, el bot de equity estática de Macondo, usando el resultado real de la partida como etiqueta. Se usaron 81M de partidas para `macondo-tf` y `macondo-tf-csw`, y 54M para el padre de `macondo-tf-selfplay`, con seis pasadas sobre las partidas y un turno aleatorio fresco por partida en cada pasada. La pérdida principal es entropía cruzada victoria/empate/derrota, con cabezas auxiliares para spread, probabilidad de bingo del rival y siguiente puntuación; cuatro cabezas espaciales por casilla se usan solo durante el entrenamiento. Optimizador AdamW a 3e-4 (el texto de la model card se corta en ese punto).

Las salidas son cuatro por fila: `value` (P(victoria) − P(derrota) en [−1, 1]), `spread` (cambio previsto de spread como tanh(puntos/130)), `opp_bingo_prob` (probabilidad de bingo del rival en su siguiente turno) y `opp_score` (puntuación prevista del rival en puntos).

## Capacidades

- Evaluación de posiciones de Scrabble: predice la probabilidad de victoria del jugador que acaba de mover.
- Predicción de spread final (margen de puntos) mediante la cabeza `spread`.
- Predicción de la probabilidad de bingo del rival en su siguiente turno (`opp_bingo_prob`).
- Predicción de la siguiente puntuación del rival (`opp_score`).
- Soporte de dos léxicos ingleses (NWL23 y CSW24) y uno español (FILE2017).
- Integración con Macondo como evaluador barato en `FAST_ML_BOT`, sin búsqueda hacia delante.
- Inferencia en CPU vía ONNX Runtime y en GPU vía Triton con motores TensorRT.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües generales.

## Casos de uso

- Bot de Scrabble para partidas casuales o de entrenamiento: `FAST_ML_BOT` puntúa los 50 mejores movimientos con la red y juega el de mayor probabilidad de victoria, con una sola pasada forward por candidato, lo que lo hace adecuado para entornos con recursos limitados.
- Análisis de partidas y revisión de jugadas: la salida `value` permite estimar, tras cada movimiento, quién va ganando, y `spread` da una estimación del margen final, útil para herramientas de análisis post-partida.
- Evaluación de movimientos en un motor de estudio: al comparar la `value` de los 50 candidatos se obtiene un ranking de jugadas por probabilidad de victoria, complementario al ranking por equity estática.
- Predicción de riesgos del rival: `opp_bingo_prob` y `opp_score` permiten a un bot o a una interfaz alertar de la probabilidad de que el rival haga bingo o de cuántos puntos se esperan en su próximo turno.
- Soporte del español en Macondo: `macondo-tf-spanish` se selecciona automáticamente para cualquier partida con la distribución de letras española, habilitando el bot con red neuronal en ese idioma.
- Despliegue en servidor de inferencia: el layout de repositorio Triton con `model.onnx` permite servir las redes con Triton y motores TensorRT construidos localmente, o en CPU con ONNX Runtime cuando no hay GPU.
- Sustituto barato de simulaciones superficiales: como una pasada forward iguala a una simulación de 2 plies, se puede usar para filtrar candidatos antes de una simulación más profunda.

## Benchmarks y rendimiento

Los resultados publicados en la model card son enfrentamientos directos, no benchmarks estándar de NLP.

| Modelo | Léxico | vs HastyBot | Head to head |
|---|---|---|---|
| `macondo-tf` (por defecto) | NWL23 y otros léxicos ingleses | 58,42% ± 0,18 | Gana a la red 8x192 en las mismas partidas 50,64% ± 0,16 |
| `macondo-tf-csw` | CSW24 (Collins) | 58,55% ± 0,18 | Gana a la red 8x192 en las mismas partidas 50,37% ± 0,16 |
| `macondo-tf-selfplay` | NWL23 | 57,07% ± 0,18 | Gana a su padre de 54M de partidas 50,37% ± 0,16 |
| `macondo-tf-spanish` | FILE2017 (español) | 58,21% ± 0,18 | Única red en español |

Los porcentajes provienen de 100.000 pares de partidas, con los mismos sorteos de fichas en ambos juegos del par y asientos intercambiados; los empates cuentan como medio y el ± es un intervalo de confianza del 95%.

| Enfrentamiento | Tasa de victoria | Spread |
|---|---|---|
| `macondo-tf` vs simulación de 2 plies (5.000 pares, NWL23) | 49,94% ± 0,78 | −0,6 por partida |

Para contextualizar: esa simulación de 2 plies gana a HastyBot 58,62% ± 1,61 (1.250 pares), y simulaciones más profundas son más fuertes (5 plies: 62,80% ± 1,58 vs HastyBot, también 1.250 pares). Las redes no sustituyen a una simulación profunda; igualan a una superficial.

## Requisitos de hardware

- VRAM estimada: muy baja por el tamaño (3,7M a 9,6M de parámetros) y el repositorio de 0,1 GB; no se publican cifras exactas de VRAM.
- GPU recomendadas: no se especifican; al construir motores TensorRT en Triton, cualquier GPU compatible con la versión de TensorRT instalada sirve. Los motores son específicos de GPU y versión de TensorRT, por lo que no se publican.
- CPU: las redes funcionan en CPU mediante ONNX Runtime con `MACONDO_TRITON_USE_TRITON=false` y `MACONDO_ONNXRUNTIME_LIB` apuntando a `libonnxruntime.so`.
- Despliegue: ONNX Runtime (CPU) o Triton Inference Server con motores TensorRT construidos en la propia máquina (`pytorch/build-engines.sh`).
- Latencia y throughput: no disponibles. La model card solo indica que una pasada forward por candidato (50 candidatos) rinde al nivel de una simulación de 2 plies.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `macondo-tf` | 9,6M | Tablero 85x15x15 + 72 escalares | 58,42% ± 0,18 vs HastyBot | GPL-3.0 | Hugging Face (ONNX) |
| `macondo-tf-csw` | 9,6M | Tablero 85x15x15 + 72 escalares | 58,55% ± 0,18 vs HastyBot | GPL-3.0 | Hugging Face (ONNX) |
| `macondo-tf-selfplay` | 3,7M | Tablero 85x15x15 + 72 escalares | 57,07% ± 0,18 vs HastyBot | GPL-3.0 | Hugging Face (ONNX) |
| `macondo-tf-spanish` | no disponible | Tablero 91x15x15 + 76 escalares | 58,21% ± 0,18 vs HastyBot | GPL-3.0 | Hugging Face (ONNX) |

No se dispone de datos de otros modelos de valor para Scrabble en la información proporcionada, por lo que la comparativa se limita a las variantes de la propia familia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni soporta instrucciones, tool calling ni razonamiento multi-paso.
- Solo cubre Scrabble y juegos de tablero de palabras similares; no es reutilizable fuera de ese dominio.
- Idiomas limitados a inglés (NWL23, CSW24) y español (FILE2017); no hay soporte para otras lenguas.
- Las redes no sustituyen a una simulación profunda: una simulación de 5 plies gana a HastyBot 62,80% ± 1,58 frente al 58,42% de `macondo-tf`.
- El entrenamiento se basa en self-play de HastyBot, por lo que hereda los sesgos y el estilo de ese bot; no se documentan sesgos adicionales.
- Riesgo de alucinación no aplica en el sentido de NLP, pero las predicciones son estimaciones probabilísticas y pueden desviarse en posiciones atípicas.
- Licencia GPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft de la GPL; conviene revisarlo antes de integrarlo en productos propietarios.
- Los motores TensorRT no se publican porque dependen de la GPU y la versión de TensorRT; hay que construirlos localmente.
- Cada versión de Macondo fija un commit concreto de este repositorio, por lo que las redes pueden cambiar entre versiones del motor.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un proyecto de nicho con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/domino14/macondo-value-nets
- Repositorio de Macondo: https://github.com/domino14/macondo
- Triton Inference Server: https://github.com/triton-inference-server/server
