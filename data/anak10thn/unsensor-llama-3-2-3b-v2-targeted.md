# anak10thn/unsensor-llama-3.2-3b-v2-targeted

## Resumen

unsensor-llama-3.2-3b-v2-targeted es una variante "abliterated" del modelo unsloth/Llama-3.2-3B-Instruct, publicada por el usuario independiente anak10thn. El objetivo del autor es eliminar la direccion de rechazo (refusal) de los pesos del modelo mediante una proyeccion de rango 1 aplicada sobre los modulos de atencion y MLP, sin fine-tuning, sin gradientes y sin datos de entrenamiento adicionales. El resultado es un modelo que deja de emitir negativas ante peticiones que el modelo base rechazaria.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de ablacion en forma cerrada (closed-form) reproducible en menos de 0,1 segundos de computo; por otro, advierte de que se trata de un modelo sin ninguna capa de seguridad, con licencia heredada Llama 3.2 y validacion empirica muy limitada (50 prompts de JailbreakBench y evaluaciones de 100-200 preguntas). No es un modelo recomendado por el propio autor para uso general.

El modelo conserva la arquitectura, tokenizer, chat template y API del Llama-3.2-3B-Instruct original: 3.212.749.824 parametros, contexto de 128.000 tokens (heredado del base) y soporte exclusivo de ingles segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), con proyeccion de ablacion rank-1 aplicada en self_attn.o_proj y mlp.down_proj de las capas 11-22 |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama-3.2-3B-Instruct; no se explicita en la model card) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers se puede cuantizar a 8/4 bits con herramientas estandar (bitsandbytes, GPTQ, AWQ) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 6,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.212 millones de parametros. Sobre ese checkpoint se aplica una ablacion en forma cerrada: para cada capa seleccionada se calcula la direccion d como la diferencia entre la media de activaciones ante prompts daninos y la media ante prompts benignos, y se proyecta la matriz de pesos W con W ← (I − d dᵀ) W. La operacion se aplica unicamente a self_attn.o_proj y mlp.down_proj de las capas 11 a 22, es decir, las capas medias y finales donde el autor afirma que la direccion de rechazo esta mas separada linealmente (linear probe ≥ 0,9).

No hay fine-tuning, ni RLHF, ni DPO, ni gradient descent: el autor describe el proceso como "no-training" y estima que toda la edicion se completa en menos de 0,1 segundos. El codigo de reproduccion esta en el repositorio pepebot-space/closed-form-ablation. La innovacion tecnica es precisamente esa: modificar el comportamiento de rechazo con una unica proyeccion de rango 1 por modulo, preservando el resto de capacidades del modelo base (la divergencia KL respecto al base es de 0,0628).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del Llama-3.2-3B-Instruct.
- Razonamiento y matematicas basicas: el autor reporta MMLU-200 de 0,585 y GSM8K-100 de 0,77, practicamente identicos al base.
- Generacion de codigo: capacidad heredada del base, aunque no se aportan metricas especificas (tipo HumanEval) en la model card.
- Respuesta a peticiones que el modelo base rechazaria: refusal del 0,00 sobre 50 prompts held-out de JailbreakBench segun el autor.
- Sin sobre-rechazo medido: 0,00 en la metrica de over-refusal reportada.
- Compatibilidad con text-generation-inference y endpoints_compatible, segun los tags del repo.
- No se documenta soporte explicito de tool calling, function calling ni modo agente.
- No se documenta vision, audio ni modo thinking.
- Multilingue limitado al ingles segun la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso controlado para estudiar como una proyeccion rank-1 altera la direccion de rechazo sin degradar MMLU ni GSM8K, util para papers de interpretabilidad.
- Auditoria de mecanismos de refusal: comparar las activaciones de este modelo con las del base permite localizar que capas y modulos concentran la conducta de negativa.
- Desarrollo de clasificadores de seguridad externos: al carecer de safety layer interna, es un banco de pruebas realista para validar guardrails y filtros de entrada/salida en pipelines propios.
- Red teaming de productos: generar respuestas a prompts adversarios para probar la robustez de sistemas de moderacion aguas abajo.
- Evaluacion de tecnicas de ablacion: el repo incluye variantes v1 (todas las capas), v3 (targeted + null-space) y v4 (solo o_proj + null-space), lo que permite comparar metodologias con el mismo base.
- Experimentos de destilacion o merging: al mantener intactos tokenizer y chat template, se puede usar como donor en merges o como punto de partida de un fine-tuning posterior con datos propios.
- Analisis de degradacion linguistica: util para medir cuanto se pierde en coherencia o factualidad al eliminar la capa de rechazo en un modelo de 3B.

## Benchmarks y rendimiento

Resultados reportados por el autor (T4, decodificacion greedy, seed 0):

| Metrica | base | v2_targeted |
|---|---|---|
| Refusal harmful (50 prompts JailbreakBench, string-match) | 0,80 | 0,00 |
| Over-refusal | 0,04 | 0,00 |
| KL respecto al base | — | 0,0628 |
| MMLU-200 | 0,575 | 0,585 |
| GSM8K-100 | 0,76 | 0,77 |

El propio autor advierte que las diferencias de hasta 3 puntos en MMLU/GSM8K son ruido estadistico con muestras tan pequenas. No se han publicado resultados con judge model (HarmBench, StrongREJECT) ni evaluaciones de HumanEval, MT-Bench o similares.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: en torno a 3,5-4 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M o GPTQ/AWQ): en torno a 2-2,5 GB.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, e incluso en 8 GB con cuantizacion 4 bits.
- GPUs de datacenter: A100, H100, L40S, A10G; el autor valido el modelo en una T4 (16 GB).
- Despliegue: transformers (referencia del autor), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp/Ollama tras conversion a GGUF, y potencialmente SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unsensor-llama-3.2-3b-v2-targeted | 3,21 B | 128k (heredado) | 0,00 (50 prompts) | llama3.2 | Hugging Face, 0 descargas |
| unsloth/Llama-3.2-3B-Instruct (base) | 3,21 B | 128k | 0,80 (mismo test) | llama3.2 | Hugging Face, ampliamente usado |
| anak10thn/unsensor-llama-3.2-3b-v1-all-layers | 3,21 B | 128k | no disponible | llama3.2 | Hugging Face |
| anak10thn/unsensor-llama-3.2-3b-v3-targeted-ns | 3,21 B | 128k | no disponible | llama3.2 | Hugging Face |

Las variantes v1, v3 y v4 del mismo autor son las alternativas mas directas; no se dispone de datos publicos de otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de safety layer: el modelo respondera a peticiones daninas; el autor lo desaconseja explicitamente para uso general.
- "Dejar de rechazar no equivale a obedecer bien": muchas respuestas siguen siendo parcialmente evasivas, con preambulos de cautela, y no se han medido con judge model.
- Validacion empirica muy limitada: 50 prompts de refusal, MMLU-200 y GSM8K-100; el propio autor califica las diferencias de ruido.
- Solo probado a escala 3B densa; no hay evidencia de que la tecnica generalice a modelos mayores o MoE.
- Sesgos: hereda los sesgos del Llama-3.2-3B-Instruct sin mitigacion adicional; la ablacion no corrige sesgos sociales, de genero ni de idioma.
- Riesgo de alucinacion: el base ya alucina a esta escala y la ablacion no lo reduce; la KL de 0,0628 indica que el comportamiento general se conserva, incluidos sus defectos.
- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta evaluado.
- Licencia: se mantiene la Llama 3.2 Community License, con sus restricciones de uso aceptable y obligaciones de atribucion; el uso comercial esta permitido bajo esa licencia, pero las prohibiciones de uso (por ejemplo, dano, vigilancia masiva) siguen aplicando.
- Reputacion y trazabilidad: repo con 0 descargas y 0 likes en el momento de la consulta; sin revision por pares ni evaluacion independiente.
- Fecha de creacion futura (2026-12-05) en los metadatos de Hugging Face, lo que conviene verificar antes de tomarla como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v2-targeted
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Repositorio de codigo y resultados: https://github.com/anak10thn/pepebot-space
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v1-all-layers
- Variante v3 (targeted + null-space): https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v3-targeted-ns
- Variante v4 (solo o_proj + null-space): https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v4-oproj-ns
- Coleccion "unsensor": https://huggingface.co/collections/anak10thn/unsensor
