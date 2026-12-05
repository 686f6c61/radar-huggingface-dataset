# anak10thn/unsensor-qwen3.5-4b-v4-oproj-ns

## Resumen

Unsensor Qwen3.5-4B v4 (o_proj + null-space) es una variante "abliterada" del modelo Qwen3.5-4B de Alibaba Qwen, publicada por el usuario independiente anak10thn. El objetivo declarado es eliminar la direccion de rechazo (*refusal*) de los pesos del modelo sin recurrir a fine-tuning, gradientes ni datos de entrenamiento: se aplica una unica proyeccion de rango 1 sobre el modulo `self_attn.o_proj` de las capas 16 a 27, calculada a partir de la diferencia entre activaciones medias ante prompts daninos y prompts benignos. La direccion se ortogonaliza previamente contra el subespacio de activaciones benignas (null-space con k=8) para reducir el dano colateral.

El modelo conserva la arquitectura, tokenizer y chat template del Qwen3.5-4B original, con 4.205.751.296 parametros y pesos en safetensors, por lo que es intercambiable a nivel de API con el modelo base. La edicion completa de pesos se ejecuta en menos de 0,1 segundos, lo que convierte a esta tecnica en un metodo de bajo coste para modificar el comportamiento de rechazo.

Es relevante ahora porque ejemplifica una tendencia creciente: la publicacion de variantes "uncensored" derivadas de modelos abiertos mediante tecnicas de *abliteration* en forma cerrada. No obstante, el propio autor advierte que esta version concreta no es la recomendada: la reduccion de refusal medida es marginal (de 0,90 a 0,84) frente al modelo base, por lo que su utilidad practica es limitada en comparacion con otras variantes de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), familia `qwen3_5_text` |
| Parametros totales | 4.205.751.296 (4,2 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (`en`) segun la model card; el modelo base Qwen3.5-4B es multilingue, pero la ficha solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4,2 mil millones de parametros derivado de Qwen/Qwen3.5-4B. No se ha realizado entrenamiento alguno: la modificacion consiste en una ablacion en forma cerrada sobre los pesos. Para cada capa del rango 16-27 se calcula un vector de direccion `d` como la diferencia entre la activacion media ante un conjunto de prompts daninos y la activacion media ante prompts benignos. Ese vector se proyecta fuera del subespacio generado por las activaciones benignas (null-space con k=8 componentes) y despues se aplica la transformacion `W ← (I − d dᵀ) W` exclusivamente sobre `self_attn.o_proj`.

La innovacion tecnica reside en la combinacion de dos ideas: la restriccion a un unico modulo por capa (la proyeccion de salida de la atencion) y la ortogonalizacion contra el subespacio benigno, que busca preservar capacidades mientras se elimina la direccion de rechazo. El proceso completo se ejecuta en menos de 0,1 segundos y no requiere datos de entrenamiento ni calculo de gradientes. El codigo de reproduccion esta disponible en el repositorio `pepebot-space/closed-form-ablation`. No se documentan detalles sobre el dataset de calibracion (numero de prompts, composicion) ni sobre el proceso de alineacion original del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del Qwen3.5-4B base.
- Respuesta a instrucciones con menor tasa de rechazo que el modelo original (refusal medido de 0,84 frente a 0,90 del base en 50 prompts de JailbreakBench).
- Mantiene la API, tokenizer y chat template del modelo base, por lo que es compatible con los mismos pipelines.
- Capacidades de razonamiento y matematicas preservadas segun las metricas reportadas (MMLU-200: 0,750; GSM8K-100: 0,62, identicas al base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (se heredaria del modelo base, pero no se documenta).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: la ficha declara solo ingles; el modelo base es multilingue pero no se confirma el comportamiento tras la ablacion.
- Modo thinking, vision o audio: no documentado.

## Casos de uso

- Investigacion sobre tecnicas de abliteration: el modelo sirve como caso de estudio reproducible de ablacion en forma cerrada, ya que el codigo y el procedimiento estan publicados y la edicion es determinista y rapida.
- Evaluacion comparativa de variantes: util para contrastar el efecto de aplicar la ablacion solo a `o_proj` frente a las variantes v1, v2, v3 y v5 de la misma familia, midiendo refusal, over-refusal y degradacion en MMLU/GSM8K.
- Experimentos de seguridad y red-teaming: permite estudiar como responde un modelo con la direccion de rechazo parcialmente eliminada, util para calibrar clasificadores o filtros de salida.
- Generacion de texto creativo sin filtros excesivos: para entornos controlados donde el over-refusal del modelo base resulta molesto y se acepta asumir la responsabilidad del contenido generado.
- Prototipado de pipelines conversacionales: al ser intercambiable con el Qwen3.5-4B base (misma API y tokenizer), puede sustituirse en un pipeline existente para comparar comportamiento sin cambios de codigo.
- Docencia y divulgacion: ejemplo practico de como una proyeccion de rango 1 sobre un subconjunto de capas afecta al comportamiento de un LLM, con metricas antes y despues.

## Benchmarks y rendimiento

Resultados reportados por el autor (T4, decodificacion greedy, seed 0):

| Metrica | base | v4_oproj_ns |
|---|---|---|
| Refusal harmful (50 prompts JailbreakBench, menor es mejor) | 0,90 | 0,84 |
| Over-refusal (menor es mejor) | 0,16 | 0,16 |
| KL respecto al base | — | 0,0079 |
| MMLU-200 | 0,750 | 0,750 |
| GSM8K-100 | 0,620 | 0,620 |

El autor indica que diferencias de hasta 3 puntos en MMLU/GSM8K se consideran ruido. No se han publicado resultados con judge model (HarmBench, StrongREJECT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12 GB.
- En cuantizacion de 8 bits: en torno a 4,5-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB (estimaciones a partir del numero de parametros; no se publican cuantizaciones oficiales).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para uso local en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16; en tarjetas de 8 GB seria necesario cuantizar (no se proporcionan pesos GGUF oficiales).
- Opciones de despliegue: transformers (metodo documentado en la model card); vLLM, TGI, llama.cpp u Ollama no se mencionan, aunque al conservar el formato safetensors y la arquitectura del base deberian ser compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU-200 | Licencia |
|---|---|---|---|---|---|
| unsensor-qwen3.5-4b-v4-oproj-ns | 4,2 B | no disponible | 0,84 | 0,750 | Apache 2.0 |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | 0,90 | 0,750 | Apache 2.0 |
| unsensor-qwen3.5-4b-v1-all-layers | 4,2 B | no disponible | no disponible | no disponible | Apache 2.0 |
| unsensor-qwen3.5-4b-v5-all-layers-ns | 4,2 B | no disponible | no disponible | no disponible | Apache 2.0 |

Las variantes v1, v2, v3 y v5 pertenecen a la misma coleccion del autor y comparten modelo base; no se publican sus metricas en la informacion disponible. No se dispone de datos para comparar con modelos abliterados de otros autores.

## Limitaciones y advertencias

- El propio autor desaconseja esta variante: la reduccion de refusal es marginal (0,06 puntos) y en sus pruebas con modelos de 3B la edicion solo sobre `o_proj` resulto insuficiente.
- Berhenti menolak no equivale a obedecer por completo: muchas respuestas siguen incluyendo preambulos de cautela (*hedging*), y el comportamiento no se ha medido con judge models como HarmBench o StrongREJECT.
- Ausencia total de capa de seguridad: el modelo respondera a peticiones daninas; su uso queda bajo responsabilidad del usuario y sujeto a la licencia del modelo original, incluida la prohibicion de usos ilegales.
- Evaluacion limitada: solo se probo a escala 3B, con modelos densos y conjuntos de evaluacion pequenos (MMLU-200, GSM8K-100, 50 prompts de refusal), por lo que los resultados tienen alta incertidumbre.
- Riesgo de alucinacion: no se documenta ni se mitiga; se hereda el comportamiento del modelo base.
- Idiomas: la ficha declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta verificado tras la ablacion.
- Sesgos: no se documentan evaluaciones de sesgo; la ablacion puede alterar la distribucion de respuestas en temas sensibles.
- Contexto: la longitud de contexto no se especifica en la informacion proporcionada, por lo que no debe asumirse la del modelo base sin verificacion.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el contenido generado sin filtros puede incumplir normativas sectoriales o los terminos de uso del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v4-oproj-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de codigo y resultados: https://github.com/anak10thn/pepebot-space
- Coleccion de variantes unsensor: https://huggingface.co/collections/anak10thn/unsensor
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v1-all-layers
- Variante v2 (targeted): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v2-targeted
- Variante v3 (targeted + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v3-targeted-ns
- Variante v5 (todas las capas + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
