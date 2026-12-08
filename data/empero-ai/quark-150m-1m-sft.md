# empero-ai/Quark-150M-1M-SFT

## Resumen

Quark-150M-1M-SFT es un modelo de lenguaje de tipo chat de aproximadamente 165 millones de parametros (140 millones sin contar los embeddings) desarrollado por empero-ai. Es el resultado del ajuste fino supervisado (SFT) del checkpoint base Quark-150M-1M-Base, y forma parte de una familia de modelos pequenos de investigacion orientada al estudio de arquitecturas eficientes, contexto largo y aprendizaje por refuerzo en modelos de escala reducida. Su rasgo mas distintivo es una ventana de contexto declarada de 1.048.576 tokens, extraordinariamente grande para su tamano.

El modelo emplea un transformer decoder-only hibrido de 16 capas (12 locales con atencion de ventana deslizante y 4 globales con atencion causal completa), anchura 768 y 12 cabezas de atencion. Incorpora innovaciones como convoluciones causales cortas con doble compuerta, residuos de valor con compuerta y un estado de inferencia reducido que solo mantiene cache KV completo en las capas globales. Puede razonar en un monologo privado (etiquetas monologue) y realizar llamadas a herramientas.

Se publica como artefacto de investigacion bajo licencia Apache 2.0, no como producto listo para produccion. Su interes actual radica en que permite estudiar el comportamiento de contexto ultralargo y el razonamiento en un modelo de menos de 200 millones de parametros, ademas de servir como punto de partida para ajuste fino propio o para comparar contra la version posterior entrenada con RL (Quark-150M-1M-RL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only hibrido (12 capas locales con sliding-window attention + 4 capas globales con atencion causal completa, GQA) |
| Parametros totales | 165.254.528 (140,0M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |
| Capas | 16 (12 locales, 4 globales) |
| Anchura / cabezas | 768 / 12 cabezas (head size 64), GQA con 4 cabezas KV en capas globales |
| Vocabulario | 32.772 tokens (tabla de embeddings rellenada a 32.896) |
| Tokens de entrenamiento | ~507B preentrenamiento + ~116B SFT |
| Modelo base | empero-ai/Quark-150M-1M-Base |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only hibrido con 16 capas y anchura 768. Doce capas son locales y aplican atencion de ventana deslizante sobre los ultimos 256 tokens, con RoPE, QK-norm y un attention sink aprendido por cabeza; en paralelo corre una convolucion causal corta de kernel 4 con doble compuerta, y ambas se mezclan por canal. Las cuatro capas globales (una cada cuatro) usan atencion causal agrupada completa (12 cabezas de consulta, 4 de clave/valor) con RoPE y QK-norm. Cada atencion posterior a la primera mezcla sus valores con los de la primera capa mediante una compuerta por token y por cabeza (gated value residuals). El flujo residual usa actualizaciones escaladas por profundidad con RMSNorm antes y despues de cada subcapa (sandwich norm) y se mantiene en float32 aunque los pesos esten en bfloat16. La MLP es una gated MLP con compuerta squared-ReLU y tamano oculto 2048. Las embeddings de entrada y salida estan atadas.

El entrenamiento parte de Quark-150M-1M-Base. El corpus SFT incluye instrucciones, razonamiento y matematicas con soluciones desarrolladas, codigo, chat multiturno, uso de herramientas y sesiones agenticas, tareas de contexto largo y conversaciones sobre la identidad y valores del propio modelo; se filtro por calidad, se deduplico y se verifico contra los conjuntos de test de benchmarks comunes. La etapa 1 (~107B tokens) uso el corpus completo con un 15% de replay del mix de preentrenamiento, secuencias de hasta 256K tokens y tasa de aprendizaje constante. La etapa 2 de anneal (~8,4B tokens) uso la parte mas limpia del corpus mas sesiones agenticas de hasta 512K tokens, 10% de replay, secuencias de 1M tokens y decaimiento de la tasa de aprendizaje hasta cero. La perdida se calcula solo sobre los turnos propios del modelo (monologo, llamadas a herramientas y respuestas), y las conversaciones nunca se truncaron al empaquetarlas en secuencias.

## Capacidades

- Generacion de texto conversacional en formato chat, con respuestas multiturno.
- Razonamiento en un monologo privado (etiquetas monologue), activable con `enable_thinking=True` o decidido por el propio modelo.
- Llamadas a herramientas (tool calling / function calling) y sesiones agenticas de multiples pasos.
- Razonamiento matematico con soluciones desarrolladas y generacion de codigo.
- Procesamiento de contexto ultralargo de hasta 1M tokens, con tareas de contexto largo incluidas en el entrenamiento.
- Capacidades multilingues limitadas al ingles.
- Tokenizador byte-level BPE con 32.768 tokens, donde cada etiqueta de chat es un unico token.

## Casos de uso

- Investigacion sobre contexto ultralargo: permite estudiar como un modelo de 165M parametros maneja secuencias de hasta 1M tokens, comparando el comportamiento de capas locales y globales en tareas de recuperacion de informacion dentro de documentos extensos.
- Analisis de repositorios o documentos completos: gracias a su ventana de 1M tokens puede procesar bases de codigo o expedientes largos en una sola pasada, sin troceado, para resumen o extraccion de informacion.
- Punto de partida para ajuste fino propio: al ser un SFT sobre un base abierto con licencia Apache 2.0, sirve para entrenar variantes especializadas en dominios concretos con recursos modestos.
- Experimentacion con RL: es el checkpoint de partida declarado para Quark-150M-1M-RL, por lo que resulta adecuado para reproducir o comparar pipelines de GRPO sobre un modelo pequeno.
- Prototipado de agentes con tool calling: sus sesiones agenticas de entrenamiento y su soporte de llamadas a herramientas permiten construir prototipos de agentes de bajo coste computacional.
- Educacion e investigacion academica: su tamano reducido (165M) y su publicacion como artefacto de investigacion lo hacen util para ensenar arquitecturas hibridas y tecnicas de atencion eficiente.
- Evaluacion comparativa de modelos pequenos: sirve como referencia en estudios que comparan modelos de menos de 300M parametros en tareas de chat y razonamiento.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-evaluation-harness 0.4.13, transformers 5.23, pesos float32 y decodificacion greedy. Precision en porcentaje.

| Benchmark | Quark-150M-1M-SFT | Quark-150M-1M-RL | SmolLM2-135M-Instruct | gemma-3-270m-it | LFM2.5-230M | LFM2-350M | LFM2.5-350M | SmolLM2-360M-Instruct | Qwen2.5-0.5B-Instruct | Qwen3-0.6B (no thinking) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Parametros | 165M | 165M | 135M | 268M | 230M | 354M | 354M | 362M | 494M | 596M |
| MMLU (5-shot) | 27,7 | 27,1 | 25,6 | 26,5 | 38,7 | 43,2 | 41, | no disponible | no disponible | no disponible |

Nota: la tabla de benchmarks proporcionada en la model card esta truncada; solo se dispone de la fila MMLU completa para los seis primeros modelos. El resto de resultados no esta disponible en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos float32 (repo de 0,7 GB) el modelo requiere en torno a 0,7 GB solo para pesos; en bfloat16 o float16 baja a aproximadamente 0,35 GB, mas el estado de inferencia.
- Estado de inferencia reducido: solo las 4 capas globales mantienen cache KV completo; las locales guardan 255 tokens de claves/valores y un estado de convolucion de 3 tokens, lo que abarata mucho el coste de contexto largo frente a un transformer convencional.
- GPU recomendadas: cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU o CPU para secuencias cortas; para explotar el contexto de 1M tokens conviene una GPU con suficiente memoria para el cache de las capas globales (A100, H100 o RTX 4090).
- Despliegue: al usar `custom_code` y transformers, la via natural es transformers; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Quark-150M-1M-SFT | 165M | 1.048.576 | 27,7 | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct | 135M | no disponible | 25,6 | no disponible | Hugging Face |
| gemma-3-270m-it | 268M | no disponible | 26,5 | no disponible | Hugging Face |
| LFM2.5-230M | 230M | no disponible | 38,7 | no disponible | Hugging Face |
| Qwen3-0.6B (no thinking) | 596M | no disponible | no disponible | no disponible | Hugging Face |

Quark-150M-1M-SFT destaca por su contexto de 1M tokens, muy superior al de los modelos comparables de su rango, aunque su MMLU queda por debajo de LFM2.5-230M y LFM2-350M. Los datos de contexto y licencia de los modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que no es un producto ni ha sido evaluado para uso en produccion.
- Seguridad no evaluada: aunque se entreno con conversaciones sobre valores y seguridad, su comportamiento seguro no se ha medido.
- Errores factuales y de razonamiento: como todo modelo pequeno, comete fallos de hechos y de logica y puede generar texto sesgado o danino.
- No usar para decisiones que afecten a personas ni desplegar sin evaluacion y salvaguardas propias.
- Limitacion idiomatica: solo se declara soporte de ingles.
- Contexto de 1M tokens: aunque declarado y entrenado, el rendimiento real en secuencias extremas puede degradarse; no se aportan benchmarks especificos de contexto largo en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja el despliegue en produccion sin evaluacion adicional.
- Requiere `custom_code` y una version de transformers compatible (la evaluacion se hizo con transformers 5.23), lo que puede complicar la integracion con otros frameworks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/Quark-150M-1M-SFT
- Modelo base: https://huggingface.co/empero-ai/Quark-150M-1M-Base
- Version con RL: https://huggingface.co/empero-ai/Quark-150M-1M-RL
- SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- gemma-3-270m-it: https://huggingface.co/google/gemma-3-270m-it
- LFM2.5-230M: https://huggingface.co/LiquidAI/LFM2.5-230M
- LFM2-350M: https://huggingface.co/LiquidAI/LFM2-350M
- LFM2.5-350M: https://huggingface.co/LiquidAI/LFM2.5-350M
- SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
