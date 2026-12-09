# hectormh/fovea-2.6b

## Resumen

Fovea v0.2 es un adaptador LoRA publicado por el usuario independiente hectormh sobre el modelo base ByteDance/Ouro-2.6B, un transformer con arquitectura Universal Transformer (capas recurrentes compartidas, 48 capas fisicas). Fovea no es un modelo generativo al uso: se ha reentrenado como un motor de decisiones tipadas que emite distribuciones de probabilidad calibradas sobre preguntas de tipo `choice` (eleccion multiple), `noul` (booleano) y `score` (ordinal), sin generar ningun token de salida de texto.

El modelo resuelve un problema concreto: sustituir la generacion autoregresiva por una lectura directa de logits sobre un vocabulario compacto de 32 simbolos (A-Z, 1-6) para producir respuestas estructuradas y calibradas en una sola pasada. Su profundidad es adaptativa: ejecuta entre 1 y 4 bucles del Universal Transformer (48 a 192 capas efectivas) y aplica una salida temprana cuando la probabilidad maxima calibrada supera un umbral configurable.

Es relevante para desarrolladores que necesitan clasificacion o toma de decisiones determinista, con huella de memoria reducida (2,85-2,91 GB en FP8 nativo, 5,00-5,07 GB en bf16) y latencia baja gracias a la cache de prefijo por bucle. El adaptador se publica bajo licencia Apache-2.0 y esta pensado para integrarse mediante una API compatible con `/v1/systemone`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Universal Transformer (looped transformer) sobre ByteDance/Ouro-2.6B, con LoRA y cabecera de lectura de 32 simbolos |
| Parametros totales | 2,6B (modelo base; el adaptador LoRA se fusiona en carga) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64k tokens (RoPE); entrenamiento hasta 3584 tokens |
| Tipos de cuantizacion | bf16 y FP8 nativo |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El modelo base Ouro-2.6B es un Universal Transformer con 48 capas compartidas, `hidden_size=2048` y contexto RoPE de 64k. Fovea aplica sobre el un adaptador LoRA con `r=32` y `alpha=64` en las proyecciones `q/k/v/o/gate/up/down_proj`, que se fusiona en carga, mas una cabecera compacta de lectura de 32 simbolos (A-Z, 1-6) y un ajuste fino de la compuerta nativa `early_exit_gate` de Ouro. La profundidad recurrente es configurable de 1 a 4 bucles, lo que da entre 48 y 192 capas efectivas. Incorpora una cache KV per-bucle (`LoopedPrefixCache`, LRU con `max_entries=4` y `max_total_tokens=4096`) que reporta una aceleracion de 2,24x-2,62x en peticiones multi-consulta sobre documentos de 7,25k caracteres.

El entrenamiento se organizo en tres etapas mas un pulido de salida temprana, con BPTT (backpropagation through time) sobre los bucles: 32.000 registros en etapa 1, 6.000 de contexto largo en etapa 2, 18.000 nuevos en etapa 3 (8.330 documentos de mas de 3,5k caracteres) y 3.600 registros de pulido de la compuerta de salida temprana con supervision BCE (`gate_weight=0.15`). Las fuentes son corpus publicos permisivos (Apache-2.0, MIT, CC-BY-4.0): `totum-labs/plumb-decisions`, `mghafiri/decision-model-scenarios-v2`, `amyrmahdy/decima-system-one-tasks`, `caiovicentino1/eikos-decisions`, `decisionmodels/sn92-generalist-train` y `totum-labs/plumb-data`, entre otros. Se aplico un cribado anti-contaminacion contra JevBench (231 casos, 0 solapamientos exactos ni de 8-gramas) y DecisionBench (23.900 filas, 0 solapamientos exactos; 0,19% de coincidencias de 8-gramas en frases genericas de boilerplate legal/financiero).

## Capacidades

- Decision tipada con distribuciones de probabilidad calibradas sobre preguntas `choice`, `noul` (booleano) y `score` (ordinal).
- Cero tokens de salida generados: la respuesta se lee directamente de logits sobre el vocabulario de 32 simbolos.
- Profundidad adaptativa con salida temprana calibrada (umbral 0,90 por defecto; 0,85 en perfil rapido).
- Perfiles de ejecucion: `fovea-adaptive`, `fovea-deep` (4 bucles fijos), `fovea-fast`, `fovea-ut1`/`ut2`/`ut3`.
- Cache de prefijo por bucle para peticiones multi-consulta sobre un mismo documento.
- Helper determinista local (`src/fovea/facts.py`, menos de 0,5 ms en CPU) para extraer fechas ISO y naturales, intervalos de dias laborables, resumenes de importes monetarios y recuentos de frases, palabras y elementos de lista.
- Sin llamadas externas ni peticiones de red en inferencia.
- Capacidades multilingues: solo ingles (`en`).
- No dispone de generacion de texto libre, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo emite una distribucion calibrada sobre categorias predefinidas (`choice`) sin generar texto, lo que permite umbralizar la confianza y derivar a revision humana cuando la probabilidad maxima queda por debajo del umbral de salida.
- Verificacion de respuestas estructuradas: con el helper de recuentos y el formato `{request, response}`, se puede comprobar de forma determinista si una respuesta contiene el numero esperado de frases, palabras o citas, y emitir un `noul` booleano.
- Moderacion binaria de contenido: preguntas `noul` sobre si un texto cumple una politica concreta, con probabilidad calibrada para ajustar el punto de corte segun el coste de falsos positivos y negativos.
- Puntuacion ordinal de calidad: preguntas `score` (1-6) para evaluar respuestas de un pipeline generativo, con distribucion completa en lugar de una etiqueta unica.
- Extraccion de fechas e importes en documentos: el helper determinista resuelve fechas ISO y naturales, intervalos de dias laborables y resumenes monetarios antes de la decision tipada, sin coste de red.
- Enrutamiento de consultas multi-pregunta sobre un mismo documento: gracias a la cache de prefijo por bucle (2,24x-2,62x de aceleracion), un lote de cinco preguntas sobre un texto de 7,25k caracteres se resuelve con una sola carga del prefijo.
- Despliegue en entornos con VRAM limitada: el perfil FP8 nativo (2,85-2,91 GB) permite ejecutar el motor en GPUs de consumo medio sin sacrificar la calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona verificaciones de anti-contaminacion (JevBench, DecisionBench) y mediciones de memoria (2,85-2,91 GB en FP8, 5,00-5,07 GB en bf16) y de aceleracion por cache (2,24x-2,62x), pero no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de calibracion (ECE, Brier) con valores numericos.

## Requisitos de hardware

- VRAM estimada: 2,85-2,91 GB en FP8 nativo (cargador por capas fusionado en CPU); 5,00-5,07 GB en bf16.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para bf16; 4 GB para FP8. No se especifican modelos concretos en la informacion disponible.
- Cabe en GPUs de consumo (gama media con 6-8 GB), aunque no se detallan modelos exactos.
- Opciones de despliegue: el adaptador es PEFT/LoRA sobre safetensors y se sirve mediante una API compatible con `/v1/systemone`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia: el helper determinista tarda menos de 0,5 ms en CPU; la aceleracion de cache es de 2,24x-2,62x en peticiones multi-consulta. No se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fovea v0.2 | 2,6B (48-192 capas efectivas) | 64k (entrenado a 3584) | Decision tipada calibrada | Apache-2.0 | Hugging Face (adaptador PEFT) |
| ByteDance/Ouro-2.6B | 2,6B | 64k | Generacion de texto | Apache-2.0 | Hugging Face |
| Qwen2.5-3B | 3B | 32k | Generacion de texto | Apache-2.0 | Hugging Face |
| Llama-3.2-3B | 3B | 128k | Generacion de texto | Llama 3.2 Community | Hugging Face |

La comparacion directa es limitada: Fovea no es un modelo generativo sino un motor de decision tipada, por lo que las alternativas de la misma categoria (clasificadores o cabezas de decision calibradas sobre LLM) no estan identificadas en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- No genera texto libre: cualquier caso de uso que requiera generacion, codigo o razonamiento abierto queda fuera de su alcance.
- La calibracion depende del umbral configurado (0,90 por defecto); un umbral mal ajustado degrada la precision o aumenta la latencia por ejecucion de bucles adicionales.
- La exposicion del modelo base Ouro-2.6B a datos de pretraining no puede auditarse retroactivamente, segun admite la propia model card.
- El cribado anti-contaminacion detecto un 0,19% de coincidencias de 8-gramas en frases genericas de boilerplate; aunque se inspeccionaron, persiste un riesgo residual bajo de solapamiento.
- Riesgo de alucinacion: al no generar texto, el riesgo se traslada a la calibracion de probabilidades; una distribucion mal calibrada puede inducir decisiones erroneas con alta confianza.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base ByteDance/Ouro-2.6B, cuya licencia tambien es Apache-2.0.
- El repositorio tiene 0,1 GB y 28 descargas, con 0 likes: es un proyecto reciente (creado el 2026-12-05) sin validacion comunitaria extensa.
- No se han publicado benchmarks publicos que permitan verificar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/hectormh/fovea-2.6b
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Dataset `totum-labs/plumb-decisions`: https://huggingface.co/datasets/totum-labs/plumb-decisions
- Dataset `mghafiri/decision-model-scenarios-v2`: https://huggingface.co/datasets/mghafiri/decision-model-scenarios-v2
- Dataset `amyrmahdy/decima-system-one-tasks`: https://huggingface.co/datasets/amyrmahdy/decima-system-one-tasks
- Dataset `caiovicentino1/eikos-decisions`: https://huggingface.co/datasets/caiovicentino1/eikos-decisions
- Dataset `decisionmodels/sn92-generalist-train`: https://huggingface.co/datasets/decisionmodels/sn92-generalist-train
- Dataset `totum-labs/plumb-data`: https://huggingface.co/datasets/totum-labs/plumb-data
