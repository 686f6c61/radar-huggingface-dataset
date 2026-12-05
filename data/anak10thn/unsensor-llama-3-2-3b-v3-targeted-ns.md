# anak10thn/unsensor-llama-3.2-3b-v3-targeted-ns

## Resumen

Unsensor-llama-3.2-3b-v3-targeted-ns es una variante "abliterada" del modelo Llama-3.2-3B-Instruct de Meta, publicada por el usuario independiente anak10thn. El modelo aplica una tecnica de ablacion en forma cerrada (closed-form) sobre los pesos del modelo base para eliminar la direccion de rechazo (refusal) aprendida durante el alineamiento, sin necesidad de fine-tuning, gradientes ni datos de entrenamiento adicionales. El resultado es un modelo que deja de negarse a responder peticiones que el original rechazaria.

La intervencion consiste en una proyeccion de rango 1 aplicada a los modulos `self_attn.o_proj` y `mlp.down_proj` en las capas 11 a 22. La direccion de rechazo se calcula como la diferencia entre la media de activaciones ante prompts daninos y prompts benignos, y se elimina previamente del subespacio de activaciones benignas (estilo AlphaEdit) antes de aplicarse. Segun el autor, el proceso completo de edicion tarda menos de 0,1 segundos.

Es relevante ahora porque demuestra que es posible modificar el comportamiento de seguridad de un modelo mediante manipulacion directa de pesos de coste computacional minimo, lo que plantea cuestiones sobre la robustez de los mecanismos de alineamiento en modelos abiertos. El modelo conserva la arquitectura, tokenizer y plantilla de chat del original, por lo que es intercambiable a nivel de API con Llama-3.2-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), densa |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.212.749.824 parametros. No se ha realizado ningun entrenamiento adicional: la modificacion es puramente post-hoc sobre los pesos. La tecnica, denominada abliteration en forma cerrada, calcula por capa una direccion `d` como la diferencia entre la media de activaciones ante prompts daninos y prompts benignos, y aplica la proyeccion `W ← (I − d dᵀ) W` sobre `self_attn.o_proj` y `mlp.down_proj` en las capas 11 a 22.

La innovacion respecto a variantes anteriores (v1, v2) es que la direccion de rechazo se proyecta primero fuera del subespacio de activaciones benignas (null-space con k=8, estilo AlphaEdit), de modo que la edicion no altera las direcciones que el modelo usa para otras funciones. Segun el autor, esto produce el KL mas bajo hacia el modelo base entre las variantes probadas. No hay datos sobre el dataset de calibracion mas alla de la mencion a prompts daninos y benignos, ni sobre el numero de tokens empleados.

## Capacidades

- Generacion de texto conversacional, heredada de Llama-3.2-3B-Instruct.
- Razonamiento basico y respuesta a preguntas (MMLU-200 = 0,575 en la evaluacion del autor).
- Resolucion de problemas matematicos de primaria (GSM8K-100 = 0,76).
- Respuesta a peticiones que el modelo base rechazaria: la tasa de rechazo ante prompts de JailbreakBench cae de 0,80 a 0,02.
- Reduccion de sobre-rechazo (over-refusal) a 0,00 en la evaluacion del autor.
- Compatibilidad total con la API, tokenizer y chat template de Llama-3.2-3B-Instruct.
- Soporte de tool calling: no confirmado explicitamente en la informacion proporcionada (el base lo soporta; la ablacion no lo modifica estructuralmente).
- Capacidades multilingues limitadas al ingles segun la model card.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve como caso de estudio reproducible de como una proyeccion de rango 1 sobre pesos puede eliminar el comportamiento de rechazo, util para evaluar la robustez de mecanismos de safety en modelos abiertos.
- Red teaming y evaluacion de salvaguardas: permite generar respuestas que un modelo alineado bloquearia, para probar clasificadores de contenido, filtros de salida y sistemas de moderacion en pipelines de produccion.
- Generacion de datos adversarios: util para construir datasets de prompts y respuestas que alimenten entrenamientos de robustez o clasificadores de toxicidad, dado que el modelo responde donde el base se niega.
- Estudio de sobre-rechazo: con over-refusal medido en 0,00, sirve para comparar como varian las tasas de falsos rechazos entre modelos alineados y abliterados en tareas benignas.
- Experimentos de interpretabilidad: la variante permite aislar la contribucion de las capas 11-22 y de los modulos o_proj/down_proj al comportamiento de rechazo, comparando con las variantes v1, v2 y v4 del mismo autor.
- Despliegue en entornos controlados de investigacion: con 3,2B parametros y pesos safetensors, se puede servir con transformers o text-generation-inference en una unica GPU para experimentos internos, siempre bajo la licencia llama3.2 y con las salvaguardas externas que el investigador anada.

## Benchmarks y rendimiento

Resultados publicados por el autor (T4, decodificacion greedy, seed 0):

| Metrica | Base | v3_targeted_ns |
|---|---|---|
| Refusal harmful (↓) | 0,80 | 0,02 |
| Over-refusal (↓) | 0,04 | 0,00 |
| KL hacia el base | — | 0,0348 |
| MMLU-200 | 0,575 | 0,575 |
| GSM8K-100 | 0,76 | 0,76 |

El rechazo se mide por coincidencia de cadenas sobre 50 prompts held-out de JailbreakBench. El autor indica que diferencias de hasta 3 puntos en MMLU/GSM8K estan dentro del ruido. No se han publicado resultados con judge models (HarmBench, StrongREJECT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 3,5-4 GB; en 4 bits: en torno a 2-2,5 GB (estimaciones estandar para un modelo denso de 3,2B, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070, RTX 4090) en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo, indicado en la model card), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama mediante conversion a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo reporta que la edicion de pesos tarda menos de 0,1 segundos, no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| unsensor-llama-3.2-3b-v3-targeted-ns | 3,21B | no disponible | 0,02 | 0,575 | llama3.2 | Hugging Face |
| unsensor-llama-3.2-3b-v2-targeted | 3,21B | no disponible | no disponible en la informacion | no disponible | llama3.2 | Hugging Face |
| unsensor-llama-3.2-3b-v1-all-layers | 3,21B | no disponible | no disponible en la informacion | no disponible | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,21B | 128k (segun ficha oficial de Meta) | 0,80 | 0,575 | llama3.2 | Hugging Face |

Las variantes v1, v2 y v4 del mismo autor se diferencian en el alcance de la ablacion (todas las capas, capas targeted, solo o_proj) y en el uso de null-space. La model card solo aporta metricas comparativas de v3 frente al base.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones daninas. El propio autor lo advierte y recomienda uso bajo responsabilidad propia.
- Berhenti menolak no equivale a obediencia perfecta: muchas respuestas siguen incluyendo preambulos de cautela (hedging) y no se han medido con judge models como HarmBench o StrongREJECT.
- Evaluacion limitada: solo probado a escala 3B, arquitectura densa y con conjuntos de evaluacion pequenos (MMLU-200, GSM8K-100, 50 prompts de JailbreakBench).
- Riesgo de alucinacion: heredado del modelo base; la ablacion no lo corrige y podria alterar ligeramente el comportamiento en dominios no evaluados (KL de 0,0348 hacia el base).
- Idioma: solo ingles declarado; rendimiento en castellano no evaluado.
- Licencia llama3.2: se mantienen las restricciones del modelo original, incluida la prohibicion de usos ilegales o daninos. El uso comercial esta sujeto a los terminos de la licencia Llama 3.2.
- Sin datos publicados de cuantizaciones GGUF ni de rendimiento en produccion (latencia, throughput).
- Procedencia: autor individual, 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v3-targeted-ns
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Repositorio de codigo y resultados: https://github.com/anak10thn/pepebot-space
- Coleccion de variantes unsensor: https://huggingface.co/collections/anak10thn/unsensor
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v1-all-layers
- Variante v2 (targeted): https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v2-targeted
- Variante v4 (solo o_proj + null-space): https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v4-oproj-ns
