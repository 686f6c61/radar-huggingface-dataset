# 96kevinli29/Qwen3-1.7B-Qwen3-4B-OPD-Distill

## Resumen

Qwen3-1.7B-Qwen3-4B-OPD-Distill es un modelo de lenguaje de 1.720.574.976 parametros derivado de la familia Qwen3, publicado por el usuario 96kevinli29 y mantenido por la comunidad Sea-Fill. Se trata de un modelo de razonamiento matematico obtenido mediante destilacion on-policy: el estudiante es Qwen3-1.7B, previamente ajustado con supervisión (SFT) sobre soluciones de Qwen3-8B, y el profesor es Qwen3-4B en modo thinking. El objetivo es trasladar capacidad de razonamiento de cadena larga a un modelo pequeno que quepa en hardware modesto.

El modelo resuelve problemas de matematicas con un presupuesto de respuesta muy amplio (hasta 30.720 tokens en evaluacion) y emplea una estructura de respuesta con etiquetas think seguidas de la solucion final encerrada en `\boxed{}`. La relevancia actual reside en que documenta de forma transparente el efecto de la destilacion on-policy a pequena escala: mejora la fiabilidad en un solo intento (pass@1) pero no eleva claramente el techo de capacidad (pass@120).

La arquitectura subyacente es la de Qwen3-1.7B (transformer decoder-only denso), distribuida en formato safetensors con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 6,9 GB y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de despliegue con vLLM, `max_model_len=32768`) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-1.7B, un transformer decoder-only denso con atencion por causalidad estandar. El proceso de entrenamiento consta de dos fases: primero, un ajuste supervisado (SFT) de Qwen3-1.7B-Base sobre soluciones generadas por Qwen3-8B; despues, una destilacion on-policy en la que el estudiante muestrea sus propias respuestas y cada token se entrena hacia el profesor Qwen3-4B mediante KL inversa por token, usando las top-64 log-probabilidades del profesor. El entrenamiento se ejecuto durante 142 pasos sobre 13.597 problemas del dataset DAPO-Math-17k, en modo thinking, con respuestas limitadas a 7.168 tokens y el framework verl (semilla 1).

La innovacion principal es el enfoque de destilacion on-policy a escala pequena: en lugar de destilar sobre trayectorias fijas del profesor, el estudiante genera sus propias trayectorias y se corrige token a token contra la distribucion del profesor, lo que reduce la discrepancia de exposicion (exposure bias). El formato de chat sigue la plantilla de Qwen, con el turno del asistente estructurado como etiquetas think que contienen el razonamiento y, a continuacion, la solucion final. El token de fin de secuencia se fija a `<|im_end|>` y el sufijo de prompt recomendado es "Please reason step by step, and put your final answer within \boxed{}."

## Capacidades

- Generacion de texto y razonamiento matematico de cadena larga (long chain-of-thought) en modo thinking.
- Resolucion de problemas de matematicas competitivas (AMC, AIME, GSM8K) con respuesta final en formato `\boxed{}`.
- Razonamiento paso a paso con presupuestos de hasta 30.720 tokens de salida.
- Generacion conversacional multi-turno mediante la plantilla de chat de Qwen.
- Soporte de tool calling / function calling: no disponible; el autor indica explicitamente que no esta ajustado para uso de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada; el razonamiento multi-paso se limita al dominio matematico.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo thinking con etiquetas think; sin vision ni audio.

## Casos de uso

- Tutoria de matematicas paso a paso: el modelo genera razonamientos detallados y verificables con respuesta final en `\boxed{}`, adecuado para plataformas educativas que necesitan explicaciones largas y estructuradas en ingles.
- Generacion de soluciones para benchmarks de matematicas: util para investigadores que necesitan un modelo pequeno que produzca cadenas de razonamiento largas para comparar metodos de destilacion o decodificacion.
- Destilacion ulterior a modelos aun mas pequenos: al ser un estudiante ya destilado, sirve como profesor intermedio o punto de partida para experimentos de compresion adicionales.
- Evaluacion de tecnicas de decodificacion con presupuesto largo: su comportamiento documentado entre pass@1 y pass@120 lo hace idoneo para estudiar el equilibrio entre fiabilidad en un intento y techo de capacidad.
- Despliegue en hardware de consumo para prototipos de razonamiento: con 1,7B parametros y contexto de 32k, puede ejecutarse en GPU consumer para pruebas de concepto de asistentes matematicos.
- Generacion de datasets sinteticos de razonamiento matematico: puede producir trayectorias largas etiquetadas con respuesta final para entrenar o evaluar otros modelos.
- Investigacion sobre exposure bias: la configuracion de destilacion on-policy documentada permite reproducir y extender el experimento con el framework verl.

## Benchmarks y rendimiento

Evaluacion en modo thinking, temperatura 0,6, puntuacion estricta (la respuesta debe terminar, cerrar las etiquetas think y dar la respuesta correcta). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y de 8.192 para GSM8K (200 problemas) y BBH. Celdas como pass@1 / pass@120 en porcentaje.

| Modelo (1,7B) | GSM8K | AMC23, presupuesto 16k | AMC23, presupuesto 30k |
|---|---|---|---|
| Mejor antes de destilar (base o inicio SFT) | 60 / 99 | 27 / 88 | 27 / 88 |
| Destilado de Qwen3-8B | 78 / 96 | 33 / 62 | 38 / 72 |
| Este modelo (destilado de Qwen3-4B) | 80 / 96 | 33 / 65 | 37 / 78 |

El pass@120 de GSM8K para este modelo se calcula con 32 intentos por problema. No se han publicado resultados de BBH ni de AIME 2026 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en fp16 (1,72B parametros) y alrededor de 1,8-2 GB en cuantizacion de 8 bits; en 4 bits, en torno a 1 GB mas overhead de contexto.
- GPU recomendadas: A100 o H100 para servir con contexto completo de 32k y lotes grandes; RTX 4090 o RTX 3090 para inferencia interactiva con contexto largo.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas de 6-8 GB con cuantizacion; el contexto de 32k incrementa el uso de memoria KV.
- Opciones de despliegue: vLLM (ejemplo oficial de la model card con `max_model_len=32768`), transformers, text-generation-inference (tag `text-generation-inference`), y herramientas compatibles con safetensors; llama.cpp u Ollama requeririan conversion a GGUF no documentada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K pass@1 | AMC23 pass@1 (30k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B-Qwen3-4B-OPD-Distill) | 1,72B | 32.768 | 80 | 37 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT | 1,72B | 32.768 (segun despliegue) | 78 | 38 | Apache 2.0 | Hugging Face |
| Base o inicio SFT (mejor antes de destilar) | 1,72B | 32.768 (segun despliegue) | 60 | 27 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos reportados en la model card; no se dispone de datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional ni para uso de herramientas, por lo que su comportamiento fuera del dominio matematico puede ser deficiente.
- Riesgo de alucinacion en razonamientos largos: al tratarse de un modelo pequeno con presupuestos de salida muy amplios, algunas respuestas a problemas dificiles agotan el presupuesto antes de dar la respuesta final, lo que se contabiliza como fallo.
- Limitacion de idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- El techo de capacidad (pass@120) no mejora claramente respecto al modelo previo a la destilacion, segun el propio autor; la mejora se concentra en la fiabilidad de un solo intento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los modelos base Qwen3 y del dataset DAPO-Math-17k citados.
- En produccion, conviene fijar el token de parada `<|im_end|>` y validar el formato `\boxed{}` de forma estricta para evitar respuestas truncadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-4B-OPD-Distill
- Modelo base (SFT): https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-SFT
- Modelo hermano destilado de Qwen3-8B: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill-TeacherSFT
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Familia Qwen3: https://huggingface.co/Qwen
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
