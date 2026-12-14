# lorn666/maxrl_smollm2_360m_gsm8k_checkpoints

## Resumen
Este repositorio contiene los checkpoints intermedios y finales de una reproducción del experimento SmolLM2-360M-Instruct sobre GSM8K descrito en el artículo *Maximum Likelihood Reinforcement Learning* (MaxRL; Tajwar, Zeng et al., arXiv:2602.02710). No es un modelo nuevo desde cero: parte de SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros desarrollado por Hugging Face, y lo afina mediante aprendizaje por refuerzo sobre problemas de aritmética de GSM8K.

El interés del repositorio es doble. Por un lado, publica 30 checkpoints independientes (cada 50 pasos, de 50 a 1500) en bf16 safetensors, lo que permite estudiar la dinámica del entrenamiento RL paso a paso en lugar de disponer solo del modelo final. Por otro, sirve como reproducción verificable del método MaxRL, cuya contribución principal es sustituir el objetivo de policy gradient habitual por uno de máxima verosimilitud sobre las trayectorias correctas.

El modelo final (`global_step_1500`) eleva el pass@1 en GSM8K-Platinum del 6,8 % del modelo base al 33,6 %, a costa de un ligero descenso del pass@32 (0,467 a 0,589, con pico en 0,684 en el paso 600). Es un modelo de investigación, en inglés y orientado exclusivamente a razonamiento matemático de primaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-360M-Instruct) |
| Parametros totales | 360 M (aproximado, heredado del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens de respuesta como maximo durante entrenamiento; contexto nativo del modelo base no indicado en la informacion disponible |
| Tipos de cuantizacion | pesos publicados en bf16 safetensors; no se documentan cuantizaciones GGUF/INT8 en el repositorio |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), un subdirectorio `global_step_N/` por checkpoint |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base SmolLM2-360M-Instruct: un transformer decoder-only denso con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos. Sobre él se aplica un proceso de RL con el objetivo MaxRL, que en lugar de optimizar la recompensa esperada con ventajas normalizadas clásicas usa una ventaja `A = (r - mean) / (mean + 1e-6)` calculada sobre 128 rollouts por prompt. La actualización es totalmente on-policy: un paso por batch, sin ratio de importancia, sin clipping y sin términos de KL ni de entropía.

Los datos de entrenamiento son los 7.473 problemas del split de entrenamiento de GSM8K. Cada paso procesa 256 prompts con 128 rollouts cada uno (32.768 rollouts por paso), con temperatura 1.0 durante el muestreo. La recompensa es binaria, verificada con Math-Verify contra la respuesta de referencia. Se entrenó durante 1.500 pasos (unas 51 épocas) con AdamW, learning rate constante de 1e-5, weight decay 0.01 y grad clip 1.0, sobre 8 GPU NVIDIA GH200 repartidas en dos nodos. La implementación usa verl con FSDP2 para el entrenamiento y vLLM para generar los rollouts; la única desviación respecto al código original de MaxRL es que la pérdida policy-gradient se normaliza por el total de tokens de respuesta del paso completo, no por micro-batch. Los prompts de entrenamiento y evaluación siguen el formato de la pregunta seguida de "Let's think step by step and output the final answer within \boxed{}", aplicando la plantilla de chat del modelo.

## Capacidades
- Generación de texto en inglés con plantilla de chat instruct.
- Razonamiento matemático de nivel escolar (problemas de aritmética tipo GSM8K) con cadena de pensamiento y respuesta final en formato `\boxed{}`.
- Resolución de problemas verbales de varios pasos, con mejora sustancial frente al modelo base en pass@1.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la cadena de pensamiento matemática.
- Capacidad multilingüe limitada al inglés según la model card.
- No dispone de visión, audio, modo thinking explícito ni otras capacidades especiales.

## Casos de uso
- Investigación sobre aprendizaje por refuerzo: comparar la evolución de 30 checkpoints intermedios permite analizar cómo cambia la política paso a paso, incluido el fenómeno de sobreajuste visible entre los pasos 600 y 1500.
- Reproducción de resultados académicos: sirve para validar la implementación de MaxRL frente a las cifras del artículo y del repositorio oficial, con los hiperparámetros documentados.
- Evaluación de técnicas de RL para modelos pequeños: con 360 M de parámetros, el coste de experimentar es bajo y permite probar variantes del objetivo, del normalizado de pérdida o del esquema de rollouts.
- Tutor de aritmética básica en inglés: el modelo final resuelve problemas verbales de primaria con pass@1 del 33,6 % y pass@32 del 58,9 %, útil como componente educativo con verificación externa de la respuesta.
- Generación de datos sintéticos de razonamiento matemático: los rollouts correctos del modelo pueden filtrarse y reutilizarse para destilación o para entrenar verificadores.
- Estudio de calibración y diversidad: el contraste entre pass@1 y pass@32 en cada checkpoint permite analizar el equilibrio entre precisión individual y cobertura de la distribución de respuestas.
- Prototipado en hardware modesto: al ser un modelo de 360 M, cabe en GPU de consumo y permite iterar en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento
Evaluación sobre GSM8K-Platinum (1.209 problemas), temperatura 0,6, top-p 0,95, 32 muestras por pregunta. pass@1 es la media de acierto sobre las 32 muestras; pass@32 es la estimación bootstrap `best@32` de verl.

| Paso | pass@1 | pass@32 |
|---:|---:|---:|
| 0 (base) | 0,068 | 0,467 |
| 100 | 0,168 | 0,582 |
| 200 | 0,196 | 0,628 |
| 300 | 0,233 | 0,654 |
| 400 | 0,263 | 0,661 |
| 500 | 0,282 | 0,670 |
| 600 | 0,292 | 0,684 |
| 700 | 0,317 | 0,677 |
| 800 | 0,314 | 0,671 |
| 900 | 0,329 | 0,657 |
| 1000 | 0,328 | 0,647 |
| 1100 | 0,328 | 0,616 |
| 1200 | 0,334 | 0,628 |
| 1250 | 0,335 | 0,605 |
| 1300 | 0,332 | 0,606 |
| 1400 | 0,339 | 0,599 |
| 1500 (final) | 0,336 | 0,589 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni otros benchmarks distintos de GSM8K-Platinum.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: en torno a 1 GB para los pesos (360 M × 2 bytes) más overhead de activaciones y caché KV; cabe holgadamente en cualquier GPU de consumo con 4 GB o más.
- GPU recomendadas: cualquier NVIDIA desde una GTX 1650 o RTX 3050 en adelante; para servir en producción, una RTX 4090 o una L4 son suficientes. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en todas las RTX y en muchas iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (como muestra la model card), vLLM para servir con throughput alto, llama.cpp/Ollama si se convierten los pesos a GGUF (no se publican GGUF en el repositorio), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 360 M de parámetros y respuestas de hasta 2048 tokens, la generación es rápida en GPU moderna, pero no se han publicado cifras medidas.
- Nota: el repositorio completo ocupa 21,7 GB por contener los 30 checkpoints; para inferencia basta con descargar el subdirectorio del paso deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K / GSM8K-Platinum | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxrl_smollm2_360m_gsm8k (paso 1500) | 360 M | no disponible | pass@1 0,336 / pass@32 0,589 en GSM8K-Platinum | apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct (base) | 360 M | no disponible | pass@1 0,068 / pass@32 0,467 en GSM8K-Platinum | apache-2.0 | Hugging Face |
| Modelos de razonamiento pequeños comparables (p. ej. Qwen2.5-Math-1.5B) | 1,5 B | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

La comparación más directa y fiable es con el propio modelo base, del que se dispone de cifras en la misma evaluación. Para alternativas de la misma categoría (modelos pequeños especializados en matemáticas) no hay datos de benchmarks en la información proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias
- Especialización estrecha: el ajuste RL se ha hecho exclusivamente sobre GSM8K, por lo que el modelo puede degradar su comportamiento generalista del modelo base y responder con formato matemático a preguntas que no lo requieren.
- Riesgo de alucinación alto en matemáticas: con pass@1 del 33,6 %, dos de cada tres respuestas son incorrectas en GSM8K-Platinum; cualquier uso en producción exige verificación externa de la respuesta.
- Sobreajuste visible: el pass@32 cae desde 0,684 en el paso 600 hasta 0,589 en el paso 1500, lo que sugiere pérdida de diversidad y posible sobreajuste al split de entrenamiento tras unas 51 épocas.
- Idioma: solo inglés; no se ha evaluado ni documentado comportamiento en castellano.
- Contexto: las respuestas que alcanzan los 2048 tokens reciben recompensa 0 durante el entrenamiento, lo que puede penalizar razonamientos largos.
- Licencia apache-2.0, que permite uso comercial, pero el modelo se distribuye como artefacto de investigación sin garantías de calidad para producción.
- Repositorio de 21,7 GB: conviene descargar solo el subdirectorio del checkpoint necesario para evitar consumo innecesario de almacenamiento.
- Sin datos de sesgos: no se ha publicado ninguna evaluación de sesgos, toxicidad ni robustez en la información disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/lorn666/maxrl_smollm2_360m_gsm8k_checkpoints
- Artículo MaxRL (arXiv:2602.02710): https://arxiv.org/abs/2602.02710
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset GSM8K-Platinum: https://huggingface.co/datasets/madrylab/gsm8k-platinum
