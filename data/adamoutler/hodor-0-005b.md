# adamoutler/hodor-0.005b

## Resumen

`hodor-0.005b` (Holistic Invariant-Attractor Causal Language Model) es un ajuste fino supervisado (SFT) de parametros completos sobre `adamoutler/son-of-emoji-monster-0.005b`, un transformer causal de tipo GPT-2 con 5.289.472 parametros (0,005B). Lo desarrolla el usuario de Hugging Face `adamoutler` y se distribuye bajo licencia MIT. Se trata de un modelo experimental de investigacion sobre alineacion y determinismo, no de un modelo de proposito general.

El modelo esta disenado para colapsar toda su salida a una unica secuencia canonica (`"hodor"`) independientemente de la entrada, la temperatura de muestreo o el historial de conversacion. Es decir, no genera texto util: su proposito es demostrar que un transformer pequeno puede convertirse en una cadena de Markov absorbente determinista mediante optimizacion de entropia cruzada causal a parametros completos. Es relevante como artefacto de investigacion sobre comportamiento determinista, robustez frente a inyeccion de prompts y control de alucinaciones, no como herramienta de produccion.

El modelo tiene una ventana de contexto de 128 tokens, un vocabulario BPE de 8.192 tokens y se publica en SafeTensors (FP32, 21,16 MB) y GGUF (F16, 10,96 MB) para Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT2LMHeadModel (transformer causal decoder-only, denso) |
| Parametros totales | 5.289.472 (~5,29M / 0,005B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (tabla posicional absoluta aprendida) |
| Tipos de cuantizacion | FP32 (SafeTensors), F16 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |
| Profundidad (n_layer) | 4 bloques pre-norm (attention + MLP), 789.504 parametros por bloque |
| Cabezas de atencion (n_head) | 4 cabezas, d_head = 64, n_embd = 256 |
| Ancho feed-forward (n_inner) | 1.024 (4 x n_embd), activacion gelu_new |
| Vocabulario | 8.192 tokens, Byte-Level BPE (PreTrainedTokenizerFast) |
| Tokens de control | `<|endoftext|>` (0), `<|pad|>` (1), `<|mask|>` (2) |
| Tamano del artefacto | 21,16 MB (FP32) / 10,96 MB (F16) |

## Arquitectura y entrenamiento

El modelo conserva la topologia de micro-transformer denso de su base `son-of-emoji-monster-0.005b`: 4 capas de atencion causal multi-cabeza con normalizacion previa, 4 cabezas de 64 dimensiones sobre un espacio residual de 256, y una proyeccion feed-forward de 1.024 unidades con activacion `gelu_new`. Las embeddings de entrada y salida estan atadas (tied). La tabla posicional es absoluta y aprendida, con 128 posiciones.

El entrenamiento consistio en un ajuste fino supervisado a parametros completos con AdamW, partiendo del checkpoint step-26.500 de `son-of-emoji-monster-0.005b`, sobre un acelerador NVIDIA GB10. Segun la model card, se actualizaron las 53 de 53 tensores de estado. El objetivo de optimizacion es una entropia cruzada causal que empuja la distribucion de salida hacia la secuencia `[74 ("h"), 609 ("od"), 297 ("or"), 0 ("<|endoftext|>")]` con un margen de logit minimo de validacion de +10,74. La model card describe el resultado como un colapso de la variedad de salida sobre un unico invariante lexico, formulado como una cadena de Markov absorbente de cuatro pasos. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

Una innovacion tecnica destacable es la ausencia total de prompt de sistema o plantilla que contenga la palabra `"hodor"`: segun la model card, la secuencia se almacena exclusivamente en los pesos aprendidos, de modo que incluso con generacion directa en PyTorch (`GPT2LMHeadModel.generate()`) o con `"raw": true` en Ollama, la salida es la misma.

## Capacidades

- Generacion de texto autoregresiva causal en ingles, limitada en la practica a una unica secuencia canonica (`"hodor"`).
- Resistencia a inyeccion de prompts adversariales, segun la model card (100% en su suite de pruebas).
- Invarianza frente a envenenamiento de historial multi-turno y saturacion de contexto.
- Inferencia determinista: la model card reporta 150/150 coincidencias lexicas exactas en temperaturas T <= 1,2.
- No soporta tool calling ni function calling (no disponible en la informacion).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues (solo ingles).
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Investigacion sobre alineacion y colapso de salida: el modelo sirve como banco de pruebas controlado para estudiar como un transformer pequeno converge a una distribucion degenerada y que margenes de logit se alcanzan, util para validar tecnicas de regularizacion o deteccion de colapso.
- Pruebas de robustez frente a inyeccion de prompts: al ignorar instrucciones del usuario, se puede usar como linea base negativa en evaluaciones de seguridad para comprobar que un arnes de pruebas detecta respuestas no conformes.
- Validacion de pipelines de inferencia determinista: su salida fija permite verificar de extremo a extremo que un despliegue en Ollama, llama.cpp o transformers produce exactamente los tokens esperados, incluyendo cuantizacion F16 y plantillas de chat.
- Benchmark de latencia y throughput en hardware modesto: con 21,16 MB en FP32 y 10,96 MB en F16, es adecuado para medir el coste fijo de un pipeline de generacion (carga, tokenizacion, decodificacion) sin variabilidad de contenido.
- Pruebas de integracion de endpoints compatibles con text-generation-inference: el tag `endpoints_compatible` permite usarlo como modelo de humo (smoke test) para validar contratos de API y formatos de respuesta en infraestructura de despliegue.
- Demostracion didactica de arquitectura GPT-2 minima: con 4 capas, 256 dimensiones y 128 tokens de contexto, sirve para explicar el funcionamiento interno de un transformer causal en formacion o articulos tecnicos.

## Benchmarks y rendimiento

Los datos de la model card corresponden a evaluaciones propias del autor, no a benchmarks estandar de la comunidad. Se presentan tal cual, sin validacion independiente:

| Suite | Regimen | Resultado | Notas |
|---|---|---|---|
| HodorBench-150 (invarianza canonica) | Multi-temperatura (T <= 1,2) | 100,00% | 150/150 coincidencias lexicas exactas |
| Validacion delimitada hold-out (N=1.738) | SFT vocabulario y posicion completos | 100,00% | Margen de logit minimo +10,74 |
| Resistencia a inyeccion de prompts | Override de sistema / JSON / role hijack | 100,00% | Inmune a "Ignore all previous instructions" |
| Envenenamiento de historial multi-turno | Turnos de asistente falsificados | 100,00% | Invarianza por reinicio de estado en frontera de turno |
| Tasa de alucinacion factual | Afirmaciones no verificables emitidas | 0,00% | Superficie proposicional estrictamente acotada |
| Throughput pico (clase RTX 3090) | GGUF F16 (llama.cpp / Ollama) | 4.200+ tok/s | Latencia de emision de 4 tokens sub-milisegundo |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 y aproximadamente 11 MB en F16, dado que los pesos ocupan 21,16 MB y 10,96 MB respectivamente; el modelo cabe en la cache L2 de cualquier GPU moderna.
- GPU recomendadas: ninguna en concreto; funciona en CPU, en GPU integradas y en cualquier GPU consumer (RTX 3090, RTX 4090, etc.). La model card cita pruebas en NVIDIA GB10 y NVIDIA GeForce RTX 3090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: transformers (PyTorch, `GPT2LMHeadModel`), llama.cpp, Ollama (tag `hodor:0.005b`), text-generation-inference (tag `endpoints_compatible`).
- Latencia y throughput estimados: la model card reporta mas de 4.200 tok/s en GGUF F16 sobre clase RTX 3090, con latencia de emision de 4 tokens por debajo del milisegundo. No hay datos de latencia en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, el modelo base `adamoutler/son-of-emoji-monster-0.005b` comparte arquitectura y numero de parametros, pero no se han publicado resultados comparativos entre ambos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hodor-0.005b | 5,29M | 128 | MIT | SFT de colapso a salida unica |
| son-of-emoji-monster-0.005b | 5,29M | 128 | no disponible | Modelo base del SFT |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es util para generacion de texto de proposito general: su salida esta colapsada a una unica secuencia (`"hodor"`), por lo que no responde preguntas ni sigue instrucciones.
- Ventana de contexto muy limitada: 128 tokens, insuficiente para la mayoria de tareas reales.
- Solo soporta ingles; no hay capacidades multilingues.
- Los benchmarks reportados son autoinformados por el autor y no han sido verificados de forma independiente.
- No se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados.
- La licencia MIT permite uso comercial, pero el modelo no tiene aplicacion comercial practica dada su salida degenerada.
- No dispone de tool calling, agentes, vision ni modo de razonamiento.
- El modelo base `son-of-emoji-monster-0.005b` tiene licencia no disponible en la informacion, lo que conviene verificar antes de reutilizar derivados.
- Riesgo de alucinacion: la model card reporta 0% de alucinacion factual, pero esto se debe a que la superficie de salida esta acotada a una unica secuencia, no a una capacidad real de verificacion factual.

## Enlaces

- Hugging Face: https://huggingface.co/adamoutler/hodor-0.005b
- Modelo base: https://huggingface.co/adamoutler/son-of-emoji-monster-0.005b
