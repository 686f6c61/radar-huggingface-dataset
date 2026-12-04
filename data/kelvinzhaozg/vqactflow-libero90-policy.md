# kelvinzhaozg/VQActFlow-LIBERO90-Policy

## Resumen

VQActFlow-LIBERO90-Policy es una política de control robótico (visión-lenguaje-acción) desarrollada por Zhigen Zhao y colaboradores, publicada como parte del trabajo *VQActFlow: Vector-Quantized Action Mode Steering for Multi-Task Robot Manipulation* (arXiv:2606.21600). El modelo resuelve el problema de manipulación robótica multi-tarea: dado un par de imágenes de cámara, el estado del robot y una instrucción en lenguaje natural, predice una secuencia de acciones motoras para completar la tarea descrita. Está entrenado específicamente sobre el conjunto de demostraciones LIBERO-90, un benchmark de manipulación con 90 tareas distintas.

La innovación central es el uso de *flow matching* variacional sobre el codebook de un tokenizador de acciones VQVAE congelado. Un transformer DiT predice distribuciones categóricas sobre los índices del codebook, transportadas mediante una ODE continua, y los códigos decodificados producen un *chunk* de 32 pasos de acción (de los cuales se ejecutan 16). El modelo se condiciona en dos vistas de cámara (agente y muñeca, 128×128), un estado robótico de 8 dimensiones sobre 2 pasos de observación y la instrucción de lenguaje codificada por un CLIP ViT-B/32 congelado.

Con 287,8 millones de parámetros y un repositorio de 1,2 GB, es un checkpoint de investigación orientado a evaluación reproducible en el protocolo de la Tabla I del paper. Su relevancia radica en que combina cuantización vectorial de acciones con flow matching y guiado por clasificador (CFG), además de un crítico de factibilidad opcional que eleva la tasa de éxito de 72,3 % a 80,5 % en LIBERO-90.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 12 capas con flow matching variacional sobre codebook VQVAE; encoders ResNet-18 por cámara; encoder de texto CLIP ViT-B/32 congelado |
| Parametros totales | 287.857.095 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado a 2 pasos de observación y una instrucción de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones de lenguaje vía CLIP ViT-B/32, presumiblemente inglés por el benchmark LIBERO) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La política sigue un esquema de *flow matching* variacional sobre un codebook discreto. Un tokenizador VQVAE de acciones (congelado durante el entrenamiento de la política) define un espacio de códigos discretos; el DiT, con 12 capas, tamaño oculto 1024 y 8 cabezas de atención, predice distribuciones categóricas sobre los índices del codebook que son transportadas por una ODE continua. Los códigos decodificados generan un *chunk* de 32 pasos de acción, de los cuales se ejecutan los primeros 16. Cada vista de cámara pasa por un encoder ResNet-18 con *spatial softmax*; el estado robótico de 8 dimensiones se incorpora sobre 2 pasos de observación y la instrucción se codifica con un CLIP ViT-B/32 congelado. En inferencia se aplica *classifier-free guidance* (CFG) con una tasa de *condition-drop* de 0,1 durante el entrenamiento, y opcionalmente un crítico de factibilidad que guía el flujo.

El entrenamiento se realizó durante 500.000 pasos con tamaño de lote 128, optimizador AdamW (lr 1e-4, weight decay 1e-6), schedule coseno con 500 pasos de calentamiento y semilla 1000. Los datos provienen de las demostraciones de LIBERO-90 convertidas al formato LeRobot (dataset `kelvinzhaozg/libero_90`). El checkpoint incluye los pesos del VQVAE, aunque el repositorio del VQVAE debe ser accesible al construir la política. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del benchmark LIBERO-90.

## Capacidades

- Control robótico de manipulación multi-tarea condicionado por instrucciones en lenguaje natural.
- Predicción de secuencias de acción (*action chunks*) de 32 pasos con ejecución de 16.
- Percepción visual multimodal a partir de dos vistas de cámara (agente y muñeca) a 128×128.
- Integración de estado propioceptivo del robot (8 dimensiones sobre 2 pasos).
- *Classifier-free guidance* ajustable en inferencia para modular la fidelidad a la instrucción.
- Guiado opcional por un crítico de factibilidad para descartar trayectorias no viables.
- No dispone de tool calling, function calling ni capacidades de agente en el sentido de LLM.
- Capacidades multilingües: no disponible (depende del encoder CLIP y del benchmark, presumiblemente inglés).
- No dispone de *thinking mode*, visión general, audio ni generación de texto libre.

## Casos de uso

- Evaluación reproducible en el benchmark LIBERO-90: el checkpoint reproduce las filas de la Tabla I del paper con el protocolo de 20 episodios por tarea y semilla de evaluación 1000, lo que permite comparar variantes de CFG y crítico de forma controlada.
- Investigación en *flow matching* discreto para robótica: sirve como referencia para estudiar la combinación de cuantización vectorial de acciones con transporte ODE en políticas viso-lenguaje-acción.
- Ablación del crítico de factibilidad: permite medir el impacto de la guía por crítico (de 72,3 % a 74,3 % con CFG 1.0; de 77,6 % a 80,5 % con CFG 2.0) en un entorno estandarizado.
- Estudio de *action chunking*: el modelo predice 32 pasos y ejecuta 16, útil para analizar el equilibrio entre horizonte de predicción y reactividad en manipulación.
- Base para *fine-tuning* en tareas de manipulación propias: al estar en formato LeRobot y licencia Apache 2.0, puede adaptarse a nuevos conjuntos de demostraciones con el código de VQActFlow.
- Prototipado de pipelines de evaluación robótica: el script `scripts/eval.py` con `--env.type=libero` facilita integrar el modelo en flujos automatizados de *benchmarking*.

## Benchmarks y rendimiento

Resultados publicados en la model card para LIBERO-90 (Tabla I del paper), tasa de éxito en porcentaje:

| Peso CFG | Peso del critico (λ) | Tasa de exito (%) |
|---|---|---|
| 1.0 | 0 | 72.3 |
| 1.0 | 1.0 | 74.3 |
| 2.0 | 0 | 77.6 |
| 2.0 | 1.0 | 80.5 |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros), por no ser aplicables a este tipo de política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 287,8 M de parámetros en precisión completa (fp32) el peso ronda 1,15 GB, y en fp16/bf16 aproximadamente 0,58 GB, a lo que hay que sumar los encoders ResNet-18, el CLIP ViT-B/32 congelado y los buffers del VQVAE.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una GPU consumer moderna (RTX 3090, RTX 4090) debería ser suficiente para inferencia, aunque no se confirma.
- Cabe en GPU consumer: probablemente sí por el número de parámetros, pero no confirmado en la documentación.
- Opciones de despliegue: el código de VQActFlow (`github.com/zhigenzhao/VQActFlow`) con el extra `[libero]`; no es compatible con LeRobot estándar ni con vLLM, llama.cpp u Ollama, al tratarse de una política robótica con tipos de política personalizados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VQActFlow-LIBERO90-Policy | 287,8 M | no disponible | 72,3–80,5 % en LIBERO-90 | Apache 2.0 | Hugging Face + código VQActFlow |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos de política robótica (por ejemplo, variantes de diffusion policy o flow policy sobre LIBERO) que permitan una comparación rigurosa de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de propósito general ni un LLM; solo produce acciones motoras condicionadas a observaciones e instrucciones del dominio LIBERO.
- Entrenado exclusivamente sobre LIBERO-90; el rendimiento fuera de ese benchmark o en robots reales no está validado en la información disponible.
- Requiere el código de VQActFlow y tipos de política personalizados; no funciona con LeRobot estándar, lo que limita su integración directa en pipelines existentes.
- El repositorio del VQVAE debe ser accesible al construir la política, aunque los pesos estén incluidos en el checkpoint.
- Riesgo de alucinación en el sentido de trayectorias no viables: mitigado parcialmente por el crítico de factibilidad, pero no eliminado.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con demostraciones de LIBERO-90, puede heredar sesgos de distribución de ese dataset.
- Limitaciones de idioma: no disponible; el encoder CLIP ViT-B/32 y el benchmark sugieren instrucciones en inglés, sin confirmación.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación en entornos reales desaconseja su uso en producción sin evaluación adicional.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kelvinzhaozg/VQActFlow-LIBERO90-Policy
- Tokenizador VQVAE: https://huggingface.co/kelvinzhaozg/VQActFlow-LIBERO90-VQVAE
- Crítico de factibilidad: https://huggingface.co/kelvinzhaozg/VQActFlow-LIBERO90-Critic
- Dataset LIBERO-90 en formato LeRobot: https://huggingface.co/datasets/kelvinzhaozg/libero_90
- Código de VQActFlow: https://github.com/zhigenzhao/VQActFlow
- Paper: https://arxiv.org/abs/2606.21600
- Benchmark LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
