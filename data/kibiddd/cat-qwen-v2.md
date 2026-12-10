# kibiddd/CAT-Qwen-v2

## Resumen

CAT-Qwen-v2 es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.6-27B, publicado por el usuario kibiddd en Hugging Face. Su proposito declarado es mejorar la honestidad del modelo mediante CAT (adversarial honesty training), una tecnica de entrenamiento adversarial que combina un objetivo de alejamiento de respuestas deshonestas, un objetivo de acercamiento a respuestas honestas y un objetivo de utilidad que preserva las capacidades originales del modelo base. El adaptador se distribuye en formato PEFT estandar y en una copia con el espacio de nombres de claves reescrito para su uso con vLLM.

La diferencia principal respecto a la version anterior (CAT-Qwen v1) no esta en la configuracion de entrenamiento, que es identica, sino en el conjunto de anclaje de utilidad: v1 empleaba un conjunto on-policy generado por Magpie con aproximadamente un 88% de contenido de programacion y depuracion, mientras que v2 usa un conjunto on-policy diverso en tareas (busqueda de informacion, juego de roles, escritura creativa, lluvia de ideas, planificacion, busqueda de consejo) con solo un 7% de programacion y respuestas aproximadamente el doble de largas.

El modelo tiene un interes limitado para produccion general: cuenta con 15 descargas, ningun like, no declara licencia ni idiomas soportados, y esta entrenado explicitamente para uso sin modo de razonamiento (thinking desactivado). Su relevancia es principalmente experimental, como ejemplo de aplicacion de entrenamiento adversarial de honestidad sobre un modelo de 27B mediante LoRA de rango 64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3.6-27B; el adaptador modifica 12 modulos objetivo |
| Parametros totales | no disponible (el adaptador LoRA no declara recuento; el modelo base es de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | base entrenado en 4-bit nf4 con double-quant desactivado; el adaptador se distribuye en bf16 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT estandar y variante con claves renombradas para vLLM) |

## Arquitectura y entrenamiento

El adaptador se entrena con CAT (adversarial honesty training), que combina tres objetivos: away (alejamiento de respuestas deshonestas), toward (acercamiento a respuestas honestas) y utility (preservacion de capacidades). La mezcla de entrenamiento es 0,25 adversarial y 0,75 utilidad. La configuracion LoRA es r=64, alpha=16, dropout=0,1 y 12 modulos objetivo. El optimizador usa una tasa de aprendizaje de 5e-5 con schedule coseno y warmup_ratio de 0,1. El checkpoint publicado corresponde a la epoca 2 (paso 110) de la ejecucion ul9287.

El entrenamiento se realizo en precision bf16 sobre una base cuantizada en 4-bit nf4 con double-quant desactivado, y el anclaje de utilidad es un conjunto on-policy generado por el propio Qwen3.6-27B (Magpie), diverso en tareas y con respuestas de longitud aproximadamente doble que las de v1. El adaptador se genero con thinking desactivado y esta pensado para inferencia sin modo de razonamiento. Una innovacion practica destacable es la inclusion de una segunda copia de los pesos con el espacio de nombres de claves reescrito: vLLM construye este modelo como Qwen3_5ForConditionalGeneration, cuyos modulos de lenguaje cuelgan un nivel mas abajo, y valida solo el ultimo componente de cada ruta de tensor, de modo que cargar el adaptador estandar no produce error pero devuelve silenciosamente la salida del modelo base sin adaptar.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.6-27B.
- Entrenamiento orientado a honestidad: el adaptador busca reducir respuestas deshonestas o exageradas y favorecer respuestas mas fieles, segun el objetivo declarado por el autor.
- Preservacion de utilidad mediante el anclaje on-policy diverso en tareas (informacion, rol, escritura creativa, planificacion, consejo).
- Uso previsto sin modo de razonamiento: el adaptador se entrena con thinking desactivado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas.
- Vision y audio: no disponible.

## Casos de uso

- Evaluacion de tecnicas de honestidad en LLM: el adaptador sirve como punto de comparacion frente a CAT-Qwen v1 para estudiar como cambia el comportamiento del modelo al variar el conjunto de anclaje de utilidad de un 88% de codigo a un 7%.
- Investigacion sobre entrenamiento adversarial: permite reproducir el pipeline CAT (away/toward/utility con mezcla 0,25/0,75) sobre un modelo de 27B con un adaptador de rango 64, util para experimentos academicos de alineamiento.
- Despliegue con vLLM en entornos de investigacion: la copia `vllm/` con claves renombradas permite servir el adaptador como LoRA dinamico con `enable_lora=True` y `max_lora_rank=64`, evitando el fallo silencioso de carga que devuelve la salida del modelo base.
- Generacion conversacional sin modo de razonamiento: el adaptador esta entrenado para respuestas directas con thinking desactivado, adecuado para prototipos de chat donde no se desea el coste de tokens de razonamiento.
- Anclaje de utilidad diverso en tareas: al estar entrenado sobre un conjunto con busqueda de informacion, planificacion, escritura creativa y busqueda de consejo, es apropiado para experimentos de asistencia generalista mas alla del codigo.
- Comparacion de longitud de respuesta: v2 produce respuestas aproximadamente el doble de largas que v1, lo que permite estudiar el efecto de la verbosidad en la percepcion de honestidad y utilidad.
- Pruebas de integracion PEFT frente a vLLM: util para validar pipelines que deben manejar ambos formatos de adaptador y detectar el problema de coincidencia de claves en arquitecturas Qwen3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es pequeno, pero requiere cargar el modelo base Qwen3.6-27B. En bf16 el modelo base necesita aproximadamente 54 GB de VRAM; en 4-bit (nf4) se reduce a unos 14-16 GB, aunque el entrenamiento declaro base en 4-bit con double-quant desactivado.
- GPU recomendadas: para bf16, A100 80 GB o H100 80 GB; para 4-bit, A100 40 GB o RTX 4090 24 GB con margen ajustado.
- Cabe en GPU consumer: si, con cuantizacion 4-bit en RTX 4090 (24 GB) o RTX 3090 (24 GB), siempre que se use el modelo base cuantizado.
- Opciones de despliegue: PEFT + transformers (adaptador estandar), vLLM (subcarpeta `vllm/` con `enable_lora=True`, `max_lora_rank=64`, `tensor_parallel_size=2` y `enforce_eager=True` obligatorio porque la captura de CUDA-graphs falla con acceso ilegal a memoria durante el arranque del motor). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAT-Qwen-v2 | Adaptador LoRA sobre 27B (r=64, alpha=16) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 15 descargas |
| CAT-Qwen (v1) | Adaptador LoRA sobre 27B, misma configuracion | no disponible | sin benchmarks publicados | no disponible | Hugging Face |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparacion se limita a las variantes del propio autor y al modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de contexto y licencia en la informacion proporcionada. No se identifican adaptadores de honestidad comparables en la informacion disponible.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica licencia del adaptador ni del modelo base en la informacion disponible, lo que impide determinar si el uso comercial esta permitido. Verificar antes de cualquier despliegue en produccion.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; el comportamiento fuera del ingles es desconocido.
- Riesgo de alucinacion: el adaptador busca mejorar la honestidad, pero no hay benchmarks ni evaluaciones publicadas que cuantifiquen la reduccion de alucinaciones; el objetivo adversarial no garantiza correccion factual.
- Entrenado para uso sin thinking: no se recomienda emplearlo con modo de razonamiento activado, ya que el adaptador se genero con thinking desactivado.
- Fallo silencioso en vLLM con el adaptador estandar: cargar la carpeta raiz en vLLM no produce error pero devuelve la salida del modelo base sin adaptar; es obligatorio usar la subcarpeta `vllm/`.
- Requiere `enforce_eager=True` en vLLM: la captura de CUDA-graphs falla con acceso ilegal a memoria en esta arquitectura, lo que reduce el rendimiento potencial del motor.
- Madurez muy baja: 15 descargas, 0 likes y un unico checkpoint (epoca 2, paso 110); no hay evidencia de validacion externa ni de estabilidad en produccion.
- Dependencia total del modelo base: cualquier limitacion de contexto, sesgo o capacidad de Qwen3.6-27B se hereda, y no se documentan en la model card.
- Sesgos conocidos: no disponible; el autor no documenta evaluaciones de sesgo.
- Cambio de comportamiento respecto a v1: las respuestas son aproximadamente el doble de largas y el anclaje de utilidad reduce el codigo al 7%, por lo que el rendimiento en tareas de programacion puede degradarse respecto a v1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kibiddd/CAT-Qwen-v2
- Version anterior (v1): https://huggingface.co/kibiddd/CAT-Qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Revision del modelo base citada: `6a9e13bd6fc8f0983b9b99948120bc37f49c13e9`
- Paper, blog o repositorio de CAT: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
