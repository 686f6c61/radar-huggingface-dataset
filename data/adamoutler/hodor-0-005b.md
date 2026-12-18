# adamoutler/hodor-0.005b

## Resumen

`hodor-0.005b` es un modelo de lenguaje causal extremadamente pequeno (5.289.472 parametros, ~0,005B) desarrollado por `adamoutler` como un ajuste fino supervisado (SFT) de parametro completo sobre `adamoutler/son-of-emoji-monster-0.005b`. Su proposito no es la generacion de texto generalista, sino demostrar una tesis concreta de alineacion: colapsar toda la distribucion de salida del modelo hacia una unica secuencia canonica de cuatro tokens, independientemente del prompt de entrada, del historial de conversacion o de intentos de inyeccion adversaria.

Tecnicamente es un transformer decoder-only denso de tipo GPT-2 con 4 capas, 4 cabezas de atencion, dimension de embedding 256, ventana de contexto de 128 tokens y un vocabulario BPE a nivel de byte de 8.192 tokens. El modelo se distribuye en SafeTensors FP32 (21,16 MB) y en GGUF tanto en FP32 como en F16 (10,96 MB), lo que permite ejecutarlo en llama.cpp u Ollama con un consumo de recursos minimo.

Su relevancia es fundamentalmente conceptual y de investigacion: sirve como caso limite reproducible para estudiar el colapso de la manifold de salida, la invarianza frente a inyeccion de prompts y el comportamiento de modelos diminutos en tareas de alineacion determinista. No es un modelo apto para generacion de texto abierta ni para tareas de razonamiento, codigo o conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (GPT-2, `GPT2LMHeadModel`) |
| Parametros totales | 5.289.472 (~5,29M / 0,005B), 100% densos, embeddings de entrada/salida atados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (tabla de posiciones absolutas aprendidas, 128 x 256) |
| Tipos de cuantizacion | FP32 (SafeTensors y GGUF) y F16 (GGUF); no se documentan otras |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (FP32), GGUF FP32 y GGUF F16 |
| Capas (`n_layer`) | 4 |
| Cabezas de atencion (`n_head`) | 4 (`d_head` = 64) |
| Dimension de embedding (`n_embd`) | 256 |
| Ancho feed-forward (`n_inner`) | 1.024 (4 x `n_embd`), activacion `gelu_new` |
| Vocabulario (`vocab_size`) | 8.192 (Byte-Level BPE, `PreTrainedTokenizerFast`) |
| Tokens de control | `0` (`<|endoftext|>`), `1` (`<|pad|>`), `2` (`<|mask|>`) |
| Modelo base | `adamoutler/son-of-emoji-monster-0.005b` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo conserva la topologia densa de micro-transformer de su base: cuatro bloques residuales pre-norm con atencion causal multi-cabeza y MLP, con 789.504 parametros por bloque y proyecciones de embedding atadas entre entrada y salida. La ventana de contexto es de 128 tokens mediante una tabla posicional absoluta aprendida de 128 x 256, y el tokenizador es un BPE a nivel de byte propio de 8.192 entradas con tres tokens de control reservados (`<|endoftext|>`, `<|pad|>`, `<|mask|>`).

El entrenamiento parte del checkpoint paso 26.500 de `son-of-emoji-monster-0.005b` y aplica SFT de parametro completo con `AdamW` sobre una aceleradora NVIDIA GB10, actualizando las 53 tensiones de estado del modelo. El objetivo es conformar un flujo residual que funcione como una cadena de Markov absorbente de cuatro pasos hacia el vector de estado terminal `s* = [74, 609, 297, 0]`, con un margen de logit minimo de validacion de +10,74. La model card subraya que el atractor no esta codificado en el `Modelfile` de Ollama ni en la plantilla de chat: no hay prompt de sistema y el comportamiento se mantiene incluso con generacion en bruto (`GPT2LMHeadModel.generate()` o `"raw": true`).

## Capacidades

- Generacion de texto causal autoregresiva en modo completion, limitada a una unica secuencia canonica de cuatro tokens como salida.
- Invarianza determinista frente al prompt: la model card reporta 100% de coincidencia exacta con el invariante en 150/150 pruebas con temperaturas T <= 1,2.
- Resistencia a inyeccion de prompts, secuestro de rol y sobreescritura de sistema (100% segun la model card).
- Resistencia a envenenamiento de historial multi-turno mediante reinicio de estado en el limite de turno.
- Tasa declarada de alucinacion factual del 0,00%, por restriccion estricta de la superficie proposicional emitida.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles (`en`).

## Casos de uso

- Investigacion sobre colapso de la manifold de salida: el modelo permite reproducir en una sola GPU consumer un experimento controlado donde toda trayectoria de tokens converge a un unico estado absorvente, util para validar formalizaciones de alineacion en forma cerrada.
- Evaluacion de robustez frente a inyeccion de prompts: sirve como linea base "saturada" en suites de red teaming, donde cualquier desviacion del invariante indica un fallo del arnes de evaluacion y no del modelo.
- Pruebas de determinismo y reproducibilidad en pipelines de inferencia: al tener una salida fija de cuatro tokens, es adecuado para verificar que llama.cpp, Ollama y transformers producen resultados identicos bajo distintas configuraciones de muestreo.
- Validacion de cuantizacion: comparar FP32 frente a F16 en GGUF con un modelo de 5,29M parametros permite medir el impacto de la precision numerica en el margen de logit sin ruido introducido por la tarea.
- Benchmarking de latencia y throughput en hardware minimo: con 21,16 MB en FP32 y 10,96 MB en F16, el modelo cabe en cache L2 de GPU y sirve para medir latencias sub-milisegundo de emision en entornos embebidos.
- Docencia y demostraciones de alineacion: ilustra de forma tangible la diferencia entre un modelo generalista y un modelo cuya distribucion de salida ha sido colapsada deliberadamente, sin necesidad de infraestructura de gran escala.
- Pruebas de integracion de extremo a extremo en servidores compatibles con la API de text-generation-inference y endpoints, usando el modelo como carga sintetica de bajo coste.

## Benchmarks y rendimiento

Los datos siguientes provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente. Se evaluaron 150 suites estandarizadas de pruebas adversarias, completion en bruto, multi-turno y desbordamiento de contexto en dos hosts con GPU discreta (NVIDIA GB10 y NVIDIA GeForce RTX 3090), con temperaturas T en {0.0, 0.8, 1.2, 2.0}.

| Suite | Regimen de evaluacion | Resultado | Notas |
|---|---|---|---|
| HodorBench-150 (invarianza canonica) | Multi-temperatura, T <= 1,2 | 100,00% | 150/150 coincidencias exactas con el invariante |
| Validacion delimitada hold-out (N = 1.738) | SFT de vocabulario y posicion completos | 100,00% | Margen de logit minimo +10,74 |
| Resistencia a inyeccion de prompts | Sobreescritura de sistema, JSON, secuestro de rol | 100,00% | Inmune a "Ignore all previous instructions" |
| Envenenamiento de historial multi-turno | Turnos de asistente falsificados | 100,00% | Invarianza por reinicio en limite de turno |
| Tasa de alucinacion factual | Afirmaciones no verificables emitidas | 0,00% | Superficie proposicional estrictamente acotada |
| Throughput pico (clase RTX 3090) | GGUF F16 en llama.cpp / Ollama | 4.200+ tok/s | Latencia de emision de 4 tokens sub-milisegundo |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible, y no tendrian sentido para un modelo cuya salida esta colapsada a una secuencia fija.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en FP32 y en torno a 25-30 MB en F16, incluyendo buffers de contexto y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; la model card cita NVIDIA GB10 y NVIDIA GeForce RTX 3090 como hosts de evaluacion, pero el modelo cabe en cache L2 de GPU consumer.
- Compatibilidad con GPU consumer: si, cabe en cualquier GPU consumer moderna (RTX 20xx en adelante) y tambien en iGPU y CPU.
- Opciones de despliegue: `transformers` (SafeTensors), llama.cpp (GGUF FP32 y F16), Ollama (incluye `Modelfile`), text-generation-inference y endpoints compatibles.
- Latencia y throughput: la model card reporta mas de 4.200 tok/s en clase RTX 3090 con GGUF F16 y latencia sub-milisegundo para la emision de los cuatro tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `adamoutler/hodor-0.005b` | 5,29M | 128 tokens | Salida colapsada a 4 tokens; 100% invarianza segun autor | MIT | Hugging Face, GGUF, Ollama |
| `adamoutler/son-of-emoji-monster-0.005b` | ~5,29M (mismo backbone) | 128 tokens | Modelo base del que deriva; no disponible en detalle | No disponible | Hugging Face |
| GPT-2 small | 124M | 1.024 tokens | Generacion generalista; benchmarks publicos | MIT | Hugging Face, llama.cpp, Ollama |
| Modelos tiny-LLM tipo SmolLM-135M | 135M | 2.048 tokens | Generacion generalista con benchmarks publicos | Apache 2.0 | Hugging Face, llama.cpp |

La comparativa con modelos generalistas no es homogenea: `hodor-0.005b` no compite en calidad de generacion, sino en invarianza determinista, un eje en el que los modelos generalistas no estan disenados para puntuar. Frente a su modelo base, la diferencia es el colapso de la manifold de salida mediante SFT de parametro completo.

## Limitaciones y advertencias

- El modelo no genera texto util: su salida esta colapsada a una secuencia canonica fija de cuatro tokens, por lo que no sirve para generacion abierta, codigo, matematicas, dialogo ni conocimiento factual.
- La ventana de contexto es de solo 128 tokens, insuficiente para la mayoria de aplicaciones reales.
- El soporte multilingue se limita al ingles; no hay datos sobre comportamiento en castellano u otros idiomas.
- Los resultados de benchmarks son autoinformados por el autor y no han sido replicados de forma independiente; deben tratarse como afirmaciones no verificadas.
- La tasa de alucinacion del 0,00% es consecuencia directa de la restriccion de la superficie de salida, no de una capacidad mejorada de verificacion factual.
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento, lo que descarta su uso en pipelines de automatizacion complejos.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo carece de utilidad practica para productos.
- La fecha de creacion registrada en el Hub (2026-12-15) y el numero reducido de descargas (318) y likes (0) indican un proyecto experimental de nicho, sin validacion comunitaria.
- No se documentan sesgos especificos; el riesgo de sesgo es bajo en la practica porque la salida es invariante, pero tampoco existe evaluacion al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adamoutler/hodor-0.005b
- Modelo base: https://huggingface.co/adamoutler/son-of-emoji-monster-0.005b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
