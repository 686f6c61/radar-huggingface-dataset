# Ihor/gemma-anchor

## Resumen

Gemma-anchor es una variante experimental del modelo multimodal Gemma-4-26B-A4B-it de Google, publicada por el usuario Ihor en Hugging Face. No se trata de un fine-tuning ni de un modelo nuevo entrenado desde cero: los pesos son exactamente los originales de Gemma 4, bit a bit, y lo unico que cambia es el paso forward. La modificacion consiste en evaluar dos veces cada una de las cuatro capas decoder centrales (13, 14, 15 y 16 de un total de 30), siguiendo la receta del articulo *Training-Free Looped Transformers* (arXiv:2605.23872) con la variante de actualizacion "anchored".

El interes tecnico reside en que aplica iteracion de capas sobre un backbone Mixture-of-Experts sin reentrenar nada, con anclaje Runge-Kutta para evitar el sobreajuste de la iteracion ingenua, fijado del routing de expertos en la primera iteracion y una estrategia de cache KV que mantiene el mismo tamano que el modelo base. El coste es de aproximadamente un 13% mas de computo en el decoder (cuatro pasadas extra de capa sobre 30 mas cuatro llamadas de atencion adicionales), sin incremento de memoria.

Es relevante ahora porque demuestra que se puede modificar el comportamiento de un modelo MoE de 25.800 millones de parametros totales con 4.000 millones activos sin tocar pesos, y porque incluye correcciones para integrar la arquitectura en vLLM a traves de su backend de Transformers, sorteando varios problemas conocidos del backend con Gemma 4. La licencia es Apache 2.0, aunque el modelo base remite a la licencia propia de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Mixture-of-Experts (Gemma 4) con iteracion de capas "looped" y actualizacion anchored Runge-Kutta |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4.000 millones (A4B, 8 expertos enrutados por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repo; el modelo base soporta cuantizaciones estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors, con codigo custom (`modeling_gemma4_looped.py`) |
| Capas totales | 30 (4 capas iteradas: 13, 14, 15, 16) |
| Numero de loops | 2 (configurable via `loop_config.num_loops`) |
| Anchor beta | 0.5 |
| Estrategia de cache KV | `first` (por defecto) o `last` |
| Fijado de routing | si (`pin_routing: true`) |
| Tamano del repo | 51,6 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Gemma-4-26B-A4B-it, un transformer decoder con mezcla de expertos donde cada token enruta a 8 expertos. Sobre esa base se aplica la receta de *Training-Free Looped Transformers* en modo "layer": las capas 13 a 16 se evaluan K = 2 veces cada una antes de pasar a la siguiente, en el orden L13^K ∘ L14^K ∘ L15^K ∘ L16^K. El routing de expertos se fija a la primera iteracion para evitar oscilaciones entre expertos en cada pasada.

La innovacion clave es la actualizacion "anchored" K-stage Runge-Kutta (algoritmo 3, ecuacion 16 del paper). Cada capa pre-norm `L(x) = x + R(x)` se interpreta como un paso de Euler con h = 1; en lugar de aplicarla dos veces de forma ingenua (lo que sobrepasa a t = 2), se subdivide el mismo intervalo con h = 1/K y se ancla el resultado a la pasada original: `out = beta·a + (1-beta)·w` con beta = 0.5, equivalente a `x0 + 0,75·R(x0) + 0,25·R(z)`. El ancla sirve ademas como primera etapa, de modo que cada capa iterada cuesta exactamente dos evaluaciones.

En cuanto a la cache KV, las iteraciones atienden a la cache canonica del pasado mas su propia cache del token actual y no dejan residuo. Una pasada de "stash" escribe una unica entrada KV canonica por capa iterada, calculada desde la entrada del loop (estrategia `first`, preferida por el paper para cadenas de razonamiento largas) o desde la salida (`last`). El tamano de la cache KV es identico al del modelo base. No hay fine-tuning, ni RLHF, ni datos de entrenamiento nuevos: los pesos son los originales de Google.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Gemma 4.
- Razonamiento multi-paso, con la iteracion de capas orientada a mejorar cadenas de razonamiento largas (la estrategia de cache `first` esta pensada para long CoT).
- Procesamiento de imagenes y texto (pipeline image-text-to-text); el modelo base soporta entrada multimodal.
- Soporte de tool calling y function calling, heredado del modelo instruct base.
- Capacidades de agente y razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: iteracion de capas configurable en tiempo de inferencia (`num_loops: 1` recupera el modelo original sin cambios).
- En transformers, el modelo base soporta video y audio; en vLLM solo se sirven texto e imagenes.

## Casos de uso

- Razonamiento de cadena larga: la estrategia de cache `first` y la iteracion de capas estan disenadas para tareas de long CoT, como resolucion de problemas matematicos o analisis logico extendido, donde el modelo puede beneficiarse de la profundidad efectiva adicional sin coste de memoria.
- Investigacion sobre looped transformers: sirve como banco de pruebas reproducible para estudiar el efecto de la iteracion de capas y del anclaje Runge-Kutta sobre un MoE de 26B, ya que `num_loops: 1` recupera el modelo original y permite comparaciones controladas.
- Despliegue en produccion con vLLM: se sirve con `vllm serve` usando el backend de Transformers, con paged attention, kernels MoE fusionados, batching continuo, torch.compile y CUDA graphs, lo que permite integrarlo en infraestructura existente de vLLM.
- Asistentes multimodales de imagen y texto: al heredar el pipeline image-text-to-text, puede gestionar conversaciones que combinen imagenes y texto, por ejemplo en soporte tecnico con capturas de pantalla.
- Experimentacion con routing de expertos: el fijado de routing en la primera iteracion lo convierte en una herramienta util para estudiar el comportamiento del enrutamiento MoE bajo pasadas repetidas.
- Evaluacion comparativa de tecnicas training-free: permite medir el impacto de modificaciones del forward pass sin reentrenar, util para equipos que evaluan si merece la pena adoptar tecnicas de iteracion de capas en sus propios modelos.
- Prototipado de agentes con tool calling: al conservar las capacidades instruct del base, puede usarse en pipelines de agentes que requieran razonamiento multi-paso con llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 52 GB solo para pesos (25,8B parametros a 2 bytes), mas cache KV y activaciones; se recomienda al menos 80 GB para margen comodo.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`.
- En GPU consumer: no cabe en una RTX 4090 (24 GB) en bfloat16; requeriria cuantizacion, cuyos formatos no estan documentados en la informacion disponible.
- Opciones de despliegue: vLLM (con `--trust-remote-code`, usando el backend de Transformers), transformers con `AutoModelForImageTextToText` y `trust_remote_code=True`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- En vLLM, el modo de CUDA graphs se fuerza a `FULL_DECODE_ONLY` para evitar salidas incorrectas en prefill; el prefill sigue compilado con torch.compile.
- Latencia y throughput: no disponibles. El autor indica un coste de aproximadamente un 13% mas de computo en el decoder respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-anchor (este) | 25,8B | 4B | no disponible | Apache 2.0 | Gemma 4 con 4 capas iteradas 2 veces, training-free |
| google/gemma-4-26B-A4B-it | 25,8B | 4B | no disponible | Licencia Gemma 4 | Modelo base sin modificaciones; `num_loops: 1` lo recupera |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el propio modelo base, del que este checkpoint difiere unicamente en el forward pass. No se dispone de datos de rendimiento comparado con otros modelos.

## Limitaciones y advertencias

- Alucinacion: el modelo hereda los riesgos de alucinacion del base Gemma 4; la iteracion de capas no los corrige y no hay evaluacion publicada de su efecto.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; se heredan los del modelo base.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: la longitud de contexto no esta documentada en la ficha.
- Licencia: el repo declara Apache 2.0, pero enlaza a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial del modelo base antes de desplegarlo en produccion.
- vLLM: el modelo depende del backend de Transformers de vLLM y de codigo custom (`trust_remote_code`); requiere vLLM reciente (los alias de `top_k_experts` se anadieron en 0.33) y desactiva CUDA graphs en prefill.
- Modalidades en vLLM: solo texto e imagenes; video y audio no estan disponibles a traves de vLLM, aunque si en transformers.
- Madurez: el modelo tiene 25 descargas y 0 likes, creado en diciembre de 2026, sin benchmarks publicados ni validacion independiente; no es recomendable para produccion sin evaluacion propia.
- Dependencia del paper: la receta procede de un articulo (arXiv:2605.23872) cuyos resultados no se reproducen en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Ihor/gemma-anchor
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper *Training-Free Looped Transformers*: https://arxiv.org/abs/2605.23872
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repo referenciado en los ejemplos de uso: https://huggingface.co/U-LM/gemma-4-26B-A4B-it-looped
