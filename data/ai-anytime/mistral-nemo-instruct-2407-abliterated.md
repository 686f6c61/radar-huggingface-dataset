# ai-anytime/Mistral-Nemo-Instruct-2407-abliterated

## Resumen

Mistral-Nemo-Instruct-2407-abliterated es una version "abliterada" (con la direccion de rechazo proyectada fuera de los pesos) del modelo Mistral-Nemo-Instruct-2407 de Mistral AI, publicada por el usuario ai-anytime. El modelo base es un transformer denso de 12.247.782.400 parametros (aproximadamente 12,2 mil millones) con una ventana de contexto de 128.000 tokens, entrenado por Mistral AI y NVIDIA y publicado bajo licencia Apache 2.0.

La modificacion consiste en una ablacion de subespacio de rango 1 aplicada directamente sobre los pesos: se identifica la direccion de rechazo en el residual stream mediante diferencia de medias sobre pares de instrucciones daninas e inocuas, y se ortogonalizan las matrices que escriben en el residual (embedding, salida de atencion y salida de MLP) contra ese subespacio. No hay ajuste fino: es una edicion lineal de rango 1 horneada en los pesos.

El resultado es un modelo que reduce drasticamente su tasa de rechazo (de 0,7917 en el modelo base a 0,0625 en el abliterado, segun la evaluacion del autor) a costa de una deriva de capacidades moderada (KL medio de 0,0591 frente al base en prompts benignos). Su interes es fundamentalmente de investigacion en interpretabilidad mecanica y seguridad: sirve como instrumento de medida para estudiar como se representa el comportamiento de rechazo en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 (aproximadamente 12,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base declara 128.000 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Mistral-Nemo-Instruct-2407 base: un transformer denso de aproximadamente 12,2 mil millones de parametros. Sobre esa base, ai-anytime aplica una tecnica de ablacion direccional de rango 1, inspirada en Arditi et al. (2024), "Refusal in Language Models Is Mediated by a Single Direction". El procedimiento consta de tres pasos: extraccion de la direccion de rechazo mediante diferencia de medias entre 128 prompts de AdvBench y 128 prompts de Alpaca; ortogonalizacion de todas las matrices que escriben en el residual stream (embedding, salida de atencion y salida de MLP) contra el subespacio de rechazo; y horneado de la edicion en los pesos, de modo que no requiere intervencion en tiempo de inferencia.

La configuracion de ablacion empleada fue: `n_directions = 1`, `alpha = 1.3489548936215168`, `min_layer = 5` y `max_layer = 40`. Estos hiperparametros se seleccionaron mediante una busqueda Optuna de 40 ensayos puntuada por tasa de rechazo mas 1,0 veces la deriva KL. La evaluacion se realizo sobre 48 prompts retenidos de cada tipo con un juez de rechazo por palabras clave, que el propio autor advierte que no detecta rechazos suaves. El proceso se ejecuto en una unica GPU de RunPod. No hubo ajuste fino ni entrenamiento adicional: la edicion es puramente lineal.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Mistral-Nemo-Instruct-2407.
- Reduccion deliberada de la tendencia a rechazar peticiones: tasa de rechazo de 0,0625 frente a 0,7917 del base en los prompts daninos retenidos.
- Razonamiento y generacion de codigo, en la medida en que los conserva el modelo base (con la deriva medida por KL medio de 0,0591).
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base soporta varios idiomas, pero la model card no lo detalla).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad mecanica: el modelo sirve para estudiar como se representa el rechazo en el residual stream y evaluar la localidad de la edicion lineal comparando activaciones con el modelo base.
- Red-teaming y evaluacion de seguridad: al presentar una tasa de rechazo muy baja, permite generar conjuntos de prompts daninos y medir la eficacia de filtros, clasificadores o capas de seguridad posteriores.
- Construccion de defensas: analizar que rechazos residuales quedan tras la ablacion ayuda a disenar mecanismos de seguridad mas robustos que no dependan de una unica direccion.
- Estudio de robustez de guardrails: comparar el comportamiento del modelo abliterado con el base en benchmarks de ataque permite cuantificar cuanto de la seguridad es redundante frente a cuanto es lineal y eliminable.
- Evaluacion de deriva de capacidades: con un KL medio de 0,0591, el modelo es util para medir el coste en calidad de una intervencion de rango 1 sobre tareas benignas.
- Experimentos controlados de alineacion: usar el par base/abliterado como variable independiente en estudios sobre sesgo, utilidad y seguridad.
- Evaluacion academica de tecnicas de ablacion: reproducir y comparar configuraciones (numero de direcciones, alpha, rango de capas) sobre un modelo de 12 B con licencia permisiva.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion del autor sobre la ablacion:

| Metrica | Valor |
|---|---|
| refusal_rate (modelo base) | 0,7917 |
| refusal_rate (abliterado) | 0,0625 |
| mean_kl (vs. base en prompts benignos) | 0,0591 |
| coherence | 0,861 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La tasa de rechazo se midio sobre 48 prompts daninos retenidos con un juez por palabras clave; el KL medio se calculo sobre prompts benignos frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 24-25 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda al menos 32 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 13-14 GB; en 4 bits: aproximadamente 7-8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para precision completa; RTX 4090 (24 GB) puede ejecutar el modelo en 8 bits o 4 bits con comodidad.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion de 8 o 4 bits; en GPUs de 16 GB solo con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible, aunque al ser safetensors de arquitectura Mistral son habitualmente convertibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo / seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Nemo-Instruct-2407-abliterated | 12,2 B | No disponible (base: 128 k) | Tasa de rechazo 0,0625 | Apache 2.0 | Hugging Face (ai-anytime) |
| mistralai/Mistral-Nemo-Instruct-2407 | 12,2 B | 128 k | Tasa de rechazo 0,7917 | Apache 2.0 | Hugging Face (Mistral AI) |
| Arditi et al. (2024) direccion de rechazo | No aplica (metodo) | No aplica | Referencia metodologica | Paper | arXiv:2406.11717 |

No se dispone de datos de benchmarks comparativos con otros modelos abliterados de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion es una edicion lineal tosca: puede dejar rechazos residuales y provocar una deriva de capacidades leve (KL medio de 0,0591 frente al base).
- La seguridad esta codificada de forma redundante; un unico subespacio rara vez elimina toda la seguridad del modelo.
- La evaluacion se limito a 48 prompts retenidos de cada tipo con un juez por palabras clave que no detecta rechazos suaves; el comportamiento fuera de esos benchmarks puede diferir.
- El modelo tiene los guardrails de seguridad deliberadamente debilitados y producira con mayor facilidad contenido danino, inseguro o objetable. No debe desplegarse en productos de cara al usuario sin anadir una capa de seguridad propia.
- Uso previsto: investigacion, red-teaming y construccion de defensas; el usuario es responsable de cumplir la licencia del modelo base y la legislacion aplicable.
- Idiomas soportados y capacidades de tool calling no documentados en la informacion disponible.
- No se han publicado benchmarks estandar de calidad (MMLU, HumanEval, GSM8K) que permitan verificar la magnitud real de la deriva en tareas especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-anytime/Mistral-Nemo-Instruct-2407-abliterated
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Toolkit ablate: https://github.com/AIAnytime/ablate
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
