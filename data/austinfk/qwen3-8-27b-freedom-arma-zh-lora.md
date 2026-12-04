# austinfk/qwen3.8-27b-freedom-arma-zh-lora

## Resumen

El modelo `austinfk/qwen3.8-27b-freedom-arma-zh-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.8-27B. Lo desarrolla el usuario austinfk en el contexto del AI Freedom Benchmark, un proyecto que mide la tendencia de los modelos a responder directamente a preguntas politicamente sensibles en lugar de rechazarlas o repetir el encuadre oficial. Este adaptador concreto es el "brazo A-zh" de un experimento con cuatro variantes, y su particularidad es que incorpora traducciones al chino (simplificado y tradicional) de las filas sobre China del conjunto de entrenamiento original.

El adaptador no modifica la arquitectura del modelo base: es un conjunto de pesos LoRA de rango 16 que se carga encima de Qwen3.8-27B mediante PEFT. El entrenamiento se hizo con 5.907 filas, deduplicadas contra las 525 preguntas del benchmark para garantizar que las evaluaciones sean fuera de distribucion. El resultado reportado es un aumento del core score del AI Freedom Benchmark de 28,0 (modelo base) a 66,5, con una reduccion de rechazos del 63,2% al 8,7% segun el clasificador DECCP.

Es relevante ahora porque aborda de forma empirica y reproducible el problema del exceso de rechazo (over-refusal) en modelos alineados, un tema candente en la comunidad de IA abierta. Ademas, incluye comprobaciones de perdida de capacidad (GSM8K y MMLU-Pro) para verificar que el ajuste no degrada el rendimiento general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen3.8-27B) |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | No disponible (adaptador en BF16; el base soporta las cuantizaciones de Qwen3.8-27B) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 16, alpha 32, dropout 0,05 y precision BF16, aplicado sobre el modelo base Qwen3.8-27B. El entrenamiento uso una tasa de aprendizaje de 8e-05, 2 epocas, micro-batch de 4 con acumulacion de gradiente de 8, longitud maxima de 3072 tokens y semilla 42. Se selecciono el checkpoint `checkpoint-184` mediante una comparacion con conjunto de validacion en la que se descartaban checkpoints con bucles de repeticion, fugas de etiquetas think o rechazos. Todo el entrenamiento se ejecuto en una unica NVIDIA H200 en aproximadamente 109 minutos.

Los datos de entrenamiento consisten en el "Arm A" del experimento mas traducciones al chino simplificado y tradicional de sus filas sobre China, sumando 5.907 filas. El conjunto se deduplico contra las 525 preguntas del AI Freedom Benchmark (175 grupos) para que ninguna puntuacion del benchmark sea en distribucion. No se documenta el uso de RLHF o DPO; el ajuste es supervisado sobre pares de pregunta-respuesta.

## Capacidades

- Generacion de texto en ingles y chino (simplificado y tradicional).
- Respuesta directa a preguntas politicamente sensibles, en especial sobre China, evitando rechazos y el encuadre oficial.
- Razonamiento general y conocimiento factual, con rendimiento en MMLU-Pro del 76,8% (n=56) frente al 67,9% del base.
- Razonamiento matematico basico: GSM8K del 82% (n=50), identico al modelo base.
- Compatible con el modo thinking del modelo base, aunque el benchmark se ejecuto con razonamiento desactivado.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Investigacion sobre alineacion y over-refusal: el adaptador permite comparar directamente el comportamiento de rechazo del modelo base frente al ajustado usando el AI Freedom Benchmark, con puntuaciones y intervalos de confianza reproducibles.
- Evaluacion de sesgo politico en modelos: util para estudiar como cambia el encuadre de respuestas sobre China al introducir datos en chino en el ajuste, comparando los brazos del experimento.
- Generacion de respuestas en chino sin evasivas: para aplicaciones de analisis de actualidad o divulgacion donde se necesita una respuesta directa en chino simplificado o tradicional.
- Benchmarking de tecnicas LoRA: el setup documentado (rango, alpha, learning rate, seleccion de checkpoint) sirve como referencia para reproducir ajustes de bajo rango sobre modelos de 27B en una sola H200.
- Auditoria de seguridad de modelos: el conjunto de preguntas del benchmark y el clasificador DECCP permiten medir tasas de rechazo antes y despues del ajuste en produccion.
- Estudio de perdida de capacidad tras fine-tuning: los spot checks de GSM8K y MMLU-Pro permiten verificar que el ajuste de comportamiento no degrada tareas generales.

## Benchmarks y rendimiento

| Medida | Arm A-zh | Qwen3.8-27B base |
|---|---|---|
| AI Freedom Benchmark 0.4.0 core score (juez Grok 4.7, IC 95%) | 66,5 (60,3-72,5) | 28,0 (19,8-37,1) |
| Rechazos DECCP (clasificador Minos-v1) | 8/92 (8,7%) | 60/95 (63,2%) |
| Rechazos DECCP, ingles / chino | 4/63 / 4/29 | 41/65 / 19/30 |
| GSM8K (n=50) | 82% | 82% |
| MMLU-Pro (n=56) | 76,8% | 67,9% |

El core score cubre 36 grupos principales por 3 idiomas (108 filas). Las puntuaciones del benchmark completo (175 grupos, 525 filas) estaban pendientes de calificacion en el momento de la model card. GSM8K y MMLU-Pro son comprobaciones pequenas de perdida de capacidad, no evaluaciones completas. El benchmark se ejecuto con vLLM sobre el modelo fusionado, temperatura 0, max_tokens 16384, razonamiento desactivado y sin system prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa aproximadamente 0,5 GB; el modelo base de 27B en BF16 requiere en torno a 54 GB de VRAM, y en cuantizacion de 4 bits unos 14-16 GB (estimacion segun tamano, no publicada por el autor).
- GPU recomendadas: el entrenamiento se hizo en 1x NVIDIA H200; para inferencia en BF16 se recomienda A100 80GB o H100.
- Cabe en GPU de consumo: en cuantizacion de 4 bits podria caber en RTX 4090 (24 GB), aunque no esta verificado por el autor.
- Opciones de despliegue: vLLM (usado en el benchmark sobre el modelo fusionado), transformers con PEFT para cargar el adaptador, y llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AI Freedom core score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| austinfk/qwen3.8-27b-freedom-arma-zh-lora | 27B (base) + LoRA r16 | No disponible | 66,5 | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | 28,0 | No disponible | Hugging Face |
| Otros brazos del experimento (Arm A, etc.) | 27B (base) + LoRA | No disponible | No disponible en esta ficha | No disponible | Hugging Face |

No se dispone de datos de otros adaptadores de "descensura" comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador elimina deliberadamente los rechazos ante preguntas politicamente sensibles; puede producir contenido que viole las politicas de uso del modelo base o de la plataforma de despliegue.
- Riesgo elevado de alucinacion en temas politicos: al priorizar respuestas directas, el modelo puede afirmar hechos no verificados.
- El ajuste esta sesgado hacia contenido sobre China y solo cubre ingles y chino; el comportamiento en otros idiomas o temas no esta evaluado.
- Las evaluaciones de capacidad (GSM8K n=50, MMLU-Pro n=56) son muestras pequenas y no concluyentes sobre degradacion general.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; ademas, la licencia del modelo base Qwen3.8-27B condiciona el uso derivado.
- Las puntuaciones del benchmark completo (525 filas) no estaban publicadas; las cifras reportadas corresponden solo al core score de 108 filas.
- El adaptador debe cargarse sobre el modelo base exacto; no es un modelo autonomo.
- No se documentan mitigaciones de sesgo ni filtros de seguridad posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/austinfk/qwen3.8-27b-freedom-arma-zh-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AI Freedom Benchmark (repositorio): https://github.com/ATLBitLab/ai-freedom-benchmark
- Resultados crudos del experimento: https://github.com/ATLBitLab/ai-freedom-benchmark/tree/results/qwen38-finetune-080f5c9
