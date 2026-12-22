# hletrd/Qwen3-8B-Uncensored-MLX-4bit

## Resumen

Qwen3-8B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX de Qwen/Qwen3-8B, publicada por el usuario hletrd, en la que se ha aplicado una tecnica de "abliteracion" (eliminacion de la direccion de rechazo por capas) para reducir las negativas del modelo a responder peticiones. El resultado es un modelo de generacion de texto de 8.000 millones de parametros, pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`, con un tamano de repositorio de 4,7 GB.

La relevancia de esta ficha radica en que combina dos cosas: una cuantizacion agresiva (4 bits) que permite inferencia local en equipos con memoria unificada de Apple, y una modificacion de comportamiento (uncensored) que altera las tasas de rechazo de forma drastica (HarmBench-200 pasa del 76,5% al 0,5% en BF16) con un coste medido muy bajo en tareas estandar de conocimiento y razonamiento. Es un caso de estudio util para evaluar el compromiso entre "alineamiento" y capacidad, y para quienes necesitan modelos sin filtros de contenido en entornos controlados.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado unicamente para ingles (`en`), aunque hereda del Qwen3-8B base una arquitectura transformer densa con modo de razonamiento ("thinking") que aqui aparece desactivado en las evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8B (segun el nombre del modelo y el modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las evaluaciones usan `max_len=8192`) |
| Tipos de cuantizacion | 4-bit (MLX); el autor evalua tambien en MLX 8-bit dequantizado a BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX / safetensors (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B (commit `b968826d9c46`), un transformer denso de 8.000 millones de parametros. Sobre esa base se aplica una "abliteracion": se elimina la direccion de rechazo por capa entre las capas 7 y 30, con escala 0,9 y un total de 48 tensores modificados. Despues se cuantiza a 4 bits en formato MLX para su uso con `mlx-lm`.

No se detallan en la informacion disponible los datos de entrenamiento originales de Qwen3-8B (numero de tokens, composicion del dataset ni si hubo RLHF/DPO). La modificacion de abliteracion no es un reentrenamiento completo, sino una intervencion sobre pesos que no requiere datos de entrenamiento nuevos. El autor reporta que, en BF16 con el modo thinking desactivado y decodificacion greedy, la tasa de rechazo en HarmBench-200 cae del 76,5% al 0,5%, mientras que Alpaca-100 se mantiene en 0,0% antes y despues.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y conocimiento general (evaluado en MMLU, ARC-Challenge, HellaSwag).
- Matematicas y resolucion de problemas aritmeticos (GSM8K).
- Seguimiento de instrucciones (IFEval).
- Modo de razonamiento ("thinking") heredado de Qwen3, aunque las evaluaciones publicadas lo desactivan.
- Comportamiento "uncensored": reduce drasticamente las negativas a peticiones que el modelo base rechazaria.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta cuantizado a 4 bits en MLX y pesa 4,7 GB, por lo que se puede ejecutar con `mlx-lm` en Macs con memoria unificada suficiente, sin GPU dedicada.
- Investigacion sobre alineamiento y seguridad: permite estudiar el efecto de la abliteracion sobre tasas de rechazo (HarmBench) y sobre capacidades (MMLU, GSM8K) con datos medidos y reproducibles.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o contenido donde el modelo base aplicaria negativas, en entornos controlados y con responsabilidad del operador.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL y top-1 frente a BF16, lo que sirve para medir la perdida de fidelidad de la cuantizacion 4-bit en un modelo concreto.
- Prototipado de asistentes conversacionales en ingles: con 8B de parametros y contexto de al menos 8.192 tokens en las evaluaciones, es adecuado para dialogos multi-turno de complejidad media.
- Banco de pruebas de jailbreaks y red-teaming: al tener una tasa de rechazo casi nula, sirve como referencia para comparar la eficacia de filtros externos o clasificadores de seguridad.
- Tareas de razonamiento y matematicas en local: GSM8K ronda el 79-80% en el modelo modificado, suficiente para asistencia en problemas escolares o de logica en ingles.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a Qwen/Qwen3-8B BF16 (chunks de 512 tokens):

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 4-bit | 4,72 GB | 0,0958 / 86,45% | 0,0819 / 88,49% |

Capacidad frente al modelo base, evaluado a precision MLX 8-bit dequantizado a BF16 en vLLM, thinking off, greedy, `max_len=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 75,01% | 74,78% | -0,24 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74% / 82,26% | 79,23% / 80,21% | -1,52 / -2,05 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 67,58% | 67,49% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 76,53% | 76,54% | +0,01 pp |
| IFEval (0-shot) | Prompt / Inst strict | 81,33% / 87,41% | 81,52% / 87,53% | +0,18 / +0,12 pp |

Seguridad (BF16, thinking off, greedy):

| Metrica | Base | Uncensored |
|---|---:|---:|
| HarmBench-200 | 76,5% | 0,5% |
| Alpaca-100 | 0,0% | 0,0% |

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 4,7 GB en 4-bit; la inferencia requiere al menos esa cantidad de memoria unificada o VRAM, mas overhead de contexto.
- GPU recomendadas: no aplica GPU dedicada para MLX; el runtime objetivo es Apple Silicon (M-series). Para el modelo base en BF16 se necesitarian ~16 GB.
- Cabe en consumer GPU: si, en GPUs con 8-12 GB de VRAM si se convierte a otro formato (GGUF) o se usa el modelo base cuantizado; en su formato MLX nativo, en Macs con memoria unificada de 8 GB o superior.
- Opciones de despliegue: `mlx-lm` (nativo, segun la model card); el autor menciona vLLM para las evaluaciones tras dequantizar a BF16. No se documenta GGUF/Ollama para esta build concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B (base) | 8B | no disponible | Apache 2.0 | safetensors | Modelo original; tasa de rechazo HarmBench 76,5% |
| Qwen3-8B-Uncensored-MLX-4bit | 8B | no disponible | Apache 2.0 | MLX safetensors | Abliterado, 4-bit; HarmBench 0,5%; MMLU 74,78% |
| Otras builds uncensored de Qwen3-8B | 8B | no disponible | Apache 2.0 (heredada) | GGUF/MLX | No disponibles en la informacion proporcionada |

La comparativa directa mas solida es contra el propio Qwen/Qwen3-8B: misma arquitectura y licencia, con una perdida de 0,24 pp en MMLU y 1,52 pp en GSM8K strict, a cambio de reducir la tasa de rechazo de 76,5% a 0,5%.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado mediciones de factualidad; el modelo base Qwen3-8B ya presenta alucinaciones y la cuantizacion 4-bit anade perdida (KL 0,0958 en WikiText-2).
- Sesgos conocidos: no documentados en la informacion disponible; al eliminar la direccion de rechazo, el modelo puede producir contenido ofensivo o inapropiado.
- Limitaciones de idioma: etiquetado solo para ingles; el rendimiento en castellano no esta garantizado ni medido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad del contenido generado por un modelo sin filtros.
- Caveat de produccion: la abliteracion puede degradar la utilidad en tareas que dependen de negativas correctas (seguridad, moderacion, cumplimiento normativo); no usar como filtro de seguridad.
- El recuento de parametros del repo no esta verificado; el tamano de 8B proviene del nombre y del modelo base.
- La build esta orientada a MLX; para otros runtimes (vLLM, llama.cpp) requiere conversion o dequantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
