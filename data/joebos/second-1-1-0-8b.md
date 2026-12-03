# joebos/Second-1.1-0.8B

## Resumen

Second-1.1-0.8B es un modelo de lenguaje especializado en la generación de explicaciones de ajedrez a partir de hechos verificados procedentes de Stockfish y de la posición sobre el tablero. Lo desarrolla el autor independiente joebos como el nivel ligero y rápido de la familia Second, construido mediante un ajuste fino del modelo base Qwen/Qwen3.5-0.8B. Su función no es jugar al ajedrez ni evaluar posiciones por sí mismo, sino transformar datos objetivos ya calculados (evaluación del motor, variantes, rasgos de la posición) en dos a cuatro frases en inglés claro para el usuario.

El modelo resuelve un problema concreto de producto: ofrecer explicaciones de jugadas en una extensión de navegador y en dispositivos de gama baja, donde no cabe un modelo mayor. Con 1.006.672.704 parámetros totales y un peso descargable de aproximadamente 508 MB en cuantización GGUF, está pensado para ejecutarse en el navegador mediante wllama (WASM) dentro de la extensión Second para Chrome.

La relevancia actual reside en su enfoque de "grounding" estricto: el modelo no razona sobre el tablero, sino que verbaliza hechos aportados por el motor, lo que reduce el riesgo de alucinación en un dominio donde los errores factuales son especialmente visibles. La model card reporta métricas sobre un conjunto de evaluación congelado (testset-1.1, 320 ítems) con una tasa de fallo grave del 2,81 % y una precisión de veredicto del 99,48 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.006.672.704 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repo separado (`Second-1.1-0.8B-GGUF`); pesos originales en safetensors; niveles concretos de cuantizacion no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo secundario para wllama WASM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se ajusta de forma supervisada para una tarea acotada: convertir hechos de ajedrez verificados en texto explicativo breve. Las etiquetas del repositorio indican entrenamiento con refuerzo mediante GRPO y DAPO (variantes de optimización de política con recompensas verificables), lo que encaja con el enfoque de recompensa por rúbrica descrito en la model card (Reward v3).

La innovación técnica principal no está en la arquitectura, sino en el pipeline de datos y recompensas: el modelo se entrena contra un conjunto de hechos procedentes de Stockfish y de la posición, y se evalúa con una rúbrica de recompensa (Reward v3) más una rúbrica "debiased" puntuada por un modelo juez (gemini-3.8-flash). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo una fase de DPO separada.

## Capacidades

- Generación de texto breve en inglés (2-4 frases) a partir de hechos de ajedrez aportados por el motor.
- Verbalización de evaluaciones de Stockfish y de rasgos de la posición (veredictos, variantes, errores).
- Formato de salida controlado: la model card reporta un 100 % de longitudes dentro de la banda objetivo.
- Precisión de veredicto alta (99,48 %) sobre el conjunto de evaluación congelado.
- Ejecución en navegador mediante wllama (WASM) con pesos GGUF.
- Integración en extensión de Chrome (repositorio `kleinebossie/second`).
- No se documentan tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Revisión de partidas en el navegador: la extensión Second usa el modelo para explicar en lenguaje llano las jugadas de una partida ya terminada, apoyándose en las evaluaciones de Stockfish y en los hechos de la posición para evitar que el modelo invente valoraciones.
- Dispositivos de gama baja: al ocupar unos 508 MB en GGUF, puede ejecutarse en portátiles modestos o incluso en el navegador sin GPU dedicada, lo que permite ofrecer explicaciones de ajedrez sin infraestructura de servidor.
- Estudio y aprendizaje de ajedrez: el modelo traduce la salida numérica del motor a frases comprensibles para jugadores principiantes o intermedios, señalando por qué una jugada es buena o mala.
- Anotación automática de partidas de Lichess: a partir de los datos de una partida y del análisis del motor, el modelo genera comentarios concisos para cada jugada, útil en visores o plataformas de análisis.
- Generación de resúmenes post-partida: produce un texto breve con los momentos clave de la partida, adecuado para correos, notificaciones o fichas de estudio.
- Filtrado y control de calidad en pipelines de ajedrez: al ser un modelo pequeño y determinista en formato, puede usarse como capa de verbalización en un sistema mayor donde el motor aporta los hechos y el modelo solo redacta.
- Demostraciones educativas de grounding: sirve como ejemplo de modelo pequeño entrenado con RL para tareas de verbalización con hechos verificados, replicable en otros dominios.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre `testset-1.1` (320 ítems, Reward v3):

| Metrica | Valor |
|---|---|
| Tasa de fallo grave (Hard-Fail Rate) | 2,81 % (9/320) |
| Recompensa media (Mean Reward) | 0,9519 |
| Precision de veredicto (Verdict Accuracy) | 99,48 % |
| Longitud dentro de la banda objetivo | 100,0 % |
| Rubrica debiased (gemini-3.8-flash) | 3,54 / 5,0 (119W-122L-79T; 49,53 % LC-WR frente a Second-1.1-2B) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; con 1.006 millones de parámetros, en fp16 ocuparía unos 2 GB, y en cuantizaciones GGUF de 4-8 bits se sitúa en el entorno de 0,5-1 GB (la model card cita ~508 MB de descarga).
- GPU recomendadas: no requiere GPU dedicada para el modo navegador; en servidor, cualquier GPU consumer (RTX 3060 o superior) es suficiente por tamaño.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer actuales e incluso en CPU.
- Opciones de despliegue: wllama (WASM) en navegador, llama.cpp y Ollama mediante el repo GGUF; vLLM y TGI son viables con los pesos safetensors, aunque no se documentan configuraciones específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-0.8B | 1.006 M | no disponible | Explicador de ajedrez con grounding | Apache 2.0 | Hugging Face y GGUF |
| Second-1.1-2B | no disponible | no disponible | Explicador de ajedrez (nivel superior de la misma familia) | no disponible | Referenciado en la model card |
| Qwen/Qwen3.5-0.8B | ~0,8 B | no disponible | Modelo base generalista | no disponible | Hugging Face |

La model card menciona explícitamente a Second-1.1-2B como referencia de comparación en la rúbrica debiased (49,53 % LC-WR), pero no se aportan sus especificaciones completas. No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo verbaliza hechos aportados por el motor; no debe usarse para evaluar posiciones ni jugar al ajedrez por sí mismo.
- Está entrenado únicamente en inglés, lo que limita su uso en otros idiomas.
- No se documentan sesgos específicos, pero al ser un ajuste sobre Qwen3.5-0.8B puede heredar sesgos del modelo base.
- Riesgo de alucinación reducido por el diseño de grounding, pero no eliminado; la model card reporta un 2,81 % de fallos graves en el conjunto de evaluación.
- Diseñado exclusivamente para revisión post-partida: la extensión oficial falla de forma cerrada en partidas en vivo y puzles (`extension/src/lock.ts`), por lo que no debe emplearse como asistencia en juego activo.
- La licencia Apache 2.0 permite uso comercial, pero el uso como ayuda en vivo podría contravenir las normas de fair play de plataformas como Lichess.
- No se detallan la longitud de contexto ni los niveles de cuantización disponibles, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-0.8B
- Pesos GGUF para navegador: https://huggingface.co/joebos/Second-1.1-0.8B-GGUF
- Demo estática: https://huggingface.co/spaces/joebos/second-chess-demo
- Código fuente y extensión de Chrome: https://github.com/kleinebossie/second
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
