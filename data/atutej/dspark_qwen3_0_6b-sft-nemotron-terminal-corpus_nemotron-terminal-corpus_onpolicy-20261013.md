# atutej/dspark_qwen3_0_6b-sft-nemotron-terminal-corpus_nemotron-terminal-corpus_onpolicy-20261013

## Resumen

DSpark es un modelo borrador (*drafter*) de decodificación especulativa diseñado para acelerar la inferencia del modelo objetivo `atutej/sft_qwen3_0_6b_nemotron-terminal-corpus-20261011`, un Qwen3-0.6B afinado sobre el corpus Nemotron-Terminal. Lo desarrolla el usuario de Hugging Face `atutej` y se entrena con la librería `speculators` (fork propio, rama `nemotron-terminal-preset`). No es un modelo conversacional autónomo: su única función es proponer tokens candidatos que el modelo objetivo verifica, reduciendo el coste por token generado sin alterar la distribución de salida del modelo grande.

El borrador emplea bloques de 8 tokens, 3 capas y un vocabulario reducido de 32.000 entradas, con 130,4 millones de parámetros totales según los pesos en safetensors. Se entrenó en línea (*on-policy*) sobre los estados ocultos del modelo objetivo, servidos por vLLM a través de Mooncake, con una longitud de secuencia de 16.384 tokens.

Su relevancia es práctica: en la validación *teacher-forced* alcanza una tasa de aceptación de 0,7605 y una longitud media aceptada de 5,73 tokens por paso, lo que implica una aceleración teórica significativa en la generación. Está orientado a cargas de trabajo de terminal y agentes de código, no a uso general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificación especulativa (DSpark), 3 capas, bloque de 8 tokens, cabeza Markov de rango 256, cabeza de confianza |
| Parámetros totales | 130.381.441 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code`, requiere `DSparkSpeculatorConfig` de la librería `speculators`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de tipo DSpark con tres capas y bloques de 8 tokens. Incorpora una cabeza Markov de rango 256 (variante *vanilla*) y una cabeza de confianza que estima la probabilidad de aceptación por posición. El vocabulario del borrador está reducido a 32.000 entradas para abaratar el coste de cada propuesta. El `config.json` apunta a un `config.py` con la clase `DSparkSpeculatorConfig`, provista por la librería `speculators`; sin esa dependencia instalada el modelo no carga.

El entrenamiento es en línea: los estados ocultos del modelo objetivo se transmiten mediante vLLM y Mooncake, y el borrador se ajusta sobre ellos. Los hiperparámetros son longitud de secuencia 16.384, máximo de 6.144 anclas, tasa de aprendizaje 3e-4 y una época, con una función de pérdida compuesta de entropía cruzada (peso 0,1) y divergencia total variation (peso 0,9). Los datos provienen de `nvidia/Nemotron-Terminal-Corpus` (muestra sembrada de 100.000 conversaciones), cuyas respuestas fueron regeneradas turno a turno por el propio modelo objetivo (*target generation*), de modo que el borrador aprende la distribución real de producción del modelo grande.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa en bloques de hasta 8 posiciones.
- Estimación de confianza por posición para decidir la longitud de la propuesta aceptada.
- Predicción de los estados ocultos del modelo objetivo Qwen3-0.6B afinado en Nemotron-Terminal.
- Especialización en texto de terminal, comandos y flujos de trabajo de agentes de código.
- No soporta *tool calling* ni razonamiento autónomo: no es un modelo de chat.
- No dispone de capacidades multimodales, de audio ni de visión.
- No se han documentado capacidades multilingües específicas.

## Casos de uso

- Aceleración de inferencia en producción: desplegado junto al modelo objetivo mediante el fork de vLLM de Marin con `method: dspark`, permite servir el modelo Qwen3-0.6B con hasta 8 tokens propuestos por paso y una aceptación media de 5,73 tokens, reduciendo el coste por token generado.
- Agentes de terminal y automatización de shell: al estar entrenado sobre Nemotron-Terminal-Corpus, el borrador acierta especialmente en la sintaxis de comandos y salidas de terminal, lo que lo hace adecuado para asistentes que generan y ejecutan órdenes.
- Reducción de latencia en asistentes de código interactivos: con una ventana de 16.384 tokens cubre sesiones de edición de ficheros y contexto de repositorio de tamaño medio, manteniendo tiempos de respuesta bajos en GPUs de gama media.
- Servicio de alto rendimiento con vLLM: integrado en el pipeline de vLLM, permite aumentar el *throughput* de un modelo pequeño sin reentrenarlo ni cambiar su distribución de salida.
- Evaluación de técnicas de decodificación especulativa: sirve como referencia reproducible para comparar DSpark frente a otros métodos (EAGLE, Medusa, decodificación especulativa clásica) sobre un dominio concreto.
- Investigación sobre entrenamiento *on-policy* de borradores: el modelo documenta el flujo completo (estados ocultos transmitidos por vLLM y Mooncake, pérdida combinada CE/TV, cabeza de confianza) y puede reutilizarse como base para experimentos con otros corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas de validación *teacher-forced* sobre filas de la distribución de entrenamiento:

| Métrica | Valor |
|---|---|
| Pérdida total (epoch) | 0,2881 |
| Pérdida CE (epoch) | 0,3684 |
| Pérdida TV (epoch) | 0,0969 |
| Tasa de aceptación (epoch) | 0,7605 |
| Longitud aceptada media (epoch) | 5,7321 |
| Acierto completo del bloque (epoch) | 0,7730 |
| Acierto posición 0 | 0,9052 |
| Acierto posición 1 | 0,8637 |
| Acierto posición 2 | 0,8248 |
| Acierto posición 3 | 0,7875 |
| Acierto posición 4 | 0,7514 |
| Acierto posición 5 | 0,7170 |
| Acierto posición 6 | 0,6835 |
| Acierto posición 7 | 0,6498 |
| Longitud aceptada esperada (EAL) | 5,9185 |
| Pérdida de confianza (epoch) | 0,1640 |
| Error absoluto de confianza (epoch) | 0,1335 |
| Media de confianza predicha (epoch) | 0,7604 |
| Sesgo de producto acumulado de confianza (epoch) | -0,0148 |

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador tiene 130,4 millones de parámetros; en bfloat16 ocupa aproximadamente 0,26 GB, más el coste de caché KV de 3 capas con contexto de hasta 16.384 tokens. El modelo objetivo Qwen3-0.6B añade unos 1,2 GB en bfloat16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el conjunto objetivo + borrador en bfloat16; A100, H100 o RTX 4090 para despliegues de alto *throughput*.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB), siempre que se use el fork de vLLM compatible.
- Opciones de despliegue: exclusivamente el fork de vLLM de Marin con soporte para `method: dspark`; no hay soporte documentado en llama.cpp, Ollama ni TGI.
- Latencia y *throughput* estimados: no disponibles de forma medida; la longitud aceptada media de 5,73 tokens por paso sugiere una reducción teórica del número de pasos de decodificación de hasta 6-7 veces frente a la generación autorregresiva estándar, aunque el beneficio real depende del modelo objetivo y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de aceptación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atutej/dspark_qwen3_0_6b (este) | 130,4 M | 16.384 | 0,7605 | no disponible | Hugging Face |
| Borradores EAGLE para Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |
| Medusa heads para Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos comparables de otros borradores DSpark sobre el mismo modelo objetivo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona emparejado con el modelo objetivo `atutej/sft_qwen3_0_6b_nemotron-terminal-corpus-20261011`; con otro modelo los estados ocultos no coinciden y la aceptación caerá.
- Requiere el fork de vLLM de Marin y la librería `speculators` (rama `nemotron-terminal-preset`); sin ellas no se puede cargar.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no documentados: el entrenamiento se limita a Nemotron-Terminal-Corpus, por lo que el rendimiento fuera del dominio de terminal y código es incierto.
- Las métricas de aceptación son *teacher-forced* sobre la distribución de entrenamiento; en producción con entradas fuera de distribución la tasa de aceptación será menor.
- No corrige errores del modelo objetivo: si el modelo grande alucina, el borrador propagará la misma salida.
- Solo se ha publicado un *checkpoint* (el mejor por validación, que coincide con el último), sin variantes cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atutej/dspark_qwen3_0_6b-sft-nemotron-terminal-corpus_nemotron-terminal-corpus_onpolicy-20261013
- Modelo base (objetivo): https://huggingface.co/atutej/sft_qwen3_0_6b_nemotron-terminal-corpus-20261011
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Librería `speculators` (fork del autor, rama `nemotron-terminal-preset`): no disponible como URL directa en la información proporcionada
