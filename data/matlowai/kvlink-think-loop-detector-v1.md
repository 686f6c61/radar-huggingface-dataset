# MATLOWAI/kvlink-think-loop-detector-v1

## Resumen

KVDeck Think-Loop Micro-Detector v1 es un micromodelo de 1.345 parámetros en FP32 (5,25 KiB) desarrollado por MATLOWAI que detecta en tiempo real bucles de razonamiento no verbatim ("doubt-spirals") dentro de flujos de etiquetas think, sin truncar trazas de razonamiento largas y productivas. Se trata de un MLP de tres capas (24 → 32 → 16 → 1) que opera sobre estadísticas de logprobs, es agnóstico al tokenizador, al modelo y al motor de inferencia, y no consume FLOPs de GPU.

El proyecto nació en diciembre de 2026 con el nombre KVLink y se renombró a KVDeck para evitar colisiones con el trabajo de Yang et al. (NeurIPS 2025, arXiv:2502.16002); el slug del repositorio en Hugging Face conserva el nombre antiguo por compatibilidad. Es un prototipo de investigación temprano, explícitamente no listo para producción: los pesos v1 se calibraron únicamente sobre Qwen4-35B-A3B en trayectorias SWE-bench de Python (196 ejecuciones sobre django, sympy y requests), y la generalización a otras familias de modelos, lenguajes o cargas de producción no está demostrada.

Su relevancia actual radica en que los modelos de razonamiento modernos rara vez caen en repeticiones verbatim una vez corregidos los bugs de tokenización, pero sí pueden entrar en espirales de duda especulativas que agotan la ventana de contexto. Este detector ofrece una red de seguridad en tiempo de ejecución (4,15 µs/token amortizado en Rust puro) que complementa una capa preventiva basada en LoRA/DPO.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP: 24 → 32 (ReLU) → 16 (ReLU) → 1 (Sigmoid) |
| Parámetros totales | 1.345 (FP32) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre ventanas de logprobs, no sobre contexto de modelo) |
| Tipos de cuantización | no disponible (pesos en FP32, 5.380 B; 5.572 B con estadísticas z-score) |
| Idiomas soportados | no disponible (agnóstico al tokenizador) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (implementación custom; referencia en Rust y Python) |

## Arquitectura y entrenamiento

El modelo es un perceptrón multicapa de tres capas con activaciones ReLU y salida sigmoide, con 1.345 pesos FP32 (5,25 KiB) más 48 estadísticas z-score en FP32 (5.572 B en total). La inferencia está implementada en Rust puro con cero asignaciones en heap en el forward pass del MLP y cero FLOPs de GPU, con un coste amortizado de 4,15 µs/token a partir de 12.288 tokens de razonamiento.

Los pesos v1 se ajustaron exclusivamente sobre Qwen4-35B-A3B en trayectorias SWE-bench de Python: 196 ejecuciones de django, sympy y requests, con un conjunto eval12 de 12 tareas y un conjunto ood28 de 28 tareas no vistas a una sola semilla. El autor indica que la calibración actual es estrecha y poco probada, y que está investigando cabezas intercambiables en caliente por lenguaje de 5,25 KiB (Python, JS/TS, Rust), comprobaciones entre modelos (como el denso Qwen3.8-27B) y suites agénticas de mayor tamaño (FeatureBench-Lite, Terminal-Bench 2.1, Aider Polyglot). No se detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO en este detector.

## Capacidades

- Detección en tiempo real de espirales de razonamiento no verbatim dentro de flujos de etiquetas think.
- Agnóstico al tokenizador, al modelo y al motor de inferencia.
- Integración nativa en Rust dentro de Flare/Helios, guardia SSE puro en Python sin dependencias para vLLM, SGLang, llama-server y cualquier API OpenAI que exponga logprobs=true y top_logprobs=20.
- Referencia independiente en Rust sin crates y hook de sampler en C++ para llama.cpp.
- Recalibración en menos de 10 segundos en CPU mediante script incluido.
- Verificación por tarea incluida (vectores de verificación por tarea).
- No realiza generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es un clasificador binario de bucle.

## Casos de uso

- Guardia en tiempo de ejecución para agentes de código: el detector se inserta en el bucle de decodificación de un agente que resuelve tareas SWE-bench y corta la generación cuando detecta una espiral de duda, evitando timeouts de 65.536 tokens. En las pruebas del autor eliminó los cortes en vivo OOD (4/28 → 0/28) manteniendo Pass@1 en 16/28 frente a 15/28.
- Ahorro de tokens en razonamiento largo: en espirales no verbatim de 65k tokens, el detector permitió rescates entre 2,50× y 2,57× más rápidos, ahorrando entre 27,6k y 40,0k tokens desperdiciados y produciendo parches limpios en lugar de timeouts vacíos.
- Protección de trazas productivas: con 145/145 trayectorias pasantes preservadas y 0 falsos disparos en la validación LOTO, eval12 y OOD emparejado A/B, el modelo puede usarse como red de seguridad sin penalizar razonamientos largos legítimos (incluida una traza de 58,3k tokens en django__django-15930).
- Despliegue en servidores OpenAI-compatibles: mediante el guardia SSE en Python puro se puede monitorizar cualquier endpoint que exponga logprobs con top_logprobs=20, sin modificar el servidor de inferencia ni consumir GPU.
- Integración en llama.cpp: el hook de sampler en C++ permite aplicar la política de corte directamente en el muestreo local, útil para despliegues en CPU o en entornos con GPU limitada.
- Auditoría e investigación reproducible: el repositorio incluye todos los tensores de pesos, la implementación de referencia, el script de recalibración y los vectores de verificación por tarea, lo que permite reproducir y auditar los resultados sobre trazas propias.
- Capa 2 de una pila de eficiencia de razonamiento: combinado con la capa preventiva LoRA/DPO (kvlink-glue-dpo-qwen4-35b-a3b), el detector cubre la cola larga de sobre-razonamiento que la capa preventiva no elimina.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Trayectorias pasantes preservadas (LOTO 54 folds + eval12 + OOD A/B) | 145/145 (100%), 0 falsos disparos |
| Trayectorias pasantes preservadas en OOD en vivo (28 tareas) | 16/16, incluida traza de 58,3k tokens |
| Cortes offline de 65k detectados | 15/18 (83,3%) |
| Cortes en vivo OOD | 4/28 → 0/28 |
| Pass@1 en OOD en vivo | 16/28 frente a 15/28 del baseline |
| Aplicación de parches | 28/28 |
| Rescates en espirales no verbatim de 65k | 2,50×–2,57× más rápidos, 27,6k–40,0k tokens ahorrados |
| Recall de espirales lentas | 19/42 (conservador con una sola cabeza global) |
| Coste de inferencia | 4,15 µs/token amortizado en Rust puro, 0 FLOPs de GPU |
| Cero disparos en 5 stacks (Paper #2) | 212/213 (99,5%) |

## Requisitos de hardware

- VRAM estimada: 0 bytes en GPU (el forward pass del MLP corre en CPU con 0 FLOPs de GPU; 5,25 KiB de pesos en memoria).
- GPU recomendadas: no aplica para el detector; puede ejecutarse en cualquier CPU junto al modelo de razonamiento que se esté monitorizando (los demos del autor usan GPU Blackwell y H20 para el sistema completo KVDeck).
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU, al ser un micromodelo de 1.345 parámetros.
- Opciones de despliegue: Flare/Helios (Rust nativo), guardia SSE en Python puro para vLLM, SGLang, llama-server y APIs OpenAI con logprobs, referencia Rust sin crates y hook de sampler en C++ para llama.cpp.
- Latencia y throughput: 4,15 µs/token amortizado a partir de 12.288 tokens de razonamiento; recalibración en menos de 10 segundos en CPU.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la información disponible. El detector se posiciona frente a los rompe-bucles basados en n-gramas repetidos (que buscan tramos verbatim idénticos, por ejemplo 24 tokens repetidos 6 veces), que según el autor fallan ante espirales de duda no verbatim. La única referencia cercana es el trabajo de Yang et al. (NeurIPS 2025, arXiv:2502.16002), que motivó el renombrado del proyecto y con el que no se ofrece comparación de rendimiento.

| Modelo | Tipo | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| KVDeck Think-Loop Micro-Detector v1 | MLP detector de bucles | 1.345 | Apache 2.0 | Hugging Face + GitHub (prototipo) |
| Rompe-bucles por n-gramas verbatim | Heurística | no aplica | no aplica | Implementaciones diversas |
| Yang et al. (arXiv:2502.16002) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado experimental: prototipo de investigación temprano, explícitamente no listo para producción.
- Calibración estrecha: los pesos v1 se ajustaron solo sobre Qwen4-35B-A3B y trayectorias SWE-bench de Python; no está probado en otras familias de modelos, lenguajes distintos de Python ni cargas de producción.
- Recall conservador en espirales lentas: 19/42 con una sola cabeza global.
- Riesgo de falsos negativos fuera del dominio de calibración; el autor está evaluando cabezas por lenguaje y comprobaciones entre modelos.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica al no generar texto; el riesgo es de clasificación errónea (falso positivo o falso negativo).
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso.
- Dependencia de logprobs: el guardia SSE requiere que el endpoint exponga logprobs=true y top_logprobs=20.
- El repositorio en Hugging Face conserva el slug kvlink pese al renombrado a KVDeck; los identificadores internos kvlink se mantienen por compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/kvlink-think-loop-detector-v1
- Repositorio GitHub: https://github.com/matlowai/KVDeck
- Showcase del proyecto: https://matlowai.github.io/KVDeck/
- Notebook Colab: https://colab.research.google.com/github/matlowai/KVDeck/blob/main/examples/kvlink_midbus_yoink_playground.ipynb
- Modelo complementario (capa preventiva LoRA/DPO): https://huggingface.co/MATLOWAI/kvlink-glue-dpo-qwen4-35b-a3b
- Paper de referencia (Yang et al., NeurIPS 2025): https://arxiv.org/abs/2502.16002
- Modelo auxiliar de dirección local: https://huggingface.co/MATLOWAI/H3-Dials
