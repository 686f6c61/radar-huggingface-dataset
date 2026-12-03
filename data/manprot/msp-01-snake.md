# Manprot/MSP-01-Snake

## Resumen

MSP-01-Snake es un modelo de visión para juegos de tablero desarrollado por el equipo Manprot, publicado el 30 de noviembre de 2026 bajo licencia Apache 2.0. Se trata de una red neuronal convolucional residual (CNN) de tan solo 174.705 parámetros, entrenada desde cero para jugar al Snake en un tablero de 10×10 a partir de rejillas espaciales de visión cenital (top-down). No es un modelo de lenguaje: es un agente de refuerzo especializado en un entorno concreto, con 4 acciones discretas y una puntuación máxima de 97 manzanas.

El modelo se entrenó con 320.000 tableros estratificados muestreados de 1.000.000 de partidas simuladas (2.000 millones de pasos), combinando behavioral cloning sobre un profesor Pro Snake y optimización con PPO. Alcanza un 95,0% de tableros completados (190 de 200) sobre semillas no vistas, con una media de 93,83 manzanas de 97 posibles. La versión 1.2 (MSP-01.2-Snake, 317K parámetros) eleva esa cifra al 99,5% sin muertes por colisión.

Su relevancia es doble: por un lado, demuestra que un modelo de menos de 200K parámetros puede resolver casi por completo un juego con estado parcialmente observable y planificación a largo plazo; por otro, forma parte de una línea de investigación del autor sobre "recursive self-improvement" aplicada a entornos de juego, donde versiones sucesivas se entrenan a partir de las anteriores. El repo ocupa menos de 0,1 GB y los pesos están en Safetensors fp32 (~700 KB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN residual (top-down vision actor-critic) |
| Parámetros totales | 174.705 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: rejilla 4×10×10) |
| Tipos de cuantización | fp32 (Safetensors); no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (pesos), MIT (código de inferencia) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN residual que procesa una rejilla de observación de 4 canales × 10 × 10 celdas (presumiblemente posición de la cabeza, cuerpo, manzana y un canal auxiliar de dirección o paredes) y produce una política sobre 4 acciones discretas (arriba, abajo, izquierda, derecha) junto con una estimación de valor, siguiendo el esquema actor-critic. La cabeza de política se enmascara para impedir el giro de 180° sobre el propio cuerpo, y la evaluación se realiza con selección greedy determinista (argmax).

El entrenamiento combina dos fases: behavioral cloning sobre 320.000 tableros estratificados extraídos de 1.000.000 de partidas de un profesor Pro Snake (que sirve como techo oráculo con 100% de clears), seguido de refinamiento con PPO (Proximal Policy Optimization). El dataset de 2.000 millones de pasos simulados cubre el espacio de estados del tablero 10×10. El autor etiqueta el modelo con "recursive-self-improvement", lo que sugiere que las versiones posteriores (v1.2) se entrenan usando a la v1.0 como fuente adicional de datos o como inicialización, aunque la model card no detalla el mecanismo exacto.

## Capacidades

- Juego autónomo de Snake en tablero 10×10 desde observación visual cenital, sin estado interno explícito.
- Planificación de trayectorias para maximizar cobertura del tablero y evitar autocolisiones.
- Selección de acciones determinista (argmax) con enmascaramiento del movimiento inverso.
- Generalización a semillas no vistas (evaluado en 200 semillas held-out, 80000–80199).
- No soporta tool calling, function calling ni razonamiento multi-paso en lenguaje natural.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del tablero 10×10.

## Casos de uso

- Agente de referencia para entornos Snake: sirve como baseline reproducible (174K parámetros, 95% clears) para comparar nuevos algoritmos de RL en el mismo entorno 10×10.
- Docencia de reinforcement learning: modelo lo bastante pequeño (~700 KB) para entrenar y depurar en un portátil, con métricas claras (manzanas medias, clears, muertes).
- Investigación en behavioral cloning: el pipeline profesor Pro Snake → estudiante CNN es un ejemplo directo de destilación de política en juegos de tablero.
- Pruebas de robustez y generalización: las 200 semillas held-out permiten medir varianza y peor caso (min score 4 en v1.0) en estudios de estabilidad.
- Componente en pipelines de auto-mejora recursiva: la línea MSP-01 → MSP-01.2 documenta cómo una política pequeña puede servir de inicialización o generador de datos para la siguiente versión.
- Benchmark de eficiencia extrema: con 174K parámetros y 95% de clears, es un punto de comparación para estudiar el mínimo de capacidad necesario en tareas de control visual.
- Demo interactiva ligera: al ocupar menos de 1 MB, puede desplegarse en navegador o en dispositivos embebidos para visualizar políticas de juego en tiempo real.

## Benchmarks y rendimiento

Evaluación con selección greedy determinista (argmax con giro de 180° enmascarado) sobre 200 semillas no vistas (80000–80199), tablero 10×10, máximo 97 manzanas.

| Métrica | MSP-01-Snake (174K) | MSP-01.2-Snake (317K) | Profesor Pro C (oráculo) | Aleatorio |
|---|---|---|---|---|
| Manzanas medias (de 97) | 93,83 | 96,74 | 97,00 | 0,15 |
| Tableros completados | 95,0% (190/200) | 99,5% (199/200) | 100,0% | 0,0% |
| Peor semilla (min score) | 4 | 45 | 97 | 0 |
| Muertes por colisión | 9 (dato parcial en la model card) | no disponible en el extracto | 0 | no disponible |

## Requisitos de hardware

- VRAM para inferencia: inferior a 10 MB en fp32; el modelo completo pesa ~700 KB, por lo que cabe en cualquier GPU, CPU o incluso microcontrolador.
- GPU recomendadas: ninguna en particular; funciona en CPU, Raspberry Pi, Jetson Nano o cualquier GPU consumer (RTX 4090, RTX 3060, etc.) sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer y en la mayoría de dispositivos embebidos; no requiere aceleración dedicada.
- Opciones de despliegue: PyTorch nativo (carga directa de Safetensors), exportación a ONNX o TorchScript; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en el orden de microsegundos a milisegundos por paso en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Entorno | Clears | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSP-01-Snake | 174.705 | Snake 10×10 | 95,0% | Apache 2.0 | Hugging Face |
| MSP-01.2-Snake | 317.000 (según model card) | Snake 10×10 | 99,5% | no disponible en el extracto | Hugging Face |
| Profesor Pro C (oráculo) | no disponible | Snake 10×10 | 100,0% | no disponible | Referencia interna del autor |
| Política aleatoria | 0 | Snake 10×10 | 0,0% | no aplica | Baseline |

No se dispone de información sobre otros modelos públicos comparables de Snake 10×10 en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: solo funciona en el entorno Snake 10×10 con la codificación de observación exacta del entrenamiento; no generaliza a otros tableros, juegos ni tareas.
- Riesgo de alucinación no aplica (no genera texto), pero sí de fallo catastrófico: la peor semilla de v1.0 obtiene solo 4 manzanas, lo que indica colapsos puntuales de política.
- El dato de muertes por colisión aparece truncado en la model card ("9..."), por lo que no puede confirmarse la cifra exacta para v1.0.
- No soporta idiomas, texto, tool calling ni agentes multi-paso fuera del juego.
- Licencia Apache 2.0 permite uso comercial de los pesos; el código de inferencia es MIT. No se documentan restricciones adicionales.
- Para producción, conviene usar v1.2 (99,5% clears, peor semilla 45) en lugar de v1.0 si el objetivo es robustez; v1.0 es adecuado como baseline o para investigación.
- El modelo no incluye estado recurrente explícito; depende de la observación completa del tablero en cada paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manprot/MSP-01-Snake
- Versión 1.2: https://huggingface.co/Manprot/MSP-01.2-Snake
- Modelo de chat del mismo autor: https://huggingface.co/Manprot/MP-01-100M-Chat
- Perfil del autor: https://huggingface.co/Manprot
