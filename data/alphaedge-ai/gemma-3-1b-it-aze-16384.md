# alphaedge-ai/gemma-3-1b-it-aze-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-aze-16384` es una version recortada (trimmed) de `google/gemma-3-1b-it` optimizada para el idioma azerbaiyano mediante reduccion de vocabulario. El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Hugging Face para eliminar los tokens del vocabulario original poco relevantes para el azerbaiyano, pasando de 262.144 tokens a 16.384 (una reduccion del 93,75 %). El resultado es un modelo un 28,31 % mas pequeno: 716.770.432 parametros frente a los 999.885.952 del original.

La arquitectura subyacente es `gemma3_text`, el backbone de texto de la familia Gemma 3 de Google, con pesos en formato `safetensors` y pipeline `text-generation`. Al conservar el ajuste conversacional (sufijo `-it`) del modelo base, mantiene la capacidad de mantener dialogos multi-turno, pero con una huella de memoria notablemente inferior, lo que lo hace atractivo para despliegues en entornos con recursos limitados donde solo se necesita azerbaiyano.

Su relevancia actual radica en que demuestra una via practica de especializacion linguistica: reducir el vocabulario para abaratar el modelo sin reentrenar desde cero, a costa de degradar el rendimiento en otros idiomas. La mineria del vocabulario se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only, base Gemma 3) |
| Parametros totales | 716.770.432 (original: 999.885.952) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 16.384 tokens (original: 262.144) |
| Tamano del repositorio | 1,4 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3 1B instruct, un transformer decoder-only con atencion de tipo estandar y ajuste instructivo. No se ha realizado un reentrenamiento completo: la modificacion consiste en el recorte del vocabulario (trimming) y el ajuste de las matrices de embedding y de la capa de salida (LM head) al nuevo tamano de 16.384 tokens. Los pesos restantes se conservan del modelo base `google/gemma-3-1b-it`.

El proceso de seleccion de tokens se baso en la mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, identificando los tokens mas frecuentes y relevantes para el azerbaiyano. La reduccion del vocabulario elimina el 93,75 % de los tokens originales, lo que explica la caida de parametros del 28,31 %. No se dispone de informacion sobre datos adicionales de entrenamiento, RLHF/DPO ni innovaciones tecnicas adicionales mas alla del propio metodo de trimming.

## Capacidades

- Generacion de texto conversacional en azerbaiyano, heredada del ajuste instructivo del modelo base.
- Razonamiento y respuesta a instrucciones en formato chat mediante `apply_chat_template`.
- Capacidad multilingue muy limitada: al haberse eliminado los tokens no frecuentes en azerbaiyano, el rendimiento en otros idiomas puede degradarse significativamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base, no confirmado para esta version).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Inferencia compatible con `text-generation-inference` y endpoints compatibles.

## Casos de uso

- Atencion al cliente en azerbaiyano: el modelo puede gestionar conversaciones multi-turno en ese idioma con una huella de memoria reducida, adecuado para despliegues en servidores modestos donde solo se atiende a usuarios azerbaiyanos.
- Generacion de contenido localizado: redaccion de resumenes, respuestas y textos en azerbaiyano con un coste de inferencia inferior al del modelo original gracias a los 716 M de parametros.
- Clasificacion y etiquetado de texto en azerbaiyano: uso como base para tareas de NLP ligero (moderacion, categorizacion) en pipelines donde el ahorro de VRAM es critico.
- Prototipado rapido en entornos de desarrollo: al caber en GPU de consumo y requerir menos memoria, permite iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Despliegue en el borde (edge) o en contenedores ligeros: el menor tamano del repositorio (1,4 GB) y de parametros facilita empaquetar el modelo en entornos con almacenamiento y RAM limitados.
- Educacion e investigacion sobre trimming: sirve como caso de estudio reproducible para evaluar el impacto de la reduccion de vocabulario en un modelo instructivo concreto.
- Chatbot interno de bajo coste: integracion via `transformers` o `text-generation-inference` para asistentes internos en azerbaiyano con requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 716 M de parametros, en precision completa (fp32) rondaria unos 2,9 GB, en fp16/bf16 unos 1,4 GB y en cuantizacion de 4 bits por debajo de 1 GB (estimaciones derivadas del numero de parametros, no publicadas por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, cabria en GPU de consumo como RTX 3060, RTX 4060 o superiores, y en GPU de datacenter (A100, H100) con holgura.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 2 GB de VRAM en fp16 y menos en cuantizacion (no confirmado por el autor).
- Opciones de despliegue: `transformers` (confirmado en la model card), `text-generation-inference` y endpoints compatibles (segun tags). Otras opciones como llama.cpp, Ollama o vLLM no estan confirmadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-aze-16384 | 716.770.432 | 16.384 | azerbaiyano | Gemma Terms of Use | no disponible |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | multilingue | Gemma Terms of Use | no disponible |
| Otros modelos trimmed de la familia Gemma 3 1B | no disponible | no disponible | segun idioma | Gemma Terms of Use | no disponible |

La comparativa directa mas relevante es frente al modelo base `google/gemma-3-1b-it`: el trimmed reduce parametros un 28,31 % y vocabulario un 93,75 %, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del azerbaiyano: al eliminar tokens no frecuentes en `az`, el modelo puede fallar o producir salidas pobres en otros idiomas, incluido el castellano.
- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los del modelo base Gemma 3 1B.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de 1B de parametros; no se han publicado evaluaciones especificas para esta version.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial y cumplir con las obligaciones de atribucion. El modelo no esta afiliado ni respaldado por Google.
- Caveat de produccion: al ser una version trimmed, conviene validar el rendimiento real en azerbaiyano antes de desplegar, ya que el autor no publica metricas de evaluacion.
- Longitud de contexto: no disponible en la informacion proporcionada; debe consultarse en el modelo base Gemma 3 1B.
- Compatibilidad de tokenizer: el tokenizer ha sido modificado (16.384 tokens), por lo que no es intercambiable con el del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-aze-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
