# MAIN-Lab/smollm2-135m-chess

## Resumen

MAIN-Lab/smollm2-135m-chess es un ajuste fino de SmolLM2-135M-Instruct, un modelo transformer decoder-only de 134.515.008 parámetros desarrollado por MAIN Lab. El modelo resuelve un problema muy acotado: leer una posición de ajedrez representada como texto y proponer la mejor jugada en notación UCI, sin realizar búsqueda alguna. Cada predicción se obtiene en un único forward pass, lo que contrasta con los motores de ajedrez clásicos basados en búsqueda alfa-beta.

El ajuste se realizó sobre posiciones extraídas de la base de datos de puzles de Lichess, con soluciones verificadas por Stockfish, que actúa como profesor en un esquema de destilación. El resultado es un modelo especializado que resuelve el 24,7% de 2.500 puzles no vistos, frente al 0,6% del modelo base, y que escribe una jugada legal en el 86,8% de los casos en texto libre.

El interés actual reside en que demuestra que un modelo de 135 millones de parámetros, entrenable en CPU, puede adquirir competencia táctica concreta en ajedrez cuando se le da el formato de entrada adecuado y datos verificados por motor. La licencia Apache-2.0 y su reducido tamaño lo hacen atractivo para experimentación y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, base SmolLM2) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | no disponible; entrenado exclusivamente con notacion de ajedrez en ingles y UCI |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M-Instruct, un transformer decoder-only con atención causal estándar de la familia Llama. El ajuste es completo (full fine-tune), no LoRA, realizado en CPU con 4 núcleos y autocast en bf16, con optimizador AdamW, learning rate 3e-4 con decaimiento coseno, batch de 32 y 4.800 pasos. La pérdida se calcula únicamente sobre los tokens de la jugada, no sobre el tablero ni el prompt.

El conjunto de entrenamiento consta de 153.600 posiciones derivadas de 693.547 jugadas solución de 300.000 puzles del shard 0 de `Lichess/chess-puzzles` (CC0), con cada solución verificada por Stockfish. Los puzles de test (identificadores hasheados al bucket 0 de 50) y todas las posiciones contenidas en ellos fueron eliminados del entrenamiento, evitando fuga de datos. La innovación principal no es arquitectónica sino de representación: el tablero se dibuja desde el punto de vista del bando que mueve, con piezas blancas en mayúscula, negras en minúscula y puntos para casillas vacías, y la respuesta es una jugada UCI seguida de salto de línea.

## Capacidades

- Predicción de la mejor jugada en posiciones de puzle táctico, en formato UCI.
- Lectura de tableros en representación textual FEN-like con orientación desde el bando que mueve.
- Puntuación por verosimilitud de todas las jugadas legales para seleccionar la mejor, además de generación greedy en texto libre.
- Manejo de información de enroque en el prompt (campo "Castling").
- Generación de jugadas legales en texto libre en el 86,8% de los casos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo thinking.
- Capacidades multilingües no conservadas ni medidas; el modelo base de chat no se mantuvo.

## Casos de uso

- Análisis táctico rápido en aplicaciones de ajedrez: dado un tablero, el modelo propone una jugada en un solo forward pass, útil como sugerencia instantánea o como heurística previa a un motor de búsqueda.
- Filtrado y priorización de puzles: integrado en un pipeline que ordena puzles por dificultad aparente, usando la confianza del modelo sobre las jugadas legales como señal.
- Generación de datasets sintéticos de ajedrez: el modelo puede etiquetar posiciones con jugadas candidatas para entrenar otros sistemas o para aumentar datos.
- Enseñanza de táctica básica: en posiciones de mate en 1 y mate en 2, donde acierta el 44,2% y el 24,8% respectivamente, puede servir como pista en herramientas educativas.
- Despliegue en dispositivos con recursos mínimos: sus 135 millones de parámetros permiten inferencia en CPU o en GPUs de gama baja para demos y prototipos.
- Investigación sobre destilación de motores: sirve como caso de estudio reproducible de cómo un profesor basado en búsqueda (Stockfish) transfiere conocimiento táctico a un modelo lingüístico pequeño.
- Benchmarking de representaciones de tablero: útil para comparar formatos de prompt y esquemas de puntuación en tareas de ajedrez con modelos pequeños.

## Benchmarks y rendimiento

Resultados del Benchmark #005 sobre 2.500 puzles de Lichess no vistos (500 por conjunto; SmolLM3-3B evaluado sobre 200 por conjunto). Porcentaje de puzles resueltos con todas las jugadas de la solución correctas.

| Test | Azar | SmolLM2-135M (antes) | Gemma 3 270M | SmolLM3-3B | Este modelo |
|---|---|---|---|---|---|
| Mate en 1 | 3,4 | 0,8 | 0,4 | 1,5 | 44,2 |
| Mate en 2 | 0,1 | 0,0 | 0,0 | 0,0 | 24,8 |
| Fácil (< 1200) | 1,3 | 1,0 | 1,0 | 0,5 | 35,6 |
| Medio (1200–1800) | 0,4 | 0,6 | 0,8 | 0,5 | 14,4 |
| Difícil (≥ 1800) | 0,2 | 0,4 | 0,2 | 0,5 | 4,6 |
| Escribe jugada legal (texto libre) | – | 0,0 | 2,4 | 2,0 | 86,8 |

Resultado global: 24,7% de los 2.500 puzles resueltos, frente al 0,6% del modelo base. El autor reporta significación estadística con prueba de McNemar pareada (p < 0,01) frente a todos los comparadores, incluido SmolLM3-3B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en bf16 (134,5 M de parámetros), inferior a 0,2 GB en cuantización de 8 bits y en torno a 0,1 GB en 4 bits (estimación teórica; no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada; el modelo cabe holgadamente en GPUs integradas y en CPU.
- Cabe en cualquier GPU consumer e incluso en inferencia exclusiva por CPU; el propio autor lo entrenó en CPU con 4 núcleos.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque el autor no los publica.
- Latencia y throughput: no disponibles de forma oficial; por su tamaño, la latencia esperada es de milisegundos por jugada en GPU y de decenas de milisegundos en CPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion puzles (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAIN-Lab/smollm2-135m-chess | 134,5 M | no disponible | 24,7% | Apache-2.0 | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135 M | no disponible | 0,6% | Apache-2.0 | Hugging Face |
| Gemma 3 270M | 270 M | no disponible | no reportado global; 0,4% en mate en 1 | Gemma license | Hugging Face |
| SmolLM3-3B | 3.000 M | no disponible | no reportado global; 1,5% en mate en 1 | Apache-2.0 | Hugging Face |

La comparación se limita a los datos del benchmark del autor; no se dispone de resultados de otros modelos especializados en ajedrez de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Solo resuelve puzles: no fue entrenado con aperturas, posiciones tranquilas ni partidas completas, por lo que su uso fuera de contextos tácticos es limitado.
- No realiza búsqueda; falla especialmente en combinaciones profundas (4,6% en puzles difíciles de rating ≥ 1800).
- Su capacidad de chat general no se conservó ni se midió; no debe usarse como asistente conversacional.
- Riesgo de alucinación en la generación en texto libre: aunque escribe una jugada legal en el 86,8% de los casos, el 13,2% restante produce salidas no legales o malformadas.
- Sesgos conocidos: no documentados por el autor; el entrenamiento se limita a la base de datos de Lichess, lo que puede introducir sesgos de distribución de posiciones y estilos de juego.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base SmolLM2-135M-Instruct también es Apache-2.0 y los datos son CC0, por lo que no hay restricciones adicionales conocidas.
- Para producción, requiere validación de la jugada generada contra las reglas del ajedrez, ya que el modelo no garantiza legalidad.
- La longitud de contexto no está declarada; prompts con tableros y metadatos extensos podrían exceder la ventana efectiva del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MAIN-Lab/smollm2-135m-chess
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset de puzles: https://huggingface.co/datasets/Lichess/chess-puzzles
- Repositorio MAIN Lab (código de prompt, scoring y benchmark en `chessft/`): no disponible como URL en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
