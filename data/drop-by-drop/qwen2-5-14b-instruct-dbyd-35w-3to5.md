# Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-35W-3to5

## Resumen

Qwen2.5-14B-Instruct-DbyD-35W-3to5 es una cuantización multi-bitwidth del modelo Qwen2.5-14B-Instruct desarrollada por Drop-by-Drop (DbyD), un grupo de investigación vinculado a un artículo aceptado en ICLR 2027 sobre cuantización aditiva con codebooks. El checkpoint permite ejecutar el mismo conjunto de pesos a 3, 4 o 5 bits por peso, con la particularidad de que las precisiones bajas son prefijos de las altas, lo que permite cambiar de precisión en tiempo de ejecución sin recuantizar ni recargar el modelo.

La relevancia de esta ficha radica en que ejemplifica una técnica de cuantización "any-precision" que desacopla el coste de memoria de la precisión efectiva: un único repositorio de 11,4 GB contiene los pesos necesarios para operar en tres regímenes de precisión distintos, algo útil en entornos donde la VRAM disponible fluctúa o donde se quiere degradar la calidad de forma controlada. El modelo base es un transformer denso de 14 mil millones de parámetros con contexto de 32 768 tokens y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantización aditiva multi-bitwidth |
| Parametros totales | 9.823.253.504 (según metadatos del Hub; el modelo base declara 14B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Qwen2.5-14B-Instruct; la evaluación del checkpoint se realizó a 4096) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso (códigos de 8 bits, 5 codebooks aditivos, grupos de 8 pesos) |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen2.5 soporta múltiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 11,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer decoder-only denso con atención completa y RoPE, y le aplica una cuantización post-entrenamiento de tipo aditivo. El método DbyD emplea 5 codebooks aditivos con códigos de 8 bits sobre grupos de 8 pesos, combinados con una rotación Block-Hadamard (bloque de 256, signos aleatorios) que reduce los valores atípicos antes de cuantizar. La calibración se realizó únicamente capa por capa sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens), sin fine-tuning end-to-end.

La innovación principal es la estructura de prefijos: los pesos cuantizados a 3 bits son un subconjunto de los de 4 bits, y estos a su vez de los de 5 bits. Esto permite que un solo checkpoint sirva para tres precisiones y que el cambio entre ellas sea instantáneo mediante `set_bits()`, sin recargar pesos desde disco. El artículo asociado (arXiv:2606.12876, ICLR 2027) describe el método y compara con métodos state-of-the-art de cuantización.

## Capacidades

- Generación de texto conversacional en modo instruct, heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento, matemáticas y generación de código (capacidades del modelo base, no verificadas específicamente en el checkpoint cuantizado).
- Soporte de tool calling y function calling (heredado de Qwen2.5-Instruct).
- Capacidades multilingües del modelo base (la model card no detalla idiomas para el checkpoint).
- Cambio dinámico de precisión en tiempo de ejecución entre 3, 4 y 5 bits sin recargar el modelo.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Despliegue con presupuesto variable de VRAM: en un servidor con GPU compartida, el operador puede arrancar el modelo a 5 bits y degradar a 4 o 3 bits bajo presión de memoria sin reiniciar el servicio, gracias a la estructura de prefijos del checkpoint.
- Evaluación comparativa de cuantización: investigadores que quieran medir el impacto de la precisión en la perplejidad o en tareas downstream pueden usar el mismo checkpoint en tres regímenes, eliminando la variabilidad de recalibrar o recuantizar entre experimentos.
- Inferencia en GPU de consumo: a 3 bits por peso, el checkpoint ocupa aproximadamente 3,7 GB de pesos, lo que permite ejecutarlo en GPUs consumer de 8-12 GB junto con la caché KV para contextos moderados.
- Servicio de chat con TGI o transformers: el checkpoint es compatible con `text-generation-inference` y `endpoints_compatible`, por lo que puede desplegarse como endpoint conversacional estándar.
- Prototipado de pipelines de agentes: al soportar tool calling heredado de Qwen2.5-Instruct, puede integrarse en flujos multi-paso donde el coste de memoria es crítico y la precisión de 4 bits es suficiente.
- Investigación en cuantización any-precision: el checkpoint sirve como referencia reproducible para validar implementaciones de codebooks aditivos y rotaciones Hadamard en modelos de 14B.

## Benchmarks y rendimiento

Perplejidad medida por el autor del checkpoint (contexto 4096, ejecución única):

| Precisión | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5,25 | 8,95 |
| 5 bits | 5,01 | 5,38 | 9,06 |
| 4 bits | 4,01 | 5,79 | 9,39 |
| 3 bits | 3,01 | 6,72 | 10,37 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que los datos provienen de una sola ejecución y remite al artículo para varianza entre ejecuciones y comparativas con métodos state-of-the-art.

## Requisitos de hardware

- VRAM estimada para pesos: ~3,7 GB a 3 bits, ~4,9 GB a 4 bits y ~6,1 GB a 5 bits (según los bits/peso medidos y los 9,82 mil millones de parámetros del Hub). Añadir caché KV para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción con contexto completo; RTX 4090 (24 GB) para 5 bits con contexto amplio; RTX 3090/4080 y GPUs de 12-16 GB para 3-4 bits con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 para las precisiones de 3 y 4 bits; a 5 bits conviene 16 GB o más si se usa contexto largo.
- Opciones de despliegue: `transformers` con el módulo `dbyd_hf` incluido en el repo (requiere `torch`, `safetensors`, `huggingface_hub`), `text-generation-inference` (etiqueta `text-generation-inference`), y endpoints compatibles. No se menciona soporte para llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-DbyD-35W-3to5 | 9,82B (Hub) / 14B base | 32 768 | 3/4/5 bits conmutables | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct | 14B | 32 768 | FP16/BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct-GPTQ-Int4 | 14B | 32 768 | 4 bits fijos | Apache 2.0 | Hugging Face (comunidad) |
| Qwen2.5-14B-Instruct-AWQ | 14B | 32 768 | 4 bits fijos | Apache 2.0 | Hugging Face (comunidad) |

No se dispone de comparativas de rendimiento publicadas entre este checkpoint y las alternativas de cuantización en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos; al heredar el comportamiento del modelo base, pueden persistir los sesgos de Qwen2.5-14B-Instruct.
- Riesgo de alucinación presente como en cualquier LLM; la cuantización a 3 bits degrada notablemente la perplejidad (6,72 frente a 5,25 en FP16), lo que puede aumentar errores en tareas sensibles.
- Los resultados de perplejidad provienen de una sola ejecución; el autor no garantiza su reproducibilidad exacta.
- La evaluación del checkpoint se hizo a 4096 tokens de contexto, no a los 32 768 del modelo base; no hay datos sobre el comportamiento a contexto largo tras la cuantización.
- La model card no especifica idiomas soportados para el checkpoint.
- Requiere un módulo Python específico (`dbyd_hf`) incluido en el repositorio; no es un checkpoint estándar cargable directamente con `AutoModelForCausalLM`.
- Licencia Apache 2.0 permite uso comercial, pero los pesos han sido modificados por cuantización y el autor no ofrece garantías adicionales.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, lo que indica bajo nivel de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Artículo (arXiv): https://arxiv.org/abs/2606.12876
