# gyeongsu11/maia2-rapid-onnx

## Resumen

maia2-rapid-onnx es una conversión a formato ONNX del modelo Maia 2 (variante "rapid") desarrollado por el CSSLab (Universidad de Toronto), un motor de ajedrez entrenado para predecir movimientos humanos en lugar de jugadas óptimas. El modelo original se presenta en el paper "Maia-2: A Unified Model for Human-AI Alignment in Chess" (NeurIPS 2024) y esta versión, publicada por el usuario gyeongsu11, está optimizada para ejecutarse en el navegador mediante onnxruntime-web.

La conversión mantiene la arquitectura de red neuronal del modelo original, con pesos en fp16 (42 MB) y entradas/salidas en float32, lo que permite inferencia en cliente sin servidor. El modelo recibe un tablero codificado en 18 planos de 8x8 junto con los Elo de ambos jugadores, y devuelve una distribución de probabilidad sobre 1.880 movimientos legales en formato UCI, además de una estimación de la probabilidad de victoria. Su relevancia radica en que habilita aplicaciones educativas de ajedrez en el navegador con un modelo de alineación humana, sin necesidad de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para ajedrez (Maia 2, CSSLab); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: tablero 18x8x8 + Elo de ambos jugadores) |
| Tipos de cuantizacion | fp32 (85 MB), fp16 (42 MB, versión publicada), int8 dinámica (21 MB, descartada por pérdida de precisión) |
| Idiomas soportados | no disponible (modelo específico de ajedrez, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (maia2-rapid-fp16.onnx) |

## Arquitectura y entrenamiento

El modelo base Maia 2 es una red neuronal diseñada para alineación humano-IA en ajedrez, entrenada para predecir el movimiento que haría un jugador humano de un nivel Elo determinado, en lugar de buscar la jugada óptima como un motor tradicional. La entrada combina una representación del tablero en 18 planos de 8x8 (12 planos de piezas, 1 de turno, 4 de derechos de enroque y 1 de captura al paso) con los niveles Elo de ambos jugadores, discretizados en 11 intervalos (menos de 1100, de 1100 a 1999 en pasos de 100, y 2000 o más).

La salida consta de dos cabezas: una política con 1.880 logits correspondientes a movimientos legales en notación UCI (tras aplicar softmax sobre los movimientos legales) y una cabeza de valor que estima la probabilidad de victoria del jugador al que le toca mover mediante la transformación clamp(v/2+0.5, 0, 1). La conversión a ONNX mantiene estas entradas y salidas, con pesos en fp16 y entradas/salidas en float32. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Predicción de movimientos humanos en ajedrez condicionada por el nivel Elo de ambos jugadores.
- Estimación de la probabilidad de victoria del jugador que tiene el turno.
- Salida restringida a movimientos legales (1.880 posibles) en notación UCI.
- Ejecución en navegador mediante onnxruntime-web, sin servidor.
- Integración en aplicaciones educativas de ajedrez (Space "chess-learning-ai").
- No soporta generación de texto, código, matemáticas, visión, audio ni tool calling.
- No dispone de capacidades multilingües ni de razonamiento multi-paso más allá de la evaluación de la posición.

## Casos de uso

- Entrenamiento de ajedrez en el navegador: el modelo permite simular un oponente de nivel Elo ajustable directamente en el cliente, sin latencia de red ni costes de servidor, gracias a sus 42 MB en fp16 y a la ejecución con onnxruntime-web.
- Análisis de errores por nivel: al predecir el movimiento esperado para un Elo concreto, permite comparar la jugada real del estudiante con la distribución de probabilidad del modelo y señalar desviaciones típicas de su nivel.
- Aplicaciones educativas offline: al ser un archivo ONNX autocontenido, puede empaquetarse en una PWA o aplicación de escritorio para uso sin conexión en aulas o clubes de ajedrez.
- Herramientas de análisis post-partida: la cabeza de valor ofrece una estimación de probabilidad de victoria por posición, útil para generar gráficos de evaluación orientados al jugador humano en lugar de al motor.
- Simulación de jugadores para investigación: investigadores en alineación humano-IA pueden usar el modelo para generar trayectorias de jugadas plausibles a distintos niveles Elo en estudios de comportamiento.
- Integración en plataformas de puzzles: el modelo puede priorizar posiciones donde el movimiento humano esperado difiere del movimiento óptimo, generando puzzles adaptados al nivel del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una validación de la conversión ONNX frente al modelo PyTorch original en 10 posiciones × 4 niveles Elo (40 casos):

| Formato | Tamano | Coincidencia del 1er movimiento | Error maximo de probabilidad |
|---|---|---|---|
| fp32 | 85 MB | 40/40 | 0.0000 |
| fp16 (publicado) | 42 MB | 40/40 | 0.0007 |
| int8 dinamica | 21 MB | 29/40 | 0.58 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (pesos de 42 MB más activaciones de una entrada de 18x8x8 por lote).
- GPU recomendadas: no se requiere GPU; el modelo está pensado para ejecutarse en CPU o en el navegador mediante onnxruntime-web.
- Cabe en cualquier GPU consumer y también en CPU y dispositivos móviles.
- Opciones de despliegue: onnxruntime-web (navegador), ONNX Runtime (CPU/GPU), integrable en aplicaciones de escritorio; no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maia2-rapid-onnx | Red neuronal de ajedrez (ONNX fp16) | 42 MB | Tablero 18x8x8 + Elo | MIT | Hugging Face |
| shermansiu/maia2-rapid | Red neuronal de ajedrez (PyTorch) | no disponible | Tablero + Elo | MIT | Hugging Face |
| Maia 2 original (CSSLab/maia2) | Red neuronal de ajedrez (PyTorch) | no disponible | Tablero + Elo | MIT | GitHub |
| Stockfish | Motor de búsqueda alfa-beta | no disponible | Posición de ajedrez | GPLv3 | stockfishchess.org |

La diferencia clave frente a Stockfish es que maia2-rapid-onnx modela el comportamiento humano por nivel Elo, mientras que Stockfish busca la jugada óptima. Frente a la versión PyTorch de Maia 2, esta conversión ONNX añade la posibilidad de ejecución en navegador con pérdida mínima de precisión (error máximo de 0.0007 en fp16).

## Limitaciones y advertencias

- Modelo específico de ajedrez: no sirve para tareas de lenguaje, visión ni razonamiento general.
- La cuantización int8 dinámica degrada gravemente la precisión (29/40 en coincidencia del primer movimiento) y no se recomienda para producción.
- La salida de política debe filtrarse a movimientos legales antes de aplicar softmax; un uso incorrecto produce probabilidades sobre jugadas ilegales.
- La discretización del Elo en 11 intervalos limita la granularidad de la predicción: jugadores dentro del mismo intervalo reciben el mismo condicionamiento.
- El modelo está orientado a la predicción de movimientos humanos, no a jugar de forma óptima; no debe usarse como sustituto de un motor de análisis.
- No se dispone de información sobre sesgos específicos ni sobre el proceso de entrenamiento del modelo base en la documentación proporcionada.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright y la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/gyeongsu11/maia2-rapid-onnx
- Modelo base (conversión de pesos): https://huggingface.co/shermansiu/maia2-rapid
- Repositorio Maia 2 (CSSLab): https://github.com/CSSLab/maia2
- Paper: Tang et al., "Maia-2: A Unified Model for Human-AI Alignment in Chess", NeurIPS 2024
- Space de demostración: https://huggingface.co/spaces/gyeongsu11/chess-learning-ai
