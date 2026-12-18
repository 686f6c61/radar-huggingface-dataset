# 96kevinli29/Qwen3-4B-MathThink-Distill

## Resumen

Qwen3-4B-MathThink-Distill es un repositorio de modelos derivados de Qwen3-4B-Base, desarrollado por 96kevinli29 junto con la Sea-Fill Community, que contiene cinco modelos de lenguaje de 4.000 millones de parametros ajustados mediante SFT para resolver problemas matematicos con razonamiento largo paso a paso. La particularidad del release es que el mismo procedimiento de entrenamiento se aplica sobre trazas de razonamiento procedentes de cinco modelos fuente distintos (DeepSeek-R1, Qwen3.8-27B, Gemma 4 26B-A4B e Inkling 2 Mini en dos variantes), lo que permite comparar el efecto de la calidad y el estilo de las trazas de destilacion sobre un modelo base identico.

Cada carpeta del repositorio es un modelo completo e independiente. El modelo genera su cadena de razonamiento dentro de etiquetas think y emite la respuesta final encerrada en `\boxed{}`. Se publican dos versiones de cada variante: una entrenada en bfloat16 (baseline de baja precision) y una retrenada con pesos entrenables en float32, que segun el autor obtiene puntuaciones claramente superiores y es la recomendada para uso. El repositorio ocupa 112,6 GB en total, esta bajo licencia Apache 2.0 y solo declara soporte de ingles.

Su relevancia practica es doble: por un lado, ofrece un modelo de 4B parametros con capacidad de razonamiento matematico extendido (hasta 16.384 tokens de presupuesto) ejecutable en hardware de consumo; por otro, actua como estudio controlado sobre destilacion de cadenas de pensamiento largas, mostrando que las trazas de DeepSeek-R1 superan ampliamente a las de los otros modelos fuente con el mismo presupuesto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenamiento con secuencias de hasta 16.384 tokens; longitud maxima nativa del base no disponible |
| Tipos de cuantizacion | No documentados por el autor; pesos en float32 (bfloat16 en las carpetas originales), cargables en bfloat16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only denso de 4.000 millones de parametros, y se somete a un ajuste fino completo (full fine-tuning) de 5 epocas, hasta el checkpoint final en el paso 830, con tamano de lote 32, tasa de aprendizaje 2e-5 y longitud de secuencia de hasta 16k tokens. El conjunto de datos son 5.314 trazas matematicas verificadas como correctas por modelo, generadas por el modelo fuente correspondiente. El prompt de entrenamiento anade el sufijo "Please reason step by step, and put your final answer within `\boxed{}`" y el token de fin de secuencia se fija a `<|im_end|>`.

La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: se comparan cinco fuentes de trazas (DeepSeek-R1 via OpenR1-Math-220k, Qwen3.8-27B, Gemma 4 26B-A4B, Inkling 2 Mini e Inkling 2 Mini con el razonamiento reescrito en frases completas) sobre el mismo base y con el mismo presupuesto de entrenamiento. Ademas, se publica una segunda tanda retrenada con pesos entrenables en float32, porque en la primera tanda en bfloat16 muchas actualizaciones pequenas se redondearon a cero; el autor recomienda explicitamente usar las carpetas `fp32/`. No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto con razonamiento matematico largo paso a paso dentro de etiquetas think, seguido de respuesta final en `\boxed{}`.
- Resolucion de problemas de competicion (AIME 2025 y 2026) y de nivel posgrado en ciencias (GPQA Diamond), con presupuesto de hasta 16.384 tokens de razonamiento.
- Modo thinking activado por defecto; la model card no describe un modo sin razonamiento.
- Generacion de codigo, vision, audio y capacidades multimodales: no disponibles.
- Tool calling / function calling: no disponible; el autor indica que el modelo no esta ajustado para uso de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de agente; el razonamiento multi-paso existe solo dentro de la cadena de pensamiento matematica.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Evaluacion comparativa de destilacion de cadenas de pensamiento: el repositorio permite reproducir el mismo ajuste con trazas de cinco modelos fuente y medir el impacto en AIME y GPQA, util para investigacion en SFT y distillation.
- Resolucion de problemas matematicos de competicion en local: con 4B parametros y cuantizacion agresiva cabe en GPU de consumo, lo que permite ejecutar problemas tipo AIME sin depender de APIs externas.
- Generacion de soluciones paso a paso para plataformas educativas: el formato de etiquetas think mas `\boxed{}` permite separar el razonamiento de la respuesta final de forma programatica y mostrar el desarrollo al estudiante.
- Filtrado y verificacion de datasets matematicos: el modelo puede generar trazas candidatas que luego se validan con un comprobador simbolico, aprovechando el formato de respuesta estricto.
- Base para ajuste posterior en dominios cientificos: al estar bajo Apache 2.0 y sobre Qwen3-4B-Base, sirve como punto de partida para fine-tuning en fisica, quimica o estadistica con datos propios.
- Prototipado de pipelines de razonamiento con presupuesto de tokens: el limite de 16.384 tokens permite estudiar el compromiso entre precision y coste computacional en tareas de razonamiento largo.
- Inferencia en entornos con restricciones de privacidad: al ser un modelo de 4B desplegable en una sola GPU, se puede usar en entornos sanitarios o financieros donde no se permite enviar problemas a servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor en modo thinking, temperatura 0,6, top-p 0,95, top-k 20, presupuesto de 16.384 tokens y coincidencia estricta de respuesta (una respuesta cortada antes de la respuesta final cuenta como incorrecta). AIME es avg@32 y GPQA Diamond es avg@4, en porcentaje.

| Carpeta (fp32) | Fuente de trazas | AIME 2025 avg@32 | AIME 2026 avg@32 | AIME 2025 pass@32 | AIME 2026 pass@32 |
|---|---|---|---|---|---|
| `fp32/deepseek-r1` | DeepSeek-R1 (OpenR1-Math-220k) | 23,8 | 25,5 | 60 | 63 |
| `fp32/qwen3.8-27b` | Qwen3.8-27B | 12,8 | 10,7 | 33 | 37 |
| `fp32/gemma-4-26b-a4b` | Gemma 4 26B-A4B | 14,3 | 13,4 | 27 | 33 |
| `fp32/inkling-2-mini` | Inkling 2 Mini | 13,1 | 12,1 | 33 | 40 |
| `fp32/inkling-2-mini-rephrased` | Inkling 2 Mini reescrito | 14,0 | 12,5 | 43 | 37 |

Version original entrenada en bfloat16 (mismo protocolo, AIME avg@32, GPQA Diamond avg@4):

| Carpeta | Fuente de trazas | AIME 2025 | AIME 2026 | GPQA Diamond |
|---|---|---|---|---|
| `deepseek-r1` | DeepSeek-R1 (OpenR1-Math-220k) | 19,8 | 20,6 | 26,5 |
| `qwen3.8-27b` | Qwen3.8-27B | 8,0 | 7,8 | 24,5 |
| `gemma-4-26b-a4b` | Gemma 4 26B-A4B | 8,0 | 8,3 | 6,9 |
| `inkling-2-mini` | Inkling 2 Mini | 8,0 | 5,1 | 16,5 |

No se publican resultados de MMLU, HumanEval, GSM8K ni comparativas frente a modelos externos al propio repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8 GB en bfloat16 para un modelo de 4B (los pesos fp32 ocupan unos 16 GB, pero el autor indica que cargar en bfloat16 para inferencia es correcto); en cuantizacion de 4 bits el peso baja a unos 2-3 GB, aunque el autor no documenta cuantizaciones oficiales.
- GPUs recomendadas: A100, H100 o L40S para lotes grandes y contexto completo de 16k; RTX 4090 (24 GB) para inferencia en bfloat16 con holgura.
- GPU de consumo: cabe en RTX 3090/4090 en bfloat16 y en GPUs de 8-12 GB (RTX 3060 Ti, RTX 4070) con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (`AutoModelForCausalLM` con `subfolder`), vLLM descargando una carpeta concreta y pasando su ruta local. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Con presupuesto de 16.384 tokens por problema, la latencia puede ser alta en problemas dificiles; el autor advierte que muchas respuestas agotan el presupuesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento matematico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-MathThink-Distill (este) | 4B | Entrenado hasta 16k | AIME 2025 avg@32 hasta 23,8 (variante deepseek-r1 fp32) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4B | No disponible en la informacion | Base sin ajuste matematico especifico | Apache 2.0 | Hugging Face |
| DeepSeek-R1 (fuente de trazas) | No disponible en la informacion | No disponible | Modelo fuente de las trazas con mejores resultados | No disponible en la informacion | Hugging Face |
| Qwen3.8-27B / Gemma 4 26B-A4B / Inkling 2 Mini (fuentes de trazas) | 26B-27B (Gemma 4 con 4B activos) | No disponible | Usados como fuentes de trazas; sus trazas rinden peor que las de R1 | No disponible en la informacion | Hugging Face |

La comparativa directa con otros modelos de razonamiento de 4B no esta publicada en la informacion disponible.

## Limitaciones y advertencias

- En problemas dificiles, muchas respuestas agotan el presupuesto de 16.384 tokens antes de emitir la respuesta final y cuentan como incorrectas; algunas entran en bucles de repeticion.
- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional, chat general ni uso de herramientas.
- Solo ingles declarado; el rendimiento en otros idiomas no esta evaluado.
- Las trazas provienen de modelos de terceros (DeepSeek-R1, Qwen, Gemma, Inkling); el autor advierte de revisar sus terminos de uso antes de reutilizar los datos o los modelos derivados.
- Las carpetas originales en bfloat16 son un baseline de baja precision con actualizaciones redondeadas; el autor recomienda usar las carpetas `fp32/` para obtener los resultados publicados.
- Riesgo de alucinacion en pasos intermedios del razonamiento no cuantificado; la evaluacion usa coincidencia estricta de la respuesta final, no verificacion del proceso.
- El repo ocupa 112,6 GB por contener cinco modelos en dos precisiones; descargar solo la carpeta necesaria.
- Riesgo de sesgos heredado del modelo base y de las trazas de destilacion; no hay analisis de sesgo publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-MathThink-Distill
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo Qwen3 (cita solicitada): https://huggingface.co/Qwen
- Dataset OpenR1-Math-220k (cita solicitada): https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Sea-Fill Community: https://huggingface.co/SeaFill2025
