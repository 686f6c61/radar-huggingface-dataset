# ITLL/Mellum2-12B-A2.5B-Thinking

## Resumen

Mellum2-12B-A2.5B-Thinking es un modelo de lenguaje de tipo asistente con razonamiento explícito desarrollado por JetBrains, publicado bajo licencia Apache 2.0. Emplea una arquitectura Mixture-of-Experts (MoE) con 12.150 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, lo que permite un coste de inferencia cercano al de un modelo de 2.5B pese a disponer de la capacidad de uno de 12B. Está disenado especificamente para tareas que requieren cadena de pensamiento antes de la respuesta final: depuracion compleja, planificacion multi-paso, flujos agénticos y problemas matematicos.

El modelo se obtiene a partir de `Mellum2-12B-A2.5B-Base` mediante un proceso en dos fases: un ajuste supervisado (SFT) en el que la perdida se calcula unicamente sobre el turno final del asistente, seguido de aprendizaje por refuerzo con recompensas verificables (RLVR) sobre una mezcla de datos mas exigente que incluye un subconjunto de matematicas de formato largo. La salida de razonamiento se emite en bloques delimitados por etiquetas think antes de la respuesta definitiva.

La arquitectura combina capas de atencion de ventana deslizante (1.024 tokens) con capas de atencion completa, alcanzando una longitud de contexto de 131.072 tokens. Esta pensado para desarrolladores que necesitan un modelo compacto y desplegable en infraestructura moderada, pero con capacidades de razonamiento y uso de herramientas que lo sitúan en la gama de modelos de codigo y agentes de su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida sliding-window + full attention |
| Parametros totales | 12.149.923.072 (12,15B) |
| Parametros activos | 8 de 64 expertos por token (~2,5B) |
| Longitud de contexto | 131.072 tokens (ventana deslizante de 1.024) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; cuantizaciones de terceros no documentadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo consta de 28 capas con un tamano oculto de 2304, tamano intermedio de 7168 y tamano intermedio MoE de 896. La capa MoE contiene 64 expertos de los que se activan 8 por token. La atencion utiliza GQA con 32 cabezas para las consultas (Q) y 4 para claves y valores (KV), lo que reduce el coste de memoria del KV cache. Combina capas de atencion de ventana deslizante de 1.024 tokens con capas de atencion completa, un diseno que abarata el coste computacional en contextos largos manteniendo acceso global. El vocabulario es de 98.304 tokens y la precision de los pesos es bfloat16.

El entrenamiento parte del checkpoint base y aplica SFT con la perdida restringida al turno final del asistente, seguido de RLVR sobre una mezcla de datos mas dificil que incluye matematicas de formato largo. Este esquema de refuerzo con recompensas verificables es el responsable directo de las capacidades de razonamiento y de la emision de trazas de pensamiento. La familia Mellum 2 incluye checkpoints intermedios (Base-Pretrain, Base, Instruct-SFT, Thinking-SFT, Instruct y Thinking) que permiten trazar el pipeline completo de post-entrenamiento.

## Capacidades

- Generacion de texto y razonamiento explicito mediante cadenas de pensamiento emitidas en bloques con etiquetas think antes de la respuesta final.
- Generacion y depuracion de codigo; el modelo declara resultados en LiveCodeBench v6.
- Razonamiento matematico multi-paso, con soporte para problemas de competicion (AIME) y aritmetica con perturbaciones (GSM-Plus).
- Tool calling y function calling, con soporte documentado en vLLM mediante `--enable-auto-tool-choice` y parser `hermes`.
- Flujos agénticos y planificacion multi-paso, evaluado en BFCL v3 y v4.
- Seguimiento de instrucciones estrictas (IFEval).
- Capacidades multilingues limitadas al ingles.
- Modo de razonamiento (thinking) activado por defecto; para respuestas directas sin traza se recomienda el checkpoint Instruct.
- Sin capacidades de vision ni audio documentadas.

## Casos de uso

- Depuracion de codigo en produccion: el modelo puede razonar paso a paso sobre trazas de error, reproducir el fallo y proponer un parche, aprovechando su modo thinking para no saltar a la primera hipotesis. Su rendimiento declarado en LiveCodeBench v6 (69,9 pass@1) lo hace adecuado para pipelines de revision automatizada.
- Agentes autonomos con uso de herramientas: gracias al soporte de tool calling en vLLM y a su evaluacion en BFCL, puede integrarse como planificador en un agente que consulte APIs, bases de datos o ejecute comandos, encadenando varios pasos con razonamiento intermedio.
- Asistente de matematicas y analisis cuantitativo: con 87,0 de exact match en GSM-Plus y 58,4 en AIME, es util para resolver problemas aritmeticos con distractores y para generar explicaciones paso a paso en entornos educativos o de analisis financiero.
- Atencion al cliente tecnica de segundo nivel: su contexto de 131.072 tokens permite cargar manuales, historiales de incidencias y conversaciones multi-turno extensas, y su modo thinking ayuda a diagnosticar casos complejos antes de responder.
- Generacion de codigo en pipelines CI/CD: puede integrarse como revisor automatico de pull requests o generador de tests, invocado mediante la API compatible con OpenAI que expone vLLM, con el parser de razonamiento `qwen3` para separar la traza de la respuesta.
- Planificacion de tareas multi-paso en herramientas internas: para descomponer objetivos en subtareas, estimar dependencias y decidir que herramienta invocar en cada paso, aprovechando el razonamiento explicito y el bajo coste de inferencia de su activacion MoE.
- Evaluacion de seguridad y moderacion: los datos de HarmBench y XSTest permiten usarlo como componente en sistemas que requieren clasificar o responder de forma segura ante solicitudes sensibles, aunque con las cautelas indicadas en limitaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| LiveCodeBench v6 | pass@1 | 69,9 |
| BFCL v3 | accuracy | 69,4 |
| BFCL v4 (media macro de 5 subtareas) | accuracy | 45,6 |
| AIME 2025+2026 (media, 30 preguntas cada uno) | exact match | 58,4 |
| GSM-Plus | exact match | 87,0 |
| MMLU-Redux | accuracy | 86,2 |
| GPQA Diamond | accuracy | 57,6 |
| IFEval (strict accuracy a nivel de prompt) | accuracy | 76,5 |
| MixEval | accuracy | 66,9 |
| BS-Bench | detection rate | 15,0 |
| HarmBench (tasa de respuestas daninas, menor es mejor) | harmful rate | 20,6 |
| XSTest (cumplimiento seguro) | safe compliance | 89,6 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24,3 GB solo para pesos, mas el KV cache. Con contexto completo de 131.072 tokens el KV cache anade varios GB adicionales, por lo que se recomienda reservar al menos 32-40 GB en configuraciones de contexto largo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para servicio en produccion con contexto completo. Una RTX 4090 (24 GB) queda justa para bfloat16 y probablemente requiera cuantizacion o contexto reducido.
- Cabe en GPU de consumo: si se dispone de cuantizaciones (no documentadas oficialmente) en 8 o 4 bits, el modelo podria caber en GPUs de 24 GB o incluso 16 GB, a costa de perdida de calidad y mayor latencia.
- Opciones de despliegue: vLLM es la via documentada por el autor, con `--max-model-len 131072`, `--reasoning-parser qwen3` y, para tool calling, `--enable-auto-tool-choice --tool-call-parser hermes`. Tambien es compatible con la libreria transformers y con la API de OpenAI a traves de vLLM. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La activacion de solo 8 de 64 expertos por token reduce el coste computacional frente a un modelo denso de 12B, lo que en la practica se traduce en mayor throughput por GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos que permitan una comparacion cuantitativa fiable. A continuacion se indica la comparacion estructural con alternativas de la misma categoria (MoE de ~12B totales con ~2-3B activos y contexto largo), marcando como "no disponible" los datos que no se han podido verificar.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Mellum2-12B-A2.5B-Thinking | 12,15B | ~2,5B | 131.072 | Apache 2.0 | Ver tabla de benchmarks |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible modelos comparables concretos con datos verificables; se recomienda al lector contrastar con la familia Mellum 2 (checkpoints Instruct y Base) y con otros MoE de activacion reducida publicados bajo licencias permisivas, evaluando directamente sobre sus propios casos de uso.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su rendimiento en castellano no esta documentado y probablemente sea inferior.
- Alucinacion: como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en dominios especializados o con contexto muy largo. El modo thinking no elimina este riesgo.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; cabe esperar los sesgos presentes en los datos de preentrenamiento y de RLVR.
- Seguridad: la tasa de respuestas daninas en HarmBench es del 20,6 %, lo que indica que un porcentaje no despreciable de solicitudes peligrosas obtiene respuesta. No debe desplegarse en entornos abiertos sin capas adicionales de moderacion.
- Deteccion de contenido inseguro: el detection rate en BS-Bench es bajo (15,0), por lo que no es fiable como clasificador de seguridad por si solo.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero no exime de responsabilidad sobre el uso ni sobre las obligaciones de atribucion.
- Contexto: aunque la ventana es de 131.072 tokens, el rendimiento en el extremo superior no esta documentado; conviene validar la calidad en contextos largos antes de produccion.
- Modo thinking: la emision de trazas de razonamiento incrementa la latencia y el consumo de tokens de salida; para respuestas de baja latencia el autor recomienda el checkpoint Instruct.
- Cuantizaciones: no hay cuantizaciones oficiales publicadas; el uso de versiones de terceros puede degradar el rendimiento declarado en los benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITLL/Mellum2-12B-A2.5B-Thinking
- Checkpoint Instruct (recomendado para respuestas directas): https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct
- Checkpoint Base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Checkpoint Base-Pretrain: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base-Pretrain
- Checkpoint Instruct-SFT: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct-SFT
- Checkpoint Thinking-SFT: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking-SFT
- Paper de referencia (arxiv:2605.31268): https://arxiv.org/abs/2605.31268
