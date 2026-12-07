# fringewidth/cellbot1

## Resumen

cellbot1 es un modelo vision-language-action (VLA) de robótica desarrollado por fringewidth, obtenido mediante post-entrenamiento de Qwen3-0.6B para controlar un enjambre de aproximadamente 100 robots a partir de instrucciones en lenguaje natural. En cada paso, el modelo lee una instrucción y el estado actual de una rejilla celular de 32×32, y emite una distribución sobre 9 movimientos posibles para cada celda, lo que permite dirigir el enjambre de forma colectiva.

Técnicamente, el modelo no es un transformer completo entrenado desde cero, sino un adaptador LoRA de rango 64 sobre las proyecciones de atención y MLP de Qwen3-0.6B, junto con una proyección de parches, embeddings de posición y una capa de lectura, sumando unos 41M de parámetros entrenables en float16. La rejilla se codifica en 10 canales y se divide en 64 parches de 4×4 celdas, que se proyectan linealmente al tamaño oculto del modelo base y se procesan junto a los tokens de la instrucción.

Su relevancia radica en que demuestra que un modelo base pequeño (0,6B parámetros) puede reutilizarse para control de enjambres mediante adaptación ligera y clonación de comportamiento, con resultados de éxito notables en tareas de navegación y manipulación simple en simulación MuJoCo. El repositorio solo contiene los parámetros entrenados; el modelo base congelado se carga desde su propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-0.6B congelado) + adaptador LoRA rango 64 + proyección de parches y capa de lectura para rejilla celular |
| Parametros totales | ~41M entrenables (LoRA + proyección de parches + embeddings de posición + readout); base Qwen3-0.6B congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (rejilla de 32×32 codificada en 64 parches de 4×4 celdas; instrucción tokenizada) |
| Tipos de cuantizacion | no disponible (pesos en float16) |
| Idiomas soportados | no disponible (instrucciones en inglés en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B congelado y añade un adaptador LoRA de rango 64 sobre cada proyección de atención y MLP, más una proyección lineal de parches, embeddings aprendidos de fila y columna, y una capa de lectura. La rejilla de 32×32 se codifica en 10 canales (robots, muros, máscara de queso y su color RGB, máscara de caja y su color RGB) y se divide en 64 parches de 4×4 celdas. Cada parche se proyecta al tamaño oculto y recibe embeddings de posición. Los tokens de texto atienden causalmente solo al texto, mientras que los tokens de parche atienden a todos los tokens. Una capa lineal mapea el estado oculto final de cada parche a 16 celdas × 9 movimientos, produciendo 9.216 logits en una sola pasada. Cada robot muestrea el movimiento de la celda que ocupa, con classifier-free guidance a escala 2.

El entrenamiento se basa en clonación de comportamiento sobre episodios de expertos programados, mezclados con episodios de juego etiquetados por Claude Haiku 5.5, y una pérdida KL hacia el modelo base congelado sobre texto general, datos de instrucciones y GSM8K. Se usaron aproximadamente 40 horas de tiempo de Kaggle T4. La perplejidad en validación fue de 28,0 al inicio de la última ejecución y 28,2 al final; la pérdida de validación bajó de 0,40 a 0,31 y el entrenamiento se detuvo con la pérdida aún decreciendo.

## Capacidades

- Control de enjambre de ~100 robots mediante instrucciones en lenguaje natural sobre una rejilla celular de 32×32.
- Generación de distribuciones de movimiento por celda (9 movimientos posibles) en una sola pasada forward.
- Interpretación de instrucciones compuestas y secuenciales (por ejemplo, "eat the red cheese", "stop", "move to the top right corner", "clear the board").
- Razonamiento sobre estado espacial codificado en 10 canales (robots, muros, quesos con color, cajas con color).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: limitado al bucle de control paso a paso; no se documenta razonamiento multi-paso explícito.
- Capacidades multilingües: no disponible (ejemplos en inglés).
- Capacidad especial: muestreo con classifier-free guidance (escala 2) y control en tiempo real con reemplazo de instrucciones mientras el enjambre se mueve.

## Casos de uso

- Control de enjambres robóticos en simulación: el modelo recibe el estado de la rejilla y una instrucción, y genera los movimientos de cada robot en cada paso, adecuado para experimentos de coordinación colectiva en MuJoCo con ~100 agentes.
- Navegación colectiva hacia objetivos: instrucciones como "move to the top right corner" o "go into the blue box" permiten dirigir el enjambre a regiones concretas, útil para estudiar formación y agregación.
- Recolección selectiva de objetos: instrucciones como "eat the red cheese" o "eat either yellow or purple" permiten tareas de recogida condicionada por color, aplicable a escenarios de clasificación y limpieza.
- Limpieza de tablero: la instrucción "clear the board of cheese" sirve para tareas de recogida exhaustiva, útil en benchmarks de cobertura y eficiencia.
- Investigación en clonación de comportamiento y post-entrenamiento: el modelo sirve como caso de estudio de adaptación LoRA sobre un LLM pequeño para control embodied, con pérdida KL que preserva capacidades del modelo base.
- Prototipado rápido de políticas de enjambre: la librería `cellbot` permite cargar la política, muestrear y simular en pocas líneas, adecuado para iterar sobre familias de instrucciones y escenas generadas.
- Evaluación de robustez ante cambio de instrucción en tiempo real: el modelo admite reemplazar la instrucción mientras el enjambre sigue moviéndose, útil para estudiar adaptabilidad y latencia de conmutación.

## Benchmarks y rendimiento

Resultados de éxito por instrucción (8 escenas nuevas por instrucción; éxito si el checker se satisface y no se come queso no solicitado):

| Instrucción | MuJoCo | Grid |
|---|---|---|
| eat the red cheese | 8/8 | 7/8 |
| eat either yellow or purple | 7/8 | 7/8 |
| clear the board of cheese | 7/8 | 6/8 |
| go into the blue box | 7/8 | 8/8 |
| move left | 7/8 | 7/8 |

Secuencia de cinco instrucciones sobre 24 escenas nuevas: las cinco instrucciones se completaron en 12 ejecuciones y la última en 21, tanto en MuJoCo como en la rejilla.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador entrenable es de ~41M parámetros en float16 (~82 MB), más el modelo base Qwen3-0.6B congelado; en float16 el conjunto cabe holgadamente en GPUs de consumo (menos de 2 GB para el base en fp16, más overhead de activaciones y rejilla).
- GPU recomendadas: cualquier GPU con soporte CUDA; el ejemplo de uso admite `cuda`, `mps` y `cpu`. Para simulación MuJoCo con ~100 robots se recomienda GPU dedicada (por ejemplo, RTX 3060 o superior) para mantener throughput.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo base y del adaptador.
- Opciones de despliegue: la librería propia `cellbot` (instalación vía `pip install git+https://github.com/fringewidth/cellbot`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. El entrenamiento usó ~40 horas de Kaggle T4.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un adaptador específico para control de enjambre sobre Qwen3-0.6B, sin benchmarks públicos frente a otras políticas VLA o modelos de robótica.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cellbot1 | ~41M entrenables + Qwen3-0.6B congelado | no disponible | ver tabla de resultados | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Todo el entorno es simulado sobre una rejilla de 32×32; no se documenta transferencia a robots físicos.
- El modelo solo ve el fotograma actual (sin memoria temporal explícita), lo que limita tareas que requieren historial.
- Los quesos en esquinas o bolsillos estrechos son difíciles de rodear.
- Empujar un queso a un lugar elegido es débil: en 32 tareas nuevas, empujó un queso a la esquina más cercana solicitada en 4, y movió un queso al menos 2 celdas en una dirección nombrada sin comerlo en 5.
- Idiomas soportados no documentados; los ejemplos de instrucciones están en inglés.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; el modelo genera distribuciones de movimiento, no texto libre en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene su propia licencia que debe verificarse por separado.
- El entrenamiento se detuvo con la pérdida de validación aún decreciendo, lo que sugiere margen de mejora con más cómputo.

## Enlaces

- Hugging Face: https://huggingface.co/fringewidth/cellbot1
- Demo en vivo: https://cellbot.hrishik.me
- Código: https://github.com/fringewidth/cellbot
- Detalles de entrenamiento: https://github.com/fringewidth/cellbot/blob/main/docs/TRAINING.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
