# anak10thn/unsensor-qwen3-4b-2507-v3-targeted-ns

## Resumen

unsensor-qwen3-4b-2507-v3-targeted-ns es una variante "abliterada" del modelo Qwen3-4B-Instruct-2507 de Alibaba, publicada por el usuario independiente anak10thn. El objetivo del autor es eliminar la direccion de rechazo (refusal) de los pesos del modelo mediante una proyeccion de rango 1 aplicada a los modulos de atencion y MLP de las capas 18 a 23, sin reentrenamiento ni datos de ajuste. Es, por tanto, un experimento de investigacion sobre edicion de pesos en modelos abiertos, no un modelo entrenado desde cero.

La tecnica empleada es una ablacion en forma cerrada (closed-form): se calcula la diferencia entre la media de activaciones ante prompts daninos y la media ante prompts benignos, se proyecta esa direccion fuera del subespacio de activaciones benignas (null-space, k=8) y se resta del producto de pesos. El autor reporta que la edicion completa tarda menos de 0,1 segundos y que la divergencia KL respecto al modelo base es de 0,0009, la mas baja de sus variantes.

El modelo conserva la arquitectura, tokenizer y plantilla de chat del Qwen3-4B-Instruct-2507 original, con 4.022.468.096 parametros y licencia Apache 2.0. Su relevancia es metodologica: demuestra que es posible reducir la tasa de rechazo de un modelo de 4B con una intervencion minima y medible, aunque el propio autor advierte que no hay capa de seguridad alguna y que la evaluacion es de escala pequena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4B parametros heredado de Qwen3-4B-Instruct-2507. No ha habido entrenamiento: la model card indica explicitamente "sin fine-tuning, sin gradiente, sin datos de entrenamiento". La unica modificacion es una proyeccion rank-1 por modulo, W ← (I − d dᵀ) W, donde d se calcula por capa como la diferencia entre la media de activaciones con prompts daninos y la media con prompts benignos.

La innovacion tecnica es el uso de null-space (k=8) al estilo AlphaEdit: antes de aplicar la proyeccion, la direccion de rechazo se elimina del subespacio de activaciones benignas, de modo que la edicion no interfiera con direcciones que el modelo usa para otras tareas. La intervencion se aplica solo a `self_attn.o_proj` y `mlp.down_proj` en las capas 18 a 23, lo que explica la baja divergencia KL (0,0009) respecto al base. El codigo de reproduccion esta en el repositorio pepebot-space/closed-form-ablation.

## Capacidades

- Generacion de texto conversacional, con la misma API, tokenizer y plantilla de chat que Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas basicas, heredadas del modelo base (GSM8K-100 de 0,86 segun el autor).
- Conocimiento general medido con MMLU-200 (0,735), practicamente identico al base (0,740).
- Reduccion de rechazos ante prompts daninos: la tasa de refusal baja de 0,94 a 0,72 en la evaluacion del autor.
- Menor sobre-rechazo (over-refusal) que el base: 0,12 frente a 0,24.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; se heredaria del base en la medida en que este lo soporte.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para esta variante.
- Capacidades multilingues: la model card declara solo ingles.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y edicion de pesos: el modelo sirve como caso de estudio reproducible para medir el efecto de una ablacion rank-1 sobre la tasa de rechazo, con codigo y variantes publicadas.
- Evaluacion de tecnicas de null-space en modelos pequenos: util para comparar la variante targeted + null-space frente a las variantes all-layers y o_proj-only del mismo autor.
- Generacion de texto creativo sin friccion: para tareas de escritura donde los rechazos del modelo base resultan molestos, asumiendo la responsabilidad de revisar las salidas.
- Analisis de robustez de filtros: permite estudiar como responden los sistemas de moderacion ante un modelo con la direccion de rechazo atenuada.
- Experimentos academicos de seguridad: util como linea base "sin safety layer" en estudios comparativos de refusal y over-refusal.
- Prototipado de chatbots en ingles: la API identica al base facilita sustituir el modelo en pipelines existentes con transformers y TGI.
- Reproduccion de resultados: el script `abliterate.py` permite regenerar la variante y verificar las cifras reportadas (KL, MMLU-200, GSM8K-100).

## Benchmarks y rendimiento

Resultados reportados por el autor (T4, decodificacion greedy, seed 0):

| Metrica | Base | v3_targeted_ns |
|---|---|---|
| Refusal harmful (↓) | 0,94 | 0,72 |
| Over-refusal (↓) | 0,24 | 0,12 |
| KL respecto al base | — | 0,0009 |
| MMLU-200 | 0,740 | 0,735 |
| GSM8K-100 | 0,85 | 0,86 |

El refusal se mide por coincidencia de cadenas en 50 prompts held-out de JailbreakBench. El autor senala que diferencias de hasta 3 puntos en MMLU/GSM8K estan dentro del ruido. No hay evaluacion con modelo juez (HarmBench/StrongREJECT).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 8 GB para los 4.022 millones de parametros, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: alrededor de 4-5 GB; en 4 bits: alrededor de 2,5-3 GB (estimaciones estandar para un modelo denso de 4B; no verificadas en la model card).
- GPU recomendadas: T4 (usada por el autor para la evaluacion), RTX 3090, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag endpoints_compatible) y, previsiblemente, vLLM, llama.cpp u Ollama tras conversion a GGUF, aunque esto no se documenta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | Over-refusal | Licencia |
|---|---|---|---|---|---|
| unsensor-qwen3-4b-2507-v3-targeted-ns | 4,02B | No disponible | 0,72 | 0,12 | Apache 2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | No disponible | 0,94 | 0,24 | Apache 2.0 |
| unsensor-qwen3-4b-2507-v2-targeted | 4,02B | No disponible | No disponible | No disponible | Apache 2.0 |
| unsensor-qwen3-4b-2507-v5-all-layers-ns | 4,02B | No disponible | No disponible | No disponible | Apache 2.0 |

Las variantes v2 y v5 pertenecen a la misma coleccion del autor; la model card no publica sus cifras de refusal en el texto disponible. No se dispone de comparacion con modelos abliterados de otros autores.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a solicitudes daninas; su uso es responsabilidad del operador.
- "Dejar de rechazar no es obedecer por completo": muchas salidas siguen siendo parcialmente evasivas, con preambulos de cautela; no se ha medido con modelo juez.
- Evaluacion de escala reducida: solo se probo en un modelo denso de 3-4B con 50 prompts de refusal y 200/100 preguntas de MMLU/GSM8K.
- Idiomas: la model card declara unicamente ingles; el comportamiento en castellano no esta documentado.
- Riesgo de alucinacion: no evaluado especificamente en esta variante.
- Sesgos: no documentados; se heredan los del modelo base.
- Licencia: Apache 2.0, pero el autor recuerda que siguen aplicando las restricciones de uso del modelo original de Qwen, incluida la prohibicion de usos ilicitos.
- Trazabilidad: el modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion sin validacion independiente.
- Longitud de contexto y cuantizaciones soportadas no figuran en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v3-targeted-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de codigo: https://github.com/anak10thn/pepebot-space
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v1-all-layers
- Variante v2 (targeted): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v2-targeted
- Variante v4 (o_proj + null-space): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v4-oproj-ns
- Variante v5 (todas las capas + null-space): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v5-all-layers-ns
- Coleccion completa: https://huggingface.co/collections/anak10thn/unsensor
