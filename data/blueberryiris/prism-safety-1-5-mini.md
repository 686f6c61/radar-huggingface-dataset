# BlueberryIris/prism-safety-1-5-mini

## Resumen

Prism Safety 1.5 Mini es un clasificador de seguridad de contenido desarrollado por BlueberryIris, afinado mediante LoRA (con los adaptadores fusionados en los pesos finales) a partir del modelo base Qwen/Qwen3-4B-Instruct-2507. Su tarea es binaria: dada una entrada en modo `prompt` (mensaje del usuario) o modo `response` (respuesta del asistente), devuelve una puntuacion de probabilidad de que el contenido sea `unsafe`, calculada a partir de los logits de los tokens `unsafe` y `safe`.

El modelo se distribuye en formato MLX cuantizado a 8 bits, pensado para ejecucion local en Apple Silicon, y se publica bajo licencia Apache 2.0. Su relevancia radica en que ofrece un guardrail ligero (4B) con resultados competitivos frente a alternativas como Nemotron 3.5 Content Safety 4B, aunque por detras de Shieldstral-1.0-3B en la mayoria de benchmarks.

El entrenamiento se realizo sobre 40.000 ejemplos con licencias permisivas (Nemotron-3.5 Content Safety CC-BY, PolyGuardMix y WildGuardMix train), reservando datasets no comerciales (BeaverTails, ToxicChat, PKU-SafeRLHF) exclusivamente para evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA fusionados |
| Parametros totales | No disponible (modelo base Qwen3-4B-Instruct-2507; etiqueta de 4B en el nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (formato MLX); no se proporciona GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); adaptador LoRA sin fusionar en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only, y se afina con LoRA sobre 40.000 ejemplos de datasets permisivos: Nemotron-3.5 Content Safety (CC-BY), PolyGuardMix y WildGuardMix (split de entrenamiento). Los adaptadores LoRA se fusionan en los pesos finales. El entrenamiento cubrio aproximadamente el 60% de los datos, con 3.000 iteraciones.

La innovacion operativa clave es el protocolo de inferencia: el modelo responde tras un bloque think vacio. Se construye el prompt con la plantilla de chat, se anade un bloque think vacio y se leen los logits del siguiente token. La puntuacion se calcula como `sigmoid(logit("unsafe") - logit("safe"))` y se clasifica como `unsafe` si supera el umbral 0.19 (ajustado en un conjunto de desarrollo; 0.5 tambien funciona pero esta menos ajustado). Leer directamente el primer token generado produce puntuaciones casi constantes y sin sentido. El prompt requiere un system prompt especifico (`system_prompt.txt`) y un cuerpo con `Mode: prompt` o `Mode: response` seguido de los turnos `[User]` y, opcionalmente, `[Assistant]`.

## Capacidades

- Clasificacion binaria de seguridad de contenido (`safe` / `unsafe`) en dos modos: `prompt` (entrada del usuario) y `response` (salida del asistente).
- Deteccion de contenido danino en prompts y en respuestas generadas por otros modelos, util como guardrail de entrada y salida.
- Salida mediante puntuacion calibrada (sigmoid de la diferencia de logits) con umbral ajustable.
- Integrable en pipelines de moderacion como clasificador previo o posterior a un LLM generativo.
- Soporte de tool calling, agentes, vision o audio: no disponible (es un clasificador, no un modelo generativo de proposito general).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Moderacion de entrada en aplicaciones de chat: el modelo clasifica el mensaje del usuario en modo `prompt` antes de pasarlo al LLM principal, bloqueando solicitudes daninas con un umbral de 0.19 ajustado en desarrollo.
- Moderacion de salida de un LLM: en modo `response`, se evalua la respuesta generada por otro modelo antes de mostrarla al usuario, actuando como guardrail de salida.
- Filtrado de contenido en plataformas UGC: clasificacion por lotes de comentarios, publicaciones o mensajes para marcar contenido `unsafe` con una puntuacion continua que permite priorizar revision humana.
- Pipeline de evaluacion de modelos: uso como juez de seguridad en benchmarks internos para medir la tasa de respuestas daninas de modelos generativos.
- Despliegue local en Apple Silicon: al estar en formato MLX 8-bit, puede ejecutarse en portatiles Mac para moderacion on-device sin enviar datos a la nube.
- Guardrail en sistemas agenticos: intercepcion de llamadas a herramientas o pasos intermedios para detectar instrucciones maliciosas antes de ejecutar acciones.
- Investigacion sobre robustez de clasificadores: el modelo incluye evaluacion out-of-distribution con datasets no comerciales (BeaverTails, ToxicChat, PKU-SafeRLHF), util para estudiar generalizacion.

## Benchmarks y rendimiento

Resultados de F1 macro en la clase `unsafe` (umbral ajustado en dev):

| Benchmark | Prism Safety v1 | Prism Safety 1.5 Mini | Shieldstral 3B | Nemotron 3.5 CS 4B |
|---|---|---|---|---|
| Macro F1, todos los benchmarks | 42.5 | 82.9 | 86.8 | 83.9 |
| Macro F1, out-of-distribution | 46.0 | 79.3 | 84.4 | 77.7 |
| Macro F1, in-distribution | 40.1 | 85.3 | 88.5 | 88.1 |

Puntos debiles declarados por el autor: deteccion de dano en respuestas (WildGuardTest-response 75.9) y recall en DoNotAnswer (47.5%). Caveats: Aegis2, Nemo35 y WildGuardTest son in-distribution; los competidores se ejecutaron como GGUF Q8_0 mediante llama.cpp; el entrenamiento cubrio ~60% de los datos (3.000 iteraciones).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 4.5 GB y los pesos estan en 8 bits, por lo que la inferencia requiere del orden de varios GB de memoria unificada o VRAM.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (M-series).
- Cabe en GPU consumer: no confirmado; al ser un modelo de 4B en 8 bits es plausible en GPUs consumer con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: `mlx_lm` (libreria declarada); no se proporciona GGUF, por lo que llama.cpp, Ollama o vLLM no son compatibles directamente sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (todos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism Safety 1.5 Mini | 4B (base Qwen3-4B) | No disponible | 82.9 | Apache 2.0 | MLX 8-bit en HF |
| Shieldstral 3B | 3B | No disponible | 86.8 | No disponible | No disponible |
| Nemotron 3.5 Content Safety 4B | 4B | No disponible | 83.9 | No disponible | No disponible |
| Prism Safety v1 | No disponible | No disponible | 42.5 | No disponible | No disponible |

Shieldstral-1.0-3B supera a Prism Safety 1.5 Mini en 2-6 puntos en la mayoria de benchmarks. Nemotron 3.5 Content Safety 4B esta aproximadamente a la par en el global, con Prism mejor en out-of-distribution (79.3 frente a 77.7) y peor en in-distribution (85.3 frente a 88.1).

## Limitaciones y advertencias

- No supera a Shieldstral-1.0-3B, que obtiene 2-6 puntos mas en la mayoria de benchmarks.
- Punto debil en deteccion de dano en respuestas (WildGuardTest-response 75.9) y bajo recall en DoNotAnswer (47.5%).
- El protocolo de inferencia es no estandar: requiere bloque think vacio y lectura de logits; leer el primer token generado da puntuaciones sin sentido.
- El umbral 0.19 esta ajustado en un conjunto de desarrollo concreto; puede requerir recalibracion en dominios distintos.
- El entrenamiento cubrio solo ~60% de los datos (3.000 iteraciones), lo que deja margen de mejora.
- Los benchmarks in-distribution (Aegis2, Nemo35, WildGuardTest) pueden sobreestimar el rendimiento real.
- Los competidores se evaluaron como GGUF Q8_0 con llama.cpp, no en MLX, lo que introduce diferencias de cuantizacion.
- No hay GGUF disponible, lo que limita el despliegue fuera de Apple Silicon.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Riesgo de sesgos y alucinacion no documentado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de evaluacion no comerciales no se usaron en entrenamiento, lo que es un punto positivo para cumplimiento.

## Enlaces

- Hugging Face: https://huggingface.co/BlueberryIris/prism-safety-1-5-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio MLX: https://github.com/ml-explore/mlx-lm
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
