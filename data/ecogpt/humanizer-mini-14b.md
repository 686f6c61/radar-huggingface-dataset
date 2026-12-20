# ecogpt/humanizer-mini-14b

## Resumen

EcoGPT Humanizer Mini 14B (BF16) es un modelo denso de 14,8B parámetros derivado de Qwen/Qwen3-14B mediante destilación one-shot del modelo profesor EcoGPT Humanizer v195b (122,6B). Lo desarrollan Karsten Palmer (@karsten-ml) y EcoGPT, y su propósito es reescribir borradores de texto para que suenen a escritura humana natural, manteniendo voz, registro, estructura de párrafos, cifras, nombres propios, citas y marcadores de posición sin añadir información nueva.

El modelo emplea una plantilla ChatML directa sin bloques de razonamiento (etiquetas think ausentes), de modo que devuelve la reescritura de inmediato y es compatible con vLLM, llama.cpp, Ollama, LM Studio y MLX. Se distribuye en BF16 con pesos safetensors y un tamaño de repositorio de 29,5 GB.

Su relevancia radica en que comprime la capacidad de un profesor de 122,6B en un estudiante de 14,8B que cabe en GPU de consumo (12-16 GB de VRAM según el autor), con una fidelidad mecánica superior a la del propio profesor en la evaluación publicada (75,0% frente a 53,1%) y una tasa de aprobación conjunta del 37,5% en el conjunto de evaluación interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), plantilla ChatML sin bloques de razonamiento |
| Parametros totales | 14,8B (según model card; el recuento de parámetros del Hub no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | BF16 nativo; variantes publicadas en FP8, GGUF, MLX-8bit y MLX-4bit |
| Idiomas soportados | Inglés (en) |
| Licencia | MRL-0.1 (Mistral AI Research License), solo uso no comercial / investigación |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Qwen/Qwen3-14B (arquitectura estudiante), destilado a partir de EcoGPT Humanizer v195b, un modelo profesor de 122,6B derivado a su vez de mistralai/Mistral-Large-Instruct-2411. La destilación es de tipo one-shot sobre la tarea de reescritura humanizadora, con el objetivo de transferir el comportamiento del profesor a un estudiante mucho más pequeño y desplegable en hardware de consumo.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la destilación de un profesor de 122,6B a un estudiante de 14,8B con ganancia en fidelidad mecánica (75,0% frente a 53,1% del profesor) y retención de números del 93,6% frente al 88,9% del profesor, a costa de una tasa de aprobación conjunta algo menor (37,5% frente a 48,4%). El modelo usa una plantilla ChatML limpia sin etiquetas think, lo que elimina la latencia de un modo de razonamiento explícito.

## Capacidades

- Reescritura de texto para estilo humano: transforma borradores con voz, registro y punto de vista preservados.
- Fidelidad estructural: mantiene la estructura de párrafos y todos los elementos numerados o con viñetas.
- Preservación de hechos: retiene nombres propios, números, fechas, citas directas, URL, marcadores de posición y encabezados.
- Control de longitud: ratio de longitud mediano de 0,95x respecto al original.
- Modo de escritura one-shot sin razonamiento explícito (sin etiquetas think), con salida directa de la reescritura.
- Compatibilidad con plantilla ChatML y tokens de parada `<|im_end|>` y `<|endoftext|>`.
- Sin capacidades de visión, audio, tool calling ni agentes multi-paso documentadas.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Reescritura de correos y memorandos internos: el modelo recibe el borrador como mensaje de usuario único y devuelve una versión con tono humano, preservando cifras, fechas y encabezados de sección; es adecuado porque su fidelidad mecánica del 75,0% reduce el riesgo de perder datos en comunicaciones corporativas.
- Edición de ensayos y prosa académica: se usa para suavizar patrones de escritura artificial en textos de estudiantes manteniendo citas directas y estructura de párrafos, gracias a la retención de números del 93,6%.
- Explicaciones técnicas para documentación: reescribe explicaciones técnicas para que suenen naturales sin añadir conocimiento externo, ya que el prompt recomendado prohíbe inventar detalles.
- Procesamiento por lotes en pipelines editoriales: con vLLM y prefix caching se pueden reescribir lotes de borradores con la configuración de muestreo recomendada (temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08).
- Despliegue local en estaciones de trabajo: al caber en 12-16 GB de VRAM (o 16-24 GB en Mac) según el autor, sirve para herramientas de escritura offline en equipos de desarrollo.
- Evaluación comparativa de detectores de IA: el modelo se usa como generador controlado en experimentos que miden la tasa de aprobación de detectores como DualDet, GPTZero o Pangram, dado que la model card publica resultados con el conjunto de 64 documentos.
- Reescritura de documentación de producto: mantiene URL, marcadores de posición y encabezados, lo que permite aplicarlo a guías y manuales sin romper enlaces ni secciones.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre un conjunto de 64 borradores escritos por IA estrictamente disjuntos (memorandos, correos, ensayos, prosa académica y explicaciones técnicas), en una sola pasada (K=1), con el detector ecogpt/dualdet-v3-9b como sustituto calibrado de GPTZero 5.0b y Pangram 4.1 (no son puntuaciones de API en vivo):

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher v195b-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 14B (BF16) | 24/64 (37.5%) | 44/64 (68.8%) | 24/64 (37.5%) | 75.0% | 28.1% | 0.95x | 0.936 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12-16 GB en BF16 según el autor; el repositorio ocupa 29,5 GB en safetensors BF16.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en 12-16 GB de VRAM y en Mac de 16-24 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB de VRAM; las variantes FP8, GGUF y MLX reducen aún más el requisito.
- Opciones de despliegue: vLLM (ejemplo oficial con `--max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la evaluación interna | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 14B (BF16) | 14,8B denso | 4096 tokens | Joint Pass 37,5%; Strict 28,1%; fidelidad mecánica 75,0% | MRL-0.1 (no comercial) | Hugging Face, variantes FP8/GGUF/MLX |
| EcoGPT Humanizer v195b (profesor) | 122,6B | no disponible | Joint Pass 48,4%; Strict 20,3%; fidelidad mecánica 53,1% | MRL-0.1 | Hugging Face (nvfp4) |
| EcoGPT Humanizer Mini 9B | 9B denso | no disponible | no disponible | MRL-0.1 | Hugging Face, variantes FP8/GGUF/MLX |
| EcoGPT Humanizer Mini 27B | 27B denso | no disponible | no disponible | MRL-0.1 | Hugging Face, variantes FP8/GGUF/MLX |

## Limitaciones y advertencias

- Licencia MRL-0.1: uso solo no comercial y de investigación; el uso comercial requiere una licencia separada de Mistral AI.
- Obligación de atribución (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicación debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación: el prompt recomendado prohíbe añadir detalles, conocimiento externo o afirmaciones nuevas, pero no hay garantía formal de que el modelo lo cumpla en todos los casos.
- Evaluación con detector sustituto: los resultados de DualDet son un sustituto calibrado de GPTZero y Pangram, no puntuaciones de API en vivo.
- Tasa de aprobación conjunta del 37,5%: más de la mitad de los borradores no superan simultáneamente ambos detectores en la evaluación publicada.
- Contexto limitado a 4096 tokens en el ejemplo de despliegue; documentos más largos requieren troceado.
- Sin capacidades de tool calling, agentes, visión ni audio documentadas.
- El recuento de parámetros del Hub no está verificado; el tamaño de pesos no debe inferirse de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Detector DualDet: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Variante 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Flagship 122,6B: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio EcoGPT: https://ecogpt.com/study
- Contacto de licencias Mistral AI: https://mistral.ai/contact/
