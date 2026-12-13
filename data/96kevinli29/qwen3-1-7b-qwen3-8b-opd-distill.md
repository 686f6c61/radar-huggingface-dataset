# 96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill

## Resumen

Qwen3-1.7B-Qwen3-8B-OPD-Distill es un modelo de lenguaje de 1.720.574.976 parametros derivado de Qwen3-1.7B y sometido a un proceso de destilacion on-policy a partir de Qwen3-8B en modo thinking. Lo desarrolla el autor 96kevinli29 junto con la Sea-Fill Community, y parte de un checkpoint intermedio (Qwen3-1.7B-R1-SFT) afinado previamente sobre soluciones de DeepSeek-R1. El objetivo es trasladar parte de la capacidad de razonamiento matematico de un modelo de 8B a uno de 1.7B mediante destilacion por token, sin necesidad de un profesor del mismo tamano en produccion.

El modelo resuelve problemas de matematicas y razonamiento de varios pasos generando una cadena de pensamiento larga (long chain-of-thought) y una respuesta final delimitada con `\boxed{}`. Su interes actual reside en que documenta un resultado empirico relevante: la destilacion on-policy mejora de forma clara el pass@1 con presupuestos de respuesta largos, pero no eleva el techo de capacidad (pass@120), e incluso lo reduce en algunos conjuntos. Es, por tanto, un modelo pequeno, especializado y de licencia permisiva, util para estudiar tecnicas de destilacion y para tareas de matematicas con contexto largo.

Arquitectura transformer densa (familia Qwen3), 1.7B parametros, sin datos publicados sobre longitud de contexto nativa mas alla del uso con 32.768 tokens en vLLM. Solo se declara soporte para ingles. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (familia Qwen3), sin datos adicionales disponibles |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura 32.768 tokens en vLLM |
| Tipos de cuantizacion | no disponible (no se documentan GGUF, AWQ, GPTQ ni otras variantes) |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 1.720.574.976 parametros. El entrenamiento se articula en dos fases. Primero, Qwen3-1.7B-Base se afina de forma supervisada (SFT) sobre soluciones de DeepSeek-R1, dando lugar al checkpoint Qwen3-1.7B-R1-SFT, que es el punto de partida de esta variante. Despues se aplica destilacion on-policy: el estudiante genera sus propias respuestas y cada token se entrena hacia el profesor (Qwen3-8B en modo thinking) mediante KL inversa por token, usando las top-64 log-probabilidades del profesor. El proceso se ejecuta con el framework verl durante 142 pasos sobre 13.597 problemas del dataset DAPO-Math-17k, con respuestas limitadas a 7.168 tokens durante el entrenamiento y semilla 2.

El formato de conversacion sigue la plantilla de chat de Qwen: el turno del asistente contiene un bloque de razonamiento delimitado por etiquetas think y a continuacion la solucion final. El token de fin de secuencia se fija a `<|im_end|>`. El sufijo de prompt recomendado es "Please reason step by step, and put your final answer within \boxed{}." La innovacion tecnica principal es el uso de destilacion on-policy (el estudiante muestrea de su propia distribucion, no de la del profesor) a pequena escala, con evaluacion centrada en pass@1 y pass@120 para separar fiabilidad de techo de capacidad.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos con cadenas de pensamiento largas (long chain-of-thought).
- Modo thinking explicito: el modelo razona antes de responder y emite la respuesta final dentro de `\boxed{}`.
- Resolucion de problemas de aritmetica, algebra y competicion (AMC23, AIME 2026 en la evaluacion).
- Tareas de razonamiento simbolico y algoritmico incluidas en BBH (conteo de objetos, ordenacion de palabras, lenguajes de Dyck).
- Generacion de texto conversacional segun la plantilla de chat de Qwen.
- Soporte de tool calling / function calling: no disponible (no entrenado para ello).
- Soporte de agentes y razonamiento multi-paso con herramientas: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de destilacion: sirve como referencia reproducible para comparar destilacion on-policy frente a SFT clasico en modelos pequenos, con metricas pass@1 y pass@120 ya publicadas.
- Resolucion de problemas matematicos con verificacion automatica: el formato `\boxed{}` permite extraer la respuesta final de forma programatica en pipelines de correccion automatica.
- Generacion de soluciones paso a paso para datasets educativos: el modelo produce razonamientos largos que pueden filtrarse y revisarse para construir material didactico de matematicas en ingles.
- Experimentacion academica en razonamiento de modelos pequenos: su tamano (1.7B) permite iterar en una sola GPU consumer con cuantizacion o precision reducida.
- Generacion de datos sinteticos de razonamiento: puede usarse como generador de cadenas de pensamiento para aumentar datasets de entrenamiento, aceptando la tasa de error documentada.
- Benchmarking interno de infraestructura de inferencia: el ejemplo oficial con vLLM a 32.768 tokens de contexto y 30.720 tokens de salida sirve para medir throughput y latencia en despliegues de cadena larga.
- Prototipado de asistentes de matematicas en ingles: util como primera version de un tutor automatico antes de escalar a un modelo mayor, dado que la licencia Apache 2.0 permite uso comercial.

## Benchmarks y rendimiento

Resultados publicados en la model card. Modo thinking, temperatura 0.6, puntuacion estricta (la respuesta debe cerrar el bloque de razonamiento y dar la respuesta correcta). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras). Las celdas indican pass@1 / pass@120 en porcentaje (pass@1 / pass@8 para BBH).

| Modelo | GSM8K | AMC23 | BBH (pass@1 / pass@8) |
|---|---|---|---|
| Qwen3-1.7B-Base | 59,8 / 99,0 | 26,8 / 87,5 | 14,1 / 42,1 |
| Qwen3-1.7B-R1-SFT | 70,6 / 99,0 | 29,0 / 85,0 | 23,2 / 43,9 |
| Qwen3-1.7B-Qwen3-8B-OPD-Distill (este modelo) | 73,3 / 97,5 | 33,3 / 70,0 | 26,9 / 39,1 |

Lectura de los datos: el pass@1 mejora en los tres conjuntos respecto al SFT previo (+2,7 en GSM8K, +4,3 en AMC23, +3,7 en BBH), pero el pass@120 cae en AMC23 (70,0 frente a 85,0) y en BBH (39,1 frente a 43,9), y baja ligeramente en GSM8K (97,5 frente a 99,0). No se han publicado resultados de AIME 2026 en la tabla disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo de pesos, mas cache KV; con contexto de 32.768 tokens el consumo crece de forma significativa y conviene reservar 16-24 GB en funcion del lote.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y contexto completo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia individual con contexto largo.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 para contextos moderados, y en 4-6 GB con cuantizacion (no oficial).
- Opciones de despliegue: vLLM (ejemplo oficial en la model card), transformers, text-generation-inference (etiqueta endpoints_compatible). No se documentan integraciones con llama.cpp, Ollama ni TGI mas alla de la etiqueta.
- Latencia y throughput: no disponibles. El presupuesto de salida de hasta 30.720 tokens implica latencias altas por peticion en problemas dificiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-Qwen3-8B-OPD-Distill | 1,72B | no disponible (uso a 32.768) | 73,3 | 33,3 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-R1-SFT | 1,72B | no disponible | 70,6 | 29,0 | no disponible en la informacion | Hugging Face |
| Qwen3-1.7B-Base | 1,7B | no disponible | 59,8 | 26,8 | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion del autor. No hay datos disponibles frente a otros modelos de tamano similar (por ejemplo, alternativas de 1-2B de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en matematicas: no esta ajustado para seguridad conversacional, chat general ni uso de herramientas.
- Solo declara soporte de ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera limitado.
- Riesgo de alucinacion en razonamientos largos: el propio autor documenta que en problemas dificiles algunas respuestas agotan el presupuesto de tokens antes de llegar a la respuesta, lo que se contabiliza como fallo.
- El techo de capacidad no mejora: pass@120 cae en AMC23 (70,0 frente a 85,0) y BBH (39,1 frente a 43,9) respecto al SFT previo, por lo que el modelo es mas fiable en un intento pero no mas capaz en el limite.
- Requiere presupuestos de salida muy altos (hasta 30.720 tokens) para rendir segun lo publicado, con el coste de inferencia asociado.
- No se documentan sesgos especificos, pero al derivar de Qwen3 y entrenarse solo con datos de matematicas, puede heredar sesgos del modelo base sin mitigacion adicional.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; la release la mantiene la Sea-Fill Community.
- No se documentan variantes cuantizadas oficiales ni formatos GGUF; el despliegue en entornos sin GPU requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill
- Modelo base (SFT): https://huggingface.co/96kevinli29/Qwen3-1.7B-R1-SFT
- Paper: https://arxiv.org/abs/2609.37326
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Organizacion Qwen: https://huggingface.co/Qwen
- Sea-Fill Community: https://huggingface.co/SeaFill2025
