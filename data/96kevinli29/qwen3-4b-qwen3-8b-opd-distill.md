# 96kevinli29/Qwen3-4B-Qwen3-8B-OPD-Distill

## Resumen

Qwen3-4B-Qwen3-8B-OPD-Distill es un modelo de lenguaje de 4.022 millones de parametros derivado de Qwen3-4B-Base mediante un pipeline de ajuste supervisado (SFT) seguido de destilacion on-policy a partir de Qwen3-8B en modo thinking. Lo publica el usuario 96kevinli29 junto con la comunidad Sea-Fill, y esta pensado especificamente para razonamiento matematico de cadena larga (long-cot). El modelo genera su razonamiento dentro de etiquetas think y emite la respuesta final encerrada en `\boxed{}`.

El problema que aborda es el de la fiabilidad en un unico intento (pass@1) en tareas de matematicas competitivas con modelos pequenos. Segun la model card, la destilacion on-policy mejora notablemente el pass@1 alargando el presupuesto de respuesta, aunque el techo de capacidad (pass@120) no sube de forma clara respecto al modelo SFT de partida. Es relevante ahora porque demuestra que tecnicas de destilacion on-policy (KL inversa por token contra un profesor mayor) son viables a escala de 4B y con recursos modestos.

La arquitectura subyacente es la de Qwen3 (transformer decoder-only denso), con 4.022 millones de parametros totales, licencia Apache 2.0 y pesos en safetensors. El entrenamiento se realizo con el framework verl sobre 13.597 problemas de DAPO-Math-17k, con respuestas limitadas a 7.168 tokens durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (~4,0 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (max_model_len usado en el ejemplo de vLLM); longitud nativa de Qwen3 no confirmada en la informacion disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors de transformers es cuantizable con las herramientas habituales (GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base y se somete primero a un SFT sobre soluciones de DeepSeek-R1, dando lugar a Qwen3-4B-R1-SFT. Sobre esa base se aplica destilacion on-policy: el estudiante muestrea sus propias respuestas y cada token se entrena hacia el profesor (Qwen3-8B en modo thinking) mediante KL inversa por token, usando las top-64 log-probabilidades del profesor. El proceso consta de 142 pasos sobre 13.597 problemas de DAPO-Math-17k, con respuestas limitadas a 7.168 tokens durante el entrenamiento y semilla 2. El framework empleado es verl.

El formato de chat es la plantilla de Qwen: el turno del asistente contiene las etiquetas think envolviendo el razonamiento y, a continuacion, la solucion final. El sufijo de prompt recomendado es "Please reason step by step, and put your final answer within \boxed{}." y el token de fin de secuencia se fija a `<|im_end|>`. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal; la innovacion principal es el propio esquema de destilacion on-policy a escala pequena.

## Capacidades

- Razonamiento matematico de cadena larga (long-cot) con modo thinking explicito mediante etiquetas think.
- Generacion de soluciones paso a paso con respuesta final en formato `\boxed{}`.
- Resolucion de problemas de competicion (AMC, AIME) y aritmetica/razonamiento tipo GSM8K.
- Tareas de razonamiento algoritmico y de conteo incluidas en BBH (counting objects, word sorting, Dyck languages).
- Generacion de texto conversacional en formato chat de Qwen.
- Soporte de tool calling / function calling: no disponible (la model card indica explicitamente que no esta ajustado para uso de herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada; el modo thinking permite cadenas de razonamiento largas, pero no hay soporte de agentes.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: modo thinking con presupuesto de hasta 30.720 tokens de respuesta en evaluacion.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta entrenado para producir cadenas de razonamiento largas y cerrar con `\boxed{}`, lo que lo hace adecuado para generar soluciones verificables automaticamente en plataformas de evaluacion tipo AMC/AIME.
- Generacion de datos sinteticos de razonamiento: puede usarse como generador de trazas long-cot para aumentar datasets de entrenamiento de modelos mayores o para destilacion inversa, dado su formato de salida estructurado.
- Tutoria matematica paso a paso: con temperatura 0,6 y top_p 0,95 puede producir explicaciones detalladas de problemas, util en entornos educativos donde se requiere el desarrollo completo del razonamiento.
- Evaluacion de pipelines de razonamiento: sirve como modelo de referencia barato (4B) para medir el impacto de presupuestos de respuesta largos (hasta 30.720 tokens) en la fiabilidad pass@1.
- Investigacion en destilacion: al ser un artefacto reproducible (semilla 2, framework verl, dataset publico), es util como caso de estudio para replicar destilacion on-policy a escala pequena.
- Verificacion simbolica asistida: la salida en `\boxed{}` permite integrar el modelo en pipelines que extraen la respuesta final y la comprueban con un solver simbolico (SymPy, etc.).
- Benchmarking de infraestructura de inferencia: con 4B parametros y contexto de 32.768 tokens es un candidato comodo para probar configuraciones de vLLM y TGI en hardware modesto.

## Benchmarks y rendimiento

Resultados de la model card en modo thinking, temperatura 0,6, puntuacion estricta (la respuesta debe terminar, cerrar las etiquetas think y dar la respuesta correcta). Presupuesto de respuesta de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras). Celdas en pass@1 / pass@120 en % (BBH en pass@1 / pass@8).

| Modelo | GSM8K | AMC23 | AIME 2026 | BBH |
|---|---|---|---|---|
| Qwen3-4B-Base | 76,0 / 99,0 | 43,5 / 92,5 | 8,2 / 40,9 | 22,4 / 53,2 |
| Qwen3-4B-R1-SFT | 90,0 / 98,5 | 54,4 / 95,0 | 15,8 / 55,7 | 40,6 / 63,3 |
| Qwen3-4B-Qwen3-8B-OPD-Distill | 89,2 / 97,0 | 72,2 / 95,0 | 31,3 / 73,1 | 47,4 / 69,3 |

La mejora principal se concentra en pass@1: +17,8 puntos en AMC23 y +15,5 en AIME 2026 respecto a Qwen3-4B-R1-SFT, con un ligero descenso en GSM8K pass@1 (-0,8). El techo pass@120 apenas cambia, tal como senala el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8 GB solo para pesos (4,0 B parametros), mas KV cache; con contexto de 32.768 tokens el consumo crece de forma notable.
- VRAM estimada en cuantizacion de 8 bits: ~4-5 GB para pesos; en 4 bits: ~2,5-3 GB para pesos, mas cache.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 32.768 tokens y lotes grandes; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado o cuantizado con contexto largo.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en BF16 con contexto limitado, y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: vLLM (ejemplo oficial de la model card), TGI (tag text-generation-inference y endpoints_compatible), transformers; llama.cpp/Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste es alto en problemas dificiles porque las respuestas pueden alcanzar decenas de miles de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K pass@1 | AMC23 pass@1 | AIME 2026 pass@1 | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-4B-Qwen3-8B-OPD-Distill | 4,0 B | 32.768 (config. de ejemplo) | 89,2 | 72,2 | 31,3 | Apache 2.0 |
| Qwen3-4B-R1-SFT | 4,0 B | no disponible | 90,0 | 54,4 | 15,8 | Apache 2.0 |
| Qwen3-4B-Base | 4,0 B | no disponible | 76,0 | 43,5 | 8,2 | Apache 2.0 |

Las tres variantes comparten arquitectura y tamano, por lo que la comparativa se centra en el efecto del entrenamiento. No se dispone de datos de otros modelos de 4B de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional ni para uso de herramientas.
- No apto para tool calling ni para flujos de agente; la model card lo declara explicitamente.
- Riesgo de alucinacion en razonamientos largos: con presupuestos de 30.720 tokens algunas respuestas dificiles agotan el presupuesto antes de dar la respuesta, lo que en evaluacion estricta cuenta como fallo.
- El techo de capacidad (pass@120) no mejora de forma clara respecto al SFT; la ganancia se concentra en pass@1.
- Idioma limitado al ingles; no se declara soporte de castellano ni de otros idiomas.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias de calidad fuera del dominio matematico.
- Modelo de comunidad con 105 descargas y 0 likes en el momento de la consulta; soporte y mantenimiento limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Qwen3-8B-OPD-Distill
- Modelo base SFT: https://huggingface.co/96kevinli29/Qwen3-4B-R1-SFT
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Organizacion Qwen: https://huggingface.co/Qwen
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
