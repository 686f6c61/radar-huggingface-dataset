# flintglass/PrismCEL-4B

## Resumen

PrismCEL-4B es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3.5-4B por el autor flintglass, especializado en la síntesis de expresiones en Google Common Expression Language (CEL) para casos de seguridad, admission control en Kubernetes, IAM y policy-as-code. El adaptador se entrenó mediante LoRA SFT sobre el corpus flintglass/PrismCEL-Hard-Corpus y se verificó con ejecuciones reales mediante el intérprete celpy sobre 12 payloads JSON adversarios (6 visibles y 6 ocultos) por tarea.

La relevancia de este modelo radica en que un adaptador de 0,4 GB sobre un base de 4B parámetros logra un 88,20% de All-12 Pass@1 en el conjunto hard_test, superando al base sin ajustar (16,80%) y situándose al nivel de modelos frontera de 27B a 120B parámetros evaluados zero-shot, como Qwen3.8-27B (90,00%), Gemma-4-31B-IT (88,80%) o DeepSeek-V3.2 (88,80%). Se distribuye bajo licencia Apache-2.0, con una versión GGUF publicada para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA de 0,4 GB sobre base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en flintglass/PrismCEL-4B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT sobre Qwen/Qwen3.5-4B, entrenado mediante LoRA SFT sobre el corpus flintglass/PrismCEL-Hard-Corpus. El corpus consta de 3.200 ejemplos de entrenamiento, 300 de validación y 500 de hard_test no visto, con un total de 48.000 ejecuciones CEL en vivo mediante el oráculo celpy. El checkpoint seleccionado corresponde a la época 2, con un All-12 Pass@1 de validación del 78,33%.

La innovación técnica principal es el pipeline de verificación por ejecución: cada tarea se valida contra 12 payloads JSON adversarios (6 visibles y 6 ocultos) usando celpy como oráculo. Tanto el conjunto de entrenamiento como el hard_test fueron sintetizados por el mismo pipeline dual-model con oráculo celpy sobre dominios de seguridad y política estrictamente disjuntos. El pipeline de evaluación emplea decodificación greedy con temperatura 0,0.

## Capacidades

- Generación de expresiones CEL (Common Expression Language) para políticas de seguridad y admission control.
- Síntesis de políticas para Kubernetes, IAM y Envoy.
- Policy-as-code verificado por ejecución contra payloads JSON adversarios.
- Generación de texto conversacional (pipeline text-generation).
- Capacidad de generalización a payloads ocultos no vistos durante el entrenamiento (88,80% en Hidden 6/6).
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Admission control en Kubernetes: el modelo genera expresiones CEL para validar objetos Kubernetes contra políticas de seguridad, aprovechando su entrenamiento específico en admission y su verificación contra payloads JSON adversarios.
- Políticas IAM: síntesis de condiciones CEL para control de acceso basado en atributos, con una tasa de validez sintáctica del 99,20% que reduce la necesidad de revisión manual.
- Configuración de Envoy: generación de expresiones CEL para filtros y reglas de enrutamiento en proxies Envoy, un caso directamente cubierto por el corpus de entrenamiento.
- Policy-as-code en pipelines CI/CD: integración del adaptador en flujos de validación de políticas donde se requiera generar o corregir expresiones CEL de forma automática antes del despliegue.
- Auditoría y remediación de políticas: dado el bajo consumo de tokens (130,4 de media, un 19,4% menos que el base), el modelo es adecuado para procesar grandes volúmenes de políticas existentes y proponer correcciones.
- Generación asistida en editores y herramientas de desarrollo: el adaptador puede desplegarse sobre el base Qwen3.5-4B para autocompletar expresiones CEL en IDE o en herramientas de policy-as-code, con latencia reducida al ejecutarse sobre un modelo de 4B.

## Benchmarks y rendimiento

Resultados en el conjunto hard_test (n = 500, 6.000 evaluaciones CEL en vivo, greedy temp = 0,0):

| Modelo | All-12 Pass@1 | Valid CEL | Visible 6/6 | Hidden 6/6 | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismCEL-4B (entrenado) | 88,20% | 99,20% | 95,40% | 88,80% | 130,4 |
| Qwen/Qwen3.5-4B (base) | 16,80% | 66,80% | 21,40% | 19,00% | 161,8 |
| Qwen3.8-27B | 90,00% | 97,60% | 93,60% | 90,00% | 161,3 |
| Gemma-4-31B-IT | 88,80% | 95,80% | 91,60% | 89,00% | 198,3 |
| DeepSeek-V3.2 | 88,80% | 99,20% | 92,60% | 88,80% | 173,0 |
| GPT-OSS-120B | 75,60% | 82,80% | 79,40% | 75,60% | 373,4 |
| Qwen3.6-35B-A3B | 71,80% | 95,00% | 78,00% | 72,40% | 161,0 |

Los modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un base de 4B, los requisitos son los del base Qwen/Qwen3.5-4B más el adaptador (0,4 GB en disco).
- GPU recomendadas: no especificadas por el autor.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del base (4B) sugiere viabilidad en GPU de consumo, pero no se aportan datos.
- Opciones de despliegue: llama.cpp y Ollama mediante la versión GGUF (flintglass/PrismCEL-4B-GGUF); PEFT para carga del adaptador sobre el base.
- Latencia y throughput: no disponibles; el benchmark reporta una media de 130,4 tokens generados por tarea frente a 161,8 del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCEL-4B | Base 4B + LoRA | No disponible | 88,20% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 16,80% | No disponible | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 90,00% | No disponible | OpenRouter (evaluación) |
| Gemma-4-31B-IT | 31B | No disponible | 88,80% | No disponible | OpenRouter (evaluación) |
| DeepSeek-V3.2 | No disponible | No disponible | 88,80% | No disponible | OpenRouter (evaluación) |

## Limitaciones y advertencias

- Sesgos: no documentados por el autor.
- Riesgo de alucinación: el 0,80% de expresiones CEL inválidas en hard_test indica que la validez sintáctica no es total; se recomienda validar con celpy antes de aplicar políticas en producción.
- Limitación de idioma: solo inglés; no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Caveat de distribución: tanto el entrenamiento como el hard_test fueron sintetizados por el mismo pipeline con oráculo celpy sobre dominios disjuntos; el rendimiento en políticas reales de producción puede diferir del reportado en el conjunto sintético.
- Los modelos frontera de la comparativa se evaluaron zero-shot, no ajustados al corpus, por lo que la comparación no es homogénea en esfuerzo de entrenamiento.
- Longitud de contexto no documentada; el uso en políticas extensas puede verse limitado por la ventana del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCEL-4B
- Versión GGUF: https://huggingface.co/flintglass/PrismCEL-4B-GGUF
- Corpus de entrenamiento y evaluación: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
- Modelo base: Qwen/Qwen3.5-4B (referenciado en la model card)
