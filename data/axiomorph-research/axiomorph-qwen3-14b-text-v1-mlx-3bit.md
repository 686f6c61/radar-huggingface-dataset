# axiomorph-research/Axiomorph-Qwen3-14B-Text-v1-MLX-3bit

## Resumen

Axiomorph-Qwen3-14B-Text-v1-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen3-14B, empaquetada por axiomorph-research para su ejecucion en Apple Silicon mediante mlx-lm. El paquete ocupa 6,49 GiB en dos shards safetensors y esta pensado para equipos con 16 GB o mas de memoria unificada, lo que permite ejecutar localmente un modelo de 14B con requisitos de memoria moderados.

El modelo conserva la arquitectura y la licencia Apache-2.0 del Qwen3-14B original y cubre generacion de texto, codigo, matematicas y conversacion multilingue (ingles, chino y otros idiomas). Su interes practico radica en la relacion entre precision y huella de memoria: segun la model card, pierde unos 3,2 puntos porcentuales de media macro en un conjunto de seis benchmarks respecto al modelo base en bfloat16 (74,47 % frente a 77,71 %), un intercambio razonable para despliegues locales en portatiles y equipos de sobremesa con chip de Apple.

La ficha se centra en el paquete cuantizado, no en el modelo Qwen3-14B original, y todos los datos de rendimiento proceden de la evaluacion publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen/Qwen3-14B (no se detalla en la informacion disponible; el modelo base Qwen3-14B es un transformer decoder-only) |
| Parametros totales | 14B en el modelo base Qwen/Qwen3-14B (el recuento del paquete cuantizado no verificado por el autor) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits (MLX), con KV cache opcional a 4 bits (--kv-bits 4) |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue segun las etiquetas de la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en dos shards (model-00001-of-00002.safetensors, model-00002-of-00002.safetensors) e indice model.safetensors.index.json |

## Arquitectura y entrenamiento

El paquete es una cuantizacion de 3 bits del modelo Qwen/Qwen3-14B, por lo que hereda la arquitectura del base: un transformer decoder-only denso de 14B parametros. La cuantizacion se ha realizado para el framework MLX de Apple, con pesos en dos shards safetensors y un diseno pensado para mlx-lm (requiere mlx >= 0.33.0 y mlx-lm >= 0.32.2). No se proporciona informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre el metodo exacto de cuantizacion aplicado por el autor.

La model card incluye un chat template en formato Jinja (chat_template.jinja) y permite controlar el modo de razonamiento mediante el parametro enable_thinking en apply_chat_template, lo que sugiere que el modelo base admite razonamiento paso a paso con etiquetas think, aunque la detailed informacion sobre este mecanismo no esta disponible en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, chino y multilingue.
- Generacion de codigo (Python y otros lenguajes), evaluada en HumanEval y MBPP.
- Razonamiento matematico y resolucion de problemas aritmeticos de varios pasos (GSM8K).
- Razonamiento general y conocimiento (MMLU, ARC-Challenge, HellaSwag).
- Soporte de chat template con control de modo razonamiento (enable_thinking).
- Ejecucion local en Apple Silicon con API compatible con OpenAI via mlx_lm.server.
- Capacidad de generar codigo funcional con tests unitarios, segun el ejemplo de la model card.
- No se documenta en la informacion disponible soporte explicito de tool calling, agentes, vision ni audio.

## Casos de uso

- Generacion de codigo en local para desarrolladores con Mac: el proceso puede generar funciones Python con tests unitarios mediante mlx_lm.generate o la API local, evitando enviar codigo a servicios en la nube.
- Asistente de programacion integrado en el flujo de trabajo de un portatil: el servidor local (mlx_lm.server) expone una API compatible con OpenAI, lo que permite conectar el modelo a editores y herramientas que ya hablan ese interfaz.
- Prototipado rapido de aplicaciones de chat multilingue: al soportar ingles y chino con una licencia permisiva, sirve para bot conversacionales locales sin coste por tokens.
- Resolucion de problema matematicos de varios pasos: activando el razonamiento paso a paso (enable_thinking) el modelo alcanza el 82,26 % de exact match en GSM8K en esta cuantizacion, adecuado para tutorias o validacion de ejercicios.
- Evaluacion y benchmarking interno: el paquete admite compararse directamente con el modelo base en bfloat16 para estudiar el impacto de la cuantizacion de 3 bits en una tarea concreta de una organizacion.
- Despliegue en entornos con memoria limitada: con unos 6,49 GiB de pesos, cabe en equipos con 16 GB de memoria unificada, lo que permite ejecutar un 14B sin GPU dedicada.
- Investigacion sobre cuantizacion en Apple Silicon: util como referencia para estudiar la degradacion por cuantizacion en tareas de codigo y matemeticas frente al modelo original.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (modelo base en bfloat16 frente a la cuantizacion de 3 bits):

| Benchmark | Metrica | Qwen/Qwen3-14B (bfloat16) | Axiomorph-Qwen3-14B-Text-v1-MLX-3bit |
|---|---|---|---|
| ARC-Challenge (1.172) | Accuracy | 60,58 % | 59,04 % |
| MMLU (14.042) | Accuracy | 76,22 % | 72,27 % |
| HellaSwag (10.042) | Accuracy | 78,03 % | 75,83 % |
| HumanEval (164) | pass@1 | 87,20 % | 82,32 % |
| MBPP (257) | pass@1 | 80,54 % | 75,10 % |
| GSM8K (1.319) | Exact Match | 83,70 % | 82,26 % |
| Media macro de 6 benchmarks | Media | 77,71 % | 74,47 % |

La degradacion maestra respecto al base es de aproximadamente 3,2 puntos porcentuales, concentrada especialmente en MMLU (3,95 pp) y MBPP (5,44 pp), mientras que en GSM8K la perdida es minima (1,44 pp).

## Requisitos de hardware

- Memoria: el paquete pesa 6,49 GiB; la model card indica que necesita 16 GB o mas de memoria unificada en Apple Silicon.
- Compatibilidad: exclusivo para Apple Silicon con MLX (requiere mlx >= 0.33.0 y mlx-lm >= 0.32.2); no funciona en GPU NVIDIA ni en CPU convencional con este formato.
- Cabe en portatiles Apple con 16 GB de memoria unificada y en equipos con 24 GB o 32 GB; no es un formato para GPU dedicadas como A100, H100 o RTX 4090.
- Despliegue: mlx_lm.generate para inferencia por linea de comandos, mlx_lm.server para API compatible con OpenAI; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se menciona el uso de --kv-bits 4 para reducir el KV cache, pero no hay cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento relevante |
|---|---|---|---|---|---|
| Axiomorph-Qwen3-14B-Text-v1-MLX-3bit | 14B (base) | No disponible | Apache-2.0 | Hugging Face, formato MLX | Media macro 74,47 % en 6 benchmarks |
| Qwen/Qwen3-14B (bfloat16) | 14B | No disponible | Apache-2.0 | Hugging Face | Media macro 77,71 % en los mismos 6 benchmarks |
| Axiomorph-Qwen3-14B-Text-v1-MLX-3bit vs. otras cuantizaciones GGUF de Qwen3-14B | 14B | No disponible | Apagable segun la cuantizacion | No disponible | No se han encontrado datos de comparacion en la informacion proporcionada |

La comparacion directa mas significativa es con el modelo base Qwen/Qwen3-14B en bfloat16: misma licencia y arquitectura, con una perdida media de 3,2 pp a cambio de reducir la huella a 6,49 GiB y habilitar ejecucion en Apple Silicon. No se dispone de datos de otras cuantizaciones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada el rendimiento: la media macro cae unos 3,2 pp frente al bfloat16, con perdidas maximas en MBPP (5,44 pp) y MMLU (3,95 pp).
- La aritmetica directa sin cadena de razonamiento puede fallar a este nivel de bits; se recomienda activar el razonamiento paso a paso para matematicas de varios pasos.
- Hereda las limitaciones del Qwen/Qwen3-14B original: cobertura de idiomas (principalmente ingles y chino), fecha de corte de conocimiento y sesgos del modelo base, sin detalles adicionales en la documentacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero deben revisarse las obligaciones de atribucion del modelo base y del paquete.
- Riesgo de aluncinacion propio de los modelos generativos de 14B, no cuantificado en la model card.
- Exclusividad para Apple Silicon con MLX: no es portable directamente a otros aceleradores sin reconversion.
- La longitud de contexto del paquete no se documenta; conviene verificar la del modelo base Qwen/Qwen3-14B antes de usarlo en tareas que dependan de ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-14B-Text-v1-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio de benchmarks del autor: https://github.com/axiomorph-research/benchmarks
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Contacto de evaluacion: evals@axiomorph-research.org
- X: https://x.com/Axiomorph_AI
- Bluesky: https://bsky.app/profile/axiomorph-research.bsky.social
