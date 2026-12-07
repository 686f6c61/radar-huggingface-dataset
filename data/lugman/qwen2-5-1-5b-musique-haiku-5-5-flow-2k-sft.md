# lugman/Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT

## Resumen

Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT es un ajuste fino supervisado del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 1.543.714.304 parametros totales, y ha sido entrenado especificamente sobre 2.000 preguntas multi-salto del dataset MuSiQue (2 y 3 saltos), con soluciones paso a paso generadas por Claude Haiku. Su proposito es mejorar el razonamiento multi-hop sobre contextos documentales, una tarea en la que los modelos pequenos suelen fallar por la necesidad de encadenar evidencia dispersa.

El modelo es relevante como ejemplo de especializacion de un LLM pequeno mediante SFT sobre un dataset sintetico de razonamiento, y resulta util para quienes investigan tecnicas de destilacion de cadenas de pensamiento desde modelos mayores hacia modelos de 1.500 millones de parametros. La licencia Apache 2.0 y el formato safetensors facilitan su integracion en pipelines existentes con transformers y text-generation-inference.

No obstante, conviene subrayar que se trata de un experimento de investigacion con un unico idioma declarado (ingles) y sin datos de contexto extendido mas alla del nativo de Qwen2.5. El repositorio ocupa 9,3 GB, lo que sugiere la presencia de multiples checkpoints (ramas epoch-1 y epoch-2) ademas de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; compatible con cuantizacion posterior via GPTQ/AWQ/GGUF, no documentado por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de entrenamiento | lugman/MuSiQue-Haiku-5.5-Flow-2K (config `flow`) |
| Tamano del repositorio | 9,3 GB |
| Descargas | 146 |
| Likes | 0 |
| Fecha de creacion | 2026-12-03 |
| Fecha de actualizacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). No se introduce ninguna modificacion arquitectonica respecto al modelo base; el cambio es exclusivamente de pesos mediante ajuste fino supervisado (SFT).

El entrenamiento se realizo sobre 2.000 preguntas multi-salto del dataset MuSiQue (configuracion `flow`), con soluciones paso a paso redactadas por Claude Haiku 5.5 y utilizadas tal cual. Se empleo una semilla de entrenamiento fija (3407) y tres epocas, con ramas `epoch-1` y `epoch-2` que contienen los pesos tras la primera y segunda epoca respectivamente. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT. Tampoco se detalla la configuracion de hiperparametros (learning rate, batch size, scheduler) ni si se aplicaron tecnicas como LoRA o entrenamiento completo.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento multi-hop sobre preguntas que requieren encadenar evidencia de 2 o 3 saltos, especialidad del ajuste fino.
- Resolucion de problemas matematicos (MATH) con una precision del 32,0 % segun la model card.
- Generacion de codigo (MBPP) con una tasa de aprobado del 33,9 %.
- Seguimiento de instrucciones (IFEval) con una precision del 25,1 %.
- Razonamiento cientifico basico (ARC-Challenge) con una precision del 66,0 %.
- Soporte de tool calling / function calling: no disponible en la documentacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por el entrenamiento en cadenas de solucion, pero sin soporte explicito de agentes.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en destilacion de razonamiento: el modelo sirve como caso de estudio para analizar como un LLM de 1.500 millones de parametros absorbe cadenas de pensamiento generadas por un modelo mayor (Claude Haiku) sobre un dataset controlado de 2.000 ejemplos.
- Evaluacion de robustez multi-hop: util para reproducir y comparar resultados de F1 (45,9 %) y exact match (36,9 %) en MuSiQue frente a otros ajustes finos, gracias a la semilla fija y las ramas por epoca que permiten estudiar la evolucion del aprendizaje.
- Prototipado de sistemas de question answering documental: el modelo puede integrarse en un pipeline RAG ligero donde el contexto recuperado exija encadenar varios fragmentos, aunque su ventana de contexto debe confirmarse antes de desplegar.
- Generacion de explicaciones paso a paso: adecuado para tareas educativas o de asistencia donde se requiera una traza de razonamiento explicita, siempre con supervision humana por el riesgo de alucinacion.
- Benchmarking de modelos pequenos en tareas de codigo y matematicas: sirve como linea base para comparar el impacto del SFT especializado frente al Qwen2.5-1.5B-Instruct original en MBPP y MATH.
- Experimentacion academica con licencia permisiva: al ser Apache 2.0, puede modificarse y redistribuirse en entornos de investigacion sin restricciones comerciales, aunque con las cautelas propias de un modelo experimental.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Metrica | Puntuacion |
|---|---|---|
| MuSiQue | F1 | 45,9 |
| MuSiQue | Exact match | 36,9 |
| MATH | Accuracy | 32,0 |
| IFEval | Accuracy | 25,1 |
| ARC-Challenge | Accuracy | 66,0 |
| MBPP | Pass rate | 33,9 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la misma configuracion de evaluacion, por lo que no es posible cuantificar la mejora atribuible al ajuste fino a partir de la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 5 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1,6 GB para pesos; en 4 bits, alrededor de 0,8-1 GB, aunque el autor no documenta versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) puede ejecutar el modelo en fp16 con comodidad; para despliegue en produccion con concurrencia se recomienda A100, H100 o L40S.
- Cabe en GPU consumer: si, en tarjetas con al menos 6-8 GB de VRAM segun cuantizacion y longitud de contexto.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); compatible con vLLM y llama.cpp/Ollama previa conversion a GGUF, aunque el autor no publica artefactos en esos formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT | 1.543.714.304 | no disponible | Apache 2.0 | SFT sobre MuSiQue multi-hop | Hugging Face (146 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.543.714.304 | 32.768 tokens (segun documentacion oficial de Qwen, no verificada en esta ficha) | Apache 2.0 | Modelo base instructivo generalista | Hugging Face (ampliamente distribuido) |
| Qwen2.5-1.5B (base) | 1.543.714.304 | 32.768 tokens (segun documentacion oficial de Qwen, no verificada en esta ficha) | Apache 2.0 | Modelo preentrenado sin instrucciones | Hugging Face |

La comparativa se limita al ecosistema Qwen2.5-1.5B porque no se dispone de datos de benchmarks de modelos alternativos en la misma configuracion de evaluacion. Cualquier comparacion de rendimiento con otros ajustes finos de la misma categoria requeriria reejecutar las evaluaciones bajo condiciones identicas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen2.5-1.5B-Instruct y entrenarse sobre un dataset sintetico generado por Claude Haiku, puede heredar sesgos del modelo base y del generador de datos.
- Riesgo de alucinacion: elevado en tareas multi-hop, ya que el modelo genera cadenas de razonamiento paso a paso y un solo salto incorrecto invalida la respuesta final; el F1 de 45,9 % en MuSiQue indica que mas de la mitad de la respuesta no coincide con la referencia.
- Limitaciones de contexto: la longitud de contexto no se especifica en la model card; no debe asumirse el contexto nativo de Qwen2.5 sin verificacion empirica, especialmente tras el ajuste fino.
- Limitaciones de idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta validado y probablemente degrade su rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de entrenamiento (MuSiQue-Haiku-5.5-Flow-2K) y las condiciones de generacion con Claude Haiku deben revisarse por separado antes de un uso comercial.
- Caveats para produccion: se trata de un experimento de investigacion con 0 likes y 146 descargas, sin validacion externa; el rendimiento en IFEval (25,1 %) y MBPP (33,9 %) es bajo para tareas de instrucciones y codigo, por lo que no se recomienda como modelo generalista en produccion.
- El repositorio de 9,3 GB incluye multiples checkpoints (ramas epoch-1 y epoch-2), lo que puede confundir en el despliegue si no se selecciona explicitamente la rama principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-Haiku-5.5-Flow-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Haiku-5.5-Flow-2K
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
