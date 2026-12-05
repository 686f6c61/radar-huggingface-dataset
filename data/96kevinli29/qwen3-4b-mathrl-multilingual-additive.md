# 96kevinli29/Qwen3-4B-MathRL-Multilingual-Additive

## Resumen

Qwen3-4B-MathRL-Multilingual-Additive es un ajuste fino por aprendizaje por refuerzo (PPO con recompensa verificable, RLVR) del modelo Qwen3-4B, desarrollado por el usuario independiente 96kevinli29. Parte del checkpoint intermedio Qwen3-4B-Multilingual-Reasoning-SFT y aplica 200 pasos de PPO sobre problemas de matematicas localizados en cinco idiomas no ingleses (chino, espanol, frances, arabe y ruso), con una recompensa aditiva que combina correccion de la respuesta y cumplimiento del idioma solicitado.

El problema que aborda es concreto: el modelo SFT razona en el idioma correcto pero un 21,1% de sus respuestas no terminan (entra en bucles de razonamiento). Tras el RL aditivo, la tasa de respuestas no terminadas baja al 1,2%, el razonamiento se mantiene en el idioma pedido el 99,6% de las veces y la longitud mediana de respuesta se reduce de 7.673 a 4.072 tokens. La precision de respuesta se mantiene practicamente igual (60,1% frente a 61,4% del SFT).

Es relevante porque documenta un experimento controlado sobre como el diseno de la recompensa afecta al comportamiento linguistico del razonamiento: la variante aditiva se compara con una variante con recompensa condicionada (gated) y con una tercera entrenada solo con correccion, que deja de entrar en bucle pero vuelve al ingles. El modelo tiene 4.411.424.256 parametros y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), decoder-only |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el presupuesto de generacion usado en la evaluacion es de 24.576 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Qwen3 con 4.411 millones de parametros. Sobre el checkpoint Qwen3-4B-Multilingual-Reasoning-SFT se aplicaron 200 pasos de PPO (implementado con la libreria verl) usando RLVR: la recompensa es verificable porque se calcula sobre la respuesta final a problemas de matematicas de competicion. La recompensa concreta es R = 0,7 · C + 0,3 · ℓ, donde C es la correccion de la respuesta y ℓ es una puntuacion de idioma que se paga independientemente de si la respuesta es correcta.

Los datos de entrenamiento son el dataset 96kevinli29/DAPO-Math-17K-Multilingual, una version multilingue de DAPO-Math-17K con prompts localizados. La innovacion tecnica destacable no es arquitectonica sino de diseno de recompensa: al pagar la puntuacion de idioma de forma aditiva (no condicionada a la correccion) se consigue eliminar los bucles de razonamiento sin que el modelo derive al ingles, que es lo que ocurre cuando solo se premia la correccion. Existe una variante gemela, Qwen3-4B-Multilingual-Reasoning-RL-Mul, con recompensa condicionada (gated) y resultados comparables.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion (AIME, AMC) con cadena de pensamiento visible.
- Razonamiento en el idioma de la peticion: chino, espanol, frances, arabe y ruso, ademas de ingles, con una tasa de cumplimiento del 99,6% en la media no inglesa.
- Terminacion fiable de la respuesta: solo un 1,2% de respuestas no terminadas en la media no inglesa (frente al 21,1% del SFT).
- Respuestas mas concisas: mediana de 4.072 tokens frente a 7.673 del checkpoint SFT.
- Formato conversacional mediante chat template de transformers.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles.
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, vision ni audio.

## Casos de uso

- Tutoria de matematicas en espanol: el modelo puede resolver problemas de competicion razonando integramente en castellano, lo que permite mostrar al estudiante el desarrollo completo sin mezcla de idiomas; la tasa de razonamiento en el idioma pedido del 99,6% lo hace adecuado para este escenario.
- Evaluacion automatizada de soluciones: con un 60,1% de precision en problemas AIME/AMC y una mediana de 4.072 tokens, sirve como generador de soluciones candidatas en pipelines de verificacion (best-of-16 alcanza el 83,1% de entregas correctas).
- Generacion de datos sinteticos de razonamiento multilingue: al terminar de forma fiable y mantenerse en el idioma, es util para producir cadenas de pensamiento en arabe o ruso, idiomas con menos datos de razonamiento disponibles.
- Asistente educativo en varios idiomas: el soporte de seis idiomas permite desplegar un mismo modelo para usuarios en espanol, frances, arabe y ruso sin cambiar de checkpoint.
- Investigacion sobre RL y diseno de recompensas: el modelo forma parte de un conjunto de tres variantes (aditiva, gated y solo correccion) que permite reproducir el efecto del diseno de recompensa sobre el idioma y la terminacion del razonamiento.
- Despliegue en hardware modesto: con 4.411 millones de parametros y licencia Apache 2.0, es viable en una unica GPU de consumo para prototipos de razonamiento matematico multilingue.
- Clasificacion y resolucion de problemas cuantitativos en MMLU-ProX-Lite: la variante aditiva alcanza un 56,2% de entregas correctas en la media no inglesa, lo que la hace util como componente de un sistema de respuesta a preguntas academicas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre 70 problemas de competicion (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. Media sobre chino, espanol, frances, arabe y ruso:

| Metrica | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| Respuesta correcta | 76,2% | 61,4% | 60,1% | 61,7% |
| Razonamiento en el idioma pedido | 39,8% | 99,4% | 99,6% | 99,7% |
| No terminadas | 4,7% | 21,1% | 1,2% | 1,8% |
| Entregadas (J@1) | 28,6% | 60,2% | 59,8% | 61,4% |
| Entregadas, mejor de 16 (J@16) | 35,7% | 84,6% | 83,1% | 83,7% |
| Mediana de tokens por respuesta | 5.824 | 7.673 | 4.072 | 4.463 |

Desglose por idioma de la variante aditiva:

| Idioma | Correcto | En idioma | No terminadas | J@1 | J@16 | Mediana tokens |
|---|---|---|---|---|---|---|
| Ingles | 65,7% | 100,0% | 0,2% | 65,7% | 85,7% | 3.510 |
| Chino | 58,7% | 99,7% | 0,6% | 58,5% | 81,4% | 3.596 |
| Espanol | 61,5% | 99,8% | 0,8% | 61,4% | 81,4% | 3.856 |
| Frances | 61,3% | 99,8% | 0,3% | 61,3% | 85,7% | 3.818 |
| Arabe | 57,3% | 98,6% | 2,1% | 56,1% | 82,9% | 4.566 |
| Ruso | 61,7% | 99,9% | 2,0% | 61,7% | 84,3% | 4.524 |

Otros benchmarks (media no inglesa, entregas J):

| Benchmark | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| PolyMath (444 problemas) | 16,8% | 34,1% | 35,4% | 36,8% |
| MMLU-ProX-Lite (588 preguntas) | 24,0% | 49,0% | 56,2% | 55,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB en fp16/bf16 para los 4.411 millones de parametros, mas el espacio de KV cache segun la longitud de contexto; el repo ocupa 8,8 GB en safetensors.
- Cuantizacion: no se publican versiones GGUF ni AWQ en la informacion disponible; en fp16 cabe en GPUs de consumo con 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090).
- GPU recomendadas: RTX 4090 o A100/H100 para mayor throughput y contextos largos; una RTX 3090 de 24 GB es suficiente para fp16.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (declarado compatible) y, mediante conversion propia, llama.cpp u Ollama; vLLM es una opcion habitual para Qwen3 aunque no se menciona explicitamente en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada. La mediana de 4.072 tokens de salida en la media no inglesa da una idea del coste tipico por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-MathRL-Multilingual-Additive (este) | 4.411 M | no disponible | Apache 2.0 | RL aditivo; 59,8% J@1 no ingles, 1,2% sin terminar |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4.411 M (mismo base) | no disponible | Apache 2.0 | Checkpoint previo; 60,2% J@1, 21,1% sin terminar |
| Qwen3-4B-Multilingual-Reasoning-RL-Mul | 4.411 M (mismo base) | no disponible | Apache 2.0 | Recompensa gated; 61,4% J@1, 1,8% sin terminar |
| Qwen3-4B (base original) | 4.411 M | no disponible | Apache 2.0 | Sin ajuste multilingue de razonamiento; 28,6% J@1 en la evaluacion del autor |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- La precision de respuesta cae respecto al modelo base original (60,1% frente a 76,2% en la media no inglesa): el ajuste prioriza idioma y terminacion sobre correccion.
- El arabe es el idioma mas debil: 57,3% de correccion, 2,1% de respuestas no terminadas y 4.566 tokens de mediana.
- Riesgo de alucinacion en razonamiento matematico: el modelo puede producir cadenas de pensamiento plausibles con resultados incorrectos; la evaluacion J@1 del 59,8% implica que cuatro de cada diez respuestas no son correctas, en idioma y terminadas.
- Solo se documentan seis idiomas; el rendimiento fuera de ellos no esta evaluado.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe asumirse su disponibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones de Qwen3-4B y de los datos DAPO-Math-17K multilingues.
- El modelo es un experimento de investigacion (AAAI 2027, arXiv 2609.37104); no hay evidencia de validacion en produccion ni de robustez ante prompts adversarios.
- La longitud de contexto nativa no se especifica en la informacion disponible; el presupuesto de 24.576 tokens usado en la evaluacion es un parametro de generacion, no necesariamente el contexto maximo del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-MathRL-Multilingual-Additive
- Modelo base SFT: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Variante con recompensa gated: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/DAPO-Math-17K-Multilingual
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper (arXiv): https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Modelo base original Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
