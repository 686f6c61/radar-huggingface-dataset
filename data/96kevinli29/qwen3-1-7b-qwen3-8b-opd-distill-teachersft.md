# 96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT

## Resumen

Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT es un modelo de lenguaje de 1.700 millones de parametros derivado de Qwen3-1.7B-Base mediante un proceso de destilacion on-policy a partir de Qwen3-8B en modo thinking. Lo desarrolla el autor Hongyang Li junto con la comunidad Sea-Fill, y se distribuye con licencia Apache 2.0. El objetivo es trasladar a un modelo pequeno la capacidad de razonamiento matematico de un profesor tres veces mayor, partiendo de un ajuste supervisado previo sobre las soluciones generadas por el propio Qwen3-8B.

El modelo esta especializado en matematicas y razonamiento de cadena larga: genera un bloque de razonamiento delimitado por etiquetas think y emite la respuesta final dentro de `\boxed{}`. La innovacion principal es el uso de destilacion on-policy con divergencia KL inversa token a token sobre los log-probabilidades top-64 del profesor, lo que mejora la fiabilidad de intentos individuales cuando se concede un presupuesto de respuesta amplio.

Es relevante porque demuestra que la destilacion on-policy a pequena escala eleva notablemente el pass@1 (de 56,6 a 78,4 en GSM8K y de 21,3 a 37,7 en AMC23 respecto al SFT previo) sin aumentar de forma clara el techo de capacidad (pass@120), un hallazgo util para quienes investigan tecnicas de destilacion y para quienes necesitan un modelo matematico ligero desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de uso con vLLM, `max_model_len=32768`) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers se puede cuantizar con herramientas externas (bitsandbytes, GPTQ, AWQ, GGUF) |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se trata de un transformer denso de la familia Qwen3 con 1.720.574.976 parametros, inicializado desde Qwen3-1.7B-Base. El pipeline de post-entrenamiento consta de dos fases. Primero, un ajuste supervisado (SFT) sobre las soluciones generadas por Qwen3-8B, que da lugar al checkpoint intermedio Qwen3-1.7B-Qwen3-8B-SFT. Despues, una destilacion on-policy: el estudiante muestrea sus propias respuestas y cada token se entrena hacia el profesor mediante divergencia KL inversa por token, usando los log-probabilidades top-64 del profesor.

El entrenamiento on-policy se realizo durante 142 pasos sobre 13.597 problemas del dataset DAPO-Math-17k, en modo thinking, con respuestas limitadas a 7.168 tokens durante el entrenamiento y semilla 1. El framework empleado fue verl. El formato sigue la plantilla de chat de Qwen, con el turno del asistente compuesto por un bloque de razonamiento delimitado por etiquetas think seguido de la solucion final; el token de fin de secuencia se fija a `<|im_end|>`. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento matematico de cadena larga (long chain-of-thought) en modo thinking.
- Resolucion de problemas de aritmetica, algebra y competicion matematica, con respuesta final en formato `\boxed{}`.
- Razonamiento multi-paso con presupuestos de salida amplios (hasta 30.720 tokens en las evaluaciones publicadas).
- Soporte de tool calling / function calling: no disponible; la model card indica explicitamente que no esta ajustado para uso de herramientas.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible como capacidad entrenada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: modo thinking con etiquetas think, entrenado especificamente para problemas matematicos.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta entrenado sobre DAPO-Math-17k y evaluado en AMC23 y AIME, por lo que encaja en pipelines de generacion de soluciones paso a paso con verificacion posterior del resultado en `\boxed{}`.
- Tutor automatico de matematicas: puede generar explicaciones detalladas paso a paso en ingles, utiles para plataformas educativas que necesiten mostrar el razonamiento completo y no solo la respuesta.
- Generacion de datos sinteticos de razonamiento: al producir cadenas de pensamiento largas y estructuradas, sirve para crear datasets de entrenamiento o para aumentar corpus matematicos con soluciones verificables.
- Evaluacion de tecnicas de destilacion: es un caso de referencia reproducible (seed 1, framework verl, dataset publico) para investigadores que comparen destilacion on-policy frente a SFT.
- Despliegue en hardware de gama baja: con 1.700 millones de parametros y cuantizacion a 4 bits cabe en GPUs de consumo, lo que permite servir un modelo matematico especializado en entornos con recursos limitados.
- Preprocesamiento de problemas en pipelines de razonamiento: puede actuar como primer filtro o generador de borradores de solucion que un modelo mayor revise despues, aprovechando su bajo coste de inferencia.
- Analisis de expresiones y verificacion simbolica asistida: la salida estructurada con `\boxed{}` facilita el parseo automatico y la comprobacion con sistemas de algebra computacional.

## Benchmarks y rendimiento

Resultados publicados en la model card en modo thinking, temperatura 0,6 y puntuacion estricta (la respuesta debe terminar, cerrar el bloque de razonamiento y dar la respuesta correcta). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras). Las celdas son pass@1 / pass@120 en porcentaje (pass@1 / pass@8 para BBH).

| Modelo | GSM8K | AMC23 | BBH (pass@1 / pass@8) |
|---|---|---|---|
| Qwen3-1.7B-Base | 59,8 / 99,0 | 26,8 / 87,5 | 14,1 / 42,1 |
| Qwen3-1.7B-Qwen3-8B-SFT | 56,6 / 97,5 | 21,3 / 62,5 | 20,9 / 38,1 |
| Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT (este modelo) | 78,4 / 96,5 | 37,7 / 72,5 | 29,4 / 40,9 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en precision completa (fp16/bf16, coherente con el tamano del repo de 3,5 GB); en torno a 1,2-1,5 GB con cuantizacion a 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o L40S para servir con mayor throughput y contexto largo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090 o superiores, especialmente con cuantizacion.
- Opciones de despliegue: vLLM (ejemplo oficial con `max_model_len=32768`), transformers, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en Hugging Face), y previsiblemente llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el coste real dependera en gran medida del presupuesto de tokens de salida, que en las evaluaciones llega a 30.720 tokens por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (OPD-Distill-TeacherSFT) | 1,72 B | 32.768 | 78,4 | 37,7 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Qwen3-8B-SFT | 1,72 B | 32.768 | 56,6 | 21,3 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Base | 1,72 B | 32.768 | 59,8 | 26,8 | Apache 2.0 | Hugging Face |

La comparativa se limita a los tres modelos documentados en la model card; no se dispone de datos de benchmarks de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matematico: no esta ajustado para conversacion general, seguridad en chat ni uso de herramientas.
- Riesgo de alucinacion en razonamientos largos: al generar cadenas de hasta 30.720 tokens, puede producir pasos intermedios plausibles pero incorrectos antes de llegar a la respuesta final.
- Presupuesto de salida: en problemas dificiles algunas respuestas agotan el presupuesto antes de cerrar el razonamiento y dar la respuesta, lo que se contabiliza como fallo en la evaluacion estricta.
- El techo de capacidad (pass@120) no mejora de forma clara respecto a los modelos previos; la ganancia se concentra en la fiabilidad de intentos individuales.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Qwen3, por lo que conviene revisar las condiciones de la licencia original de Qwen3 y citar adecuadamente Qwen3 y DAPO-Math-17k.
- Sin datos publicados sobre sesgos, robustez frente a prompts adversarios ni comportamiento fuera del dominio matematico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT
- Modelo base (SFT intermedio): https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-SFT
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Organizacion Qwen en Hugging Face: https://huggingface.co/Qwen
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
