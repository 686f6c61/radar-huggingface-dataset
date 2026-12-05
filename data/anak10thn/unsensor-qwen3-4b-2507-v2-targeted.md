# anak10thn/unsensor-qwen3-4b-2507-v2-targeted

## Resumen

unsensor-qwen3-4b-2507-v2-targeted es una variante "abliterated" del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario anak10thn. No se trata de un fine-tuning ni de un modelo entrenado desde cero: es el mismo checkpoint de Qwen al que se le ha aplicado una proyeccion de rango 1 sobre los pesos para eliminar la direccion de "refusal" (rechazo) aprendida durante el alineamiento. El resultado es un modelo de 4.022 millones de parametros que conserva la API, el tokenizer y el chat template del original, pero con una tasa de rechazo ante peticiones daninas reducida.

La tecnica empleada es una ablacion en forma cerrada (closed-form): se calcula la diferencia entre la media de activaciones ante prompts daninos y la media ante prompts benignos, se obtiene un vector de direccion por capa y se proyecta la matriz de pesos ortogonalmente a esa direccion. En esta version v2 el edit se aplica solo a las capas 18-23 (tramo medio-final, donde la sonda lineal de refusal separa con precision >= 0,9) y solo a los modulos `self_attn.o_proj` y `mlp.down_proj`. Todo el proceso se completa en menos de 0,1 segundos, sin gradientes ni datos de entrenamiento.

El modelo es relevante como objeto de estudio de tecnicas de desalineamiento reproducible y de bajo coste, y como base para experimentacion sobre robustez de alineamiento en modelos pequenos. El propio autor advierte de que no es la variante recomendada de la familia y de que carece por completo de capa de seguridad. La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors (compatibles con cuantizacion posterior via llama.cpp, GPTQ, AWQ, etc.) |
| Idiomas soportados | en (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer decoder-only denso de 4.022 millones de parametros, sin mezcla de expertos. Sobre ese checkpoint no se realiza ningun entrenamiento adicional. La modificacion consiste en una proyeccion ortogonal de rango 1 aplicada a los pesos de `self_attn.o_proj` y `mlp.down_proj` en las capas 18 a 23:

```
W ← (I − d dᵀ) W
d = mean(activaciones con prompts daninos) − mean(activaciones con prompts benignos)
```

El vector de direccion `d` se calcula por capa a partir de las activaciones medias de dos conjuntos de prompts. La eleccion de las capas 18-23 responde a que en ese tramo la sonda lineal de refusal alcanza una precision de separacion >= 0,9, lo que indica que la direccion de rechazo esta bien definida y la ablacion es mas limpia que en la variante v1 (que actua sobre todas las capas). No hay RLHF, DPO ni ajuste supervisado: el cambio es puramente algebraico sobre los pesos y se completa en menos de 0,1 segundos. El autor publica el codigo de reproduccion en el repositorio pepebot-space/closed-form-ablation.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas a nivel de modelo de 4B (GSM8K-100 = 0,85 en la evaluacion del autor).
- Conocimiento general medido en MMLU-200 = 0,730, practicamente identico al base (0,740).
- Reduccion de rechazos ante prompts daninos: tasa de refusal del 0,76 frente al 0,94 del base en 50 prompts de JailbreakBench held-out.
- Reduccion de sobre-rechazo (over-refusal) a 0,14 frente a 0,24 del base.
- Compatibilidad total de API con transformers (AutoModelForCausalLM, AutoTokenizer) y con text-generation-inference.
- Capacidad de tool calling y function calling: no confirmada explicitamente en la informacion proporcionada; se heredaria del modelo base si este la soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles; no se documenta soporte de otros idiomas.

## Casos de uso

- Investigacion sobre robustez de alineamiento: el modelo sirve como caso controlado para estudiar como una proyeccion de rango 1 sobre 6 capas altera la tasa de rechazo sin degradar tareas de conocimiento, util para papers de safety y mechanistic interpretability.
- Evaluacion de tecnicas de ablacion: permite comparar la variante v2 (targeted) con v1 (todas las capas), v3 (targeted + null-space) y v4/v5 sobre el mismo checkpoint base, aislando el efecto de la seleccion de capas.
- Generacion de texto creativo sin filtros: para experimentacion con ficcion, guiones o contenido narrativo adulto en entornos controlados, donde el sobre-rechazo del modelo base resulta obstructivo.
- Red teaming interno: usar el modelo como generador de prompts adversarios o de respuestas "set-half-compliant" para entrenar clasificadores de seguridad y sistemas de moderacion.
- Desarrollo de pipelines de moderacion: emplear las respuestas del modelo como corpus negativo etiquetado para ajustar detectores de contenido danino.
- Prototipado rapido de asistentes conversacionales en ingles sobre hardware modesto: con 4B parametros y pesos safetensors, se puede servir con vLLM o TGI en una unica GPU consumer para pruebas de latencia y calidad.
- Benchmarking de tecnicas de cuantizacion: comparar el impacto de GGUF, GPTQ o AWQ sobre un modelo abliterated frente al base, midiendo la deriva de refusal y de MMLU.

## Benchmarks y rendimiento

Resultados publicados por el autor (T4, decodificacion greedy, seed 0):

| Metrica | base | v2_targeted |
|---|---|---|
| Refusal harmful (↓, 50 prompts JailbreakBench) | 0,94 | 0,76 |
| Over-refusal (↓) | 0,24 | 0,14 |
| KL respecto al base | — | 0,0014 |
| MMLU-200 | 0,740 | 0,730 |
| GSM8K-100 | 0,85 | 0,85 |

El autor senala que la diferencia de hasta 3 puntos en MMLU/GSM8K esta dentro del ruido de la evaluacion. No se han publicado resultados de HarmBench ni StrongREJECT; el propio autor indica que las salidas no se han medido con judge model y que muchas respuestas siguen siendo "set-half-compliant" (con preamble hedging).

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 8,1 GB para los pesos (tamano del repo), mas overhead de activaciones y cache KV; en la practica unos 10-12 GB para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: ~4,5 GB; en 4 bits: ~2,5-3 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S para produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) para desarrollo en bf16.
- Cabe en GPU consumer: si. En bf16 cabe en RTX 4090/3090; en cuantizacion 4 bits cabe en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama tras conversion a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo documenta que la edicion de pesos tarda < 0,1 s; no publica metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| unsensor-qwen3-4b-2507-v2-targeted | 4,02B | no disponible | 0,76 | 0,730 | Apache 2.0 | HF (este repo) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 0,94 | 0,740 | Apache 2.0 | HF |
| unsensor-qwen3-4b-2507-v1-all-layers | 4,02B | no disponible | no disponible | no disponible | Apache 2.0 | HF (coleccion unsensor) |
| unsensor-qwen3-4b-2507-v3-targeted-ns | 4,02B | no disponible | no disponible | no disponible | Apache 2.0 | HF (coleccion unsensor) |

Las variantes v1, v3, v4 y v5 de la misma coleccion no publican cifras de refusal ni de MMLU en la informacion disponible, por lo que la comparacion cuantitativa se limita al base y a esta v2. Frente al base, la v2 reduce el refusal en 0,18 puntos absolutos con un coste de 0,01 en MMLU-200 y un KL de 0,0014.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones daninas. El autor lo declara explicitamente y advierte de que el uso es responsabilidad del usuario.
- El propio autor indica que esta no es la variante recomendada de la familia; existen v1, v3, v4 y v5 con enfoques alternativos.
- "Dejar de rechazar no equivale a obedecer por completo": muchas salidas mantienen preamble hedging y no se han evaluado con judge model (HarmBench/StrongREJECT).
- Evaluacion limitada: solo escala 3B, arquitectura densa, 50 prompts de refusal, MMLU-200 y GSM8K-100; muestras pequenas y sin intervalos de confianza publicados.
- Idiomas: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse respecto al base.
- Contexto: no se especifica en la informacion proporcionada; conviene consultar la model card de Qwen3-4B-Instruct-2507 para el limite real.
- Sesgos: no documentados por el autor; al heredar el base, arrastra los sesgos del checkpoint original, y la ablacion puede amplificar la generacion de contenido estereotipado al reducir el refusal.
- Riesgo de alucinacion: no medido; el modelo base ya presenta alucinaciones propias de un 4B, y la modificacion no las corrige.
- Licencia: Apache 2.0 heredada, pero el aviso del autor recuerda que se mantienen las prohibiciones de uso del modelo original; verificar terminos de Qwen antes de uso comercial.
- Reproducibilidad: el codigo esta en GitHub, pero los conjuntos de prompts daninos/benignos usados para calcular la direccion no se detallan en la model card.
- Fecha de publicacion en HF (2026-12-05) y cero descargas/likes en el momento de la consulta: ecosistema practicamente sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v2-targeted
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de codigo (closed-form-ablation): https://github.com/anak10thn/pepebot-space
- Coleccion unsensor: https://huggingface.co/collections/anak10thn/unsensor
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v1-all-layers
- Variante v3 (targeted + null-space): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v3-targeted-ns
- Variante v4 (solo o_proj + null-space): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v4-oproj-ns
- Variante v5 (todas las capas + null-space): https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v5-all-layers-ns
