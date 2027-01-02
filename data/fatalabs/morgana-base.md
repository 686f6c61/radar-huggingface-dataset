# FataLabs/Morgana-Base

## Resumen

Morgana-Base es un modelo base de lenguaje de tipo decoder-only desarrollado desde cero por Fata Research Labs (FataLabs) y publicado como pesos abiertos bajo licencia Apache 2.0. Con 109.529.856 parametros (aproximadamente 109,5 millones), emplea una arquitectura estilo Llama con tamano oculto de 768, 12 capas, 12 cabezas de atencion y un vocabulario BPE de 32.000 tokens, con una longitud de contexto de 2.048 tokens.

El modelo fue entrenado sobre 2.000.158.720 tokens (paso final 7.630) en dos GPUs Tesla T4, en tres iteraciones documentadas de entrenamiento y evaluacion. Su relevancia radica en que es un ejemplo transparente de un modelo base de escala reducida con registro detallado de su proceso de entrenamiento, incluyendo perplejidades por iteracion, pruebas de memorizacion y una puerta de seguridad y fiabilidad antes de la publicacion.

No es un modelo de instrucciones ni de chat: no tiene ajuste por instrucciones ni ajuste de seguridad, y su funcion es predecir continuaciones de texto. Se distribuye en formatos safetensors (FP32), GGUF F32 y ONNX FP32, lo que facilita su uso en distintos entornos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Llama (transformer), hidden size 768, 12 capas, 12 cabezas de atencion |
| Parametros totales | 109.529.856 (~109,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican FP32 en safetensors, GGUF F32 y ONNX FP32; sin versiones cuantizadas) |
| Idiomas soportados | Ingles y chino mandarin |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), GGUF F32, ONNX FP32 |
| Vocabulario | 32.000 tokens (tokenizer BPE) |

## Arquitectura y entrenamiento

Morgana-Base es un transformer decoder-only con arquitectura estilo Llama: 12 capas, hidden size 768, 12 cabezas de atencion y vocabulario de 32.000 tokens mediante tokenizer BPE. Se entreno desde inicializacion aleatoria sobre 2.000.158.720 tokens en tres iteraciones documentadas (probar, evaluar, corregir) ejecutadas en 2x Tesla T4.

La iteracion 1 cubrio 0,862B tokens en ingles y mandarin, con perplejidad en held-out de 25,94 en ingles y 125,96 en mandarin; los prompts factuales few-shot fallaban, por lo que se reanudo el entrenamiento anadiendo datos de codigo. La iteracion 2 alcanzo 1,674B tokens, con perplejidad de 22,52 en ingles, 106,48 en mandarin y 1,88 en codigo. La iteracion 3 llego a 2,000B tokens; en el paso 7.000 la perplejidad del log de entrenamiento era de 21,92 en ingles, 102,11 en mandarin y 1,86 en codigo, y en la evaluacion final de muestra pequena (n=16) se registro 20,70 en ingles, 151,58 en mandarin y 1,59 en codigo. No se menciona el uso de RLHF ni DPO. El conjunto de datos de entrenamiento es confidencial y no se revela su composicion.

## Capacidades

- Generacion de texto por continuacion de prompts, propio de un modelo base sin ajuste por instrucciones.
- Capacidad emergente limitada de recall factual few-shot: en la iteracion 2 respondio correctamente "Paris" a la capital de Francia, pero la capital de Japon seguia fallando en la iteracion 3.
- Procesamiento de dos idiomas: ingles y chino mandarin, con rendimiento notablemente superior en ingles.
- Codigo: perplejidad baja en datos de codigo, aunque el autor advierte que esto se debe en parte a la alta repetitividad del codigo y no constituye evidencia de buena generacion de codigo.
- No dispone de instruction tuning, comportamiento de chat ni ajuste de seguridad.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion academica sobre entrenamiento de LLM a pequena escala: el modelo incluye un registro completo de iteraciones, perplejidades y pruebas de memorizacion, por lo que sirve como referencia reproducible para estudiar el efecto de anadir datos de codigo o reanudar el entrenamiento.
- Experimentos de continuacion de texto controlados: al ser un modelo base de 109,5M parametros y contexto de 2.048 tokens, es adecuado para estudios de perplejidad y comparativas de tokenizadores sin el coste de modelos grandes.
- Desarrollo y validacion de pipelines de inferencia: los pesos se publican en safetensors, GGUF F32 y ONNX FP32 con KV cache, lo que permite comparar el comportamiento de logits entre runtimes (transformers, llama.cpp, ONNX Runtime) en tareas de verificacion.
- Punto de partida para ajuste fino supervisado (SFT): al estar bajo Apache 2.0, se puede usar como inicializacion para experimentos de fine-tuning en dominios concretos, siempre que se anada una fase de evaluacion propia.
- Prototipos educativos de generacion de texto en ingles o mandarin: su tamano permite ejecutar inferencia en CPU o GPU consumer para demostraciones didacticas de modelos de lenguaje.
- Pruebas de seguridad y memorizacion: el registro del autor sobre la sonda de memorizacion puede servir de base para validar metodologias de deteccion de reproduccion literal de texto repetitivo antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Los unicos datos publicados son perplejidades de evaluacion durante el entrenamiento:

| Iteracion | Tokens de entrenamiento | Perplejidad ingles | Perplejidad mandarin | Perplejidad codigo |
|---|---|---|---|---|
| 1 | 0,862B | 25,94 | 125,96 | No disponible |
| 2 | 1,674B | 22,52 | 106,48 | 1,88 |
| 3 (paso 7.000) | 2,000B | 21,92 | 102,11 | 1,86 |
| 3 (evaluacion final, n=16) | 2,000B | 20,70 | 151,58 | 1,59 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB solo para los pesos; en la practica se recomienda al menos 1-2 GB para el modelo, el tokenizer y el KV cache a contexto de 2.048 tokens.
- GPU recomendadas: el modelo fue entrenado en 2x Tesla T4; para inferencia basta con GPUs modestas como T4, RTX 3060 o RTX 4090, o incluso CPU.
- Cabe holgadamente en cualquier GPU consumer; tambien es viable en CPU con llama.cpp gracias a la conversion GGUF F32.
- Opciones de despliegue: transformers, llama.cpp (mediante GGUF), ONNX Runtime (ONNX FP32 con KV cache), text-generation-inference y endpoints compatibles.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Morgana-Base | ~109,5M | 2.048 | en, zh | Apache 2.0 | safetensors, GGUF F32, ONNX |
| GPT-2 small (referencia) | ~124M | 1.024 | en | MIT (pesos abiertos) | safetensors, GGUF |
| TinyLlama-1.1B (referencia) | ~1,1B | 2.048 | en (y multilingue parcial) | Apache 2.0 | safetensors, GGUF |

No se dispone de benchmarks comparativos publicados en la informacion disponible para Morgana-Base frente a estas alternativas; las filas de referencia son orientativas por tamano y contexto similares.

## Limitaciones y advertencias

- Es un modelo base sin instruction tuning, sin comportamiento de chat y sin ajuste de seguridad; no debe desplegarse como asistente sin evaluacion y salvaguardas propias.
- Recall factual few-shot debil: en la informacion disponible se documenta que no responde "Tokyo" a la capital de Japon y que puede copiar una respuesta anterior ("Seoul") en formato de preguntas y respuestas.
- El mandarin es sustancialmente mas debil que el ingles, como reflejan las perplejidades (102-151 frente a 20-26).
- Riesgo de alucinacion alto en contenido factual; el propio autor indica que no es una fuente fiable de hechos.
- La perplejidad baja en codigo no deberia interpretarse como capacidad de generacion de codigo.
- Puede reproducir literalmente texto boilerplate duplicado o muy repetitivo (un caso de mandarin con 50/50 tokens coincidentes en la sonda de memorizacion), aunque la memorizacion general es baja (mediana de 1/50 tokens en ingles y mandarin).
- Los datos de entrenamiento son confidenciales; no se puede auditar la composicion del corpus, lo que limita la trazabilidad para usos sensibles.
- Restriccion de licencia: Apache 2.0 permite uso comercial de los pesos, pero no cubre derechos sobre los datos de entrenamiento, que no se han divulgado.

## Enlaces

- Hugging Face: https://huggingface.co/FataLabs/Morgana-Base
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
