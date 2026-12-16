# flintglass/Gemma-4-E4B-PrismOpenAPI

## Resumen

`flintglass/Gemma-4-E4B-PrismOpenAPI` es un adaptador LoRA PEFT de ajuste supervisado (SFT) sobre el modelo instructivo `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. Su objetivo es especializar un modelo de ~4.000 millones de parametros en la sintesis de especificaciones REST OpenAPI 3.1.0 validas y ejecutables, incluyendo esquemas JSON y contratos de peticion/respuesta coherentes.

El modelo se entrena exclusivamente sobre `flintglass/PrismOpenAPI-Hard-Corpus`, un corpus 100% sintetico verificado con `openapi-spec-validator` y `Draft202012Validator` que cubre 14 dominios de API. El resultado es una mejora muy pronunciada en la tarea objetivo (All-Pass@1 del 2,60% en la base al 89,60% en el adaptador) con una reduccion del 60,5% en tokens generados, lo que lo hace relevante para pipelines de generacion automatizada de contratos de API donde la validez estricta de OpenAPI 3.1 y la ausencia de `nullable: true` heredado son requisitos criticos.

Al tratarse de un adaptador LoRA y no de un modelo completo, el repositorio ocupa solo 0,6 GB y requiere cargar el modelo base `google/gemma-4-e4b-it` para su uso. Existe una version cuantizada en GGUF publicada en un repositorio hermano para inferencia local con Ollama o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `google/gemma-4-e4b-it`) con adaptador LoRA PEFT |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto del modelo base; tamano de repo 0,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`flintglass/Gemma-4-E4B-PrismOpenAPI-GGUF`); cuantizaciones especificas no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA); GGUF en repo hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo (PEFT) entrenado mediante SFT sobre el modelo instructivo `google/gemma-4-e4b-it`. No se especifican en la informacion disponible el rango LoRA, los modulos objetivo, la tasa de aprendizaje ni el numero de tokens de entrenamiento. El checkpoint seleccionado corresponde a la Epoca 1, elegido estrictamente sobre `validation.jsonl` (300 tareas) con un mejor All-Pass@1 de validacion del 88,00%.

El dataset de entrenamiento, `flintglass/PrismOpenAPI-Hard-Corpus`, es 100% sintetico y generado por un pipeline dual con oraculos `openapi-spec-validator` y `Draft202012Validator` a partir de `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`. Los splits usan dominios REST estrictamente disjuntos, y la evaluacion cubre 4 dominios visibles y 4 dominios ocultos no vistos. No se reporta uso de RLHF ni DPO; el entrenamiento es unicamente SFT supervisado sobre datos verificados por ejecucion.

## Capacidades

- Generacion de especificaciones OpenAPI 3.1.0 validas y ejecutables, con esquemas JSON conformes a `Draft202012Validator`.
- Cumplimiento estricto de higiene OpenAPI 3.1: ausencia de `nullable: true` heredado de versiones anteriores (95,80% de limpieza 3.1 frente al 90,20% de la base).
- Sintesis de contratos de peticion y respuesta verificables estructuralmente para endpoints REST.
- Generacion de texto y comportamiento conversacional heredado del modelo base instructivo.
- Capacidad de generalizacion a dominios de API no vistos durante el entrenamiento (89,80% de acierto en el conjunto oculto de 4 dominios).
- Eficiencia en longitud de salida: media de 451,7 tokens frente a 1.144,3 del modelo base, una reduccion del 60,5%.
- Soporte multilingue limitado al ingles (`en`).
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la informacion proporcionada (dependera de las capacidades del modelo base `google/gemma-4-e4b-it`).

## Casos de uso

- Generacion automatizada de contratos OpenAPI en pipelines de diseno de API: el adaptador produce especificaciones 3.1.0 validas por `openapi-spec-validator` en un 95,80% de los casos, lo que permite integrarlo en un flujo de CI/CD que valide y rechace automaticamente las especificaciones no conformes antes de publicarlas.
- Migracion de especificaciones OpenAPI 3.0 a 3.1: la tasa de limpieza 3.1 del 95,80% (frente al 90,20% de la base) y la eliminacion de `nullable: true` lo hacen adecuado para tareas de modernizacion de contratos existentes.
- Generacion de esquemas JSON de peticion y respuesta: el modelo sintetiza payloads conformes a `Draft202012Validator` con un 94,60% de acierto en los 4 payloads visibles por endpoint, util para crear mocks y fixtures de pruebas.
- Documentacion de APIs internas a partir de descripciones funcionales: al ser un modelo de ~4B con adaptador ligero, puede desplegarse en infraestructura modesta para generar borradores de especificacion que luego revisa un ingeniero.
- Asistencia en IDEs y editores de API: el modelo puede sugerir endpoints y esquemas coherentes con un dominio REST dado, reduciendo el trabajo manual en herramientas tipo editor de OpenAPI.
- Evaluacion comparativa de calidad de API: el propio corpus y las metricas (All-Pass@1, Vis-4, Hid-4) sirven como banco de pruebas para comparar modelos en tareas de sintesis de especificaciones, con un modelo de 4B que iguala a modelos frontier de 27B-120B en esta tarea concreta.
- Generacion de contratos para dominios nuevos: el 89,80% de acierto en los 4 dominios ocultos indica capacidad de generalizacion razonable a dominios de API no vistos durante el entrenamiento.

## Benchmarks y rendimiento

Evaluacion sobre `PrismOpenAPI-Hard` (`hard_test`, n = 500 especificaciones / 4.000 validaciones de payload, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=1536`, usando `openapi-spec-validator` (`OpenAPIV31SpecValidator`), comprobaciones estrictas de higiene OpenAPI 3.1 y `Draft202012Validator`:

| Modelo | All-Pass@1 | Valid 3.1.0 | 3.1 Clean | Vis-4 | Hid-4 | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismOpenAPI` (Ep 1) | 89,60% | 95,80% | 95,80% | 94,60% | 89,80% | 451,7 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 2,60% | 95,40% | 90,20% | 3,60% | 3,00% | 1.144,3 |
| `Qwen3.8-27B` | 93,20% | 98,20% | 98,20% | 97,00% | 94,00% | 1.107,0 |
| `Gemma-4-31B-IT` | 89,00% | 94,80% | 94,80% | 92,00% | 89,60% | 1.071,6 |
| `DeepSeek-V3.2` | 88,60% | 98,60% | 98,40% | 96,00% | 89,80% | 1.049,5 |
| `GPT-OSS-120B` | 88,40% | 98,60% | 98,40% | 94,60% | 89,60% | 1.029,7 |
| `Qwen3.6-35B-A3B` | 7,60% | 68,40% | 67,80% | 8,00% | 7,80% | 1.143,8 |

Nota del autor: los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste sobre este corpus. Todos los splits usan dominios REST estrictamente disjuntos sintetizados por el mismo pipeline con oraculos `openapi-spec-validator` y `Draft202012Validator`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA es ligero (repo de 0,6 GB) y el modelo base `google/gemma-4-e4b-it` de ~4B requiere aproximadamente 8-10 GB en FP16/BF16, aunque la cifra exacta no esta publicada.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano del modelo base (~4B), cabria en GPU de consumo como RTX 4090 (24 GB) en BF16 y en GPUs de 8-16 GB con cuantizacion GGUF.
- Cabe en GPU de consumo: previsiblemente si, en GPUs con 8 GB o mas usando cuantizacion GGUF; no confirmado con datos del autor.
- Opciones de despliegue: PEFT con `transformers` (cargando adaptador sobre el base), `ollama` y `llama.cpp` mediante el repositorio GGUF hermano.
- Latencia y throughput estimados: no disponibles. El dato de eficiencia reportado es de longitud media de salida (451,7 tokens frente a 1.144,3 de la base), no de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismOpenAPI` | ~4B base + LoRA | No disponible | 89,60% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `google/gemma-4-e4b-it` | ~4B | No disponible | 2,60% | No disponible en la informacion | Hugging Face |
| `Gemma-4-31B-IT` | ~31B | No disponible | 89,00% | No disponible en la informacion | Hugging Face |
| `Qwen3.8-27B` | ~27B | No disponible | 93,20% | No disponible en la informacion | OpenRouter |
| `DeepSeek-V3.2` | No disponible | No disponible | 88,60% | No disponible en la informacion | OpenRouter |
| `GPT-OSS-120B` | ~120B | No disponible | 88,40% | No disponible en la informacion | OpenRouter |

La comparativa relevante es que un modelo de ~4B con adaptador LoRA iguala o supera en All-Pass@1 a modelos de 27B-120B evaluados zero-shot, con un 60,5% menos de tokens generados, a costa de estar especializado en una unica tarea (sintesis OpenAPI 3.1).

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado exclusivamente para sintesis OpenAPI 3.1.0; su rendimiento en tareas generales de generacion de texto, codigo o razonamiento no se ha evaluado y previsiblemente se degrada respecto al modelo base.
- Idioma: solo ingles (`en`); no se reporta soporte para castellano ni otros idiomas.
- Datos 100% sinteticos: el corpus de entrenamiento y evaluacion es generado por un pipeline dual, lo que puede introducir sesgos de distribucion hacia los dominios sintetizados y no garantiza el rendimiento en APIs reales con estilos o convenciones distintas.
- Riesgo de alucinacion en esquemas: aunque la tasa de validez 3.1.0 es del 95,80%, un 4,20% de especificaciones no son validas y un 10,20% de payloads ocultos fallan; en produccion conviene validar siempre con `openapi-spec-validator` y `Draft202012Validator`.
- Dependencia del modelo base: requiere cargar `google/gemma-4-e4b-it`; las condiciones de licencia del base deben verificarse aparte, aunque el adaptador se publica como Apache-2.0.
- Contexto no documentado: no se especifica la longitud de contexto, lo que impide evaluar su uso en especificaciones muy extensas.
- Sin datos de tool calling ni agentes: no hay evidencia publicada de soporte para function calling o razonamiento multi-paso en este adaptador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: senal de que el modelo es muy reciente y no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismOpenAPI
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismOpenAPI-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOpenAPI-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
