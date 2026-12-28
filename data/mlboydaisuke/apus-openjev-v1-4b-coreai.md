# mlboydaisuke/APUS-OpenJev-v1-4B-CoreAI

## Resumen

APUS-OpenJev-v1-4B-CoreAI es un paquete de pesos cuantizados en formato `.aimodel` para el runtime Core AI de Apple (iOS 27 / macOS 27), derivado de `apus-ailab/APUS-Reflex-4B`, que a su vez es un ajuste fino de Qwen3.5-4B. El modelo no es un generador de texto conversacional al uso: es un modelo de decisión ("system-one") cuya salida se interpreta como una distribución de probabilidad sobre hasta 16 criterios ordenados, leída directamente desde los logits de los tokens correspondientes a las letras A–P (ids 32–47 en el tokenizador de Qwen3.5).

El autor lo publica como `mlboydaisuke/APUS-OpenJev-v1-4B-CoreAI` bajo licencia Apache-2.0, con etiquetas `coreai`, `qwen3_5`, `decision-model` y `system-one`. La importación está pensada para tareas de enrutado de flujos de trabajo, selección de acciones de navegador y juicios proposicionales, no para diálogo general.

La relevancia actual es práctica: Core AI es el sucesor de Core ML presentado por Apple para ejecutar modelos PyTorch exportados (`.aimodel`) en GPU o Neural Engine. Este bundle conserva la ruta de texto de 32 capas del Qwen3.5-4B original, con cuantización `int8hu --head-sym` y una ventana exportada limitada a 4.096 tokens, lo que permite echar modelos de 4B en hardware Apple Silicon sin salir del ecosistema nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5-4B; se exporta la ruta de texto de 32 capas (16 capas en la evaluación reducida reportada por el autor) |
| Parametros totales | 4B nominales según el nombre del modelo base (Qwen3.5-4B); número exacto no disponible |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (límite del bundle exportado; la fuente admitía hasta 8.192) |
| Tipos de cuantizacion | `int8hu --head-sym` (int8 con cabecera simétrica) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (bundle Core AI, runtime iOS 27 / macOS 27); pesos fuente BF16 fusionados en el checkpoint-5949 |
| Tamano del repo | 5,8 GB |

## Arquitectura y entrenamiento

El modelo es una adaptación de Qwen3.5-4B (transformer denso de 32 capas en su ruta de texto) ajustada como modelo de decisión. No genera texto libre: recibe un estado compartido, instrucciones y un conjunto ordenado de 2 a 16 criterios, y devuelve una distribución de probabilidad calculada con softmax (T = 1) sobre los logits de los tokens `A`–`P` en el índice `logits[0, -1, label_ids]`. El checkpoint de origen es `apus-ailab/APUS-OpenJev-v1-4B`, revisión `65797c526c27c4d24f564333779162cd4a64328e`, con los pesos BF16 fusionados de un fine-tune.

El contrato de decisión se denomina `jev.dynamic.prompt.v2`: acepta `id`, `group_id`, un `state` no vacío, `instructions` no vacías, un `primitive` (`choice`, `noul` o `score_level`) y entre 2 y 16 criterios ordenados con `id` y `description`. El estado, si es JSON, se serializa como texto. La plantilla de usuario se compila como un único mensaje con `add_generation_prompt=True` y `enable_thinking=False` (etiquetas think cerradas en la plantilla), y se codifica con `add_special_tokens=False`; la posición de respuesta es `len(ids)-1`. La exportación al bundle Core AI emplea el exportador de Qwen3.5-4B del zoo sin cambios (`coreai.llm.export`), con la cuantización `int8hu --head-sym` y un límite máximo de 4.096 tokens.

El ajuste se realizó con lecturas de logits sobre etiquetas de letra en lugar de una pérdida de generación textual. El autor reporta que la fusión BF16 mantiene 160/160 acuerdos de decisión, pero su validación estricta de deriva de probabilidad falló: el máximo |Δp| observado fue 0,061457 a 32 capas y 0,092269 a 16 capas, frente al umbral original de ≤0,05. Según el autor, el modelo retiene la cabecera LM del vocabulario completo.

## Capacidades

- Selección de acciones de navegador: recibe un estado de página en JSON y criterios etiquetados A–P, y devuelve una distribución sobre la siguiente acción.
- Enrutado de flujos de trabajo: `primitive` de tipo `choice` para elegir entre ramas ordenadas.
- Juicios proposicionales: primitivas `noul` y `score_level` para decidir o puntuar entre opciones descritas.
- Modo de pensamiento desactivado de forma explícita en la plantilla (etiquetas think vacías), lo que reduce latencia.
- Retiene la cabecera LM del vocabulario (Qwen3.5), aunque el uso previsto es leer los logits de las letras.
- Multilingüe limitado: `en` y `zh` según las etiquetas de idioma.
- Decodificación especulativa y llamadas a herramientas: no documentadas en la información disponible.

## Casos de uso

- Agentes de navegador en producción: el modelo elige la siguiente acción (rellenar un campo, pulsar un botón, hacer scroll, detenerse) a partir de un estado JSON de la página. Con 16 criterios etiquetados A–P cubre la mayoría de las acciones discretas de un agente web sin necesidad de salida en texto libre.
- Enrutado de flujos de trabajo internos: en lugar de un clasificador dedicado por caso, el `primitive: choice` unifica la selección entre hasta 16 ramas de un workflow con descripciones en lenguaje natural.
- Sistemas "system-one" de baja latencia: para activaciones en las que el modelo debe decidir en una pasada, la etiqueta `system-one` indica que no se espera una cadena de razonamiento explícita.
- Control de permisos y validación de formularios: el estado y las instrucciones pueden describir reglas; los criterios cubren las ramas permitidas (por ejemplo, "esperar a que termine la carga" o "detenerse porque la tarea ya está confirmada").
- Enrutado en aplicaciones Edge para Apple: al exportarse a `.aimodel`, puede desplegarse en iOS 27 / macOS 27 usando GPU o Neural Engine sin servidor; según el autor, Core AI rinde a 94 tok/s en un Qwen3-8B 4-bit en M4 Max, aunque no se publican mediciones de esta variante.
- Evaluación de decisiones con estado estructurado: útil como módulo de evaluador en pipelines que generan el estado como JSON y quieren una señal de probabilidad (softmax sobre criterios) en lugar de una cadena.
- Selección de opciones en cuestionarios y atributos: los benchmarks reportados por el autor usan paneles de BoolQ, MNLI, HelpSteer3 y decisiones de atributos, lo que sugiere uso directo en tareas de clasificación de enunciados.

## Benchmarks y rendimiento

| Evaluacion | Resultado reportado | Notas |
|---|---|---|
| Frozen80 development panel (profundidad completa, 32 capas) | 66/80 (82,50%) | Medición del autor, no re-medida; panel de ingeniería reutilizado que cubre Browser, HelpSteer3, BoolQ, MNLI y decisiones de atributos |
| Evaluación fusionada, 16 capas | 61/80 | `merged-evaluation.json` del checkpoint de origen |
| Acuerdo de decisión antes/después de fusión BF16 | 160/160 | Reportado por el autor |
| Máximo deriva de probabilidad (gate ≤0,05) | 0,061457 a 32 capas; 0,092269 a 16 capas | El gate falló; el autor lo documenta explícitamente |

Los resultados provienen del autor y no se han reproducido. El panel no es un benchmark ciego ni una tasa de éxito de navegador. No hay resultados publicados de MMLU, HumanEval o GSM8K para este bundle.

## Requisitos de hardware

- VTAM estimada: no disponible en la información proporcionada; el bundle pesa 5,8 GB en disco, coherente con una cuantización int8 de un modelo de 4B más el vocabulario.
- Hardware objetivo: Apple Silicon con iOS 27 / macOS 27 (GPU o Neural Engine) mediante el runtime Core AI. No se publica compatibilidad con CUDA ni con GPUs NVIDIA.
- GPU recomendada: no disponible. Como referencia externa del runtime, el autor cita 94 tok/s en un Qwen3-8B 4-bit sobre un M4 Max GPU (protocolo de `apple-silicon-llm-bench`, macOS 27 beta 26A5353q, 2026-06-11); no hay cifras para esta variante concreta.
- ¿Cabe en GPU de consumidor? En Apple Silicon de gama M, sí, siempre que se ejecute el runtime Core AI; en cuantización int8 de 4B el peso de los parámetros ronda los 4 GB, aunque no hay desglose oficial de memoria.
- Opciones de despliegue: runtime Core AI nativo (iOS 27 / macOS 27); vLLM, llama.cpp, Ollama o TGI no están soportados para `.aimodel` según la información disponible.
- Latencia y throughput: no disponible para este bundle concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APUS-OpenJev-v1-4B-CoreAI (este) | 4B nominales, cuantización int8hu | 4.096 tokens | 66/80 en Frozen80 (32 capas), 61/80 a 16 capas, medición del autor | Apache-2.0 | Hugging Face, requiere Core AI iOS 27 / macOS 27 |
| APUS-OpenJev-v1-4B (origen) | 4B nominales, BF16 | 8.192 tokens según el contrato del autor | 66/80 en Frozen80 (32 capas), 61/80 a 16 capas | no disponible en esta ficha | Hugging Face, pesos BF16 |
| APUS-Reflex-4B | 4B nominales | no disponible | no disponible | no disponible en esta ficha | Hugging Face; modelo base de este bundle |
| Qwen3.5-4B | 4B nominales | no disponible | no disponible | no disponible en esta ficha | Hugging Face; base del ajuste |

Los dos primeros son el mismo modelo en dos formatos; el bundle Core AI reduce el contexto a 4.096 tokens y cambia el formato de pesos. No hay benchmarks públicos comparables para los modelos base.

## Limitaciones y advertencias

- Uso restringido por contrato: está diseñado para devolver una distribución sobre 2–16 criterios etiquetados A–P, no para generación libre. Usarlo como chatbot o para completar texto no es el caso de uso documentado.
- Límite de contexto reducido: el bundle requiere como máximo 4.096 tokens, frente a los 8.192 que admitía la fuente; estados JSON grandes pueden truncarse.
- Etiquetas A–P con ids 32–47: el procedimiento asume que cada letra es un único token no especial en el límite de respuesta; un cambio de tokenizador rompe la lectura de logits.
- Deriva de cuantización documentada: el gate de probabilidad ≤0,05 falló (máximo 0,061457 a 32 capas; 0,092269 a 16 capas). El autor no lo oculta, pero implica desviaciones de hasta ~6–9 puntos porcentuales en probabilidad respecto al modelo BF16.
- Resultados del panel no ciegos: el 82,50% proviene de un panel de ingeniería reutilizado, no de un benchmark ciego ni de una tasa de éxito real en navegador; no hay números independientes.
- Idiomas limitados: `en` y `zh`; el rendimiento en castellano no está documentado.
- Sistema operativo: solo Core AI en iOS 27 / macOS 27; no hay soporte CUDA, vLLM ni llama.cpp, lo que limita su despliegue fuera de Apple Silicon.
- Riesgo de alucinación no cuantificado: al leer logits de letras, el fallo se manifiesta como una distribución de probabilidad mal calibrada más que como texto incoherente, pero no hay calibración publicada.
- Restricciones comerciales: la licencia Apache-2.0 permite uso comercial sin royalties; aun así, el modelo base y el origen (`apus-ailab/APUS-OpenJev-v1-4B` y Qwen3.5-4B) deben verificarse por separado, ya que sus licencias no están recogidas en esta ficha.
- Madurez: 29 descargas y 0 likes en la fecha de actualización (2026-12-23), lo que indica ausencia de validación por terceros.

## Enlaces

- Bundle Core AI: https://huggingface.co/mlboydaisuke/APUS-OpenJev-v1-4B-CoreAI
- Bundle Core AI histórico (tag de decisión): https://huggingface.co/mlboydaisuke/APUS-Decision-v1-4B-CoreAI
- Checkpoint de origen: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B
- Revisión concreta del origen: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/tree/65797c526c27c4d24f564333779162cd4a64328e
- Model card del origen: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/blob/65797c526c27c4d24f564333779162cd4a64328e/README.md
- Evaluación fusionada del origen: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/blob/65797c526c27c4d24f564333779162cd4a64328e/merged-evaluation.json
- Modelo base del ajuste: https://huggingface.co/apus-ailab/APUS-Reflex-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencia del benchmark de Apple Silicon citada por el autor: https://github.com/john-rocky/apple-silicon-llm-bench
- Documentation de Core AI / `coreai-torch`: no disponible en la información proporcionada.
