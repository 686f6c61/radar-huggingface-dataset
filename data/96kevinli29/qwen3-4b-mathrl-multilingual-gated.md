# 96kevinli29/Qwen3-4B-MathRL-Multilingual-Gated

## Resumen

Qwen3-4B-MathRL-Multilingual-Gated es un ajuste fino por aprendizaje por refuerzo (PPO sobre verl) del modelo 96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT, que a su vez deriva del Qwen3-4B de Alibaba. Lo publica el usuario 96kevinli29 como parte de un estudio comparativo de funciones de recompensa para razonamiento matemático multilingüe, presentado en el artículo arXiv 2609.37104 (AAAI 2027). El modelo mantiene la arquitectura transformer densa de Qwen3 con 4.411.424.256 parámetros y resuelve un problema muy concreto: los modelos ajustados para razonar en el idioma de la pregunta tienden a no terminar la respuesta (bucles de razonamiento) o a derivar al inglés.

La innovación central es la función de recompensa "gated" R = C · (0,7 + 0,3 · ℓ), donde la corrección C actúa como puerta sobre la puntuación de idioma ℓ: una respuesta incorrecta no obtiene ninguna recompensa. Tras 200 pasos de PPO sobre prompts matemáticos localizados del dataset DAPO-Math-17K-Multilingual, la tasa de respuestas no terminadas en los cinco idiomas no ingleses evaluados baja del 21,1 % (modelo SFT) al 1,8 %, manteniendo el razonamiento en el idioma solicitado en el 99,7 % de los casos y reduciendo la mediana de tokens por respuesta de 7.673 a 4.463.

Es relevante porque ofrece una receta reproducible (código en GitHub, paper y página de proyecto) para post-entrenamiento con RL verificable en contextos multilingües, un área donde la mayoría de los modelos abiertos siguen anclados al inglés. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors, listo para transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3), con modo de razonamiento por cadena de pensamiento |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (las evaluaciones usan un presupuesto de generacion de 24.576 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | Ingles, chino, espanol, frances, arabe y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | 96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT (a su vez derivado de Qwen/Qwen3-4B) |
| Metodo de ajuste | PPO con recompensa RLVR "gated" sobre verl, 200 pasos |
| Dataset de entrenamiento | 96kevinli29/DAPO-Math-17K-Multilingual |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B sin modificaciones estructurales: un transformer causal denso con atención completa, tokenizador multilingüe y soporte nativo de plantilla de chat con modo de razonamiento (etiquetas think). El post-entrenamiento se realiza en dos etapas encadenadas: primero un SFT multilingüe de razonamiento (96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT) y despues 200 pasos de PPO con verl sobre el dataset DAPO-Math-17K-Multilingual, que contiene problemas matemáticos de competición localizados a varios idiomas.

La contribución técnica es la recompensa gated R = C · (0,7 + 0,3 · ℓ), donde C es un indicador binario de corrección verificada y ℓ es una puntuación de idioma en [0,1]. Al multiplicar en lugar de sumar, el modelo no puede compensar una respuesta incorrecta con un razonamiento bien localizado, lo que evita el atajo de "razonar en el idioma correcto pero responder mal". El estudio compara esta variante con una recompensa aditiva (Qwen3-4B-Multilingual-Reasoning-RL-Sum, rendimiento comparable) y con una recompensa solo de corrección, que elimina los bucles pero hace que el modelo derive de nuevo al inglés. El entrenamiento usa un presupuesto de generación de 24.576 tokens y evalua con 16 muestras por problema a temperatura 0,7.

## Capacidades

- Generación de texto y razonamiento matemático de competición (AIME, AMC) con cadena de pensamiento visible.
- Razonamiento en el idioma de la instrucción: 99,7 % de media en chino, espanol, frances, arabe y ruso.
- Terminación fiable de la respuesta: solo el 1,8 % de respuestas no terminadas en idiomas no ingleses (frente al 21,1 % del SFT).
- Multilingüismo en seis idiomas: inglés, chino, espanol, frances, arabe y ruso.
- Formato conversacional compatible con la plantilla de chat de Qwen3 y con text-generation-inference.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente; el modelo está orientado a razonamiento matemático de un solo turno.
- Modo de razonamiento con etiquetas think heredado de Qwen3.
- Sin capacidades de visión ni audio.

## Casos de uso

- Tutoria matemática multilingüe: el modelo puede resolver problemas de competición y explicar el razonamiento en el idioma del estudiante (espanol, frances, arabe, ruso o chino) con una tasa de localización del 99,7 %, lo que lo hace adecuado para plataformas educativas en mercados no anglófonos.
- Generación de soluciones paso a paso para bancos de ejercicios: con una mediana de 4.463 tokens por respuesta, encaja en pipelines que necesitan explicaciones detalladas pero acotadas, sin los bucles que disparaban el consumo a más de 7.600 tokens en el modelo SFT.
- Evaluación automática de razonamiento multilingüe: sirve como modelo de referencia en benchmarks como Multilingual-Math-Reasoning-Eval, PolyMath o MMLU-ProX-Lite para medir la calidad del razonamiento localizado.
- Asistente de investigación en matemáticas aplicadas: para resolver problemas de AIME/AMC y verificar resultados con 16 muestras por problema (J@16 del 83,7 % en idiomas no ingleses), útil en entornos donde se puede hacer best-of-n.
- Preprocesado de datos matemáticos multilingües: generar soluciones y cadenas de razonamiento en varios idiomas para aumentar datasets de entrenamiento, aprovechando la alta tasa de terminación.
- Despliegue en entornos con recursos limitados: con 4.411 millones de parámetros y pesos en safetensors, se puede servir en una sola GPU de consumo cuantizado, lo que permite prototipos locales de asistentes matemáticos multilingües.
- Base para experimentos de RLVR: el código en GitHub y la receta de recompensa gated permiten reproducir y extender el post-entrenamiento a otros dominios verificables.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre 70 problemas de competición (30 de AIME-2026 y 40 de AMC-2023) por idioma, 16 muestras cada uno a temperatura 0,7 y presupuesto de 24.576 tokens. Medias sobre chino, espanol, frances, arabe y ruso:

| Metrica | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| Respuesta correcta | 76,2 % | 61,4 % | 60,1 % | 61,7 % |
| Razonamiento en el idioma solicitado | 39,8 % | 99,4 % | 99,6 % | 99,7 % |
| No terminadas | 4,7 % | 21,1 % | 1,2 % | 1,8 % |
| Delivered J@1 | 28,6 % | 60,2 % | 59,8 % | 61,4 % |
| Delivered J@16 | 35,7 % | 84,6 % | 83,1 % | 83,7 % |
| Mediana de tokens por respuesta | 5.824 | 7.673 | 4.072 | 4.463 |

Desglose por idioma del modelo RL gated:

| Idioma | Correcto | En idioma | No terminadas | J@1 | J@16 | Mediana tokens |
|---|---|---|---|---|---|---|
| Ingles | 67,1 % | 100,0 % | 0,4 % | 67,1 % | 87,1 % | 3.591 |
| Chino | 60,5 % | 100,0 % | 2,3 % | 60,5 % | 82,9 % | 3.758 |
| Espanol | 62,4 % | 99,8 % | 1,1 % | 62,3 % | 84,3 % | 4.306 |
| Frances | 63,0 % | 99,7 % | 0,4 % | 62,9 % | 82,9 % | 4.244 |
| Arabe | 59,1 % | 98,8 % | 2,3 % | 57,9 % | 84,3 % | 4.904 |
| Ruso | 63,4 % | 100,0 % | 2,9 % | 63,3 % | 84,3 % | 5.102 |

Otros benchmarks (media no inglesa de Delivered J):

| Benchmark | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| PolyMath (444 problemas) | 16,8 % | 34,1 % | 35,4 % | 36,8 % |
| MMLU-ProX-Lite (588 preguntas) | 24,0 % | 49,0 % | 56,2 % | 55,5 % |

## Requisitos de hardware

- VRAM en precision completa (bf16/fp16): aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 12-16 GB con contexto moderado.
- Cuantizacion a 8 bits: alrededor de 5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, lo que permite ejecución en GPU de consumo de gama media.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alto throughput; RTX 4090 (24 GB) o RTX 3090 para bf16 con contexto largo; RTX 4070/4080 o superiores para cuantizacion 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090, 4090 y tarjetas con 12 GB o más usando cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (el modelo declara endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversion a GGUF (no se distribuyen pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento multilingue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-MathRL-Multilingual-Gated | 4,41 B | No disponible | 99,7 % en idioma, 61,7 % correcto (media no inglesa) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-RL-Sum | 4,41 B | No disponible | 99,6 % en idioma, 60,1 % correcto | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41 B | No disponible | 99,4 % en idioma, 61,4 % correcto, 21,1 % sin terminar | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,41 B | No disponible | 39,8 % en idioma, 76,2 % correcto | Apache 2.0 | Hugging Face |

Las tres variantes post-entrenadas comparten arquitectura y tamano; la diferencia esta en la recompensa de RL. El modelo base Qwen3-4B obtiene mayor precision bruta en el benchmark, pero solo razona en el idioma solicitado el 39,8 % de las veces, lo que explica su bajo J@1 (28,6 %).

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- La precision bruta en matematicas (61,7 % de media no inglesa) es inferior a la del Qwen3-4B original (76,2 %): el ajuste prioriza la localización y la terminación a costa de cierta exactitud.
- El arabe presenta el peor rendimiento relativo: 98,8 % en idioma y 2,3 % de respuestas no terminadas, con la mediana de tokens más alta (4.904).
- Riesgo de alucinación en pasos intermedios del razonamiento matemático; conviene verificar las respuestas finales en producción.
- El modelo esta entrenado y evaluado en problemas de competición; su comportamiento en matematicas aplicadas, cálculo simbólico o dominios no matemáticos no esta documentado.
- Solo cubre seis idiomas; fuera de ellos se espera degradación hacia el inglés.
- No hay evidencia publicada sobre tool calling ni comportamiento agente; no se recomienda asumir estas capacidades sin evaluarlas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones de Qwen3-4B y del dataset DAPO-Math-17K-Multilingual.
- El repositorio pesa 8,8 GB y no incluye versiones GGUF ni cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-MathRL-Multilingual-Gated
- Modelo base SFT: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Variante con recompensa aditiva: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum
- Modelo original Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/DAPO-Math-17K-Multilingual
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Articulo: https://arxiv.org/abs/2609.37104
- Pagina de proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
